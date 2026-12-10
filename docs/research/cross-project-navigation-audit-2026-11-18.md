# Cross-project public navigation verification — 2026-11-18

This is a **review-branch inventory**, not a deployed navigation page. Repository existence is not evidence of a working public application. Do not add reciprocal links to deliberately isolated pages.

| Area                        | Repository/source                                   | Verified 2026-11-18                                       | Public application URL                                    |
| --------------------------- | --------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------- |
| Astronomy / Universe Atlas  | https://github.com/mardukasoka/universe             | GitHub API: public, not archived; default branch `main`   | Not verified                                              |
| Historical computing / SIMH | https://github.com/mardukasoka/simh                 | GitHub API: public, not archived; default branch `master` | Not verified                                              |
| Universal Transpiler        | https://github.com/mardukasoka/transpiler           | GitHub API: public, not archived; default branch `master` | Not verified                                              |
| AI Evolution Matrix         | https://github.com/mardukasoka/lattice-ai-evolution | GitHub API: public, not archived; default branch `main`   | Not verified; standalone-page isolation must be preserved |
| Games / Chess Atlas         | https://github.com/mardukasoka/chess-atlas          | GitHub API: public, not archived; default branch `main`   | Not verified                                              |

## Relationship without repository duplication

`mardukasoka/transpiler` → **optional emulation / runtime-validation dependency** → `mardukasoka/simh`.

SIMH provides historical-machine simulation for testing generated or preserved programs. It is **not** a source-to-source translator, nor is it copied, vendored or merged into Transpiler. An executable compatibility test must identify the exact machine model, operating system and input/output expectations. Repository existence alone does not prove an emulator-based test is implemented.

## Scientific pipeline navigation

