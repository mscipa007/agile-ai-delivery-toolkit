# Agile AI Delivery Toolkit (Agent Skills & MCP Playbooks)

Practical, lightweight **Agent Skills** (`SKILL.md`) and **least-privilege MCP Playbooks** designed for Agile Leaders, Delivery Managers, Scrum Masters, and speakers adopting AI in real team workflows.

Works with Claude Code, Antigravity, Cursor, and any MCP-compatible agent client.

## Why this repository exists

Most AI failures in delivery teams are not model failures — they are workflow, verification, and permission failures:
- Decks and updates read like generic AI prose instead of holding a real executive's attention.
- Numbers and benchmarks slip into slides or status reports without verified sources.
- Teams buy AI tools before agreeing on which parts of the work stay human.
- Agents get connected to broad corporate APIs without tool filtering or audit logs.

This toolkit packages small, repeatable building blocks to fix those four gaps.

## What is inside

```text
agile-ai-delivery-toolkit/
├── skills/
│   ├── first-reader-deck/SKILL.md        # Simulates 3 cold readers (Exec, EM, SM) on talks, posts & chapters — never rewrites
│   ├── claim-notary/SKILL.md             # Enforces "no receipt, no stat" on numbers, benchmarks & freshness checks
│   ├── epic-delegation-planner/SKILL.md  # 15-min team ritual: Problem -> Platform -> Task Delegation
│   ├── retro-pattern-synthesizer/SKILL.md # Synthesizes anonymized multi-sprint retros into system actions (no individual blame)
│   └── meeting-notes-auditor/SKILL.md    # 5-step "Verify, Edit, then Trust" audit before sharing AI meeting recaps
├── templates/
│   └── structured-prompt-canvas.md       # 9-field prompt canvas + 3 non-negotiable team AI guardrails
├── mcp-playbooks/
│   ├── delivery-read-only.yaml           # Least-privilege read-only JIRA + Confluence + GitHub MCP playbook
│   └── research-and-docs.yaml            # Scoped research & documentation MCP playbook
└── docs/
    └── why-tool-filtering-matters.md     # Governance rationale for tool filtering, human-in-the-loop & audit trails
```

## Quick start

### Using a skill
Copy any folder from `skills/` into your project's skills directory (for example `.claude/skills/` or your agent's configured skills folder) and invoke it in plain language:
- *"Run first-reader-deck on my keynote draft."*
- *"Verify every number in this slide deck with claim-notary."*
- *"Run epic-delegation-planner before we start Q2 release planning."*
- *"Run retro-pattern-synthesizer on these anonymized notes from the last 3 sprints."*
- *"Audit this AI meeting summary with meeting-notes-auditor before I post it."*

### Using an MCP playbook
The YAML templates in `mcp-playbooks/` follow a declarative MCP playbook pattern (compatible with local MCP managers such as [Director](https://github.com/director-run/director)). Replace placeholder environment variables with your own credentials locally — never commit real tokens.

## Inspiration & attribution

- Agent skill design patterns (`First Reader` and `Notary` concepts) inspired by [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (Apache-2.0).
- Declarative MCP playbook structure inspired by [director-run/director](https://github.com/director-run/director).
- Delegation framework grounded in Anthropic's *AI Fluency: Framework & Foundations* (4D Framework: Delegation, Description, Discernment, Diligence).
- Meeting verification and prompt-canvas workflows informed by Scrum Alliance's *AI for Scrum Masters* combined with enterprise EU AI Act & psychological-safety guardrails.

## License & Author

MIT / Apache-2.0 compatible open templates.
Maintained by **Marián Ščípa** — [marianscipa.me](https://marianscipa.me) · [LinkedIn](https://www.linkedin.com/in/marianscipa)
