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

## 5-Point AI Tool Selection Filter & EU AI Act Art. 5 Boundary

Before adopting any new team analytics or delivery AI tool, start by inspecting what your existing tools already support and score candidates against five criteria:

1. **Data Privacy:** Clear data-handling, encryption, retention, and zero-training guarantees.
2. **Transparency (Upfront, Never Retroactive):** Team members know *before* rollout what data is collected and why.
3. **Organizational Policy Alignment:** Fits security, GDPR, and internal AI governance rules.
4. **User Experience & Workflow Fit:** Solves a real bottleneck inside the existing stack instead of adding dashboard fatigue.
5. **Explainable AI:** Surfaces the reasoning and source metrics behind every recommendation rather than black-box scores.

### Non-Negotiable Red Line in European Delivery Teams
Never connect passive chat, email, or call-transcript sentiment scanners to measure individual employee emotions or feed performance reviews:
- **EU AI Act Article 5** prohibits workplace emotion recognition (outside narrow medical/safety exceptions), and AI-driven performance evaluation falls into high-risk employment territory.
- **Psychological safety** collapses when team channels feel monitored — honest engineering feedback simply moves offline.
- **Practical alternative:** Combine anonymized, flow-based delivery metrics (cycle time, throughput, Monte Carlo forecasts) with voluntary anonymous pulse checks and direct human facilitation.

