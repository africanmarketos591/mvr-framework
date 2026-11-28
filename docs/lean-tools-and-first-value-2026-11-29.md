# Compact public tool listings and a useful first-call pause

Deployment `2026-11-29.lean-tools.1`. Evidence is in [`release-evidence/2026-11-29-lean-tools`](../release-evidence/2026-11-29-lean-tools/README.md).

## Why

A host loads every listed tool definition into its model's context on each turn. The public listings carried the evidence-item schema twice per tool (`evidence_pack` and its `evidence_items` alias) and long prose on nested and output fields. The canonical five-tool preflight listing was about 310 KB. A paused first call also gave the host nothing to show the user except the missing input.

## What changed

**Compact listings.** `tools/list` on `/mcp`, `/mcp/preflight`, `/mcp/guided` and `/mcp/openai` is now compact. The compact form is the full definition with prose removed where no model writes input.

- Every validation keyword is kept at every depth of the input and output schemas, including `type`, `enum`, `const`, `pattern`, bounds, `required` and `additionalProperties`. A host that validates arguments or results gets the same answer from either form.
- Each tool keeps its name, title, description and annotations, including the evidence field guide.
- The descriptions of each tool's own arguments are kept.
- The whole evidence-item schema is kept verbatim, including its field rules.
- Top-level output field descriptions are kept, and so are rejection-code descriptions.
- Other nested prose is omitted.
- `evidence_pack` is listed without its `evidence_items` alias. The server still accepts the alias and checks it with the same rules.

For the full definitions, send `X-MVR-MCP-Schema: full`, or list `/mcp/full`. `result._meta["com.africanmarketos/schema-detail"]` says which form was served. Licensed `/mcp/runtime` listings are unchanged. Tests check both forms for every public profile and protocol version: the same validation keywords, verbatim evidence items, and every argument description kept.

| Listing (bytes) | `.16` production, 28 Nov | This build |
|---|---|---|
| `/mcp` (7 tools) | 365,319 | 257,890 |
| `/mcp/preflight` (5 tools) | 310,433 | 221,105 |
| `/mcp/guided` (1 tool) | 65,129 | 47,546 |
| `/mcp/openai` (6 tools) | 336,816 | 229,279 |

The model-visible part of the preflight listing (names, descriptions and input schemas) falls from 193,467 to 110,577 bytes, 43% less. Most of what remains is the evidence-item field rules, repeated in each of the five tools.

**First-call pause.** A first call paused for missing context, such as an unnamed operator, now also carries `evidence_brief`: what to ask each stakeholder, the order in which evidence separates weak from strong signals, and candidate public bodies to confirm locally. The pause is otherwise unchanged. Its status, `required_user_inputs`, `continuation_disposition: await_input` and `mcp_next_call: null` are as before.

The brief also appears in the text block, as much of it as fits within the 4,500-character budget. It never displaces the action boundary, a handoff, a required input or the field guide. The brief is guidance on what to collect, never a market fact or verdict. It is left out when the input needs correction.

**Brief content.**

- A specific sector, such as agricultural inputs sold through a distributor, is now read before the generic retail channel.
- The agriculture brief adds the agro-dealer's question.
- It adds input-credit repayment as a proof step, routed to the qualified credit process.
- It names the agricultural input regulator as a candidate body for KE, UG, NG, GH, RW, TZ and ZA. These are candidates to confirm locally, since names and mandates change.

## What this does not establish

The change makes listings lighter and pauses more useful. It does not show that hosts select the tools more often. We measure that as the public `tools/list` to `tools/call` rate in operational telemetry, which counts requests, not people or outcomes.
