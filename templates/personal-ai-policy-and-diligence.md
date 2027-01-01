# Personal AI Policy & Diligence Statement Templates

A practical, customizable template for Agile Leaders, Delivery Managers, consultants, engineers, and writers who want clear personal guardrails for responsible AI collaboration — grounded in Anthropic's **AI Fluency 4D Framework** (*Diligence*: Creation, Transparency, and Deployment) and aligned with **EU AI Act** and **GDPR** boundaries.

> **Why Diligence matters:** Like driving a car, working with AI is not just about getting from point A to point B quickly. It requires following safety rules, protecting people affected by your work, and taking full personal ownership of what you ship.

---

## Part 1: The Three Pillars of Diligence (Quick Map for Teams & Agents)

| Diligence Pillar | Core Question | Practical Owner in a 3-Agent Human-Led Workflow |
|---|---|---|
| **Creation Diligence** | *Did I choose the right AI tool and protect data before starting?* | **Builder / Strategist:** Verify vendor data-handling terms (DPA, EU zero data retention, no training on inputs), open-source licenses (including subfolder exceptions), server-side read-only permissions, and 6-month maintenance activity; anonymize all inputs before prompting. |
| **Transparency Diligence** | *Does everyone who needs to know understand AI's role in this work?* | **Strategist / Author:** Match disclosure level to audience expectations (internal draft vs. client deliverable vs. public talk/book) to protect trust and respect — not just check a compliance box. |
| **Deployment Diligence** | *Can I vouch for every claim, number, and source under my own name?* | **Read-Only Auditor + Human Owner:** Apply the **journalistic standard** — verify every fact, number, source, potential bias, and usage right as strictly as if you had created it from scratch. |

---

## Part 2: Personal AI Policy Template (Copy & Customize)

```markdown
# Personal AI Policy — [Your Name]
*Version: 1.0 · Last reviewed: [YYYY-MM-DD]*

## 1. Standards by Context
- **Learning & upskilling:** Use AI as a thinking partner, quizzer, and note synthesizer; complete core exercises and domain reflection personally.
- **Delivery & consulting:** Use AI for preparation, synthesis of anonymized inputs, and second-opinion risk checks; keep people leadership, conflict resolution, and client commitments strictly human.
- **Code & public templates:** Separate creation from independent read-only review; require deterministic tests and manual human approval before publishing.
- **Talks, articles, and long-form writing (books):** Keep core arguments, firsthand experience, chapter drafts, and final edits strictly human; limit AI to research, outline stress-testing, logic checks, and copy-editing.
- **Job search & applications:** Use AI for role analysis, structured preparation, and interview practice — never for bulk automated spam or fabricating experience. Be proactively transparent with hiring teams about how AI was used responsibly; mutual fit matters.

## 2. Boundaries for Sensitive & Confidential Data (Creation Diligence)
- Never paste API keys, tokens, or passwords into any AI prompt or account (including approved corporate tools).
- Never enter third-party personal data, confidential client contracts, proprietary code, or NDA-covered material into public or unapproved AI accounts.
- Replace personal names with role labels (`Backend`, `QA`, `Design`) in meeting transcripts and use synthetic datasets for public demos or workshops.
- Before adopting any new AI tool or MCP server, check four gates: (a) maintenance activity within the past 6 months, (b) open-source license including subfolder exceptions, dual/source-available boundaries (such as `Apache-2.0` vs. `BUSL-1.1` in CLI proxy packages), and missing `LICENSE` files (default *all rights reserved* — do not copy into commercial or OSS repos), (c) server-side or token-level read-only enforcement (never prompt-only), and (d) vendor data terms (DPA, EU zero data retention, no training on inputs).
- **Supply-chain hygiene for skills and hooks:** avoid unreviewed global skill installers; prefer vendored, git-tracked, manually read skill files, and verify that shell hooks never capture or log raw `stdout`/`stderr` containing secrets, tokens, or confidential payloads.

## 3. Quality Control Standards (Deployment Diligence)
- **Verify, Edit, then Trust:** No AI-assisted output is shared or published without manual human review and sign-off.
- **Independent review:** Run high-stakes outputs through a separate read-only reviewer (ideally a different model family) plus a final human read.
- **Freshness & deterministic math:** Flag AI tool/model/benchmark claims older than 6 months; recompute inequalities (`actual vs. plan`), percentages, averages (never confusing min/max with averages), and forecasts in a spreadsheet or deterministic script rather than trusting LLM arithmetic.
- **Visual + text review:** Inspect rendered outputs (`PNG`, `HTML`, `PDF`) alongside text before final release.

## 4. Domain Ethical Red Lines
- **Psychological safety:** Never use AI for covert meeting recording or workplace emotion/sentiment inference (prohibited in the EU under EU AI Act Art. 5(1)(f) outside narrow medical or safety exceptions).
- **Process insights, never individual scoring:** Delivery analytics and transcripts exist to remove system bottlenecks, never to score individual performance (high-risk employment AI under EU AI Act Annex III(4)(b)).
- **Truthfulness & anti-shortcut:** Never fabricate metrics, claim others' team work as your own, or weaken tests/criteria to force a `PASS`.

## 5. Five-Question Decision Filter for Ethical Dilemmas
Before acting in a gray area, ask:
1. **Consent & awareness:** Do affected people know AI is involved and have a fair way to opt out?
2. **Worst-case error:** If AI makes a silent mistake here, who gets hurt?
3. **Own-name test:** Would I defend every line and citation in front of peers under my own name?
4. **Legal & policy fit:** Does this respect GDPR, EU AI Act (Art. 4, 5, 50, Annex III), and client agreements?
5. **Mirror test:** If I were on the receiving end of this decision, would I see it as fair and honest?

## 6. Disclosure Tiers (Transparency Diligence)
- **Tier 0 (No formal notice):** Private notes, brainstorming, minor grammar checks on routine messages.
- **Tier 1 (Short 1–2 line footer):** Public slide decks, workshop handouts, blog posts, and open-source templates.
- **Tier 2 (Full Diligence Statement):** Books, case studies, client deliverables with AI modeling, or any context where a client, publisher, or employer asks for detailed disclosure.
```

