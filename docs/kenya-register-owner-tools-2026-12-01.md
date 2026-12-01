# Kenya registers: tools for listed companies

Deployment `2026-12-01.register-watch.11`. Registers: <https://africanmarketos.com/registers/>.

Every entry in the current edition of the three Kenyan registers has its own page (see [`kenya-register-entity-pages-2026-12-01.md`](kenya-register-entity-pages-2026-12-01.md)). The company or society named on a page is the reader most likely to look at it. Each page now has a section headed "Is this your company?".

## A badge that keeps itself current

Each entry page has a badge at `<entry page>badge.svg`, for example <https://africanmarketos.com/registers/kenya-digital-credit-providers/inventure-mobile-limited/badge.svg>. The page shows a snippet to paste into a website: a linked image that leads back to the entry page.

- The badge is drawn from the latest edition AMOS holds on every request, so it can never show an out-of-date listing.
- CBK entries show "Listed" with the directory's date.
- SACCO entries show their standing for the licence year: deposit-taking licence, non-deposit-taking (BOSA), credit-only restriction, or licence revoked.
- If a page name is no longer in the latest edition, the badge shows "Not in latest edition", not a broken image.
- Its text states the source and date, and that it is a dated copy by African Market OS, not a regulator seal, licence or endorsement. It carries no regulator logo and no tick mark.
- It is served with `Cross-Origin-Resource-Policy: cross-origin`, so it displays on other sites. Like all register surfaces, it is served `no-cache`, so a cached copy is checked before reuse.

## A path for errors

The page copies the regulator's file. If the file itself is wrong, the regulator is the one to correct it. If the page differs from the file, the "tell us" link opens AMOS's brief form with the source recorded, and AMOS checks the page against the file.

## A feed for one entry

Each entry has an Atom feed at `<entry page>changes.atom`, with one item per edition AMOS holds. Each item says how that edition lists the entry. A feed reader or team channel is told when a new edition arrives, including one that changes or drops the entry. The feed for a name not in the current edition returns 404.

## Measurement

Badge and feed requests have their own telemetry path buckets, `licensing_register_badges` and `licensing_register_entity_feeds`. The referrer host of a badge request shows which sites embed it; no fuller URL or personal data is kept.

## Limits

- A badge reflects the dated copy AMOS holds, which follows the regulator's latest published file. It does not verify identity, and it says nothing about whether any particular activity needs the licence.
- These are AMOS-authored release checks.
