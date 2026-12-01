# Kenya registers: one page per licensed entity

Deployment `2026-12-01.register-watch.10`. Registers: <https://africanmarketos.com/registers/>.

People and AI assistants ask about one named lender, payment provider or SACCO at a time: "Is Tala licensed?", "Is Pesapal authorised?", "Is Stima Sacco licensed by SASRA?". Until this release, each register had one page holding the whole list. Now every entry in each register's current edition also has its own page, answering that question with the entry's dated facts.

| Register | Pages | Example |
|---|---:|---|
| CBK Directory of Digital Credit Providers | 281 | [/registers/kenya-digital-credit-providers/inventure-mobile-limited/](https://africanmarketos.com/registers/kenya-digital-credit-providers/inventure-mobile-limited/) (Tala) |
| CBK Directory of Authorized Payment Service Providers | 44 | [/registers/kenya-payment-service-providers/safaricom-plc/](https://africanmarketos.com/registers/kenya-payment-service-providers/safaricom-plc/) |
| SASRA List of Licensed and Authorised SACCO Societies | 359 | [/registers/kenya-saccos/qona-sacco-society-ltd/](https://africanmarketos.com/registers/kenya-saccos/qona-sacco-society-ltd/) (formerly Safaricom Sacco) |

The counts are for the current editions: CBK's lender directory of 29 September 2026, CBK's payment provider directory of 10 August 2026, and SASRA's 2026 list.

## What a page holds

- **The question as a heading, and the answer in the register's own wording.** For example, "Inventure Mobile Limited (trading as Tala) appears in the Central Bank of Kenya's Directory of Digital Credit Providers updated on 2026-09-29, as entry 108, licensed on 2023-01-30." The answer uses the same statement as the lookup API. It says what the regulator's list contains on that date. It never calls an entity safe, legitimate or recommended.
- **The entry's details:**
  - entry number, listed name and the edition date;
  - for lenders, trading names and licence date;
  - for payment providers, the approved services CBK lists;
  - for SACCOs, the schedule, standing (with the reason for a revocation), county and Gazette notice, and any notice from the previous year that licensed the society;
  - the regulator's file, its SHA-256, the permanent edition file and the lookup URL.
- **The entry in every edition AMOS holds.** For example, Kumbukumbu Sacco was authorised for non-deposit-taking business in 2024 and 2025, and licensed for deposit-taking in 2026. Where the change history pairs an earlier name with the entry, the page says so, and how the pair was made (for example, the same postal box).
- **For the two CBK directories, the same name in the other one,** matched by name apart from legal-form words, with a note to confirm it is the same company.
- **How to check it yourself:** the regulator's file and page, and the entry to look for.
- **Structured data:** a breadcrumb trail, and a question-and-answer block carrying the same answer and its source.

Contact details are not republished, as on the register pages. Each page is served with `Cache-Control: public, no-cache`, as all register surfaces are.

## Finding the pages

- Each name in a register's table links to its page, and the registers index links an example.
- [`/registers/sitemap.xml`](https://africanmarketos.com/registers/sitemap.xml) lists the registers index, the three register pages and all 684 entity pages, and `robots.txt` names it.
- A URL for a name that is not in the current edition redirects to the register page's search for those words.
- The host's IndexNow key file is served at `/f30588e0e6cc4fd15d2c360e326bf495.txt`, so search engines that use IndexNow can accept notice of new or changed pages.
- The registers index now says, for each register, what changed since the previous edition.

## Limits

- Pages exist for entries in the current edition. A name that appears only in an earlier edition is listed on the entry page it was paired with, or not at all.
- The pages are generated from the same dated copies as the lookups. A page changes when the regulator publishes a new edition, or when AMOS changes how it reads the file. The edition file records each such reading change.
- These are AMOS-authored release checks; no outside party has reviewed the pages yet.
