# Register-watch.11 live evidence, 2 December 2026

Build: `2026-12-01.register-watch.11`, deployed on 2 December 2026. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in [`docs/kenya-register-owner-tools-2026-12-01.md`](../../docs/kenya-register-owner-tools-2026-12-01.md). Every entry page now has a section for the listed company with three parts:

- a badge that is drawn from the latest edition on every request and shows the entry's standing, or "Not in latest edition", and is never a regulator seal;
- a path to report a copying error;
- an Atom feed for the entry.

Badge and feed requests have their own telemetry buckets. Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-12-01.register-watch.10`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.11`, then the rows from `.10` (entity pages, sitemap, IndexNow key), `.9` and earlier. The new rows: badges in six states (a lender, a payment provider, a deposit-taking SACCO, a credit-only SACCO, a revoked SACCO and a name not in the latest edition); the owner section on an entry page; and the entry feed, including the 404 for an unknown entry. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-10.json` | Every suite's summary on this build against the same suite on `2026-12-01.register-watch.10` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

Several suites exit non-zero because they hold known misses. All 50 compared suites have the same summary as on `.10`, and every suite's exit code is the same as `.10`'s. `compare-register-watch-10.json` lists the summaries side by side.

**Register checks.** `register-live-after-deploy.json` (09:27:54 UTC) and `register-live.json` (09:28:21 UTC) each passed 85 of 85. All three registers were served from live reads of the regulators' files.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit, and recovered after the stated wait.

**Transport.** All three no-retry runs of the 112-cell transport comparison completed, with 112 primary and 112 effect cells each, as on `.10`.

**Release history.** The release chain was interrupted once, while it waited for GitHub's checks, because the operator's session ended. Local CI (295 of 295), the push and both pull requests had completed by then. Both pull requests' checks had passed when the chain resumed, and nothing was rerun or changed.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
