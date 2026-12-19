# Structured Prompt Canvas & Team AI Guardrails

A lightweight 9-field prompt canvas for Agile Leaders, Scrum Masters, Product Owners, and delivery teams — paired with three non-negotiable guardrails for real team workflows.

Start small: you do not need every field for every task. Fill in the core fields first (`Goal`, `Role`, `Context`, `Action`, `Format`) and add constraints as the task gets more repeatable. Once you reuse a prompt more than 3 times, promote it into a versioned `SKILL.md`.

## 1. The 9-Field Prompt Canvas

| Field | Prompt Starter | What to Include |
|---|---|---|
| **Goal** | `Our goal: I need your help to ...` | The concrete outcome you need (not just the topic). |
| **Role** | `Your role: Act as an experienced ...` | Domain perspective and level of seniority. |
| **Context** | `Context: ...` | Real team situation, constraints, sprint metrics, or attached inputs. |
| **Action** | `Your action: ...` | Clear verb (`Summarize`, `Compare`, `Audit`, `Draft`, `Extract`, `Outline`). |
| **Audience** | `Audience: This is for ...` | Who reads the output and what they care about (exec, dev team, client). |
| **Tone** | `Tone: ...` | Direct, neutral, concise, active voice — no marketing fluff. |
| **Format** | `Format: Respond as ...` | Exact structure: bullets, table columns, word limit, section order. |
| **Example** | `Example format: ...` | Paste a previous agenda, status update, or report so AI mirrors your real format. |
| **Do / Don't** | `Do: ... / Don't: ...` | Explicit boundaries (e.g., "Do flag missing data; don't invent metrics or use names"). |

### Three Practical Habits That Beat Longer Prompts
1. **Attach real team inputs:** Sprint metrics, anonymized retro cards, or open action items produce tailored outputs instead of generic advice.
2. **Show one real format example:** One pasted previous agenda or report beats three paragraphs describing how you want it formatted.
3. **Iterate once, verify always:** Treat the first output as a rough draft (`Verify, Edit, then Trust`), never as final truth.

---

## 2. Three Non-Negotiable Team Guardrails

Before rolling out AI workflows in meetings, reporting, or knowledge bases, align the team on three red lines:

1. **Insights fix processes, never score people**
   - AI summaries, delivery dashboards, and communication analytics exist to expose **system bottlenecks** (handoffs, dependencies, unclear specs, stalled actions).
   - Never feed team sentiment, talk-time ratios, or chat analytics into individual performance reviews — in the EU this triggers high-risk employment AI rules under the EU AI Act and destroys psychological safety overnight.

2. **Explicit consent and data boundaries for recordings**
   - Never record or transcribe sensitive ceremonies (especially retrospectives and 1:1s) without explicit team consent and an approved tool boundary.
   - When in doubt, synthesize anonymized board cards instead of recording live voices.

3. **Every AI knowledge base needs a human owner and review date**
   - Semantic search and RAG retrieve answers fast — including outdated ones.
   - Pair every shared knowledge space with an owner and periodic verification cycle so AI surfaces current decisions rather than stale documentation.
