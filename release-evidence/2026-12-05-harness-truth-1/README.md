# Harness-truth.1 live evidence, 5 December 2026

Build: `2026-12-05.harness-truth.1`. The manifest, Cloudflare version and source commit are in `deployment-verification.json`. The provider's bytes matched the prepared bundle; bindings, runtime and renderer were unchanged.

The change is described in [`docs/first-party-checks-and-digest-delivery-2026-12-05.md`](../../docs/first-party-checks-and-digest-delivery-2026-12-05.md). AMOS's licensed release suite (`amos-r8-verify`) and release tooling (`amos-release*`) now count as first-party. Licensed MCP first calls carry the caller's country instead of an empty one. The public Postman workflow names itself `mvr-public-contract-ci/postman`. Identical reconciliation alerts are sent at most once every seven days. Durable digest deliveries are recorded again.

Engine decisions did not change: every earlier suite was rerun live on this build and compared with `2026-12-05.demand-truth.1`, the build it replaces. These are AMOS-authored cases, not an independent evaluator's cohort. No scored request was retried within a run.

## Files

| File | Contents |
|---|---|
| `harness-truth-live.json` | The new live check: licensed first calls with known identities read back from stored telemetry, the Postman workflow's GitHub runs, and the operator digest destinations |
| `demand-truth-live.json` | The demand-truth.1 live check, rerun on this build |
| `independent-audit-check.json` | The independent Kenya register audit kit, run unchanged after the deploy |
| `register-live.json`, `register-live-after-deploy.json` | The live register check, run straight after the deploy and again as a postdeploy suite |
| `lean-live.json` | The compact listing and paused first-call checks |
| `sdk-client-check.json` | The official MCP SDK client against `/mcp/registers` |
| `compare-demand-truth-1.json` | Every suite's summary on this build against the same suite on `2026-12-05.demand-truth.1` |
| `r18-*-live.json`, `r17-*-live.json`, `r16*-live.json`, `r15-*-live.json`, `r14-*-live.json`, `blind-*-live.json`, `r12-*-live.json`, `route-live.json`, `live-*.json`, `first-call-parity-live.json`, `handoff-matrix-*.json`, `evaluator-exact-r1*-live.json` | Earlier suites on this build |
| `throttle-recovery-live.json` | Throttle behaviour and recovery |
| `receiver-isolation-*.json` | Isolated receiver scenarios, the observer packet and its offline verification |
| `ordered-report.json`, `transport-summary.json` | Reconnect session summary and the no-retry transport runs |
| `postdeploy-summary.json` | Exit status of every suite |
| `deployment-verification.json`, `deployment-time.json` | Provider verification of this deployment, and the provider's deployment time |
| `digest-delivery-live.json` | The first digest delivery record on this build, read from the key-value store after the 06:00 UTC cycle on 6 December |

**New check passed.** `harness-truth-live.json` passed 6 of 6 on production after the deploy. It ran from the team network (Uganda) and read the stored lead-gen events back from the key-value store:

- The served build was `2026-12-05.harness-truth.1`.
- A licensed REST first call by the release suite (`amos-r8-verify`) was stored as `first_call_activation`, with country `UG` and `ci_likely: true`.
- A licensed MCP first call by the release suite was stored as `licensed_mcp_first_call` with country `UG` and `ci_likely: true`. Before this build, events on this route had an empty country and no flag.
- A licensed MCP first call by an unflagged agent (`amos-ht1-agent/1`) was stored with country `UG` and `ci_likely: false`: the country is carried for every caller, and only named checks are flagged.
- Two runs of the public Postman workflow on GitHub runners in the United States each made 5 sandbox calls, and all 10 were stored with `ci_likely: true`. Run 47570498502 ran on the pull request before the deploy; the build it hit already recognised `mvr-public-contract-ci`. Run 47573559497 was started by hand at 21:51:41 UTC, after the deploy.
- The Worker's only operator digest destination is the plain-text alert form setting (host `formspree.io`). The WordPress lead bridge is a separate secret setting for lead alerts, which digests skip. Its value was not read.

**Digest delivery.** The operator's mailbox received the daily digest every morning from 26 September to 5 December 2026, except for the digests for 25–30 October. In that window the alert form service reported that the monthly submission limit was reached. Repeated reconciliation alerts had used up that limit. This build caps them, and records each durable digest delivery again. The first record on this build was written by the 06:00 UTC cycle on 6 December. `digest-delivery-live.json`, read from the key-value store at 06:12 UTC, passed 3 of 3: the digest for 5 December reached its destination (host `formspree.io`) with HTTP 200 on attempt 1, and the record names the WordPress lead bridge as excluded, with the reason (`lead_only_receiver`).

**Independent audit passed.** The reviewer's kit, unmodified, checked the live register JSON against its baseline and printed "PASS: 9 editions, 1989 row appearances, 12 PDF hashes."

**Register checks.** `register-live-after-deploy.json` (21:52:27 UTC) and `register-live.json` each passed 92 of 92. **MCP SDK client.** At 22:28:01 UTC the official SDK client passed 5 of 5 checks against `/mcp/registers`. **Compact listings.** `lean-live.json` passed 16 of 16. **Demand-truth check.** `demand-truth-live.json` passed 5 of 5, as on `demand-truth.1`.

**Earlier suites.** Several suites exit non-zero because they hold known misses. Of the 52 suite summaries compared, 51 are the same as on `demand-truth.1`. The one difference is `harness-truth-live.json`, which is new. `compare-demand-truth-1.json` lists the summaries side by side. Each suite's exit code matches the code it reached on `demand-truth.1`. On `demand-truth.1` four suites needed a rerun after missing inputs; here every suite ran once, with no reruns: 192 of 192 frozen cases and 12 of 12 prose cases.

**Throttle recovery passed.** The suite was throttled after 30 anonymous requests by the per-minute limit. It received HTTP 429 with `Retry-After: 26`, waited 27 seconds and then received 200.

**Transport.** Three no-retry runs of the 112-cell transport comparison each completed 112 primary and 112 effect cells, with exit code 0.

**Release machine clock.** During this release the release machine's clock fell about 2 days 12 hours behind real time, after an unclean restart. Every live suite run in Node used a clock corrected to the server's HTTP `Date` header, so their timestamps are real time. Two files carry the uncorrected local clock: `verified_at` in `deployment-verification.json`, and `checked_at` in `independent-audit-check.json`, which the kit's Python runner writes. Both show 3 December. The provider's deployment time is 21:50:50 UTC on 5 December 2026 (`deployment-time.json`).

Receiver results come from AMOS-operated stores. They do not establish buyer operation or production authority.
