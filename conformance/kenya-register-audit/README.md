# Independent audit of the AMOS Kenya registers

The kit preserves the 30 November 2026 audit of nine editions and provides a release check for the same 1,989 row appearances. It covers the digital credit providers, payment service providers and SACCO registers. All inputs are public. No API key or ChatGPT account is required.

## Run on a release

From this directory, use Python 3.9 or higher.

```sh
python3 verify_release.py
```

The check downloads the three edition indexes, opens each of the nine original edition permalinks, and compares their contents by register, edition, schedule and row number. It also downloads all 12 PDFs at the URLs in the audit and recomputes their digests. A nonzero exit signals a difference or an incomplete run. A new or missing edition is flagged for independent review. To extend coverage, independently read the new source, review its rows and record a new baseline. Keep the dated original.

The manifest compares the exact audited published names, trading names, licence dates, approved services, schedules, standing and counties. It adds the two normalized counties and five literal town values supported by the original extraction. The 30 November evidence in its own directory is unchanged. The release check tolerates added JSON fields and a different order of entries. Fields introduced after the audit, such as notice text, legal basis, cache validators and revision history, are outside this row comparison.

- `row-manifest.csv` contains the expected published values after the seven documented corrections. Array cells contain JSON. Empty scalar cells indicate a missing or inapplicable value.
- `2026-11-30/row-comparison.csv` contains the PDF readings, AMOS values as observed on that date, comparison outcomes and source notes.
- `2026-11-30/pdf-hashes.csv` contains agency URLs, file sizes, original snapshot URLs and independently computed SHA-256 values for the nine sources and three excluded or superseded files.
- `check_fingerprint.py` is a standalone, standard-library check of the combined row projection and published source digests. It prints the digest and exits nonzero on a difference. Use the full verifier to locate the row or rehash the original PDFs. The projection fingerprint is separate from AMOS's hash of the full entries JSON.
- For offline use, pass `--json-dir DIR` and/or `--pdf-dir DIR` to the main verifier. Save JSON below DIR using the paths after `/registers/`, including the indexes. Name PDF files by the 64-character SHA-256 followed by `.pdf`.

## Reproduce the original extraction

Install PyMuPDF 1.26.6 and make Poppler's `pdftotext` available on PATH. The original comparison used Poppler 25.03.0.

```sh
python3 -m pip install PyMuPDF==1.26.6
python3 recompute_pdfs.py
```

This runner checks the original PDF hashes, reruns the original extractor in a temporary directory, and compares its results with the differences recorded on 30 November. It can also use `--pdf-dir DIR`. Printed differences can be expected in this historical replay. Its exit code and final line report whether the result reproduced. Extraction differences after a dependency change need investigation. The original extractor supports these nine editions and their layouts. The 2025 Good Hope row is a documented Gazette correction, applied after reading the SASRA file. Read the historical README and county-exceptions CSV for the details.

## Attribution

Independent recomputation by OpenAI Codex (AI-assisted), 30 November 2026. Release-check package prepared 2 December 2026. Primary data from the Central Bank of Kenya and SASRA. AMOS may copy, adapt and run these scripts and include the manifest in its repository. Attribute future AMOS-run checks to AMOS.
