# Demand-truth.1 live evidence, 5 December 2026

Build: `2026-12-05.demand-truth.1`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in [`docs/daily-digest-outside-activity-2026-12-05.md`](../../docs/daily-digest-outside-activity-2026-12-05.md). The operator's daily digest now opens with outside activity: pages opened in a real browser, agent tool calls from outside the team network, checkouts, payments and answerable contacts. AMOS's own release checks, which identify themselves as `amos-release-check`, now count as first-party.

Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-12-03.register-watch.13`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `demand-truth-live.json` | The new live check: release checks add nothing to outside activity, a real-browser script load and an agent tool call from the team network are counted on the team line, and a browser-like page fetch without the script is not counted |
| `independent-audit-check.json` | The independent Kenya register audit kit, run unchanged after the deploy |
| `register-live.json`, `register-live-after-deploy.json` | The live register check, run as a postdeploy suite and once straight after the deploy |
| `lean-live.json` | The compact listing and paused first-call checks |
| `sdk-client-check.json` | The official MCP SDK client against `/mcp/registers` |
| `compare-register-watch-13.json` | Every suite's summary on this build against the same suite on `2026-12-03.register-watch.13` |
| `r18-*-live.json`, `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r1*-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite, including the four-suite rerun under `harness_rerun` |
| `deployment-verification.json` | Provider verification of this deployment |

**New check passed.** `demand-truth-live.json` passed 5 of 5 on production after the deploy, run from the team network (Uganda) and read back from the day's `usage:outside:*` counters:

- The served build was `2026-12-05.demand-truth.1`.
- Three script loads and two register tool calls identified as `amos-release-check/1` left both team-network counters unchanged (0 and 0).
- One script load by a browser-identified client raised the browser team-network counter from 0 to 1, and the outside counter stayed 0.
- One browser-identified fetch of `/diagnostic/` that did not load the script left the browser counter unchanged.
- One register tool call by an agent identified as `amos-dt1-agent/1` raised the agent team-network counter from 0 to 1, and the outside counter stayed 0.

**Independent audit passed.** At 19:16:51 UTC the reviewer's kit, unmodified, checked the live register JSON against its baseline and printed "PASS: 9 editions, 1989 row appearances, 12 PDF hashes."

**Register checks.** `register-live-after-deploy.json` (19:10:25 UTC) and `register-live.json` (19:16:17 UTC) each passed 92 of 92. **MCP SDK client.** At 20:08:32 UTC the official SDK client passed 5 of 5 checks against `/mcp/registers`. **Compact listings.** `lean-live.json` passed 16 of 16.

**Earlier suites.** Several suites exit non-zero because they hold known misses. All 50 earlier suites compared have the same summary as on `.13`. `compare-register-watch-13.json` lists the summaries side by side.

**Four suites were rerun.** In the first post-deploy run, `fresh-live`, `prose-live` and `receiver-store` could not open their input files (`frozen.json`, `prose-frozen.json`, `verify-store.py`), because these had not been copied into this release's working folder. `receiver-reconnect` passed every functional check but missed its timing assertion: the stale receiver refused with `BUYER_FEED_NOT_FRESH` and committed nothing, but the refusal landed after the commit's validity window had ended. The inputs were copied unchanged, and each of the four suites ran once more as a complete new run. On the rerun all four exited 0: 192 of 192 frozen cases and 12 of 12 prose cases, the same as `.13`, the reconnect scenario, and an `ok` store integrity check. `postdeploy-summary.json` records both runs under `harness_rerun`. No scored request was retried within a run.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit. It received HTTP 429 with `Retry-After: 29`, waited 30 seconds and then received 200.

**Transport.** Three no-retry runs of the 112-cell transport comparison each completed 112 primary and 112 effect cells, with exit code 0.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
