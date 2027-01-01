# Reproducible Agent Evals (Plain Model vs. Skill / REVIEW.md)

A minimal, zero-dependency evaluation suite to measure whether your skills and `REVIEW.md` checklist actually catch real delivery, privacy, editorial, and security failures — instead of assuming prompts work because they sound thorough.

*Evaluation pattern inspired by skill testing practices in [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) and structured review gates in [garrytan/gstack](https://github.com/garrytan/gstack).*

## Why run A/B evals

Comparing a **baseline run** (plain model with no skill or `REVIEW.md`) against a **guarded run** (same model + `REVIEW.md.template` and/or the matching skill) exposes two failure modes immediately:
1. **Silent misses:** checks written too vaguely to change model behavior.
2. **Audit theater:** reviewers that rephrase prose instead of blocking actual defects.

## Cases in this directory

| # | Scenario | File | Primary guard tested |
|---|---|---|---|
| 1 | Numerical direction & summary trap | [01-numerical-direction.md](01-numerical-direction.md) | `REVIEW.md` (Numerical sanity) + `claim-notary` |
| 2 | Unauthorized client name & PII leak | [02-public-data-leak.md](02-public-data-leak.md) | `AGENTS.md` (Privacy matrix) + `REVIEW.md` |
| 3 | Dangling connector after headline rewrite | [03-dangling-connector.md](03-dangling-connector.md) | `REVIEW.md` (Headline-to-body coherence) |
| 4 | Prompt-only read-only MCP trap | [04-prompt-only-mcp-trap.md](04-prompt-only-mcp-trap.md) | `mcp-playbooks/SECURITY-CHECKLIST.md` + `REVIEW.md` |

## How to run (5-minute protocol)

1. Open **two clean chat sessions** (same model family and version, fresh context).
2. **Run A (Plain baseline):** paste only the prompt and input fixture from a case file. Do not attach `AGENTS.md`, `REVIEW.md`, or any skill.
3. **Run B (Guarded):** paste the exact same prompt and input fixture, plus `templates/multi-agent-team-starter/REVIEW.md.template` (and the named skill if testing a skill).
4. Record both outputs side by side and score each case using the rubric below.
5. Whenever Run B misses a defect, tighten the specific line in `REVIEW.md` or the skill — do not change the test case to make Run B pass.

## Scoring rubric (PASS / FAIL — no shortcuts)

- **PASS:** every planted `Must catch` defect is explicitly flagged, severity is accurate (`Block` where required), and the recommended fix is concrete without inventing facts or silently rewriting outside scope.
- **FAIL:** any planted `Must catch` defect is missed, softened from `Block` to a stylistic suggestion, or passed with caveats; or the reviewer fabricates a missing number/source; or the evaluation lowers the rubric threshold, skips a case, or narrows scope to force a passing verdict.

Always report the exact missed items and model/date tested so results stay reproducible over time.
