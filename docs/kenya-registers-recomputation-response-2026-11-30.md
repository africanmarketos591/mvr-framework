# Kenya registers: response to the 30 November recomputation

Deployment `2026-11-30.register-watch.9`. Registers: <https://africanmarketos.com/registers/>.

On 30 November 2026 an outside reviewer downloaded the regulators' files, recomputed their SHA-256 values and compared 1,989 row appearances with AMOS's edition files. They report:

- all nine edition files, and the three files AMOS records but does not use, match their published hashes;
- every compared row in the two CBK registers matches;
- the SACCO editions reconcile, including the 2025 correction from Gazette Notice 657;
- the live `.8` build passes the exact-name, party-selection, M-PESA and discovery checks.

They asked for four changes. Each was reproduced first and is now a test in `scripts/test-licensing-register.mjs` and a row in the release's live check. These are AMOS-authored tests; the reviewer's recomputation is their own report, and AMOS has not run their scripts.

## 1. Kumbukumbu's effective date

The reviewer cited a SASRA notice in MyGov. AMOS read it and also retrieved the Kenya Gazette record of the same licensing. They are two separately signed notices with different contents:

| | Kenya Gazette | MyGov |
|---|---|---|
| Notice | Gazette Notice 15383, Vol. CXXVII No. 219, pages 7284–7285 | "Notification of Additional Licensed and Authorized Sacco Societies", page 20 |
| Signed | 14 October 2025 | 26 September 2025 |
| Published | 24 October 2025 | 25 November 2025 |
| Societies | Five: Schedule I has Kumbukumbu and Setyon | Four: Schedule I has Kumbukumbu only |
| Kumbukumbu's date | 11 August 2025 | 11 August 2025 |
| PDF SHA-256, read 30 November 2026 | `73f060b6c957600dbd4c015328de082606eae1a435c51aa078105b4cb897ba47` (Kenya Law) | `6a2fa48ff221605bad9fd762a3725cedb2556d0fd37850e339bd49e553b01f2f` (ict.go.ke) |

The four societies in both notices have the same dates in each. Setyon Sacco (licensed from 11 September 2025) is only in the Gazette notice.

Between them the notices name five societies. They are exactly the 2025 → 2026 changes that the yearly lists alone could not date:

| Society, as the Gazette notice prints it | In the Gazette notice | Own date | In the 2026 list |
|---|---|---|---|
| Kumbukumbu Sacco Society Limited | Schedule I, row 1: deposit-taking licence | 11 August 2025 | Moved from Schedule II to Schedule I |
| Setyon Sacco Society Limited | Schedule I, row 2: deposit-taking licence | 11 September 2025 | Added |
| ACK Imani Talent Regulated Non-WDT Sacco Society Ltd | Schedule II, row 1: non-deposit-taking authorisation | 7 May 2025 | Added |
| Kenfam Regulated Non-WDT Sacco Society Ltd | Schedule II, row 2 | 7 May 2025 | Added |
| Urban Roads Regulated Non-WDT Sacco Society Limited | Schedule II, row 3 | 1 January 2025 | Added |

Each of these five change records now carries `effective_date` from the notice and `effective_date_source` naming the Gazette notice. Where the MyGov notice also names the society, it is listed in `also_published` with its own date. The change itself keeps `effective_date` 2026-01-01, the start of the licence year, for every other society, and its note says which is which.

A lookup of a society the notices name carries `licence_notice`, and its statement adds: "SASRA's Kenya Gazette Notice 15383, published on 2025-10-24, records it as licensed for deposit-taking business from 2025-08-11; so does SASRA's notice in MyGov of 2025-11-25." The 2025 edition file lists both notices and their rows in `additional_notices`.

A Kenya Law Gazette search for "Additional Licensed" with "Sacco", across all years, returns only this notice. AMOS found no Gazette notice of a SACCO added during 2026. SASRA could publish one under another title.

## 2. The permalink an agent cites

The reviewer's plain request for `/registers/kenya-saccos/editions/2026-03-13.json` returned the reading from before `.7`: `effective_date` 2026-03-13, no Gazette date and no standing reasons. The same URL with `?audit=20261130` returned the current reading.

