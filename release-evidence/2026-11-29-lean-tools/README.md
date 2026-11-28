# Lean-tools live evidence, 29 November 2026

Build: `2026-11-29.lean-tools.1`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/lean-tools-and-first-value-2026-11-29.md`](../../docs/lean-tools-and-first-value-2026-11-29.md). The engine's decisions did not change. Every earlier suite was rerun live on this build to show it. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried.

| File | Contents |
|---|---|
| `lean-live.json` | Compact and full listings for every public profile and protocol version on production, with their sizes. It also has the paused first-call brief and the canonical chain through the compact listing |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording, on this build |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, and any rerun with its cause |
| `deployment-verification.json` | Provider verification of this deployment |

| `lean-live-attempt-1.json` | The first live listing check. 12 of 16 rows failed because the check script still expected the `evidence_items` alias, a defect in the check and not in production. The corrected check is `lean-live.json` |
| `compare-v16.json` | Every suite's summary on this build against the same suite on `2026-11-18.exact-reducer.16`. 49 of 50 are identical. In the 50th, the R18 closure closing set, all 280 rows returned and passed; on `.16`, 4 requests failed client-side and 260 of 264 returned rows passed |

**Reruns.** A local DNS outage (`getaddrinfo ENOTFOUND`, no HTTP response) cut twelve suites in the first post-deploy run. Each was rerun once, and `postdeploy-summary.json` records both runs. The receiver-isolation rerun stopped at setup, before any scenario ran, on the store left by the cut first run. That directory was archived and cleared, and isolation was run once more. No scored request was retried within a run.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
