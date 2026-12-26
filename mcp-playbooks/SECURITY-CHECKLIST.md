# MCP 2026-07-28 Security Checklist (Playbook Templates)

The YAML playbooks in this directory are **declarative, read-only examples** for local MCP managers. Before using them against shared or production systems, align your server and client setup with the **Model Context Protocol (MCP) 2026-07-28** specification:

- **Stateless core & bound state:** MCP 2026-07-28 removed protocol-level sessions and the initialization handshake. Every HTTP request carries its own version and identity; if an application stores multi-step state, bind that handle cryptographically to the authenticated user.
- **OAuth 2.1 resource server:** Prefer short-lived, least-privilege OAuth 2.1 tokens over static personal access tokens (`Bearer ${..._TOKEN}` placeholders in these examples are for quick local evaluation only).
- **Protected Resource Metadata (RFC 9728):** Expose `/.well-known/oauth-protected-resource` so clients can discover the authorization server without hardcoded endpoints.
- **Issuer verification (RFC 9207):** Require clients to validate the `iss` parameter on authorization responses and bind stored credentials to their issuing authorization server.
- **Client registration:** Prefer **Client ID Metadata Documents (CIMD)** over Dynamic Client Registration where supported.
- **No token passthrough:** Never forward client bearer tokens directly to downstream APIs; enforce explicit audience (`aud`) checks on the MCP server.
- **Transport hygiene:** Avoid the deprecated legacy HTTP+SSE transport; use current stateless HTTP transport combined with playbook-level `tools.include` allow-lists (read-only by default).
- **Human-in-the-loop for side effects:** Keep write, delete, merge, and comment tools excluded from delivery/research profiles. Any future write-enabled tool should require explicit user confirmation before execution.

## References

- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP 2026-07-28 Key Changes (Changelog)](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [The 2026-07-28 Specification — MCP Blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
