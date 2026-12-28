# Agent Calibration & Pre-Training Guide

A short, practical guide on **how to sharpen each specialist agent** before relying on it for real work — using generalized, public-safe materials instead of private conversations.

Most teams stop after writing a system prompt. In practice, a 15-minute calibration pass using **1–2 real, reviewed examples** per role improves output quality far more than adding another 50 lines of abstract rules.

---

## 1. What materials work best for calibration (by role)

| Role | Best calibration materials | What to avoid |
|---|---|---|
| **Builder (`builder-ludo`)** | One clean reference repository or layout you already admire; your real build/test commands; a short checklist of security and accessibility basics (e.g., OWASP LLM Top 10, WCAG AA contrast); 2–3 examples of visual styles you dislike ("AI slop"). | Dumping an entire legacy codebase or pasting outdated framework tutorials older than 6 months. |
| **Strategist / Scout (`scout-vcielka`)** | Your real target profile and hard deal-breakers; 2–3 job descriptions you genuinely liked (plus 1 you would skip); public salary bands / collective agreement benchmarks for your target region; a structured evaluation rubric (e.g., 1–5 scoring + STAR+R reflection). | Feeding vague wishes ("find me a good role") or letting the agent invent missing compensation data. |
| **Read-Only Auditor (`auditor-david`)** | One real, reviewed artifact with marked-up corrections (for example, an edited public page, presentation, or article); a list of recurring language clichés and formatting rules; your source-freshness policy (e.g., 6 months for AI claims); explicit privacy boundaries. | Letting the auditor rewrite the file itself, or giving it conflicting style guides without a priority order. |

---

## 2. Four principles for safe calibration

1. **Calibrate on controlled, reviewed examples:** use sanitized or public artifacts where you already know what "good" looks like. Never feed raw private chats, client secrets, or unredacted personal data into shared agent files.
2. **Pair every rule with a concrete before/after:** agents respond much better to *"Heading without trailing period: `Team health` instead of `Team health.`"* than to *"Write clean headings."*
3. **Update the playbook, not just the chat:** whenever you catch a repeating mistake, add one crisp rule (or pitfall entry) to the agent's skill/memory file so the improvement survives across future sessions.
4. **Stay human-led step by step:** the goal is verified, human-controlled quality — never mindless AI-generated volume or spam. Keep ideas, judgment, and final sign-off in human hands.

---

## 3. Ready-to-use calibration prompts

Calibrate one role at a time, inspect each output yourself, and optimize for verified quality rather than AI-generated volume.

### Builder calibration prompt
```text
Read `AGENTS.md` and `.agents/memory/builder-decisions.md`.
Here is one reference layout/component I like and one example of what to avoid: [paste sanitized snippets or descriptions].
Summarize 5 concrete design and engineering standards you will apply on future tasks (typography, spacing, desktop/mobile QA, security checks, test verification), and propose 2 lines to add to `builder-decisions.md`. Do not modify files yet.
```

### Scout / Strategist calibration prompt
```text
Read `AGENTS.md` and my target profile: [paste role, location, language, compensation floor, deal-breakers].
Score these 2 sample postings (one strong fit, one weak fit) on our 1–5 rubric across match, alignment, compensation, culture, and red flags. Explain briefly why you would apply or pass on each, and flag any missing data instead of guessing.
```

### Read-Only Auditor calibration prompt
```text
Read `AGENTS.md`. Below is a sanitized draft containing a few deliberate issues (tone clichés, an unverified or outdated stat, a formatting inconsistency, and one vague claim): [paste draft].
Return your strictly read-only 5-point PASS/FIX report with exact quotes, reasons, and concrete replacements. Do not edit the file. If anything is outside your scope, list it under "Not verified."
```

---

## 4. Recommended public resource categories (keep them fresh)

When building each agent's own playbook (`SKILL.md` or reference folder), curate **3–5 current links** per category rather than a giant bookmark dump:

- **For Builder:** official framework/SDK docs (verify version < 6 months old), accessibility checklists (WCAG AA), current OWASP LLM/Web security guidance, and editorial UI/diagram references. Ready-to-use in this repo: [SECURITY-CHECKLIST.md](../../mcp-playbooks/SECURITY-CHECKLIST.md).
- **For Scout:** direct ATS board search patterns (Greenhouse, Ashby, Lever, Workday, SmartRecruiters), local pay-transparency laws and salary benchmarks (published within the last 12 months), and open-source evaluation rubrics.
- **For Auditor:** plain-language style guides (e.g., GOV.UK style principles for English, national orthographic rules for your local language), current AI/data regulations relevant to your region (e.g., EU AI Act), and primary statistical sources for any recurring numbers. Ready-to-use in this repo: [why-tool-filtering-matters.md](../../docs/why-tool-filtering-matters.md).

Re-check AI-related links every **6 months** during your scheduled Tech Radar or Audit run and replace anything stale.

> **Tooling note (keep it lean):** On small repos, scripts, and Markdown docs, targeted file reading and grep are faster and more reliable than running a semantic LSP MCP server (such as Serena). Add LSP-backed retrieval only when working across large, multi-module codebases — and avoid enabling a second built-in memory store alongside your Git-tracked `builder-decisions.md` so the team keeps one source of truth.

