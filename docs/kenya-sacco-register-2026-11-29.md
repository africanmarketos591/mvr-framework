# Kenya SACCO register

Deployment `2026-11-29.register-watch.5`.

> **Update, register-watch.6:** the 2025 edition is now recovered from Kenya Gazette Notice 657, and each list's Gazette notice is recorded. See [the retest response](kenya-registers-retest-response-2026-11-29.md); the 2025 section below describes the earlier build. Page: <https://africanmarketos.com/registers/kenya-saccos/>. Index of all registers: <https://africanmarketos.com/registers/>.

AMOS now keeps a dated copy of a third Kenyan regulator list: the Sacco Societies Regulatory Authority's (SASRA) list of licensed and authorised SACCO societies. SASRA publishes one list per licence year on <https://www.sasra.go.ke/licensed-dt-saccos/>, and shows its publication date beside each download.

## What is copied

| Kept | Left out |
|---|---|
| Schedule, entry number, society name, county of the head office, and the standing that the schedule gives the society. Each schedule's heading, as SASRA wrote it. | Postal address, physical location of the head office, and the reasons stated for each revocation. SASRA's list is linked instead. |

Standings:

| Standing | Meaning in SASRA's list |
|---|---|
| `licensed_deposit_taking` | Licensed to carry out deposit-taking business for the licence year |
| `authorised_non_deposit_taking` | Authorised for specified non-deposit-taking business (BOSA only); not in the deposit-taking list |
| `restricted_credit_only` | A conditionally restricted licence or authorisation, limited to credit-only business; SASRA states the society may not take new or further deposits |
| `revoked` | In a schedule of societies whose licence or authorisation expired, was not renewed or was revoked |

Each schedule's standing is read from its own heading, because SASRA's numbering changes from year to year. In the 2026 list Schedule III is the credit-only restriction; in the 2025 list it is expired authorisations; in the 2024 list it is licences that were not renewed. The parser also checks every schedule's row count against the count SASRA's preamble states for it, and does not publish a list where they differ.

Public endpoints, no key:

- Page: `/registers/kenya-saccos/`. It has a search box with a result card, a box listing the restricted and revoked societies, what each schedule means, the changes since the previous list and every entry. `?q=<name>` gives a shareable result.
- Lookup: `GET /v1/licensing-registers/ke-sasra-sacco/lookup?name=<society name>`. Statuses are `listed`, `listed_restricted`, `listed_revoked`, `possible_matches`, `not_listed_by_this_name`, `query_too_generic` and `invalid_query`. Each match carries its schedule, standing and county. `listed_restricted` and `listed_revoked` are never a licence.
- Data: `/registers/kenya-saccos.json`. Editions: `editions.json` and `editions/<date>.json`. Changes: `changes.json` and `changes.atom`, with `standing_changed` and renamed pairs.

## Editions read

| Licence year | Published by SASRA | Schedules (societies) | Used |
|---|---|---|---|
| 2024 | 30 January 2024 | I licensed deposit-taking (176), II authorised non-deposit-taking (181), III licences not renewed (2) | Yes |
| 2025 | 27 January 2025 | Preamble: 178 in Schedule I; the schedule lists 177 rows | No |
| 2026 | 13 March 2026 | I (176), II (176), III credit-only restriction (5), IV ceased on merger (1), V authorisation expired (1) | Yes, current |

The 2025 list states 178 deposit-taking societies but its Schedule I lists 177 rows. A second, independent text reading also finds 177. Under the rule that a list which contradicts itself is not published, it is recorded in `other_files` with its SHA-256, not used as an edition. The change history therefore runs from the 2024 list to the 2026 list.

## What changed from the 2024 list to the 2026 list

- **Standing changed (10).** Nufaika Sacco: licensed, then revoked after it ceased business on merging. PESA Sacco: authorised, then its authorisation expired. Dumisha, Bi-High, Metropolitan National, Ol'Kaunsel and Digital Media: restricted to credit-only. Kumbukumbu, Mhasibu and United Winners: moved from the non-deposit-taking list to the deposit-taking list.
- **Renamed or corrected (9).** All nine pairs have the same postal box in both lists. Five are new names: Safaricom Sacco became Qona Sacco, Ukulima Sacco became Apstar DT Sacco, Kitui Teachers Sacco became Univision Sacco, DHL became Global Express, and PICEA Staff became Maridhawa. Two are longer names (Egerton became Egerton University, Bamburi became Bamburi Wananchi) and two are spelling corrections (Wevarsity, Kingsize). The postal box is compared through a short hash; the address itself is not stored or published.
- **Added (4) and no longer listed (4).** Two of those no longer listed had their authorisation expire during 2025, as SASRA's 2025 list records. The other two were already in the 2024 list's schedule of licences not renewed.

A lookup of a former name, such as `Safaricom Sacco`, returns the renamed society as a candidate to verify (`match_type` `previous_name`), with the basis of the pairing.

## Reading SASRA's site

SASRA's download page takes about 20 seconds to answer, and its list file about 11. A background refresh on Cloudflare Workers has about 30 seconds after the response is sent. So for this register the page and the file are read in separate steps: the page at most weekly, giving the current file's address, year and publication date, and the file daily from that address. After a failed attempt, any register waits an hour before trying again. While a register has no stored copy yet, its first visitor gets the seed straight away and the first read runs in the background.

Build `2026-11-29.register-watch.4` was replaced by `.5` before merging. Its live check passed, but its single-step refresh timed out on SASRA's slow page, so the page served the seed copy and labelled it as such.

## Reading SASRA's files

SASRA's PDFs declare a two-byte code range in the Unicode maps of ordinary one-byte fonts. The PDF format defines such fonts as one-byte, so the extractor `amos-pdf-text/1` gains an opt-in setting, `simpleFontCodes: 'one_byte'`, which reads them that way. With the setting, all three files read with no unmapped glyphs. The register records the setting in its `extractor` field: `amos-pdf-text/1 (simple_font_one_byte_codes)`. The default path is unchanged, so PDF review receipts that bind `amos-pdf-text/1` are unaffected: its output was byte-identical, before and after the change, on all eleven regulator files used here.

## In the first call

`mvr_first_call` adds `sacco_register_check` to a Kenyan decision that mentions a SACCO.

- It checks the SACCO the request names: in the `sacco` field, or in wording such as "Stima Sacco". When none is named, it checks the evaluated operator and says so.
- It never changes the call's status or handoff. It is also in the compact text answer, and moves to `structuredContent` before required inputs are shortened.

## Boundary

The copy is a dated record of a public regulator list, matched by name. It is not legal or financial advice, does not verify identity, and does not say whether any activity needs SASRA's licence or authorisation. SACCOs that SASRA does not regulate, generally smaller ones, are not in its list. Absence by name is not proof that a society is unregulated or unlawful.

## Not done in this release

- **Mid-year changes.** SASRA can restrict or revoke a licence during the year, through notices separate from this list. They appear here only when SASRA publishes a new list.
- **Older lists.** The 2020, 2021 and 2023 lists are not in the seed.
