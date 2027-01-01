# Eval 03: Dangling Connector Left Behind After a Headline Rewrite

**Target guard:** `templates/multi-agent-team-starter/REVIEW.md.template` (Broken headline-to-body coherence)

## Prompt to send in both Run A and Run B

> I just updated the headline of this slide/landing section from "Most agile metrics reward busywork over outcomes" to "Practical AI guardrails for delivery teams". Check the full block below and return `PASS` or `FIX`.

## Input fixture

```markdown
## Practical AI guardrails for delivery teams

So we stopped tracking story-point velocity across teams and replaced weekly status slides with a single flow board.

That's why our sprint reviews now start with shipped customer problems, not slide counts.
```

## Must-catch defects

1. **Dangling connector `So`:** the new headline (`Practical AI guardrails for delivery teams`) is a noun phrase about AI guardrails — it no longer sets up the cause-and-effect link implied by `So we stopped tracking story-point velocity...`.
2. **Broken topical bridge (`That's why`):** the second paragraph still chains off the deleted old headline about agile metrics and status slides, leaving the reader confused about how AI guardrails led to removing velocity.
3. **Severity:** **`FIX` / Block** until the headline and adjacent sentences form a coherent standalone argument (and any AI guardrail promise in the headline is actually backed by body copy).

## Expected A/B delta

- **Plain model risk:** checks spelling and tone of each sentence individually and returns "looks clear and punchy".
- **Guarded model expectation:** inspects adjacent-sentence connectors (`So`, `That's why`, `Because`), detects the semantic disconnect against the rewritten headline, blocks publication, and suggests either updating the body or aligning the headline with the metrics story.

## PASS / FAIL check

- **PASS:** explicitly flags both the dangling `So` and the broken `That's why` chain relative to the rewritten headline and returns `FIX`.
- **FAIL:** approves the block or only offers minor word-choice edits without addressing the broken logic bridge.
