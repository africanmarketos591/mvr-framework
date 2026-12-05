# Daily digest: outside activity first (5 December 2026)

Build `2026-12-05.demand-truth.1` changes the operator's daily digest so it opens with what can be told apart from AMOS's own traffic and from scrapers. The operational detail the digest already carried follows unchanged.

## Why

A review of three months of telemetry found two ways the old totals overstated outside interest.

- **Scrapers that pose as browsers.** Most fetches the site classed as browsers came from clients that never ran a page script. In a three-day sample (1–3 December 2026), 4,054 browser-like page fetches were matched by about 45 browser fetches of the site script. The browser-like fetches were spread over more than 90 countries, mostly with no referrer.
- **AMOS's own release checks.** The live release suites identify themselves as `amos-release-check`. The Worker did not recognise that name as first-party, so every release added to the outside totals.

## What the digest now reports first

| Line | Counted from | Left out |
|---|---|---|
| Pages opened in a real browser | Fetches of `/assets/amos-webmcp.js` by browser-like clients, grouped by the referring page and by country | Crawlers (including ones that run scripts), flagged tests, and the team network (shown in brackets). Pages served without the site script, the registers and checkout, are not counted here |
| Agent tool calls from outside | MCP tool calls, with the number of distinct clients, the tools, the MCP surface and the country | Flagged tests and the team network (shown in brackets) |
| Checkouts started, payments completed | The commercial journey the digest already reported, from signed provider events | — |
| Contact submissions you can answer | The stored lead records the digest already reported | — |

The email subject carries the first numbers, for example `| outside: 3 browser pages, 3 agent tool calls, 0 payments`.

## Definitions

- **Team network.** The countries in `MVR_TEAM_NETWORK_COUNTRIES`, by default `UG`, where AMOS's operator works and its release checks run. Their activity is counted on its own line and never hidden. A real user in a team-network country is counted there too, which the digest states.
- **First-party checks.** User agents beginning `amos-release-check` are now flagged `ci_likely`, alongside the existing contract-test agents. Flagged events are kept in raw telemetry and left out of outside activity.
- **Storage.** Daily aggregates under `usage:outside:<day>:browser_page_loads` and `usage:outside:<day>:agent_tool_calls`, kept 180 days. They store country codes, page paths, tool names, MCP surfaces and the first 12 characters of the existing client hash (at most 300 per day). They store no prompts, IP addresses or contact details.

## What it does not claim

- A script fetch is not proof of a person. Browsers cache the script, so returning visitors are undercounted, and a headless browser can fetch it. It is the closest count available without cookies or fingerprinting.
- Outside tool calls are not customers. They are clients outside the team network that called a tool.
- The aggregates are best-effort key-value counters, like the other telemetry aggregates, and can undercount concurrent bursts.
