# Agile Prompt Sandbox (3 Hands-On Scenarios)

A safe, fully fictional practice lab for Scrum Masters, Agile Delivery Managers, and product teams learning structured prompting (**3P Canvas + 4-Step Action Sequencing + Two-Turn Stress-Test + Numerical Sanity Check**).

All inputs use a fictional B2B logistics SaaS team (**Northstar Ops**) with anonymized role labels instead of personal names — safe to paste into any workshop or training tool.

Companion canvas: [templates/structured-prompt-canvas.md](structured-prompt-canvas.md).

---

## Scenario 1: Retrospective Consensus Split (Actions vs. Open Proposals)

### Anonymized Input (Sprint 11 Retro Notes)
```text
Facilitator: Let's review what worked and what slowed us down in Sprint 11.
Backend A: Automated contract tests caught two breaking API payloads before staging. That saved us at least a day.
Frontend A: Agreed, contract tests helped. What slowed me down was unclear ticket readiness — two stories entered the sprint missing error-state copy.
QA: Same here. Also, our staging environment was locked for 6 hours on Thursday during a manual data migration.
Product Owner: On error-state copy, I can add a mandatory UX check to our Definition of Ready before Sprint 12 refinement.
Backend B: Good idea. Should we also add a 30-minute mid-sprint triage meeting on Wednesdays to catch blockers earlier?
Frontend A: I don't think we need another recurring meeting. If we actually flag blocked tickets in the Daily Scrum board column before 10:00, we solve it without adding calendar load.
QA: I prefer fixing the Daily Scrum board over a new meeting. Let's test a "Blocked > 4 h" tag in Sprint 12 first.
Facilitator: So for Sprint 12 we agree on: (1) adding error-state copy to Definition of Ready (PO), and (2) testing the "Blocked > 4 h" tag in Daily Scrum (whole team). We also need an owner to automate the staging seed script so Thursday locks stop happening.
```

### Turn 1 Prompt (3P + 4-Step Action)
```text
Role: Act as an experienced Agile Delivery Manager facilitating Sprint 11 wrap-up for a B2B SaaS team.
Goal: Capture agreed retrospective action items and separate real team decisions from proposals that did not reach consensus.
Context: The notes above are anonymized with role labels. The output will be posted in the team channel so everyone can confirm commitments before Sprint 12 starts. Keep the tone factual and concise.
Action:
1. Read the anonymized Sprint 11 retrospective notes.
2. Extract agreed action items and decisions made by the team.
3. Focus on separating agreed commitments from open proposals where the team disagreed, and flag any action missing an owner.
4. Flag any assumptions or missing deadlines.
Format: Two short bulleted lists — (A) Agreed Actions (Action | Owner | Missing detail), (B) Disagreed / Deferred Proposals (Proposal | Team stance).
Do: Cite only what is explicitly stated in the notes.
Don't: Invent owners, deadlines, or consensus where team members disagreed.
```

### Turn 2 Prompt (Targeted Follow-Up)
```text
Focus only on the "Blocked > 4 h" Daily Scrum experiment. Suggest a 3-line working agreement and one simple way to evaluate after Sprint 12 whether the experiment worked without tracking individual developers.
```

---

## Scenario 2: Sprint Planning Second Opinion (With Missing Baseline Check)

### Anonymized Input (Sprint 9–11 Summary + Sprint 12 Candidates)
```text
Historical Team Summary (2-week sprints, 6-person cross-functional team):
- Sprint 9: Planned 32 pts | Completed 29 pts | Avg cycle time: 4.8 days | Open carried-over bugs at sprint end: 3
- Sprint 10: Planned 34 pts | Completed 33 pts | Avg cycle time: 4.2 days | Open carried-over bugs at sprint end: 4
- Sprint 11: Planned 34 pts | Completed 36 pts | Avg cycle time: 3.9 days | Open carried-over bugs at sprint end: 6 (2 High severity)

Candidate Stories for Sprint 12:
- NS-401: Export shipment audit log to CSV (Complexity: Medium, dependency on Permissions API)
- NS-402: Multi-warehouse filtering on dispatch dashboard (Complexity: High, UX mockups still in review)
- NS-403: Retry dead-letter webhook events from admin UI (Complexity: Medium, clear acceptance criteria)
```

