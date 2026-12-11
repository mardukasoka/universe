"""Offline acquisition guard tests; no archive requests."""
import io
import json
import sys
import unittest
from contextlib import nullcontext
from types import ModuleType
from unittest.mock import MagicMock, Mock, patch

import acquire_webb_benchmark as acquisition
from acquire_webb_benchmark import CAP, NAME, URI, copy_bounded, select_product


class AcquisitionTests(unittest.TestCase):
    def row(self, **changes):
        return dict(productFilename=NAME, dataURI=URI, productType="SCIENCE",
                    calib_level=3, size=4, **{}) | changes

    def test_exact_product(self):
        self.assertEqual(select_product([self.row()]), 4)

    def test_reject_wrong_or_duplicate_product(self):
        for rows in ([], [self.row(dataURI="wrong")], [self.row(calib_level=2)],
                     [self.row(productType="AUXILIARY")], [self.row(), self.row()]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                select_product(rows)

    def test_size_limits(self):
        for size in (0, -1, CAP + 1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                select_product([self.row(size=size)])
        self.assertEqual(select_product([self.row(size=CAP)]), CAP)

    def test_exact_transfer(self):
        out = io.BytesIO()
        copy_bounded(io.BytesIO(b"abcd"), out, 4)
        self.assertEqual(out.getvalue(), b"abcd")

    def test_truncated_and_oversized_transfer(self):
        for payload in (b"abc", b"abcde"):
            with self.subTest(payload=payload), self.assertRaises(ValueError):
                copy_bounded(io.BytesIO(payload), io.BytesIO(), 4)

    def test_invalid_expected_size(self):
        for size in (0, -1, CAP + 1):
            with self.subTest(size=size), self.assertRaises(ValueError):
                copy_bounded(io.BytesIO(), io.BytesIO(), size)


    def check_filter_pupil_gate(self, identity, should_publish):
        payload = b"mock"
        archive_client = Mock()
        archive_client.query_criteria.return_value = [{"dataRights": "PUBLIC"}]
        archive_client.get_product_list.return_value = [self.row()]
        astroquery = ModuleType("astroquery")
        astroquery.__path__ = []
        astroquery.mast = ModuleType("astroquery.mast")
        astroquery.mast.Observations = archive_client

        response = io.BytesIO(payload)
        response.status = 200
        response.headers = {"Content-Length": str(len(payload))}
        directory, fits_file, output = MagicMock(), Mock(), Mock()
        directory.__truediv__.return_value = fits_file
        fits_bytes, output_text = io.BytesIO(), io.StringIO()
        fits_file.open.return_value = nullcontext(fits_bytes)
        output.open.return_value = nullcontext(output_text)

        def validate(path):
            self.assertIs(path, fits_file)
            self.assertEqual(fits_bytes.getvalue(), payload)
            return {"telescope": "JWST", "instrument": "NIRCAM", **identity}

        with (
            patch.dict(sys.modules, {"astroquery": astroquery, "astroquery.mast": astroquery.mast}),
            patch.object(sys, "argv", ["acquire_webb_benchmark.py", "--output", "validation.json"]),
            patch.object(acquisition, "Path", side_effect=[output, directory]),
            patch.object(acquisition.tempfile, "TemporaryDirectory", return_value=nullcontext("scratch")),
            patch.object(acquisition, "urlopen", return_value=nullcontext(response)) as download,
            patch.object(acquisition, "validate", side_effect=validate) as gate_input,
        ):
            if should_publish:
                acquisition.main()
            else:
                with self.assertRaisesRegex(ValueError, "Unexpected FITS filter or pupil identity"):
                    acquisition.main()

        directory.__truediv__.assert_called_once_with(NAME)
        fits_file.open.assert_called_once_with("wb")
        download.assert_called_once()
        gate_input.assert_called_once_with(fits_file)
        if should_publish:
            output.open.assert_called_once_with("x", encoding="utf-8")
            report = json.loads(output_text.getvalue())
            self.assertEqual((report["filter"], report["pupil"]), ("F322W2", "CLEAR"))
            self.assertEqual(report["archive_uri"], URI)
        else:
            output.open.assert_not_called()
            self.assertEqual(output_text.getvalue(), "")

    def test_filter_and_pupil_match_publishes_report(self):
        self.check_filter_pupil_gate({"filter": "F322W2", "pupil": "CLEAR"}, True)

    def test_wrong_filter_or_pupil_does_not_publish(self):
        for identity in ({"filter": "F444W", "pupil": "CLEAR"},
                         {"filter": "F322W2", "pupil": "MASKRND"}):
            with self.subTest(identity=identity):
                self.check_filter_pupil_gate(identity, False)

    def test_missing_filter_or_pupil_does_not_publish(self):
        for identity in ({"pupil": "CLEAR"}, {"filter": "F322W2"}):
            with self.subTest(identity=identity):
                self.check_filter_pupil_gate(identity, False)


if __name__ == "__main__":
    unittest.main()
