# Register-watch.13 live evidence, 3 December 2026

Build: `2026-12-03.register-watch.13`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in the 3 December update of [`docs/kenya-registers-recomputation-response-2026-11-30.md`](../../docs/kenya-registers-recomputation-response-2026-11-30.md). The 2025 SACCO edition's Good Hope correction keeps Kenya Gazette Notice 657 as its source and gains `confirmed_by`: SASRA's addendum in MyGov of 4 February 2025, page 7. The note on the Government Advertising Agency copy cites the same addendum. No row changed.

Separately, before this deploy, a Cloudflare Configuration Rule exempted `/registers` and its subpaths from the Browser Integrity Check, so Python's default client can read them.

Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-12-02.register-watch.12`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `independent-audit-check.json` | The independent audit kit (`conformance/kenya-register-audit`), run unchanged through `amos_release_check.py` after the deploy. This is the first release in which it runs as a postdeploy suite. |
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.13`: the Good Hope `confirmed_by` source with the row unchanged, and `Python-urllib` reaching the register pages and files. The rows from `.12` and earlier follow. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-12.json` | Every suite's summary on this build against the same suite on `2026-12-02.register-watch.12` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

**Independent audit passed.** At 22:18:07 UTC on 2 December the reviewer's kit, unmodified, checked the live register JSON against its baseline and printed "PASS: 9 editions, 1989 row appearances, 12 PDF hashes." The regulator PDFs came from saved copies named by SHA-256. The kit checks their bytes and hashes itself. The Good Hope change does not alter any row, so the baseline still matches.

**Register checks.** `register-live-after-deploy.json` (22:15:58 UTC) and `register-live.json` (22:17:29 UTC) each passed 92 of 92. All three registers were served from live reads of the regulators' files. The two new rows passed:

- The 2025 correction still cites Gazette Notice 657 as its source. Its `confirmed_by` names MyGov of 4 February 2025, page 7, with SHA-256 `bdc05ea5686a0fa3117f95f1eb6da71149de17b40ba327c19d0d1879ebafe814`. Schedule I row 46 is still Good Hope Sacco, Narok, licensed deposit-taking.
- With the identity `Python-urllib/3.14`, four register paths returned HTTP 200: the editions index, the SACCO page, `/registers` and an entry badge.

**MCP SDK client.** At 22:16:09 UTC the official SDK client passed 5 of 5 checks against `/mcp/registers`. **Compact listings.** `lean-live.json` passed 16 of 16.

Several suites exit non-zero because they hold known misses. All 50 compared suites have the same summary as on `.12`. Every suite's exit code is the same as `.12`'s, and the new `independent-audit` suite exited 0. `compare-register-watch-12.json` lists the summaries side by side.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit. It received HTTP 429 with `Retry-After: 28`, waited 29 seconds and then received 200.

**Transport.** Three no-retry runs of the 112-cell transport comparison each completed 112 primary and 112 effect cells, with exit code 0.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
