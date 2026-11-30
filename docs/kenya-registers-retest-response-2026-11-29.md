# Kenya registers: response to the 29 November retest

Deployment `2026-11-29.register-watch.8`. Registers: <https://africanmarketos.com/registers/>.

An outside retest of all three live registers found two problems that affect every register and a gap in the SACCO history. Each finding below was reproduced before changing anything, and each is now a test in `scripts/test-licensing-register.mjs`.

## 1. Exact-name matching

| Search | Before | Cause | Now |
|---|---|---|---|
| Inventure Mobile Kenya Limited | Listed: Inventure Mobile Limited, entry 108 | Names were compared after dropping company suffixes, the word Kenya and the letter K, so an added country word disappeared | `possible_matches`, `match_type` `legal_name_variant`, difference "The search adds “Kenya”." |
| Safaricom Kenya Limited | Listed: Safaricom PLC, entry 1 | The same, and Limited and PLC were both dropped | `possible_matches`, difference "The search adds “Kenya”; the search says Limited where the register says PLC." |
| Stima Non-WDT Sacco | Listed: Stima DT, Schedule I | SACCO category words (DT, Non-WDT) were dropped before comparing | `possible_matches`, `match_type` `category_conflict`: the search says Non-WDT; the society is in Schedule I, licensed for deposit-taking business |
| Accel DT Sacco Society Ltd | Listed: Accel Regulated Non-WDT, Schedule II | The same, in the other direction | `possible_matches`, `category_conflict` |

A name is now exact only if the search adds no country qualifier and names no other legal form. "Ltd" and "Limited" are one form. Leaving out the country word or the legal form stays exact, so "Cellulant", "Airtel Money" and "Inventure Mobile Ltd" are still listed. Every candidate now carries a `difference` field that says what differs, including "“Flash” appears inside “FlashPesa”" and "the same letters, spaced differently".

## 2. Which party the agent checks

| Wording | Before | Cause | Now |
|---|---|---|---|
| "Little Limited is the buyer. The lender is Tala. Is the lender listed…?" | Searched "Tala. Is the lender listed in", no match | Names were read across sentence boundaries, and the role phrase was matched without case, so lowercase words joined the name | Checks Tala: listed, entry 108 |
| "…Inventure Mobile is the lender…" with Little Limited as the operator | Selected Little Limited, entry 141 | With no role phrase recognised, the evaluated operator was checked | Checks Inventure Mobile; a party the request calls the buyer is never checked |
| "Example Retailer is the merchant. The payment provider is Pesapal Limited. Which approved services…?" | Included "Which approved services appear" in the name | As above | Checks Pesapal Limited: listed, entry 11, two approved services |
| "…accept payments through Pesapal Limited" | Selected the merchant | "Payments through X" was not read as naming the provider | Checks Pesapal Limited |
| "Example Employer is the employer. The SACCO is Dumisha. Can the society take new deposits?" | Checked the word "SACCO": too generic | "The SACCO" matched the society-name pattern | Checks Dumisha: `listed_restricted`, may not take new or further deposits |

Names are now read one sentence at a time. A party the request assigns the regulated role ranks first: in a field, or in wording such as "the lender is X", "X as the payment provider" or "the SACCO is X". Wording that implies the role ("credit from X", "payments through X", "X Sacco") ranks next, then named partners, then the evaluated operator. A party the request gives another role (buyer, merchant, employer, customer and similar) is never checked as the regulated party.

The headline is also checked against the secondary results. If the top candidates tie, or the top one cannot be checked by name, the check returns `status` `party_ambiguous`, lists the candidates with their results and asks a `question` such as "Which party is the payment provider: "Pesapal" or "Cellulant"?". The compact text answer keeps the question.

## 3. SACCO history and dates

**The 2025 edition is recovered.** SASRA's 2025 file lists 177 deposit-taking societies against the 178 it states. Kenya Gazette Notice 657 of 24 January 2025 (Vol. CXXVII No. 15, pages 166–175) lists all 178, plus 177 non-deposit-taking societies and 2 revoked ones. Row by row, the only society missing from SASRA's file is Good Hope Sacco (Schedule I, row 46, Narok County). Schedules II and III match the Gazette exactly.

The 2025 edition is SASRA's file with this one correction, which records its source. The stated counts still decide: 178, 177 and 2. The seed builder checks that the file fails without the correction, for exactly that reason.

A second copy, on the Government Advertising Agency site (gaa.go.ke), reaches 178 rows by repeating 12 of them, and leaves out 12 societies the Gazette lists. This matches the print error the retest describes; AMOS did not itself retrieve the addendum. The parser now refuses any schedule that repeats a society, so this copy is recorded, with its SHA-256, and not used.

The change history now runs 2024 → 2025 → 2026. The renames (Safaricom Sacco to Qona Sacco and eight others, all with the same postal box) sit in 2024 → 2025. Kumbukumbu's move to deposit-taking, the five credit-only restrictions and the two ended permissions sit in 2025 → 2026.

**Dates are kept apart.** Each SACCO answer now carries:

- `register.gazette`: the list's Kenya Gazette notice and publication date (2026: Notice 1146, 30 January 2026, page 327; 2025: Notice 657, 24 January 2025);
- `register.list_uploaded_on`: the date SASRA uploaded the file (13 March 2026);
- `register.licence_period`.

