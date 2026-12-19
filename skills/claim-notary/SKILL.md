---
name: claim-notary
description: Audits every number, percentage, date, and benchmark in a presentation deck, CV, executive report, or client proposal. Enforces "no receipt, no stat", flags stale sources older than 12 months when newer data exists, and replaces unmeasured metrics with N/A.
---

# Claim Notary (Receipts for Every Number)

A statistic without a verifiable source weakens executive credibility. Run this skill before shipping any presentation, executive update, CV, or client proposal.

## Non-Negotiable Rules

1. **No receipt, no number.** Every figure (%, headcount, time saved, cost, adoption rate, survey result) must have an explicit receipt pointing to a primary source, file, or logged output.
2. **Never invent or extrapolate.** If a metric was not measured, label it `N/A (not measured)` — never estimate a tidy percentage.
3. **Freshness gate (12-month rule).** For public industry statistics (AI adoption, productivity studies, market surveys), record the publication date. Flag any study older than 12 months so the author can check for a newer edition or frame it explicitly as historical context.
4. **Distinguish source types honestly.** Explicitly tag every claim as one of:
   - `PRIMARY_RESEARCH` (peer-reviewed paper, official vendor/government report)
   - `TRAINING_FRAMEWORK` (methodology from a training body, not empirical research)
   - `FIRST_HAND_EXPERIENCE` (author's own verified scope — check against approved facts)
   - `UNVERIFIED` (must be verified or removed before publishing)

## Output Format

Return a compact verification table:

| Claim / Figure | Location (Slide / Section) | Source Type | Receipt (URL / File + Exact Quote) | Date | Status |
|---|---|---|---|---|---|
| Example: 35+ use cases | Slide 26 | `FIRST_HAND_EXPERIENCE` | Approved scope log | 2026 | `PASS` |
| Example: X% productivity gain | Slide 10 | `PRIMARY_RESEARCH` | Study title + URL + date | 2024 | `STALE - check newer` |

Finish with a short **Action List** containing only `UNVERIFIED` and `STALE` items.
