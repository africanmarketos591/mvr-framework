# Register-watch.3 live evidence, 29 November 2026

Build: `2026-11-29.register-watch.3`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/kenya-payment-service-providers-register-2026-11-29.md`](../../docs/kenya-payment-service-providers-register-2026-11-29.md). Engine decisions did not change: every earlier suite was rerun live on this build and matched `2026-11-29.register-watch.2`. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

| File | Contents |
|---|---|
| `register-live.json` | The payment service provider register on production: the Worker's own read of CBK's file, lookups with approved services, the page, editions with the two CBK files not used, change feeds, the index page, discovery files and the payments first-call check, plus the lender register checks carried over from `.2` |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-2.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.2`: 50 of 50 identical |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, and the one rerun with its cause |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. Each has the same count and the same misses as on `.2`; `compare-register-watch-2.json` lists them side by side.

**One suite rerun.** In the first post-deploy run, `r17-closure-holdout` passed 460 of 464. Two cases, `h-pharma-ng-W3` and `h-pharma-ng-W4`, ended in a client `TypeError` in both profiles, with no HTTP response recorded. A direct replay of the same four requests returned HTTP 200 with every effect in its expected state. The suite was rerun once and passed 480 of 480, as on `.2`. `r17-closure-holdout-attempt-1.json` is the first run.

**Register read.** The Worker read CBK's national payments system page and the linked directory itself (`served_from: live`). The file's SHA-256 matched the seed's 10 August 2026 edition, so that edition is still CBK's current file.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
