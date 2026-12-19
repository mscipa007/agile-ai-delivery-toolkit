---
name: retro-pattern-synthesizer
description: Synthesizes anonymized sprint retrospective notes across 2–3 sprints into recurring system bottlenecks, a fresh agenda for the next retrospective, and an owner-assigned action table with a privacy guardrail that blocks individual blame or HR scoring.
---

# Retro Pattern Synthesizer

Turn scattered retrospective notes from 2–3 sprints into system-level improvement initiatives without turning team data into individual evaluation.

## Non-Negotiable Privacy & Safety Guardrails

1. **Anonymize first:** Reject or strip personal names, individual blame, and HR-sensitive remarks before analyzing. If raw transcripts contain names tied to mistakes, redact them to role-level labels (e.g., `[Backend]`, `[QA]`, `[PO]`).
2. **System over person:** Analyze recurring friction in workflows, handoffs, dependencies, tooling, and ceremonies — never score individual team members or feed outputs into performance reviews.
3. **Human facilitation stays human:** AI prepares synthesis and format ideas; the Scrum Master and team choose priorities and commitments together.

## Inputs to Request (if missing)

- Anonymized retro board cards or notes from the last 2–3 sprints
- Open action items from the previous sprint (done / stalled / dropped)
- Team size, remote/hybrid setup, and timebox for the upcoming retro (default: 60 min)
- Optional: 2–3 high-level delivery metrics (e.g., spillover count, unplanned work share)

## Output Structure

### 1. Recurring System Patterns (Max 5)
Group repeated themes across sprints with frequency count and impact:
- **Pattern:** Short system-level label
- **Evidence across sprints:** Which sprints / anonymous signals surfaced it
- **Root-cause hypothesis:** Process, dependency, clarity, or tooling gap

### 2. Action Items Audit (Previous Sprint)
Briefly classify prior actions into `Completed`, `In Progress`, or `Stalled (needs re-scoping or explicit drop)`.

### 3. Proposed Next-Retro Agenda (Fresh Format)
Recommend one non-repetitive facilitation format tailored to the top bottleneck, broken into timeboxed blocks (Opening, Data Review, Focused Discussion, Action Selection, Closing) with 3–4 sharp, open questions.

### 4. Candidate Improvement Initiatives Table

| Initiative | System Bottleneck Addressed | Proposed Owner (Role) | Target Check-in | Definition of Done |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

## Verification Gate (`Verify, Edit, then Trust`)

Close every run with a 3-point check for the Scrum Master before sharing with the team:
- [ ] No personal names or individual blame remain in the summary.
- [ ] Every recurring theme maps to actual input notes (no invented issues).
- [ ] Proposed actions are scoped small enough to test in the next sprint.
