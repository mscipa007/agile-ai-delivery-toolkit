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
│   ├── first-reader-deck/SKILL.md              # Simulates 3 cold readers (Exec, EM, SM) on talks, posts & chapters — never rewrites
│   ├── claim-notary/SKILL.md                   # Enforces "no receipt, no stat" on numbers, benchmarks & freshness checks
│   ├── epic-delegation-planner/SKILL.md        # 15-min team ritual: Problem -> Platform -> Task Delegation
│   ├── retro-pattern-synthesizer/SKILL.md      # Synthesizes anonymized multi-sprint retros into system actions (no individual blame)
│   ├── meeting-notes-auditor/SKILL.md          # 5-step "Verify, Edit, then Trust" audit before sharing AI meeting recaps
│   └── sprint-estimate-second-opinion/SKILL.md # Explainable "Second Opinion" placed alongside team estimates (never overrides team)
├── examples/
│   └── monte-carlo-second-opinion/             # Zero-dependency Python 3 Monte Carlo + Second Opinion script over demo Jira CSVs
├── templates/
│   ├── structured-prompt-canvas.md             # 9-field 3P prompt canvas, 4-step Action Sequencing, 2-turn Stress-Test & EU AI Act guardrails
│   ├── agile-prompt-sandbox.md                 # 3 anonymized practice scenarios (Retro, Planning Second Opinion, Spot-the-Hallucination drill)
│   ├── personal-ai-policy-and-diligence.md     # Personal AI Policy template, 3 Diligence pillars & 4 copy-ready Diligence Statements
│   └── multi-agent-team-starter/               # 3-agent maker-checker-scout blueprint (AGENTS.md, DESIGN.md, REVIEW.md, agents, automations)
├── evals/                                      # 4 reproducible A/B eval cases (plain model vs. skill / REVIEW.md)
├── mcp-playbooks/
│   ├── delivery-read-only.yaml                 # Least-privilege read-only JIRA + Confluence + GitHub MCP playbook
│   ├── research-and-docs.yaml                  # Scoped research & documentation MCP playbook
│   └── SECURITY-CHECKLIST.md                   # MCP 2026-07-28 stateless & OAuth 2.1 security checklist
└── docs/
    └── why-tool-filtering-matters.md           # Tool filtering, 5-point AI tool selection filter & EU AI Act Art. 5 boundary
```

## Quick start

### Using a skill
Copy any folder from `skills/` into your project's skills directory (for example `.claude/skills/` or your agent's configured skills folder) and invoke it in plain language:
- *"Run first-reader-deck on my keynote draft."*
- *"Verify every number in this slide deck with claim-notary."*
- *"Run epic-delegation-planner before we start Q2 release planning."*
- *"Run retro-pattern-synthesizer on these anonymized notes from the last 3 sprints."*
- *"Audit this AI meeting summary with meeting-notes-auditor before I post it."*
- *"Run sprint-estimate-second-opinion on our last 6 sprints and Sprint 7 candidates."*

### Using the 3P Canvas, Sandbox & Personal AI Policy
- Repeatable team prompts (3P fields, 4-step Action Sequencing, two-turn Stress-Test, numerical checks): [templates/structured-prompt-canvas.md](templates/structured-prompt-canvas.md)
- 30-minute anonymized team practice scenarios (Retro, Planning Second Opinion, Spot-the-Hallucination): [templates/agile-prompt-sandbox.md](templates/agile-prompt-sandbox.md)
- Customizable Personal AI Policy & copy-ready Diligence Statements: [templates/personal-ai-policy-and-diligence.md](templates/personal-ai-policy-and-diligence.md)

### Setting up a 3-agent team (`templates/multi-agent-team-starter/`)
Start with [templates/multi-agent-team-starter/README.md](templates/multi-agent-team-starter/README.md) to copy `AGENTS.md.template`, `DESIGN.md.template`, `REVIEW.md.template`, three role definitions (Builder, Strategist/Scout, Strictly Read-Only Auditor), and recurring automation prompts into your own repository in ~15 minutes.

### Running reproducible A/B evals (`evals/`)
Use [evals/README.md](evals/README.md) to test whether `REVIEW.md` and skills actually catch real defects (numerical direction reversals, public client/PII leaks, dangling connectors, and prompt-only MCP traps) compared with a plain baseline model.

### Running the Monte Carlo + Second Opinion demo (Python 3, no dependencies)
```bash
python3 examples/monte-carlo-second-opinion/forecast_and_second_opinion.py
```
Generates a 10,000-run Monte Carlo throughput forecast (P50 / P70 / P85 / P95) and an explainable risk table placed alongside the team's Sprint Planning estimates using anonymized demo Jira CSV exports.

### Using an MCP playbook
The YAML templates in `mcp-playbooks/` follow a declarative MCP playbook pattern (compatible with local MCP managers such as [Director](https://github.com/director-run/director)). Replace placeholder environment variables with your own credentials locally — never commit real tokens.

## Inspiration & attribution

- Agent skill design patterns (`First Reader` and `Notary` concepts) inspired by [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (Apache-2.0).
- Declarative MCP playbook structure inspired by [director-run/director](https://github.com/director-run/director).
- Career evaluation rubric (4.0/5.0 filter, A–G analysis, STAR+R prep) inspired by [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) (MIT).
- Delegation and Diligence frameworks grounded in Anthropic's *AI Fluency: Framework & Foundations* (4D Framework: Delegation, Description, Discernment, Diligence).
- Meeting verification, estimation second-opinion, and prompt-canvas workflows informed by Scrum Alliance's *AI for Scrum Masters* combined with enterprise EU AI Act (Art. 4, Art. 5, Art. 50, and Annex III) and psychological-safety guardrails.

## AI Diligence Statement

In developing this repository, I collaborated with multi-model AI assistants (Google Gemini and Anthropic Claude) using separate creation and strictly read-only audit roles for scaffolding, documentation, and verification checks. All architectural decisions, domain guardrails, and test runs were executed and reviewed manually; no confidential employer data or third-party personal data was shared with AI tools. I maintain full responsibility for the content, accuracy, and licensing of this toolkit. On `2027-01-01`, all 6 skills in `skills/` passed a deterministic static scan with `NVIDIA/SkillSpector v2.14.0 --no-llm` (score `0/100 LOW`, `0` findings, `100.0%` file coverage; see [mcp-playbooks/SECURITY-CHECKLIST.md](mcp-playbooks/SECURITY-CHECKLIST.md)).

## License & Author

MIT License (see [LICENSE](LICENSE)).
Maintained by **Marián Ščípa** — [marianscipa.me](https://marianscipa.me) · [LinkedIn](https://www.linkedin.com/in/marianscipa)
