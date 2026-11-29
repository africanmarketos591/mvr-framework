# Register-watch.5 live evidence, 29 November 2026

Build: `2026-11-29.register-watch.5`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/kenya-sacco-register-2026-11-29.md`](../../docs/kenya-sacco-register-2026-11-29.md). Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-11-29.register-watch.3`, the last merged build. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

| File | Contents |
|---|---|
| `register-live.json` | The SACCO register on production, carried over checks for both CBK registers, the index of three registers, the discovery files, and the SACCO, payments and lender first-call checks. It covers the Worker's own read of SASRA's list, standings from schedules, restricted and revoked societies, a former name, the 2025 list recorded as not used, and change feeds with standing changes |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-3.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.3`: 50 of 50 identical |
| `register-live-register-watch-4.json` | The same register check on the replaced build `2026-11-29.register-watch.4` (40 of 40), with the SACCO copy served from the seed after its refresh timed out |
| `sacco-live-read.json` | Requests to the SACCO data file after deployment, showing each refresh step and the copy served |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. Each has the same count and the same misses as on `.3`; `compare-register-watch-3.json` lists them side by side.

**SASRA read live, in two steps.** SASRA's download page takes about 20 seconds to answer. On the replaced build `.4`, a single refresh step timed out (`REGISTER_TIMEOUT` at 13:47:49 UTC), so the SACCO page served the seed copy and said so. On `.5`, after the one-hour backoff from that failure ended, the first request started the page step: at 14:54:46 UTC the Worker found the 2026 list and its publication date, 13 March 2026. After the five-minute claim, the next request started the file step: at 15:07:11 UTC the Worker read the file, and its SHA-256 matched the seed's 2026 list (`status: unchanged`). From then on the data file reports `served_from: live`. Each request and its result is in `sacco-live-read.json`.

**Register checks.** `register-live.json` passed 40 of 40. It ran before SASRA's backoff ended, so its SACCO row records the seed copy. The CBK directories were read live; their files are unchanged since earlier today.

**Correction.** The first commit of this folder carried this section with its code-formatted words lost and left out `sacco-live-read.json`; the following commit restored both.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