Change records carry `effective_date`, the start of the newer list's licence year (2026-01-01), plus both lists' Gazette notices. They no longer use the upload date. Each SACCO edition file (`editions/<date>.json`) and the editions index carry the same fields: `licence_year`, `effective_date`, `list_uploaded_on`, `gazette` and, for 2025, `corrections`, which names Good Hope Sacco and its Gazette source. The lists do not say when during a year a standing changed. News coverage reports 11 August 2025 as the effective date of Kumbukumbu's deposit-taking licence, but AMOS has not yet retrieved the SASRA or Gazette notice for it. So the change record leaves the society's own effective date empty and says why.

**Ended permissions say why.** Revoked entries carry `standing_reason`, read from their schedule's heading. Nufaika is `ceased_on_merger`: it ceased business on merging its membership with another regulated SACCO, and its licence was revoked on expiry. PESA Sacco is `authorisation_expired`: it did not renew its authorisation, which expired and was automatically revoked. The reason leads the statement, the result card and the JSON.

## 4. Discovery, M-PESA and citations

- The lookups are now operations in the agent OpenAPI: `lookupLicensingRegister` (`/v1/licensing-registers/{register_id}/lookup`) and `lookupAllLicensingRegisters` (`/v1/licensing-registers/lookup`). Both are public, with `security: []`. The MCP server card links the register index and both lookups.
- The llms.txt line now ends "check the named lender, payment provider or SACCO". It names all three register pages and the lookup across all three, at 7,975 characters, inside the 8,000 budget.
- Searching M-PESA returns `possible_matches` with `match_type` `product_of_company`: Safaricom PLC, CBK entry 1. Safaricom's own M-PESA page is the `reference_url`, and the answer is labelled as a product-to-company reference, not a register entry.
- Every lookup and every first-call register check carries `source_sha256` and `edition_permalink`, beside the regulator URL and edition date.

## Beyond the retest

- **One lookup across all three registers.** `GET /v1/licensing-registers/lookup?name=` returns each register's answer, with `status` set to the strongest result. The `/registers/` index has a search box that uses it. Searching "Safaricom" shows the payment provider entry and, in the SACCO list, the former Safaricom Sacco's rename.
- **The MVR Atlas carries the registers as live fact nodes.** <https://africanmarketos.com/atlas/> now has a "Live Regulator Registers" section showing each register's edition, entry count, last read and source SHA-256, with a search box. `/.well-known/mvr-atlas.json` lists the registers under `regulator_registers`. The Atlas's two corridor nodes are unchanged.
- **Stored histories follow the seed.** Change records copied from an older seed are replaced by the current seed's records when served, so a recovered edition reaches the feeds at once.

Build `2026-11-29.register-watch.6` was replaced by `.7` before merging. Its live check passed 51 of 54 rows:

- **Edition files.** The 2025 edition file carried each corrected row's source but no top-level `corrections`, Gazette notice or licence year, and it dated SACCO editions by upload date.
- **Timing.** One row read the stored copy while the parser's automatic re-read was still running. That re-read finished seconds later.
- **Stale expectation.** One row in the check itself still expected the earlier parser.

## Register-watch.8: the SACCO register follows the same exactness rule

A check of the live `.7` build against the retest's own rule ("across all three registers") found the SACCO register still short of it:

| Search | On .7 | Now |
|---|---|---|
| Stima DT Sacco PLC | Listed: Stima DT, Schedule I | `possible_matches`, `legal_name_variant`, difference "The search says PLC where the register says Limited." |
| Stima Kenya DT Sacco | Not listed by this name | `possible_matches`, `legal_name_variant`, difference "The search adds “Kenya”." |
| Stima Non-WDT Sacco PLC | `possible_matches`, `category_conflict`: the difference named the category only | `possible_matches`, `legal_name_variant`: the difference names the legal form and the category |

The cause: SACCO names are compared without the words Sacco, Society, DT, Regulated and Non-WDT, and that path never checked the legal form. SACCO names also keep the word Kenya, which is part of many society names, so an added Kenya matched nothing at all. Now a SACCO search that names a legal form other than Limited, or adds a country word to a listed name, is a candidate with its difference. Every society is registered as Limited, so "Ltd", "Limited" and no legal form at all stay exact. "Co" in "Co-operative" is not read as a legal form. A sweep of every society in the current list, as written, with Limited for Ltd, and with "Sacco Society Ltd" shortened to "Sacco", found no name that stopped matching exactly (1,077 names).

The match-type meanings now follow the register. A SACCO answer explains `legal_name` as "the society name as SASRA lists it" and never says "licensed company name"; the SACCO data file lists only the match types a SACCO answer can carry. The CBK meaning of `legal_name` previously said "ignoring company suffixes such as Limited or Ltd", which the .6 rule made inexact: it now says that Ltd and Limited count as one legal form, that leaving out the legal form or a country word still matches, and that adding one or naming another form is a `legal_name_variant`. Each register page's developer section gives the same rule with a worked example.

## Not done in this release

- Kumbukumbu's own effective date, until a primary notice is retrieved.
- Product references other than M-PESA. Each needs a company page that can be checked.
- Independent recomputation of every PDF hash and row by an outside party, as the retest itself noted.

Update, 30 November 2026: the outside reviewer's recomputation and Kumbukumbu's date (Kenya Gazette Notice 15383) are covered in [`kenya-registers-recomputation-response-2026-11-30.md`](kenya-registers-recomputation-response-2026-11-30.md).
