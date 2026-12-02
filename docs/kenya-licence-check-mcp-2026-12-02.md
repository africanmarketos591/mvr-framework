# Kenya licence check: an MCP server for AI assistants

Deployment `2026-12-02.register-watch.12`. Endpoint: `https://africanmarketos.com/mcp/registers`.

AI assistants that use tools are often asked "Is this loan app licensed?", "Is this payment company authorised?" or "Is this SACCO licensed by SASRA?". AMOS's main MCP profiles are built for market-permission decisions; none has a tool shaped like that simple question. `/mcp/registers` is a separate, small server with exactly that tool. Nothing in the existing profiles changes.

## Connecting

- **Transport:** Streamable HTTP with JSON responses. POST one JSON-RPC 2.0 request per call. There is no event stream, so `GET` returns `405`.
- **No key, no account.** The public agent rate limit that protects `/mcp` applies here too.
- **Protocol versions:** `2025-06-18`, `2025-03-26` and `2024-11-05`. An unknown version is answered with `2025-06-18`.
- **Server name:** `amos-kenya-registers`. Its instructions tell the assistant to quote the regulator's list and its date, never to call an entity safe, and that a name not found is not proof of being unlicensed.
- **Supported methods:** `initialize`, `ping`, `tools/list` and `tools/call`. Notifications receive `202`. Other methods return `-32601`, batches `-32600` and malformed JSON `-32700`.

## Tools

Both tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`), and their input schemas reject unknown fields.

| Tool | Input | Returns |
|---|---|---|
| `kenya_licence_check` | `name` (2–120 characters); optional `register`: `all` (default), `ke-cbk-dcp`, `ke-cbk-psp` or `ke-sasra-sacco` | For each register checked: its answer in the register's own wording, the list's date, the source file and its SHA-256, the permanent edition file, and the entry's own page when there is a match. Also the strongest status across the registers and the boundary statement. The text content repeats the answer with the links. |
| `kenya_registers_info` | none | For each register: the regulator, the latest edition's date, the entry count, the source file and SHA-256, and links to the page, data file, editions and change feed |

An invalid argument returns a tool result with `isError: true` and a plain message; an unknown tool returns `-32602`.

The answers are the same as the public lookup API's, because both are built by the same code from the same dated copies.

## Discovery

The server is linked from:

- the MCP server card, as `links.licensing_register_mcp`;
- every entity page's section for developers and AI agents;
- the registers section of the agent guide (`llms-full.txt`).

Its requests are counted in their own telemetry path bucket, `mcp_registers`, using the standard MCP event names.

## Limits

- **Tested with a real client.** After the deploy, the official MCP TypeScript SDK (`@modelcontextprotocol/sdk` 1.32.0, `Client` with `StreamableHTTPClientTransport`) connected to the live server and passed 5 of 5 checks:
  - it connected;
  - it listed both read-only tools;
  - it called `kenya_licence_check` for Tala and received the entry page;
  - it called `kenya_registers_info`;
  - it received a tool error for a one-letter name.

  The result is in the release evidence as `sdk-client-check.json`. Release tests also replay the client's request sequence offline. No assistant product (ChatGPT, Claude or others) has been connected to it yet.
- The server is not yet listed in any MCP directory.
- It answers about the three Kenyan registers only. It does not verify identity, and it does not say whether any particular activity needs a licence.
