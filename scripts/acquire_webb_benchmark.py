"""Acquire one documented public JWST benchmark, then run the metadata gate.

Run manually: python scripts/acquire_webb_benchmark.py --output validation.json
Requires astroquery, astropy, numpy. No credentials or persistent FITS storage.
"""
import argparse
import json
import tempfile
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

from validate_webb_fits import validate

OBS_ID = "228645392"
NAME = "jw05594-o145_t147_nircam_clear-f322w2_i2d.fits"
URI = "mast:JWST/product/" + NAME
CAP = 256 * 1024 * 1024


def select_product(rows):
    matches = [
        row for row in rows
        if str(row["productFilename"]) == NAME
        and str(row["dataURI"]) == URI
        and str(row["productType"]) == "SCIENCE"
        and int(row["calib_level"]) == 3
    ]
    if len(matches) != 1:
        raise ValueError("Expected exactly one matching science product")
    size = int(matches[0]["size"])
    if not 0 < size <= CAP:
        raise ValueError("Archive size outside transfer budget")
    return size


def copy_bounded(source, destination, expected):
    if not 0 < expected <= CAP:
        raise ValueError("Invalid expected size")
    remaining = expected
    while remaining:
        chunk = source.read(min(1024 * 1024, remaining))
        if not chunk:
            raise ValueError("Truncated response")
        destination.write(chunk)
        remaining -= len(chunk)
    if source.read(1):
        raise ValueError("Response exceeds advertised size")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    from astroquery.mast import Observations

    obs = Observations.query_criteria(obsid=OBS_ID, obs_collection="JWST")
    if len(obs) != 1 or str(obs[0]["dataRights"]).upper() != "PUBLIC":
        raise ValueError("Expected one public JWST observation")
    size = select_product(Observations.get_product_list(obs))
    url = "https://mast.stsci.edu/api/v0.1/Download/file?" + urlencode({"uri": URI})
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / NAME
        with urlopen(url, timeout=60) as response:
            if response.status != 200 or int(response.headers.get("Content-Length", "-1")) != size:
                raise ValueError("Unexpected HTTP status or content length")
            with path.open("wb") as destination:
                copy_bounded(response, destination, size)
        report = validate(path)
        if report["telescope"] != "JWST" or report["instrument"] != "NIRCAM":
            raise ValueError("Unexpected FITS instrument identity")
        if report.get("filter") != "F322W2" or report.get("pupil") != "CLEAR":
            raise ValueError("Unexpected FITS filter or pupil identity")
        report.update({"archive_uri": URI, "observation_id": OBS_ID,
                       "archive_size_bytes": size, "transfer_cap_bytes": CAP})
        with args.output.open("x", encoding="utf-8") as stream:
            json.dump(report, stream, indent=2)
            stream.write("\n")


if __name__ == "__main__":
    main()
