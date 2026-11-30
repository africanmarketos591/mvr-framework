# Register-watch.9 live evidence, 30 November 2026

Build: `2026-11-30.register-watch.9`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The changes and their limits are described in [`docs/kenya-registers-recomputation-response-2026-11-30.md`](../../docs/kenya-registers-recomputation-response-2026-11-30.md), which answers an outside recomputation of the three registers. In short:

- SACCO changes are dated from SASRA's additional-licence notices (Kenya Gazette Notice 15383 and the MyGov notice of 25 November 2025).
- Every register surface is served no-cache, and data files and lookups carry an ETag.
- The 2024 counties are restored, and towns printed in the county column are kept as printed.
- The combined lookup links each edition.
- The lender register states Legal Notice 191 of 2026 as its legal basis.

Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-11-29.register-watch.8`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.9`, then the `.8` rows, the 29 November retest's rows and the earlier register checks. The new rows: the parser's re-read of SASRA's file; each lookup's `edition_permalink` opened exactly as given; the combined lookup's edition links; Kumbukumbu's notice dates; the dated change records; counties; Gazette records; the lender register's legal basis; and the cache headers of every register surface. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy with the first version of the cache rows (see below) |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-8.json` | Every suite's summary on this build against the same suite on `2026-11-29.register-watch.8` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, with `input_rerun` (see below) |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. All 50 compared suites have the same summary as on `.8`; `compare-register-watch-8.json` lists them side by side.

**Register checks.** `register-live.json` (08:33:38 UTC) passed 69 of 69. All three registers were served from live reads of the regulators' files, and the new parser had already re-read SASRA's file when the check began.

**The first run after deploy passed 65 of 69, because of a check written too strictly.** `register-live-after-deploy.json` (08:31:22 UTC) expected the strong ETag the Worker sets (`"…"`). In production, Cloudflare's edge serves it as a weak validator (`W/"…"`) when it compresses a response, and removes it from HTML pages. The four rows that failed are the three cited-permalink rows and the surface-header row. Each stopped at that assertion, so its later assertions did not run on that pass.

The check was then corrected, and the corrected rows are stricter where it matters:

- They accept either ETag form, and require its value to be the SHA-256 of the body.
- They require `304 Not Modified` for a conditional request with the weak and with the strong form.
- They require `no-cache` on every surface, including HTML pages; for HTML pages they record the missing ETag rather than require it.

The first run's file is kept unchanged.

**Three suites were run a second time because their input files were missing.** This release folder was set up from `.8`'s scripts without three input files: `frozen.json`, `prose-frozen.json` and `verify-store.py`. `fresh-live`, `prose-live` and `receiver-store` exited at the first file read, before sending any request, so they wrote no results. The files were copied unchanged from `.8`, as their SHA-256 values show, and each suite was run once, whole. The reruns match `.8`: the frozen 192 cases and the 12 prose cases have the same summaries, and the store verification passes. `postdeploy-summary.json` records both runs' exit codes under `input_rerun`.

**Throttle recovery passed.** The suite was throttled after 32 anonymous requests by the per-minute limit, and recovered after the stated wait.

**Transport.** All three no-retry runs of the 112-cell transport comparison completed, with 112 primary and 112 effect cells each, as on `.8`.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
