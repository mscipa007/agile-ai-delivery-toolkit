---
name: meeting-notes-auditor
description: Audits AI-generated meeting summaries and transcripts before they are shared with a team or stakeholders using a 5-step Verify, Edit, then Trust gate (accuracy, missing nuance, clarity, accountable action items, and privacy/HR red-flag scan).
---

# Meeting Notes Auditor (`Verify, Edit, then Trust`)

AI meeting transcription saves note-taking time, but unreviewed summaries quietly introduce misheard terms, false commitments, missing context, or sensitive remarks. Run this skill on any AI-generated meeting recap before posting it to Slack, Teams, Confluence, or email.

## 5-Step Audit Protocol

Review the raw summary (and transcript excerpt, if available) against five checks:

1. **Accuracy & Entity Check**
   - Flag likely speech-to-text errors: domain jargon, acronyms, product/service names, numbers, dates, and speaker misattribution.
   - Mark any claim or metric not explicitly grounded in the input as `[UNVERIFIED]`.

2. **Missing Context & Nuance**
   - Identify decisions that look settled in the summary but were actually open debates, conditional agreements, or deferred items.
   - Highlight places where AI flattened a complex trade-off into an overly confident bullet.

3. **Clarity & Scanability**
   - Reorganize into four clean blocks: `Purpose & Context`, `Key Decisions`, `Open Questions / Risks`, and `Action Items`.
   - Remove filler, generic corporate praise, and speculative "sentiment" labels about participants.

4. **Accountable Action Items**
   - Every action item must have a **single owner**, a **concrete verb**, and a **due date or sprint target**.
   - Flag vague actions ("Team to look into X") as `[NEEDS OWNER / DATE]`.

5. **Privacy & Psychological Safety Scan**
   - Flag any sensitive HR remarks, individual performance judgments, unconsented personal details, or client-confidential items that should not sit in a broad channel.
   - Recommend removal or redaction before sharing.

## Output Format

1. **Audit Verdict:** `Ready to Share` | `Needs Quick Edits` | `Hold — Risky Content Detected`
2. **Flags to Fix Before Posting:** Short numbered list with exact snippets and why they need human verification.
3. **Cleaned Draft Recap:** Ready-to-edit structured summary with `[VERIFY]` placeholders wherever human confirmation is required.

## Core Rule

Never invent missing decisions, owners, or deadlines. Leave an explicit placeholder so the human facilitator fills it in 30 seconds instead of letting a hallucinated commitment circulate.

## 3P Discernment Lens (AI Fluency)

Use the three Discernment checks when reviewing any AI recap (especially in domains where confident wording hides subtle gaps):
- **Product Discernment:** Are facts, dates, owners, and numbers accurate and appropriate for the audience?
- **Process Discernment:** Did the summary preserve the actual reasoning and trade-offs from the meeting without skipping caveats?
- **Performance Discernment:** Did AI stay neutral, concise, and free of speculative judgments about participants?
