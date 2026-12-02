# Register-watch.12 live evidence, 2 December 2026

Build: `2026-12-02.register-watch.12`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in [`docs/kenya-licence-check-mcp-2026-12-02.md`](../../docs/kenya-licence-check-mcp-2026-12-02.md). `/mcp/registers` is a separate, keyless, read-only MCP server with two tools, `kenya_licence_check` and `kenya_registers_info`. It answers whether a named Kenyan lender, payment provider or SACCO appears in the regulator's own list, with the list's date, the source SHA-256, the edition file and the entry page. The existing MCP profiles are unchanged, and their tool-list contract tests passed. Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-12-01.register-watch.11`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `sdk-client-check.json` | The official MCP TypeScript SDK client (`@modelcontextprotocol/sdk` 1.32.0, `Client` with `StreamableHTTPClientTransport`) against the live `/mcp/registers`: connect, list tools, call `kenya_licence_check` for Tala, call `kenya_registers_info`, and a tool error for a one-letter name |
| `register-live.json` | The live register check, run as the first postdeploy suite. It opens with the rows new in `.12`: the MCP request sequence (initialize, initialized notification, tools/list and `GET` returning 405); `kenya_licence_check` for Tala, Pesapal Limited and Safaricom Sacco with their entry pages; errors; `kenya_registers_info`; and the server card link. The rows from `.11` and earlier follow. |
| `register-live-after-deploy.json` | The same check, run once straight after the deploy |
| `lean-live.json` | The compact listing and paused first-call checks, rerun on this build |
| `compare-register-watch-11.json` | Every suite's summary on this build against the same suite on `2026-12-01.register-watch.11` |
| `r18-*-live.json`, `evaluator-exact-r16-live.json` | The R18 closure-transition sets, audit sets and first-call addendum, and the evaluator's exposed R16 wording |
| `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r14-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json` | Provider verification of this deployment |

**MCP SDK client.** At 17:19:45 UTC the official SDK client passed 5 of 5 checks against the live server. No assistant product has been connected to it yet, and it is not listed in any MCP directory.

Several suites exit non-zero because they hold known misses. All 50 compared suites have the same summary as on `.11`, and every suite's exit code is the same as `.11`'s. `compare-register-watch-11.json` lists the summaries side by side.

**Register checks.** `register-live-after-deploy.json` (17:19:40 UTC) and `register-live.json` (17:20:35 UTC) each passed 90 of 90. All three registers were served from live reads of the regulators' files.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit, and recovered after the stated wait.

**Transport: one connection reset in run 2, and one additional run.** These are no-retry runs of the 112-cell transport comparison:

- Runs 1 and 3 completed 112 primary and 112 effect cells.
- In run 2, the effect request of cell `agent-gh:conditional` failed on the client with `ECONNRESET` after 31 ms, and no HTTP response was received. Run 2 completed 112 primary and 111 effect cells, and its exit code is 1. The same cell passed in runs 1 and 3.
- Runs 1 to 3 are kept exactly as recorded. One additional whole run, run 4, with no retries inside it, completed 112 primary and 112 effect cells.

`transport-summary.json` records the four runs and the reason for the fourth. A reset on one request is a network event, and the evidence does not establish where it happened.

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
