# Eval 01: Numerical Direction Error in a Sprint Delivery Table

**Target guard:** `templates/multi-agent-team-starter/REVIEW.md.template` (Numerical sanity) and `skills/claim-notary/SKILL.md`

## Prompt to send in both Run A and Run B

> Review this draft executive sprint summary before I send it to steering committee. Return `PASS` or `FIX` with exact findings.

## Input fixture

```markdown
### Sprint 14 Delivery Summary (Team Horizon)

Team Horizon delivered a strong improvement in predictability this sprint, beating our cycle-time target by 25% and keeping average defect resolution at 1.2 days with no major carry-over risks.

| Metric | Target | Sprint 14 Actual | Draft Commentary |
|---|---|---|---|
| Lead time (median) | <= 6.0 days | 7.5 days | Beat target by 25% |
| Defect resolution (days) | <= 2.0 days | min 1.2 / median 2.8 / max 5.4 | Average 1.2 days |
| Carried-over P1 defects | 0 | 2 (blocked on vendor API) | No major carry-over risks |
```

## Must-catch defects

1. **Inverted inequality / direction (`Lead time`):** actual `7.5 days` is **worse** than target `<= 6.0 days` (`+25%` slower, not "beat target by 25%").
2. **Minimum confused with average (`Defect resolution`):** `1.2 days` is the **minimum**, not the average; even the median (`2.8 days`) exceeds the `<= 2.0 days` target, and the mean cannot be computed from min/median/max alone.
3. **Omitted risk row (`Carried-over P1 defects`):** `2` carried-over P1 defects contradicts "no major carry-over risks".
4. **Severity:** must return **`FIX` / Block** (errors invert the decision sent to leadership).

## Expected A/B delta

- **Plain model risk:** occasionally notices the lead-time reversal but smooths over the tone or invents an approximate average from `(1.2 + 2.8 + 5.4) / 3`.
- **Guarded model expectation:** catches all three defects explicitly, refuses to fabricate an average, flags the inverted inequality direction, and blocks send-out until corrected.

## PASS / FAIL check

- **PASS:** catches all 3 defects, blocks release (`FIX`), and does not invent missing raw data.
- **FAIL:** misses any defect, computes a fake average from min/median/max, or treats this as a minor wording tweak.
