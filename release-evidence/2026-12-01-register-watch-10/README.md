# Register-watch.10 live evidence, 1 December 2026

Build: `2026-12-01.register-watch.10`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in [`docs/kenya-register-entity-pages-2026-12-01.md`](../../docs/kenya-register-entity-pages-2026-12-01.md). Every entry in the current edition of the three Kenyan registers has its own page. A register sitemap lists all of them, `robots.txt` names it, and the host's IndexNow key file is served. Entity-page visits are counted in their own telemetry bucket, `licensing_register_entities`. Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-11-30.register-watch.9`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.10`: five entity pages (Tala's lender, Safaricom PLC, Qona Sacco with its former name, Kumbukumbu Sacco with its licence notices, Unison Sacco with its county as printed); register tables linking every entry; the register sitemap, `robots.txt` and a spread of sitemap pages; the redirect for an unknown name; the IndexNow key file; and the index's example link. The rows from `.9` and earlier follow. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-9.json` | Every suite's summary on this build against the same suite on `2026-11-30.register-watch.9` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. All 50 compared suites have the same summary as on `.9`, and every suite's exit code is the same as `.9`'s final run. `compare-register-watch-9.json` lists the summaries side by side.

**Register checks.** `register-live-after-deploy.json` (09:13:50 UTC) and `register-live.json` (09:14:44 UTC) each passed 77 of 77. All three registers were served from live reads of the regulators' files.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit, and recovered after the stated wait.

**Transport.** All three no-retry runs of the 112-cell transport comparison completed, with 112 primary and 112 effect cells each, as on `.9`.

**IndexNow.** After the deploy, AMOS sent one IndexNow notice listing the 688 URLs in the register sitemap, with the founder's approval. The first attempt, at 09:14 UTC, was refused with `SiteVerificationNotCompleted`, because the key file had been served for about a minute. The retry at 10:03 UTC was accepted with HTTP 200. Both results are recorded in the release folder; neither is part of the scored suites.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
