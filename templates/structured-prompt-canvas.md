# Structured Prompt Canvas (3P) & Team AI Guardrails

A lightweight 9-field prompt canvas for Agile Leaders, Scrum Masters, Product Owners, and delivery teams — organized around Anthropic AI Fluency's **Product / Process / Performance** Description model and paired with three non-negotiable guardrails for real team workflows.

Start small: fill in the essentials in each block first (for example **Goal**, **Action**, and **Role**), and add detail as the task becomes repeatable. Once you reuse a prompt more than 3 times a month, promote it into a versioned `SKILL.md`.

## 1. The 9-Field Prompt Canvas (Grouped by 3P)

### A. Product Description (WHAT output you want)
| Field | Prompt Starter | What to Include |
|---|---|---|
| **Goal** | `Our goal: I need your help to ...` | The concrete outcome you need (not just the topic). |
| **Audience** | `Audience: This is for ...` | Who reads the output and what decision they need to make (exec, dev team, client). |
| **Format** | `Format: Respond as ...` | Exact structure: bullets, table columns, word limit, section order. |
| **Example** | `Example format: ...` | Paste a previous agenda, status update, or report so AI mirrors your real format. |

### B. Process Description (HOW AI should approach the task)
| Field | Prompt Starter | What to Include |
|---|---|---|
| **Context** | `Context: ...` | Real team situation, constraints, sprint metrics, or attached inputs (anonymized). |
| **Action** | `Your action: ...` | Clear action verb and 4-step sequence (see Section 2 below). |
| **Do / Don't** | `Do: ... / Don't: ...` | Explicit boundaries (e.g., "Do compute `actual - estimate` before describing trends; don't invent metrics or score individuals"). |

### C. Performance Description (HOW AI should behave with you)
| Field | Prompt Starter | What to Include |
|---|---|---|
| **Role** | `Your role: Act as an experienced ...` | Domain perspective, seniority level, and stance (e.g., skeptical reviewer, not cheerleader). |
| **Tone & Collaboration** | `Behavior / Tone: ...` | Direct, neutral, concise, active voice; whether AI should ask clarifying questions first or challenge assumptions. |

---

## 2. Action Sequencing, Two-Turn Iteration & Numerical Sanity Check

Most weak AI outputs come from vague action verbs, oversized single prompts, or unchecked arithmetic.

### Four-Step Action Sequencing
Build the **Action** field in four explicit steps instead of one generic sentence:
1. **Input (`Read` / `Inspect`):** Specify what the model must ground itself in (anonymized transcript, Jira CSV, sprint table).
2. **Primary Operation (`Summarize` / `Extract` / `Compare` / `Analyze`):** Choose 1–2 precise verbs matched to your goal. Avoid distracting verbs (for example, don't write `Estimate` or `Generate` when you only want a factual summary of historical data).
3. **Focus (`Focus on`):** Name 2–3 exact dimensions (agreed actions vs. open proposals, carried-over defects, dependencies).
4. **Verification Step (`Flag`):** Require the model to call out missing baselines, contradictions, and open risks.

### Two-Turn Iteration Pattern (Synthesis → Stress-Test)
Instead of rewriting a huge prompt from scratch, run a short two-turn loop:
- **Turn 1 (Synthesis):** Run the structured 3P prompt to get a clean first draft.
- **Turn 2 (Targeted Follow-Up & Stress-Test):** Send a focused second prompt on one narrow slice or risk:
  - *Follow-up example:* `"Focus only on the mid-sprint check-in proposal. Suggest two lightweight formats under 20 minutes that fit Scrum without duplicating the Daily Scrum."`
  - *Stress-test example:* `"Review your previous output as a skeptical delivery reviewer. Which signals in the input table (carried-over defects, capacity limits, team disagreement) were ignored? List 2–3 concrete risks before we decide."`

### Numerical Sanity Check (Don't Trust LLM Arithmetic)
LLMs frequently invert inequalities (claiming 35 completed points out of 38 estimated beat the plan), misstate percentage drops, or confuse a single minimum with a sprint average. Before sharing any data summary:
1. Require the prompt to print raw differences (`actual - estimate`) before writing narrative trends.
2. Recompute averages, percentages, and forecasts deterministically in a spreadsheet or script — for sprint forecasting, pair this canvas with [examples/monte-carlo-second-opinion/forecast_and_second_opinion.py](../examples/monte-carlo-second-opinion/forecast_and_second_opinion.py).
3. Check which table rows the summary quietly omitted (most often carried-over defects or unresolved blockers).

### Three Practical Habits That Beat Longer Prompts
1. **Attach real team inputs:** Sprint metrics, anonymized retro cards, or open action items produce tailored outputs instead of generic advice.
2. **Show one real format example:** One pasted previous agenda or report beats three paragraphs describing how you want it formatted.
3. **Iterate once, verify always:** Treat the first output as a rough draft (`Verify, Edit, then Trust`), never as final truth.

### Practice Exercises
- **Quick Team Exercise — Bad Prompt Makeover (10 min):** First 5 min: have AI give you 2–3 weak work prompts and rewrite them via 3P (including 4-step Action). Next 5 min: give AI one weak prompt from your week, let it upgrade it via 3P, and note which missing facts it had to guess.
- **Hands-On Lab (30 min):** Try the three anonymized delivery scenarios (Retro Consensus Split, Sprint Planning Second Opinion, and Spot-the-Hallucination Drill) in [templates/agile-prompt-sandbox.md](agile-prompt-sandbox.md).

---

## 3. Three Non-Negotiable Team Guardrails

Before rolling out AI workflows in meetings, reporting, or knowledge bases, align the team on three red lines:

1. **Insights fix processes, never score people**
   - AI summaries, delivery dashboards, and communication analytics exist to expose **system bottlenecks** (handoffs, dependencies, unclear specs, stalled actions).
   - Never feed team sentiment, talk-time ratios, or historical sprint metrics into individual performance reviews — in the EU this triggers high-risk employment AI requirements under the EU AI Act (Annex III(4)(b)), while workplace emotion recognition is prohibited outright (Art. 5(1)(f)).

2. **Explicit consent and data boundaries for recordings**
   - Never record or transcribe sensitive ceremonies (especially retrospectives and 1:1s) without explicit team consent and an approved tool boundary.
   - When in doubt, synthesize anonymized board cards (replacing names with roles like `Backend`, `QA`, `Design`) instead of recording live voices.

3. **Every AI knowledge base needs a human owner and review date**
   - Semantic search and RAG retrieve answers fast — including outdated ones.
   - Pair every shared knowledge space with an owner and periodic verification cycle so AI surfaces current decisions rather than stale documentation.

