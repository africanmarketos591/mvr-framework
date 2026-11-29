# Kenya payment service provider register

Deployment `2026-11-29.register-watch.3`. Page: <https://africanmarketos.com/registers/kenya-payment-service-providers/>. Index of both registers: <https://africanmarketos.com/registers/>.

AMOS now keeps a dated copy of a second Central Bank of Kenya list: the Directory of Authorized Payment Service Providers. CBK links the current file from its national payments system page, <https://www.centralbank.go.ke/national-payments-system/>. The copy works in the same way as the [digital credit provider register](kenya-licensing-register-2026-11-29.md).

## What is copied

| Kept | Left out |
|---|---|
| Entry number, institution name, date first licensed, and each approved service as CBK words it (for example "To issue, process, store, send and facilitate mobile money payments"), plus any note CBK prints at the end of the directory. | Postal address, telephone, email, website, physical address and the names of officers. CBK's directory is linked instead. |

Public endpoints, no key:

- Page: `/registers/kenya-payment-service-providers/`. It has a search box with a result card, a table of approved services with the number of providers for each, the changes since the previous edition and every entry. `?q=<name>` gives a shareable result.
- Lookup: `GET /v1/licensing-registers/ke-cbk-psp/lookup?name=<company name>`. It uses the same statuses and match types as the lender register. A `listed` statement names the approved services.
- Data: `/registers/kenya-payment-service-providers.json`. Editions: `editions.json` and `editions/<date>.json`. Changes: `changes.json` and `changes.atom`. Each change lists added, removed and renamed entries, and `services_changed` for providers whose approved services differ between editions.

## Editions read

| Directory date ("as at") | CBK upload folder | Entries | Change from the previous edition |
|---|---|---|---|
| 15 May 2026 | 2026-06 | 42 | First copy |
| 17 June 2026 | 2026-07 | 43 | Quidexplus Kenya Limited added (first licensed 17 June 2026) |
| 10 August 2026 | 2026-09 | 44 | Raha Pay Limited added (first licensed 10 August 2026) |

No provider was removed, renamed or given different approved services across these three editions.

CBK published two more files that AMOS does not use as editions. Both are recorded, with their SHA-256 values, in the 17 June 2026 edition's `other_files`:

- `Directory-of-Authorized-Payment-Service-Providers-17th-June-2026.pdf`, CBK's first 17 June upload, is headed "as at May 15, 2026" but lists a provider first licensed on 17 June 2026. The parser rejects any directory whose heading date is earlier than a licence date inside it, so this file is not stored under either date. CBK's corrected upload (`…17th-June-2026-1.pdf`) is used instead.
- `Directory-of-Authorized-Payment-Service-Providers-August-7-2026.pdf`, uploaded in August 2026, is headed "as at June 17, 2026". Its names, licence dates and approved services match the 17 June edition; only contact details AMOS does not copy differ. The seed builder checks both claims before recording either file.

The Worker applies the same rules when it reads CBK's site. A reissue with an unchanged date and unchanged published fields records no change. A file dated earlier than the stored copy is kept as an edition but does not replace the current copy.

## In the first call

`mvr_first_call` adds `payment_provider_register_check` to a Kenyan payments decision. Payments wording includes payments, mobile money, wallets, merchant or card acquiring, remittances and checkout.

- It checks the payment provider the request names: in `payment_provider`, `psp`, `payment_partner` and similar fields, or in wording such as "X as the payment provider" or "use X to collect payments". When none is named, it checks the evaluated operator and says so. Named partners get their own labelled checks.
- A credit decision keeps `licensing_register_check` for the lender. It gets the payment provider check only when it names a payment provider, so a loan question that only mentions repayments is unchanged.
- Neither check changes the call's status or handoff. Both are also in the compact text answer and move to `structuredContent` before required inputs are shortened.

## Boundary

The copy is a dated record of a public regulator list, matched by name. It is not legal, financial or credit advice, does not verify identity, and does not say whether any activity needs this authorisation. Apps, wallets and payment brands usually belong to a company with another name: M-PESA, for example, appears under Safaricom PLC. A business that takes payments through an authorised provider is not listed itself, and CBK lists banks separately.

## Not done in this release

- **SASRA SACCO register.** The 2026 gazette schedules list 176 deposit-taking SACCOs and 5 restricted to credit-only business. This register is a next candidate.
- **Older payment editions.** CBK still hosts 2023 editions. They are not in the seed, so the history starts at 15 May 2026.
- **Not yet verifiable.** Whether CBK keeps linking the current file from the same page, and how often it reissues files under the same date, can only be observed over time.
