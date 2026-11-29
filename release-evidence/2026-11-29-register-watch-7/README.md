# Register-watch.7 live evidence, 29 November 2026

Build: `2026-11-29.register-watch.7`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in [`docs/kenya-registers-retest-response-2026-11-29.md`](../../docs/kenya-registers-retest-response-2026-11-29.md). Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-11-29.register-watch.5`, the last merged build. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## The replaced build

Build `2026-11-29.register-watch.6` went live first and was replaced by `.7` before either pull request merged. Its live check, kept here as `register-live-register-watch-6.json`, passed 51 of 54 rows:

- **Edition files.** The 2025 SACCO edition file carried each corrected row's source but no top-level `corrections`, Gazette notice or licence year, and SACCO editions were dated by the day SASRA uploaded the file. This was a real gap, and `.7` fixes it: SACCO edition files and the editions index now carry `licence_year`, `effective_date` (the start of the licence year), `list_uploaded_on`, `gazette` and, for 2025, `corrections`.
- **Timing.** One row read the stored copy while the parser's automatic re-read was still running. That re-read finished seconds later. `.7` keeps the same parser, so no re-read ran after this deploy.
- **Stale expectation.** One row in the check itself still expected the earlier parser.

## Files

| File | Contents |
|---|---|
| `register-live.json` | The 29 November retest's findings on production, then the earlier register checks, run as the first postdeploy suite. The retest rows cover four exact-match searches with their differences, four searches that stay exact, revocation reasons with Gazette dates, the 2025 edition file's corrections and Gazette notice, the lookup across all three registers, the OpenAPI operations, the server card, the Atlas register section, and the three first-call formulations through `mvr_first_call`. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy, before the postdeploy suites |
| `register-live-register-watch-6.json` | The same check on the replaced build `.6` (51 of 54; see above) |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-5.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.5` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. Of the 50 suites compared, 49 have the same summary as on `.5`; `compare-register-watch-5.json` lists them side by side. The one that differs is throttle recovery, explained below.

**Register checks.** `register-live-after-deploy.json` (17:47:40 UTC) and `register-live.json` (17:48:26 UTC) each passed 54 of 54. All three registers were served from live reads of the regulators' files, not the seed copies. The parser is unchanged from `.6`, so no automatic re-read was running.

**Throttle recovery did not pass, and the cause is the day's quota, not this build.** `throttle-recovery-live.json` sends anonymous requests to the public first-call route until one is throttled, waits for the time the response gives (at most 75 seconds), and sends one more. Anonymous first calls are limited per address per minute and to 300 per day. Today's register-watch release checks all ran from one address, and by the time this suite ran, that address's daily allowance was used up. Its first request was throttled (`requests_before_limit: 0`) with `Retry-After: 20086`, which is the time left until 00:00 UTC. The four checks of the response itself passed: the recovery contract, `retryable`, `request_consumed: not_consumed`, and a `retry_after_seconds` equal to the header. The fifth check, a successful request after waiting, could not pass: the suite waited 76 seconds against the 20,086 the server stated, so the next request was throttled too. On `.5` the same suite was throttled after 30 requests by the per-minute limit and recovered after 23 seconds. The rate-limiting code is unchanged between `.5` and `.7`. An anonymous MCP first call made after this suite was answered normally, because the MCP route is limited separately.

**Transport.** All three no-retry runs of the 112-cell transport comparison completed with 112 primary and 112 effect cells each, as on `.5`.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