- Webb FITS discovery: `scripts/discover_webb_mast.py` in Universe draft PR #4; source catalog is NASA MAST. **Discovery script committed; actual MAST query results not verified.**
- Webb FITS metadata validation: `scripts/validate_webb_fits.py` in draft PR #4; real exposure validation not verified.
- Image reprojection: `scripts/reproject_sky_fits.py`; synthetic CI passed in [run 45106994567](https://github.com/mardukasoka/universe/actions/runs/45106994567) (reported 2026-11-24); real-image accuracy remains unverified.
- SPICE observer geometry, Jupiter/Juno reconstruction and Roman compatibility: requirements/design only, not validated implementations.
- SPHEREx reference data: DR1 and QR3 are now available; individual overlapping products and alignment remain unverified. See update below.

## URL verification discipline

1. Read deployment configuration (`pages` settings, workflows, custom domains, Workers config) before assigning a public URL.
2. Independently request the exact URL and capture timestamp, HTTP response, redirect destination and page title.
3. Test key navigation targets and distinguish HTTP failure from JS runtime failure.
4. Mark as **unverified**, not **broken**, whenever direct HTTP testing is unavailable.
5. Record scientific dataset identifiers, observation epochs, coordinate frames and citations independently from deployment status.
6. Keep the isolated AI Matrix and other explicitly standalone pages unlinked from the main Atlas unless authorized.

**Verification provenance:** Connected GitHub repository search, 2026-11-18. This run did not establish a successful direct HTTP check for any deployed application. Do not infer a live website from a repository URL.

## Verification update — 2026-11-25

- [SPHEREx DR1 overview](https://irsa.ipac.caltech.edu/data/SPHEREx/docs/overview_dr1.html) and [release guide](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-releases/) accessed 2026-11-25. DR1 covers surveys 1–2 and includes a 102-channel all-sky cube. Use DR1 and QR3 together; do not silently mix older QR2 calibration with these releases.
- Dataset provenance: spectral images DOI `10.26131/IRSA678`; all-sky cube DOI `10.26131/IRSA679`. Select a bounded overlapping field through the [IRSA access guide](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-access/), retaining wavelength, PSF, flags, variance and product identifiers. No FITS bytes retrieved in this update.
- [Application CI job](https://github.com/mardukasoka/universe/actions/runs/45106994571/job/137470454436) logs inspected 2026-11-25: Prettier reported five research files, including this inventory; typecheck/build in the checks job was skipped. Visual job passed. Do not bypass the formatting gate.
- Candidate URL `https://mardukasoka.github.io/universe/` could not be retrieved by the web client on 2026-11-25. Deployment configuration and HTTP status remain unverified; this is not a confirmed broken page.

## Verification update — 2026-11-26

- Deployment configuration inspected: [CI workflow](../../.github/workflows/ci.yml) deploys GitHub Pages only on a push to main, after checks pass. This confirms deployment intent, not the actual public URL or deployment success. The package metadata points to upstream chrisjz/universe, so it is not reliable evidence of the fork's public URL.
- Candidate URLs https://mardukasoka.github.io/universe/ and https://mardukasoka.github.io/chess-atlas/ were inaccessible to the web client; HTTP status and runtime remain unverified, not confirmed broken.
- First real Level 3 test candidate: public JWST NIRCam F322W2 product `jw05594-o145_t147_nircam_clear-f322w2_i2d.fits`, observation ID `228645392`, documented in the [Astropy MAST tutorial](https://learn.astropy.org/tutorials/catalog-overlay-on-fits.html) accessed 2026-11-26. Archive URI: `mast:JWST/product/jw05594-o145_t147_nircam_clear-f322w2_i2d.fits`. The tutorial documents a successful download; Atlas has not downloaded or validated it. Check size before transfer and retain checksum, calibration context and epoch. Use Gaia matches for independent astrometric residuals; SPHEREx overlap and PSF compatibility remain to be checked.
- Draft PR #4 confirmed open and unmerged. SIMH dependency and standalone AI Matrix boundary unchanged.

## Verification update — 2026-11-27

- Draft PR #4 rechecked via GitHub: open, draft, unmerged. Validator and reprojection scripts read back. The validator requires SCI; the reprojector currently selects the first usable 2-D celestial HDU. Before real-data alignment, explicitly select SCI for JWST and verify that the reference image is the intended science plane, not an uncertainty or quality plane.
- [STScI MAST download notebook](https://spacetelescope.github.io/mast_notebooks/notebooks/JWST/download_by_program_id/download_by_program_id.html) checked 2026-11-27: product lists expose byte size and calibration level. For observation `228645392`, query the product list, match the exact filename and public science product, record size, and enforce a 256 MiB local transfer cap for this initial benchmark. If larger, select a smaller documented public Level 3 product; do not silently substitute. No archive query or download completed today.
- Candidate Universe and Chess Atlas Pages URLs were retried on 2026-11-27; web client could not retrieve either. HTTP status remains unknown. Matter and engineering application URLs remain unresolved. SIMH dependency and AI Matrix isolation unchanged.

## Verification update — 2026-11-29

- Draft PR #4 remains open, draft and unmerged. GitHub Actions lookup for commit `15e3b09279047824b825e4495ef87dc0d45487af` reports the FITS reprojection and provenance workflow completed successfully; application CI completed with failure. Real MAST ingestion and measured astrometry remain unverified.
- [IRSA release guide](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-releases/) (2026-11-18), rechecked 2026-11-29: QR2 is no longer searchable; direct downloads end after February 2027. Use DR1/QR3 for new work. [IRSA access guide](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-access/) identifies SIA2 collection `spherex_dr1` for wide-survey spectral images and an on-premises cutout service; prefer bounded cutouts over bulk transfers.
- [IRSA news archive](https://irsa.ipac.caltech.edu/news.html), checked 2026-11-29: Euclid DR1-Foundation released 2026-11-12, covering approximately 1,900 square degrees of the wide survey. Candidate reference layer only; no ingestion verified.
- Universe and Chess Atlas candidate Pages URLs could not be retrieved on 2026-11-29; HTTP status unknown. No broken-page classification. SIMH optional dependency and AI Matrix isolation unchanged.

## Verification update — 2026-12-01

- Draft PR #4 rechecked: open and draft, targeting `main` from the isolated feature branch.
- Cosmology simulation timeline candidate: <https://mardukasoka.github.io/uranometria/web/cosmology-simulations/>. User supplied this address on 2026-12-01; independent web retrieval failed. Universe and Chess Atlas candidate URLs also could not be retrieved. HTTP status remains unknown for all three; do not classify as broken.
- [MIT News, 2026-10-26](https://news.mit.edu/2026/watch-universe-emerge-from-dark-ages-with-lumina-1026), accessed 2026-12-01: Lumina models cosmic evolution beginning approximately 45 million years after the Big Bang through the first two billion years, including hydrogen and helium reionization. Register under cosmological simulation timelines, distinct from observed imagery. [Project website](https://lumina-simulation.com/) is linked by MIT; independent retrieval not established in this check. No simulation data ingested.
- Real MAST acquisition remains unverified. Preserve the existing SIMH optional dependency and isolated AI Matrix boundary.

## Verification update — 2026-12-03

- Draft PR #4: open, draft, unmerged; head `d6e0ac639f585eade9ad4e513084736df5c47960`. Actions lookup for this head reports scientific FITS tests successful and application CI failed. The PR description's statement that CI has not executed is stale; real-data validation remains outstanding.
- [NASA SPHEREx Galactic Centre visualization](https://science.nasa.gov/image-article/apod-2026-november-25-spherex-seeing-through-dust/) (2026-11-25), retrieved 2026-12-03: wavelength-dependent dust obscuration; NASA/JPL-Caltech SPHEREx, IRSA data, third-party processing. Register as visualization reference, not calibrated FITS or an astrometric benchmark.
- [Cygnus X chemical mapping](https://science.nasa.gov/photojournal/nasas-spherex-mission-maps-water-ice-throughout-cygnus-x/) (2026-04-15), retrieved 2026-12-03: water ice and PAH signatures; candidate Stellar Seeds/Matter Atlas reference, not an ALMA observation or ingested dataset.
- Universe, Chess Atlas and cosmology timeline candidate URLs retried; web retrieval unavailable, HTTP status unknown. SIMH optional dependency and AI Matrix isolation unchanged.

## Verification update — 2026-12-04

- Gaia DR4 released 2026-12-02: [ESA announcement](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) and [DPAC documentation v1.0](https://gea.esac.esa.int/archive/documentation/GDR4/) checked 2026-12-04. Candidate independent astrometric reference and Milky Way catalogue; reference epoch J2017.5 (TCB). Propagate positions and uncertainties to the JWST exposure epoch before matching; retain release, source IDs, quality filters and query. No catalogue rows ingested or residuals measured.
- Head `a9b5e9363d3fbb450730769be3f7b72912cb4e70`: [scientific CI passed](https://github.com/mardukasoka/universe/actions/runs/47033653791); [application CI failed](https://github.com/mardukasoka/universe/actions/runs/47033653823). Draft PR #4 open and unmerged. Real acquisition remains outstanding.
- Universe, Chess Atlas and cosmology timeline URLs retried 2026-12-04; web retrieval unavailable, HTTP status unknown. SIMH optional dependency and isolated AI Matrix boundary preserved.

## Verification update — 2026-12-05

- Draft PR #4 inspected: open, draft, unmerged. Added `scripts/acquire_webb_benchmark.py` in commit `691772f84512928b1cb35b382f2e15d27f045f6b`; exact source read back. Manual CLI only; runtime and real FITS acquisition not yet verified. Requires public observation metadata, exact product identity, size preflight and bounded streaming before the existing metadata gate. SHA-256 is recorded, not compared to an independently published checksum.
- [STScI JWST access documentation](https://jwst-docs.stsci.edu/accessing-jwst-data) checked 2026-12-05: products can be reprocessed quarterly; retain calibration version. [Public AWS registry](https://registry.opendata.aws/mast-jwst/) confirms anonymous access as a fallback, not yet tested for this product.
- [Gaia@AIP download guide](https://gaia.aip.de/files/cms/services/download/) checked 2026-12-05: DR4 TAP access available; archive warns of high traffic and timeouts. Prefer a small bounded query, not bulk download. No query executed.
- Universe, Chess Atlas and cosmology timeline URLs retried; retrieval unavailable, HTTP status unknown. SIMH optional dependency and standalone AI Matrix boundary unchanged.

## Verification update — 2026-12-06

- Draft PR #4 open, draft, unmerged. Scientific FITS workflow successful and application CI failed for commit `4bbd62b739bca85a060ea1e97e051e063c1f0a6d`. Offline acquisition guard tests added in `da01b8cd4f61bca18c21b0f855e77fda57c91049`, source read back; execution not yet verified. Run `python -m unittest discover -s scripts -p test_acquire_webb_benchmark.py`. Real acquisition remains pending; FITS filter/pupil identity is not explicitly enforced by acquisition CLI.
- SPHEREx DR1 provenance verified 2026-12-06: [spectral images DOI](https://doi.org/10.26131/IRSA678) and [all-sky cube DOI](https://doi.org/10.26131/IRSA679). Distinguish individual calibrated images from the 102-channel derived cube; neither ingested. [Release guide](https://caltech-ipac.github.io/spherex-archive-documentation/spherex-data-releases/) dated 2026-11-18 confirms DR1/QR3 calibration compatibility.
- Universe, Chess Atlas and cosmology timeline candidate URLs retried; retrieval unavailable, HTTP status unknown. Preserve standalone AI Matrix and SIMH as optional Transpiler emulation dependency; no repository duplication or deployment.

## Verification update — 2026-12-07

- Draft PR #4 open, draft, unmerged at inspection. Scientific FITS CI successful and application CI failed for head `8db9e7b77091216857557fbe9b58e4dd94a47541`; acquisition test execution not established by these aggregate results. Benchmark filter/pupil gate added in `fa052d778d1ca28563fd4d27153ac6fffe401dc8`, source read back; runtime pending. [STScI imaging calibration table](https://jwst-docs.stsci.edu/jwst-calibration-status/nircam-calibration-status/nircam-imaging-calibration-status) confirms F322W2/CLEAR is a calibrated configuration; actual benchmark headers remain unverified.
- All-Scope evidence record `AS-2026-12-07-NIRCAM-PASSBAND-v1`: [STScI filter table](https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-instrumentation/nircam-filters), checked 2026-12-07, gives F322W2 pivot 3.247 micrometres and bandwidth 1.340 micrometres, with nominal edges 2.432–4.013 micrometres. This is a broad response, not a monochromatic SPHEREx channel. Future comparison requires throughput-weighted spectral synthesis and PSF matching; WCS alignment alone cannot establish photometric agreement. Instrument reference, not a new observation; no measured residuals or correction to historical observations. Publication/measurement dates not established.
- Universe, Chess Atlas and cosmology timeline candidate URLs retried; retrieval unavailable, HTTP status unknown. SIMH optional dependency and standalone AI Matrix boundary unchanged.

## Verification update — 2026-12-08

- Draft PR #4 open, draft, unmerged at inspection. Head `383e6052d1f0350d60a0565305c28126a238a579`: [scientific CI](https://github.com/mardukasoka/universe/actions/runs/47745763925) passed, but workflow source excludes acquisition tests. [Application CI](https://github.com/mardukasoka/universe/actions/runs/47745763873) failed at format check; visual job passed, checks typecheck/build and deployment skipped. Added offline acquisition test command and path triggers in `8a6d53b102a8643df20a9e541ce741e5ba08b5dc`; exact source read back, execution pending. No real data acquired.
- All-Scope record `AS-2026-12-08-NIRCAM-CALIBRATION-v1`: [STScI May 2026 SOC update](https://www.stsci.edu/files/live/sites/www/files/home/jwst/science-planning/user-committees/jwst-users-committee/_documents/jstuc-0526-soc-update-brown.pdf#page=18), retrieved 2026-12-08, reports delivered imaging flux calibration and aperture correction updates relative to earlier calibration. Preserve historical calibration context; do not apply September 2023 uncertainty estimates universally to reprocessed data. Instrument documentation, not a new measurement by Atlas; exact benchmark calibration and correction magnitude unresolved. [Historical calibration reference](https://jwst-docs.stsci.edu/jwst-calibration-status/nircam-calibration-status/nircam-imaging-calibration-status).
- AI Observatory catch-up evidence `AI-2026-12-08-METR-HORIZONS-v1`: [METR Q4 assessment, 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), retrieved 2026-12-08, evaluates R&D-related task capability with bounded scaffolds and uncertain human baselines. [Historical leaderboard](https://metr.org/time-horizons/) stopped active updates 2026-09-08 and warns about estimates above 16 hours on its older suite. Task difficulty measured in human time is not unattended agent runtime or evidence of recursive self-improvement. Candidate evaluation reference only; no Matrix integration or benchmark reproduction.
- Universe and standalone AI Matrix candidate public URLs retried 2026-12-08; web retrieval unavailable, HTTP status unknown. Other URL statuses unchanged, not rechecked. Preserve SIMH optional dependency and standalone boundaries.

## Verification update — 2026-12-10

- Draft PR #4 remains open, draft and unmerged. PR reports 9/9 local mocked acquisition tests and local application checks at `9611fa4ec053556fd0eb1a8de53d13083621ca99`; push workflow lookup returned no runs for that revision. Prior scientific CI pass is not a current-head pass. Real MAST acquisition remains unverified.
- All-Scope record `AS-2026-12-09-REPROJECT-UNITS-v1`, verified 2026-12-10: branch source `scripts/reproject_sky_fits.py` (blob `1f5b02ec83b25c95c8b4ebf29afc4a2d60cc7729`) uses interpolation and writes reference WCS without source BUNIT. [Reproject v0.21.0 documentation](https://docs.astropy.org/projects/reproject/en/stable/celestial.html) confirms interpolation assumes surface brightness and does not guarantee photometric flux conservation. Analytic control: halving both pixel dimensions yields four times as many pixels for the same area; constant brightness remains unchanged but the raw pixel sum quadruples. Integrate brightness against pixel solid angle, preserve source units, and test point-source photometry independently. This is a methodological finding, not an observed flux error; no observation epoch or dataset ingestion applies. Preserve earlier synthetic results within their scope.
- Universe and cosmology timeline candidate public URLs retried 2026-12-10; retrieval unavailable, HTTP status unknown. Other verification dates unchanged. Preserve standalone AI Matrix and SIMH as optional Transpiler emulation dependency.