### Turn 1 Prompt (Second Opinion)
```text
Role: Act as a skeptical Scrum Master preparing a Sprint 12 planning briefing.
Goal: Produce an initial Fibonacci story-point reference (second opinion) and readiness risk check for three candidate stories so the team can discuss them during Sprint Planning.
Context: Output is a discussion aid placed alongside the team's own estimates — never a top-down commitment.
Action:
1. Inspect the Sprint 9–11 historical table and the three candidate stories.
2. Calculate exact variance (completed minus planned) for Sprints 9–11 before commenting on velocity trends.
3. Suggest a Fibonacci estimate range for NS-401, NS-402, and NS-403 based on complexity and risk.
4. Flag carried-over defects, missing acceptance criteria, and why historical averages alone cannot set a hard capacity cap.
Format: A 3-line historical reality check (including defect trend), followed by a table: Story | Suggested Range | Readiness Gaps & Discussion Questions.
Do: Keep historical data strictly at team level; note that no 1-point reference story was provided.
Don't: Recommend pushing sprint capacity above 36 points just because Sprint 11 increased.
```

### Turn 2 Prompt (Stress-Test + Deterministic Bridge)
```text
Challenge your own briefing: if the team commits to 38+ points in Sprint 12 without reserving capacity for the 6 carried-over bugs (including 2 High severity), list the 3 most likely failure modes and what deterministic data we should pull from Jira (throughput distribution / Monte Carlo) before locking scope.
```

*(For deterministic probabilistic forecasting over Jira CSVs, run [examples/monte-carlo-second-opinion/forecast_and_second_opinion.py](../examples/monte-carlo-second-opinion/forecast_and_second_opinion.py).)*

---

## Scenario 3: Spot-the-Hallucination Drill (10-Minute Team Exercise)

Give your team this small delivery table and the "polished" AI recap below. Ask them to find **all 4 errors** in 3 minutes without opening a calculator first, then spend 7 minutes unpacking how to guard against each failure mode.

### Source Table
| Metric | Sprint 9 | Sprint 10 | Sprint 11 |
|---|---|---|---|
| Planned vs. Completed | 32 planned / 29 done | 34 planned / 33 done | 34 planned / 36 done |
| Sample Task Lead Time | 6.0 h (T1) | 5.0 h (T2) | 4.0 h (T3) and 3.0 h (T4) |
| Carried-Over Open Bugs | 3 | 4 | 6 (2 High, 4 Medium) |

### Faulty AI Output to Audit
> *"Northstar Ops consistently beat its sprint plan across all three sprints (29/32, 33/34, 36/34) and reduced average task lead time from 6.0 h to 3.0 h (a steady 10% drop per sprint). Based on this momentum, the team can safely commit to 42 story points in Sprint 12."*

### Answer Key (Why `Verify, Edit, then Trust` Matters)
1. **Inverted inequality:** In Sprint 9 (`29 < 32`, `-3`) and Sprint 10 (`33 < 34`, `-1`), the team delivered **below** plan, not above.
2. **Minimum confused with average (plus tiny sample):** Sprint 11 listed two sampled tasks (`4.0 h` and `3.0 h`), so the Sprint 11 sample average is **`3.5 h`**, not `3.0 h`. Note also that 1–2 sampled tasks per sprint are far too small to prove a team-wide lead time trend.
3. **Misstated percentage:** Dropping from `6.0 h` to `5.0 h` is **`-16.7%`** (not `-10%`), and from `5.0 h` to `3.5 h` is **`-30.0%`**.
4. **Silent omission of quality debt:** Carried-over bugs doubled from `3` to `6` (including `2 High`), yet the AI ignored them completely and suggested pushing Sprint 12 to `42` points.

---

## When to Promote a Sandbox Prompt into a Skill

Once your team reuses any two-turn prompt more than **3 times per month**, move it out of copy-paste docs into a versioned `SKILL.md` (see [skills/retro-pattern-synthesizer/SKILL.md](../skills/retro-pattern-synthesizer/SKILL.md) and [skills/sprint-estimate-second-opinion/SKILL.md](../skills/sprint-estimate-second-opinion/SKILL.md)).
