# First-party checks and digest delivery (5 December 2026)

Build `2026-12-05.harness-truth.1` corrects two ways AMOS's own checks still looked like outside use. It also fixes how the operator's daily digest was being crowded out of delivery. Engine decisions do not change.

## What was wrong

**Licensed first calls with no country.** A licensed MCP tool call is answered by an internal request to the REST route behind the tool. That internal request has no Cloudflare request metadata, so its first-call event was stored with an empty country. In the 30 days to 4 December 2026, 11,612 first-call events had an empty country. All of them came from this internal route, and they were AMOS's own licensed release suite. That suite names itself `amos-r8-verify`, a name the Worker did not recognise as first-party.

**Sandbox calls from the public repository's CI.** Each change to the public API files runs the Postman sandbox collection from a GitHub runner in the United States. Those runs made 505 sandbox calls in the same 30 days, in fixed sequences of five. All 101 sequences fall between the start and end of a run of that workflow. Newman sent its default user agent, so the calls looked like outside developers.

**Digests crowded out.** The daily digest shares the operator alert form's monthly submission quota with other alerts. Each morning the Dodo reconciliation could fail with a provider rate limit (HTTP 429). The scheduler retries a failed run, and every attempt sent its own identical alert, from three to six in a morning. In October 2026 the quota ran out, and the digests for 25–30 October were never delivered. In November it came close again.

**The WordPress digest route.** Until 24 September 2026 the digest was also posted to the site's WordPress lead bridge (`/wp-json/mvr/v1/lead-alert-v2`). The bridge checks lead fields and answered every digest with HTTP 400 `invalid_payload`. Since 26 September digests have not been sent to lead-only receivers. The same change moved digest delivery into the durable outbox, and after that, delivery results were recorded only inside the runtime. The last delivery records the operator could read were from 24 September, which made the route look as if it were still failing.

## What changed

| Change | Effect |
|---|---|
| `amos-r8-verify`, `amos-release`, `amos-release-pin` and `amos-release-drift` count as first-party, beside `amos-release-check` and the existing contract-test agents | AMOS's release suites and release tooling are flagged `ci_likely` and left out of outside activity |
| An internal licensed request remembers the caller's request | Its events carry the caller's country, internal marker and first-party flag, instead of an empty country and no flags |
| The Postman workflow runs a copy of the collection that names itself `mvr-public-contract-ci/postman` | Its sandbox calls are flagged first-party. The published collection is unchanged |
| An identical reconciliation alert is sent at most once every seven days | A new kind of failure or anomaly still alerts at once. Repeats are counted, not sent |
| The digest's Dodo reconciliation section has a `last run` line | It reports every run's status and reason, so a suppressed repeat is still visible daily |
| Each durable digest delivery is recorded again under `leadgen_digest_delivery:<day>:<time>` | It records the destination (host and path only), HTTP status, a short provider response, the attempt, and the lead-only receivers that are excluded, with the reason |

## Definitions

- **Caller's request.** The request a client sent to `/mcp/runtime`. The internal request built from it is kept in a weak map, only for reading its telemetry. No header or credential is added to the internal request.
- **Identical alert.** The same reconciliation status with the same error, ignoring timestamps, or the same set of anomaly kinds, ignoring counts.
- **Lead-only receiver.** A destination configured for lead alerts only. It never receives operational digests.

## What it does not claim

- A flag is not proof of identity: any client can send these agent names, and doing so only removes its own calls from the outside counts.
- Events recorded before this build keep their stored values. The 30-day figures above come from those stored events.
- The seven-day rule limits repeated emails; it does not fix the provider rate limit behind the reconciliation failures.