---

## Part 3: Ready-to-Use Diligence Statement Templates

### 1. Presentation / Talk Footer (Tier 1)
```text
AI Diligence Note: Prepared with AI assistance for research synthesis, [bilingual] structuring, and quality checks. All facts, numbers, examples, and final wording were manually verified and approved by the author, who takes full responsibility for the output.
```

### 2. Open-Source Repository / Case Study (Tier 2)
```text
AI Diligence Statement: In developing [this repository / case study], I collaborated with multi-model AI assistants using separate creation and strictly read-only review roles for scaffolding, documentation, and verification checks. All core design choices, domain guardrails, and test runs were executed and reviewed manually. No confidential employer data or third-party personal data was shared with AI tools. I maintain full responsibility for the accuracy, licensing, and final output of this [release / case study].
```

### 3. Client Consulting Deliverable (Tier 2)
```text
AI Diligence Statement: During the preparation of this deliverable, approved AI tools were used exclusively for secondary research synthesis, structural editing, and sensitivity-model checks using anonymized inputs or verified public sources. No confidential client data or third-party personal data was entered into public or unapproved AI models. All calculations, primary sources, and recommendations were independently verified by the consulting team, which retains full professional responsibility for the final deliverable.
```

### 4. Book / Long-Form Authoring (Tier 2)
```text
Author's AI Transparency Note: All chapters, first drafts, and stylistic edits in this work were written solely by the author, who also made all final editorial decisions. AI assistants were used strictly for background research, outline stress-testing, logical consistency checks, and copy-editing — never to generate manuscript prose. The author holds full responsibility for all facts, citations, and ideas presented.
```

---

*AI Diligence Note: This template was co-developed with AI assistance for structuring and editorial review; all guardrails, legal references, and final wording were manually verified and approved by the author.*
