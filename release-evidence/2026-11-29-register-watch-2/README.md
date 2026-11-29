# Register-watch.2 live evidence, 29 November 2026

Build: `2026-11-29.register-watch.2`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/kenya-register-review-response-2026-11-29.md`](../../docs/kenya-register-review-response-2026-11-29.md). Engine decisions did not change: every earlier suite was rerun live on this build. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

| File | Contents |
|---|---|
| `register-live.json` | The review's cases on production: the lender party, match types, the licence date, the result card, edition permalinks, change feeds and discovery files, plus whether the Worker read the regulator's site itself |
| `lean-live.json` | The compact listing and paused first-call checks from the previous release, rerun on this build |
| `compare-register-watch-1.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.1` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, and any rerun with its cause |
| `deployment-verification.json` | Provider verification of this deployment |

**First live check and a stored-data repair.** `register-live-attempt-1.json` is the first live check, which passed 17 of 19.

- **Old parser copy.** The data file still came from parser `cbk-dcp-directory/1`: the first request after deployment served the stored copy while a background re-read ran. That re-read finished seconds later, as `reparsed`, keeping the original retrieval date.
- **Change records without source links.** The two change records stored under `.1` predate the source-PDF link fields. They were checked to be identical to the seed's records apart from those links, the stored value was kept, and the records were rewritten with the links.

`register-live.json` is the check after both, 19 of 19.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
