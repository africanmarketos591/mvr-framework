# Independent audit kit: how AMOS runs it

[`../kenya-register-audit/`](../kenya-register-audit/) is an independent audit of the three Kenyan registers, committed exactly as received. Its files are byte-identical to the ZIP the reviewer supplied, which has SHA-256 `04fbcc0e3f33cfd628746632d80ba376f0eba572e7866fe04943d2f097e8db59`. It holds:

- the 30 November 2026 recomputation: nine editions, 1,989 row appearances, and SHA-256 values for 12 regulator PDFs;
- the original PDF extraction script, which AMOS has not rerun (see Limits);
- a release verifier;
- a row manifest that includes the seven county corrections AMOS made in `register-watch.9`.

**Credit:** independent recomputation performed with OpenAI Codex on 30 November 2026. Subsequent release checks are run by African Market OS.

## On each release

```sh
python3 conformance/kenya-register-audit-amos/amos_release_check.py --out independent-audit-check.json
```

`amos_release_check.py` runs the kit's `verify_release.py` unchanged and classifies the result:

| Status | Meaning | Exit |
|---|---|---|
| `pass` | Every audited edition, row and PDF hash matches the independent baseline | 0 |
| `new_edition_pending_review` | The only difference is an edition the baseline does not hold, because a regulator published a new list. It needs independent review before it joins the baseline. | 0 |
| `fail` | A row, an edition file, an index entry or a PDF hash differs from the baseline | 1 |
| `incomplete` | The run could not finish, for example because a regulator site timed out | 1 |

AMOS does not extend the independent baseline itself. A new edition stays `new_edition_pending_review` until an independent reviewer has read the new source.

## First AMOS run, 2 December 2026

`runs/2026-12-02.json` holds the result: `pass`, "PASS: 9 editions, 1989 row appearances, 12 PDF hashes."

- **Register files** were read live from production.
- **Regulator PDFs** were read from saved copies named by their SHA-256, because the Government Advertising Agency host (`gaa.go.ke`) did not finish sending its file within three minutes. The other 11 PDFs downloaded live with the expected sizes. The kit checks the bytes and hash of every saved copy, so the saved copies prove the same thing.
- **The same check, fully live.** The repository's `Kenya register independent audit` workflow ran the same check on GitHub's runner (Python 3.12.3) with nothing saved, downloading all 12 regulator PDFs live. It passed with the same result in under a minute. The slow `gaa.go.ke` download is therefore specific to AMOS's local network.
- **The kit's standalone `check_fingerprint.py`** printed the expected projection fingerprint, `87160e2cdb784275330bf5ad56f321b25a70c416047fb7feffa6b890c692c2f4`.
- **Two controls:**
  - The same editions, saved, with Jacaranda Sacco's county removed: `fail`, naming the row and field.
  - The same editions with an extra, unaudited lender edition added to the index: `new_edition_pending_review`.

## A finding about AMOS's own site, fixed on 2 December 2026

On 2 December, `check_fingerprint.py` run as supplied failed from AMOS's network with `HTTP 403`.

**Cause.** Cloudflare's Browser Integrity Check refused Python's default client identity (`Python-urllib`) on `/registers/` pages and files. The `/v1/` API and `/mcp/registers` were already exempt.

**Fix.** At 21:27 UTC the same day, AMOS added a Cloudflare Configuration Rule, "AMOS public registers - programmatic clients". It turns the check off for:

- hostnames `africanmarketos.com` and `www.africanmarketos.com`;
- paths starting with `/registers/`, or the path `/registers`.

This mirrors the rule that already exempts the API and MCP paths.

**Checked afterwards from the same network:**

- `Python-urllib` received `200` on the editions index, a register page, `/registers` and a badge.
- The unmodified `check_fingerprint.py` (SHA-256 `16ca2d28…`) printed `87160e2cdb784275330bf5ad56f321b25a70c416047fb7feffa6b890c692c2f4` and exited 0.
- Other website pages still refuse `Python-urllib` (for example `/about-us/` returns `403`), so the check stays on everywhere else.

## Limits

- `recompute_pdfs.py` replays the original extraction. It needs PyMuPDF 1.26.6 and Poppler's `pdftotext`, which are not installed in AMOS's release environment, so AMOS has not rerun it. The reviewer reports that it reproduced the original results on 2 December 2026.
- The baseline covers the nine editions as of 30 November 2026. Fields added later, such as notices, legal basis and revision history, are outside its row comparison, as the kit's README states.