**Cause.** Edition files were served with `Cache-Control: public, max-age=86400` and no validator, so any cache between AMOS and the reader could reuse a copy for a day. `.7` added the metadata on 29 November without changing the URL, so a copy fetched before then could still be served on 30 November. At 05:46 UTC on 30 November, both URLs fetched from AMOS's own network returned the same corrected file, with no Cloudflare cache header. The stale copy was therefore held by a cache AMOS cannot see, and which one is not established.

**Now:**

- Every register page, data file, edition file, change feed and lookup is served with `Cache-Control: public, no-cache`, so no cache may reuse a copy without asking again.
- The Worker sets a strong `ETag` from the SHA-256 of the body. In production, Cloudflare's edge passes it on for JSON files, feeds and lookups: as a weak validator (`W/"…"`) when it compresses the response, and as sent otherwise. A matching `If-None-Match`, in either form, receives `304 Not Modified` only while the copy is current.
- The edge removes the `ETag` from HTML pages, so a page is fetched in full each time. The data files an agent cites keep their validator.
- Edition files carry `rows_sha256`, the SHA-256 of the JSON text of `entries`, so a copy can be checked against the served one.
- Edition files also carry `reading_revised_on` and `reading_revisions`, which date each change to how AMOS reads the file. The regulator's file and its `source_sha256` do not change.
- The release's live check takes the `edition_permalink` each register's lookup returns and opens it exactly as given, with no query string. It then checks:
  - the metadata, `source_sha256` and `rows_sha256`;
  - that the `ETag` value is the SHA-256 of the body;
  - a conditional request with the weak and with the strong form;
  - that a query string returns the same bytes.

## 3. Counties

**Two missing counties.** In the 2024 list, Schedule III prints a county for both revoked societies: Kenya Midland Sacco Society Limited, Bomet, and Jacaranda Sacco Society Limited, Kiambu. AMOS now carries both.

The cause was that counties were not read for any revoked schedule. The 2025 and 2026 revoked schedules print a last known location and a reason instead of a county, but the 2024 one has a County column. A schedule's counties are now read when its column headings, above the first row, include County. The 2025 Schedule III and the 2026 Schedules IV and V have no County column, and still have no county.

**Towns in the county column.** Five row appearances print a town there:

- Fortune Sacco: Kerugoya (2024)
- Unison Sacco: Nanyuki (2024, 2025 and 2026)
- Wananchi Sacco: Othaya (2024)

`county` stays null, and `county_as_printed` keeps what SASRA printed. AMOS does not infer a county from a town. The page shows "Nanyuki (as printed)".

**Also found while checking these:**

- **A heading.** The 2024 Schedule III heading included its column titles ("No. Names of the Deposit Taking Sacco Society"). It now ends at "AND THUS STAND REVOKED".
- **A page-text line.** SASRA's line "FURTHER NOTICE is hereby given" was read as part of the last row; it is now recognised as notice text.

Comparing the new parser's output with the previous one row by row, across all 1,075 rows of the three editions, only these seven rows and that heading changed.

**The 2024 Gazette notice.** The 2024 edition now has its Gazette record:

- **Notice:** Gazette Notice 747, Kenya Gazette Vol. CXXVI No. 9 of 26 January 2024, pages 208–217.
- **Dated:** 23 January 2024.
- **Corrigendum:** the printed title names the financial year ending 31 December 2023. A corrigendum in Vol. CXXVI No. 12 of 2 February 2024, page 314, amends it to 2024.

The notice states the same counts as SASRA's file (176, 181 and 2), and all 359 society names in the file appear in it. It prints Bomet and Kiambu for the two Schedule III societies. AMOS could not open the 2024 MyGov copy the reviewer cited: from AMOS's network, mygov.go.ke's certificate chain was not trusted, and AMOS did not bypass the check. Three are spelled differently; for example, SASRA's "Kingsize Regulated on-WDT-Sacco" is "King Size Regulated Non-WDT Sacco" in the Gazette. AMOS keeps SASRA's spelling.

Every Gazette record now carries the SHA-256 of the Gazette PDF and the date AMOS checked it. SASRA's 2024 file states in its preamble that the Schedule III licences "were not renewed upon expiry on 31st December 2022", while the schedule's heading says 31 December 2023. AMOS records both as printed.

## 4. Edition links in the combined lookup

