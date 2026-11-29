# Register-watch.8 live evidence, 29 November 2026

Build: `2026-11-29.register-watch.8`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change and its limits are described in the register-watch.8 section of [`docs/kenya-registers-retest-response-2026-11-29.md`](../../docs/kenya-registers-retest-response-2026-11-29.md). In short, the SACCO register now follows the same exactness rule as the two CBK registers, and SACCO answers explain their match types by society name. Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-11-29.register-watch.7`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.8`: three SACCO searches that are now candidates with their differences (another legal form, an added country word, and both together with the other category), SACCO names that stay exact, and the society-name wording in lookups, the SACCO data file and the page. Then come the 29 November retest's rows and the earlier register checks. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy, before the postdeploy suites |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-7.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.7` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. Of the 50 suites compared, 49 have the same summary as on `.7`; `compare-register-watch-7.json` lists them side by side. The one that differs is throttle recovery, which passes on this build (see below).

**Register checks.** `register-live-after-deploy.json` (19:26:08 UTC) and `register-live.json` (19:26:46 UTC) each passed 58 of 58. All three registers were served from live reads of the regulators' files.

**Twelve suites were rerun once, whole: eleven met a local network outage, and one was rate-limited.** During the first post-deploy run, this machine lost DNS for a period (`getaddrinfo ENOTFOUND africanmarketos.com`, `fetch failed`). Requests that failed this way never reached the service, so no response was received. The twelve cases:

- Nine suites had no rows at all: `r14-audit-dev`, `blind-a`, `blind-b`, `blind-c`, `evaluator-exact-r14`, `handoff-matrix-r15`, `handoff-matrix-r16`, `handoff-matrix-r17` and `r14-contract`.
- Two suites lost some rows to a client `TypeError` (fetch failed) in the same window: `r14-direct-dev` (150 of 168 rows written) and `r14-audit-holdout` (27 of 30).
- The R18 first-call addendum got HTTP 429 `rate_limited` from the service on all 20 rows, so it has no engine answers. It ran earlier than the outage, and why the key was throttled at that moment is not established; the same suite on `.7` was not throttled.

Each of the twelve suites was rerun once, as a whole run, with no retries inside it. The reruns match `.7` exactly: the addendum passes 16 of 20, with the same known misses; `r14-direct-dev` passes 240 of 240; `r14-audit-holdout` passes 28 of 30, with the same known false permit on `h2-id-under-safe-envelope` that `.7` has. The first-run outputs that were written are kept in `network-attempt-1/`, and `postdeploy-summary.json` records both runs' exit codes under `network_rerun`.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit and recovered after a 26-second wait. On `.7` it failed because this address's daily allowance of anonymous first calls was already used up; see that build's evidence. This run did not meet that limit. The local network had dropped and reconnected in between; AMOS did not record its public address, so the reason is not established.

**Transport.** All three no-retry runs of the 112-cell transport comparison completed with 112 primary and 112 effect cells each, as on `.7`.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
