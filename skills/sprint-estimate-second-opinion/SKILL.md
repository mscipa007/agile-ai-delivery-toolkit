---
name: sprint-estimate-second-opinion
description: Provides an explainable, data-grounded "Second Opinion" alongside a Scrum team's sprint estimates using historical Jira cycle time, throughput (Monte Carlo), and scope-creep patterns. Never overrides team decisions and never evaluates individual engineers.
---

# Sprint Estimate Second Opinion (Explainable AI Co-Pilot for Planning)

## Purpose
During Sprint Planning, teams routinely fall into optimism bias (planning fallacy) on complex integration stories while over-buffering familiar UI work. This skill places a transparent, history-backed **second opinion** next to the team's own estimates so the team can split oversized work early — without ever handing ownership of commitments to AI.

## Inputs Required
1. **Historical sprint data** (CSV, JSON, or pasted table of completed items from the last 4–8 sprints):
   - `issue_key`, `category` (e.g., `backend-api`, `integration`, `frontend`, `data`), `story_points`, `cycle_time_days`, `sprint`, and optional `scope_changed` (`yes`/`no`).
2. **Candidate stories for the upcoming sprint**:
   - `issue_key`, `summary`, `category`, `team_estimate_sp`, and brief acceptance criteria or dependency notes.
3. Optional: output from `examples/monte-carlo-second-opinion/forecast_and_second_opinion.py` (10,000-run Monte Carlo simulation).

## Hard Guardrails (Non-Negotiable)
- **Never override the team:** Present flags as questions and evidence alongside the team's estimate, never as a replacement commitment.
- **Explainable AI only:** Every risk flag MUST cite the exact historical baseline (median / P85 cycle time, past scope-creep frequency, or dependency signal) that triggered it. No black-box scores.
- **No individual scoring:** Strip or ignore assignee names. Analyse work-item categories, dependencies, and system bottlenecks — never individual developer speed or sentiment (aligned with psychological safety and EU AI Act Art. 5 / HR high-risk boundaries).
- **Challenge confirmation bias:** Explicitly state one reason why a flagged item might actually be *smaller* than history suggests (e.g., reusable component already built), so the team weighs both sides.

## Workflow
1. **Baseline the team's real flow**
   - Compute sprint throughput distribution (items completed per sprint) and, if available, run Monte Carlo P50 / P70 / P85 capacity bounds.
   - Compute median and P85 `cycle_time_days` grouped by `story_points` and by `category`.
   - Identify categories with high historical scope-change rate (`>= 30%`).

2. **Review each candidate story (Second Opinion table)**
   For each upcoming story, output:
   - `Issue` | `Team Est.` | `Historical Signal` | `Risk Level (Low / Medium / High)` | `Why (Explainable Evidence)` | `Suggested Planning Question`

   Flag as **High Risk** when any of the following hold:
   - The story's category historically has a P85 cycle time `> 8` working days or `>= 1.5x` the team's typical cycle time for that point size.
   - The story combines external dependencies / third-party APIs with a low estimate (`<= 3` SP).
   - The story is `>= 8` SP and lacks a clear split path.

3. **Sprint Commitment Reality Check**
   - Compare total candidate item count against historical P50 / P70 / P85 throughput.
   - Highlight the top 1–2 stories to split or de-risk before locking the Sprint Goal.

4. **Human-in-the-Loop Close**
   - End with 3 open-ended facilitation questions for the Scrum Master / Product Owner / Developers (following *Driving Positive Change*: specifics, open questions, co-owned fixes).

## Example Output Format
```markdown
## Sprint Planning Second Opinion (Sprint 7)

### 1. Throughput Reality Check (Monte Carlo, 10,000 runs)
- 85% confidence capacity: 4 items/sprint | 70% confidence: 5 items/sprint | 50% confidence: 5 items/sprint
- Planned candidate load: 6 items -> Above P85 threshold; recommend confirming stretch items upfront.

### 2. Story-by-Story Second Opinion
| Issue | Team Est. | Risk | Explainable Evidence | Planning Question |
|---|---|---|---|---|
| PAY-702 | 3 SP | High | Past `integration` stories averaged 9.0d cycle time (P85: 11.5d) with 67% scope-change rate. | Is the external webhook sandbox already verified, or should we split contract testing into a spike? |

### 3. Counter-Check Against Confirmation Bias
- Why history could overstate risk: If PAY-702 reuses the webhook auth adapter shipped in Sprint 5, actual effort may match 3 SP.
```