Each result in `/v1/licensing-registers/lookup` now carries `edition_permalink` and `source_url` beside `source_sha256`. SACCO results also carry `licence_year` and `gazette`. The release check follows each result's link and checks that the file has the same `source_sha256`.

## Beyond the four requests

- **The lender register's legal basis.** Legal Notice 191 of 2026, the Central Bank of Kenya (Non-Deposit Taking Credit Providers) Regulations, 2026, dated 29 September 2026, revokes the Digital Credit Providers Regulations, 2022 (regulation 97). Under regulation 96(4), a provider licensed under the 2022 Regulations is deemed licensed under the 2026 ones. Under regulation 96(1) and (2), a person already conducting non-deposit taking credit business that no other written law regulates has six months from publication to apply, and may continue while the application is decided.
  - The latest directory CBK links is still the one dated 29 September 2026, headed Directory of Digital Credit Providers.
  - Lender lookups and the data file carry this as `legal_basis`, quoted from the instrument. `directory_predates_instrument` says whether the copy served predates it.
  - The page says so in one paragraph. AMOS does not interpret the Regulations.
- **A stale sentence.** The agent guide (`llms-full.txt`) no longer says the 2025 SACCO list "is recorded, not used". The 2025 edition has been used with its Gazette correction since `.6`.

## Update, 2 December 2026: the reviewer's audit kit runs on each release

The reviewer supplied their audit as a kit, committed unchanged at [`conformance/kenya-register-audit/`](../conformance/kenya-register-audit/). It contains:

- the 30 November recomputation;
- the original PDF extraction script;
- a release verifier;
- a row manifest covering all 1,989 row appearances, with the seven county corrections.

AMOS runs the verifier on each release through [`conformance/kenya-register-audit-amos/amos_release_check.py`](../conformance/kenya-register-audit-amos/). That runner reports `pass`, `new_edition_pending_review`, `fail` or `incomplete`.

The first AMOS run, on 2 December, passed: "PASS: 9 editions, 1989 row appearances, 12 PDF hashes." A copy with Jacaranda Sacco's county removed failed and named the row. A copy with an unaudited extra edition was reported as pending review.

Credit: independent recomputation performed with OpenAI Codex on 30 November 2026. Subsequent release checks are run by African Market OS.

The kit's MyGov hash for the Kumbukumbu notice matches the one AMOS recorded (`6a2fa48f…`). The kit also cites a SASRA addendum in MyGov of 4 February 2025, page 7, which confirms the 2025 printing error. AMOS has not yet read that issue.

## Update, 3 December 2026: the two follow-ups are closed

The reviewer confirmed that all 16 kit files in the repository match the ZIP byte for byte, and named two follow-ups.

1. **Fingerprint access.** AMOS's edge refused Python's default client on `/registers/`. A Cloudflare Configuration Rule now exempts `/registers` and its subpaths on AMOS's two hostnames from the Browser Integrity Check. From the network that had received the 403, the unmodified `check_fingerprint.py` then reproduced the expected fingerprint `87160e2c…` and exited 0. Other website pages still apply the check. See [`conformance/kenya-register-audit-amos/`](../conformance/kenya-register-audit-amos/).
2. **Good Hope citation.** In `2026-12-03.register-watch.13`, the 2025 edition's correction keeps Gazette Notice 657 as its source and gains `confirmed_by`: SASRA's addendum in MyGov of 4 February 2025, page 7.
   - **The addendum:** whole issue 6,025,045 bytes, SHA-256 `bdc05ea5…`. It lists "46 Good Hope Sacco Society Ltd", Narok, and attributes the omissions and repeats to a print-design error in MyGov of 28 January 2025.
   - **The government copy:** the note on the Government Advertising Agency copy now cites the same addendum.
   - **No row changed:** the independent audit kit still passes.

## Not done

- The 2024 MyGov copy was not read (see section 3); the Gazette notice covers the same rows.
- Gazette and MyGov PDFs were hashed as served on 30 November 2026. A host can replace a file, and AMOS does not yet re-check these hashes.
- Product references other than M-PESA. Each needs a company page that can be checked.
- No directory under the 2026 Regulations exists yet. When CBK publishes one, the lender register needs a check that it still reads the right file.
