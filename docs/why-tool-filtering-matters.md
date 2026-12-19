# Why MCP Tool Filtering Matters for Agile & Regulated Teams

When organizations first connect AI assistants to enterprise tools (JIRA, Confluence, GitHub, Slack, Drive) via **Model Context Protocol (MCP)**, they often enable entire servers with 30–50 tools at once. That creates three immediate problems:

1. **Over-privileged agents (Blast radius):** A status-reporting assistant does not need `delete_issue`, `merge_pull_request`, or `post_public_message`.
2. **Context pollution:** Loading dozens of unused tool schemas degrades model accuracy and burns context window tokens before the user even asks a question.
3. **Audit blind spots:** Without centralized, declarative tool mappings and JSON logging, compliance and security teams cannot answer *which agent could call which tool*.

## Practical Governance Pattern (Least-Privilege Playbooks)

Instead of one all-access configuration, group tools into **task-scoped playbooks**:
- **Read-only by default** (`delivery-read-only.yaml`) for sprint analysis, dependency tracking, and executive status summaries.
- **Explicit allow-lists (`tools.include`)** rather than open access.
- **Human-in-the-loop approval** before any state-changing action (sending emails, updating production boards, deploying releases).
- **Centralized logging** so every tool invocation is reviewable.

This mirrors the **4D AI Fluency** principle of *Diligence* and maps directly to practical AI Governance for SMEs and regulated delivery teams.
