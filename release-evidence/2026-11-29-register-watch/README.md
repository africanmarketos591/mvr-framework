# Register-watch live evidence, 29 November 2026

Build: `2026-11-29.register-watch.1`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/kenya-licensing-register-2026-11-29.md`](../../docs/kenya-licensing-register-2026-11-29.md). Engine decisions did not change: every earlier suite was rerun live on this build. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

| File | Contents |
|---|---|
| `register-live.json` | The register page, data file, lookups and first-call checks on production. Includes whether the Worker had read the regulator's site itself (`served_from: live`) or was serving the seed |
| `lean-live.json` | The compact listing and paused first-call checks from the previous release, rerun on this build |
| `compare-lean-tools.json` | Every suite's summary on this build against the same suite on `2026-11-29.lean-tools.1` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, and any rerun with its cause |
| `deployment-verification.json` | Provider verification of this deployment |

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
