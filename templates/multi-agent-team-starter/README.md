# Multi-Agent Team Starter (Maker-Checker-Scout Pattern)

A lightweight, practical blueprint for turning one generic AI chat into a **3-agent specialist team** with shared rules, persistent project memory, cross-model verification, and strict human approval gates.

Works with Antigravity, Claude Code, Cursor, and any agent runtime that reads `AGENTS.md` plus Markdown agent/skill files.

---

## Why one generic AI chat breaks down

When you ask a single chat session to build, research, and review its own work:
- **Blind spots survive:** the same model that wrote a claim or a layout rarely catches its own logical slip or generic phrasing.
- **Rules drift:** privacy boundaries, formatting standards, and "do not publish without approval" get forgotten ten messages later.
- **Permissions sprawl:** an agent that only needs to critique a draft ends up with write and push permissions it should never hold.

## The 3-agent architecture

Instead of heavy orchestration frameworks or custom servers, this setup uses **plain Markdown files in a Git repository** so every chat session and background automation shares the same source of truth:

```text
               ┌─────────────────────────────────────┐
               │      AGENTS.md (Constitution)       │
               │ Facts · 6-Month Freshness · Rules   │
               │    Privacy Matrix · Git Hygiene     │
               └──────────────────┬──────────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
          ┌───────────────────┐       ┌───────────────────┐
          │  Ľudo (Builder)   │       │ Včielka (Scout &  │
          │  Code · UI · QA   │       │  HR Strategist)   │
          │  Visual Render    │       │  ATS Scan · Comp  │
          │   Model: Gemini   │       │   Model: Gemini   │
          └─────────┬─────────┘       └─────────┬─────────┘
                    │  6-Point Handoff          │  Brief & Drafts
                    └─────────────┬─────────────┘
                                  ▼
               ┌─────────────────────────────────────┐
               │    Dávid (Strictly Read-Only)       │
               │ Language · Facts · Privacy · Logic  │
               │           Model: Claude             │
               └──────────────────┬──────────────────┘
                                  │  PASS/FIX Audit
                                  ▼
               ┌─────────────────────────────────────┐
               │          Human Final Gate           │
               │  Approve · Push · Publish · Apply   │
               └─────────────────────────────────────┘
```

### Design principles that made the biggest difference

1. **Cross-model maker-checker:** One model family builds or researches (e.g., Gemini); a different model family audits (e.g., Claude). In practice, the read-only auditor caught reversed metrics, stale phrasing, missing source caveats, and subtle compliance gaps that the drafting session missed.
2. **Strictly read-only critic (`Dávid`):** The auditor holds zero write or shell permissions. Its only job is to return a structured `PASS`/`FIX` report with exact line citations, concrete replacements, and a 6-month freshness check on AI claims.
3. **Structured handoffs instead of vague chats:** Every build task ends with a mandatory 6-point Handoff (what changed, what commands actually ran, what was NOT verified, what the auditor should inspect, 1–2 optional improvements, and `Undo / rollback`).
4. **File-based project memory:** A tiny Markdown decision log (`.agents/memory/builder-decisions.md`) records repo boundaries, build commands, and past pitfalls so fresh sessions stop repeating the same mistakes.
5. **Human-in-the-loop on every external action:** No agent ever auto-publishes, auto-pushes to production, or auto-applies to jobs. Automations run in read-only or draft-only mode and hand decisions back to the human.
6. **Single-source rules, anti-shortcut guardrails & context discipline:** Pair `AGENTS.md` with a one-line `CLAUDE.md` (`@AGENTS.md`) so multiple coding tools share one constitution without drift, forbid agents from passing checks by weakening criteria, omitting missing sources, or skipping visual checks on rendered graphics, and search long docs by heading first instead of loading entire files.

---

## Files in this starter pack

```text
templates/multi-agent-team-starter/
├── README.md                       # This architecture guide & quickstart
├── AGENTS.md.template              # Shared team constitution (copy to repo root as AGENTS.md)
├── CLAUDE.md.template              # One-line pointer (@AGENTS.md) for Claude Code (copy as CLAUDE.md)
├── DESIGN.md.template              # Vendor-neutral visual/a11y design tokens spec (copy as DESIGN.md)
├── REVIEW.md.template              # Scannable Block vs. Look Closely checklist for Auditor/PR review
├── AUTOMATIONS.md.template         # Recurring schedule prompts & dual-model swarm recipe
├── CALIBRATION-GUIDE.md            # Generalized pre-training tips, sample prompts & resource categories
├── builder-decisions.md.template   # Copy to .agents/memory/builder-decisions.md
└── agents/
    ├── builder-ludo.md             # Full-stack builder, visual QA & security self-check
    ├── auditor-david.md            # Strictly read-only critic (language, facts, privacy, logic)
    └── scout-vcielka.md            # Market/HR strategist (hidden ATS search, 4.0/5.0 filter, prep)
```

---

## 15-minute quickstart

1. **Copy the constitution:** copy `AGENTS.md.template` to your workspace root as `AGENTS.md`, `CLAUDE.md.template` as `CLAUDE.md` (single shared file across tools), `DESIGN.md.template` as `DESIGN.md` (visual tokens, accessibility, and originality rules), and `REVIEW.md.template` as `REVIEW.md` (fast blocker checklist), then customize your privacy rules, tone, and approval gates.
2. **Install the agents:** copy `agents/*.md` into your project's `.agents/agents/` folder (or equivalent custom agent directory in your CLI/IDE) and tailor the profile details to your own domain.
3. **Create a memory file:** copy `builder-decisions.md.template` to `.agents/memory/builder-decisions.md` and fill in your repo paths, build/test commands, and known gotchas.
4. **Assign different model families explicitly:** setting `model: pro` in YAML only picks a tier — choose the actual model family in your client (for example, Gemini for Builder/Scout and Claude for Auditor).
5. **Commit & push to a private repo:** cloud/separate agent chats read from your Git repository, so pushing keeps every specialist chat synced on the same rules.
6. **Run manually for 1 week before scheduling:** test the maker-checker loop interactively first; once the prompts and permissions feel tight, enable recurring background automations (Tech Radar every two weeks, Audit every two weeks, weekly Market Scout) using `AUTOMATIONS.md.template`.

### Runtime tool mapping

The YAML frontmatter in `agents/*.md` uses Antigravity tool names. Map them to your runtime's equivalents (and always keep the Auditor strictly read-only):

| Capability | Antigravity | Claude Code | Cursor |
|---|---|---|---|
| Read files | `view_file` | `Read` | File read |
| Edit / write | `write_to_file`, `replace_file_content` | `Write`, `Edit` | File edit |
| Run shell | `run_command` | `Bash` | Terminal |
| Auditor (`auditor-david`) | `view_file`, `send_message` only | `Read` only | Read-only mode |

## 2-minute calibration smoke test

Before trusting the team with live deliverables, calibrate it on **one controlled, reviewed sample** (for example, a short draft doc where you deliberately plant a trailing period in a heading, an outdated AI benchmark, and an ambiguous phrase):
1. Ask **Builder** to update the draft and return its 6-point Handoff.
2. Run **Auditor** on the updated draft (read-only). Confirm it returns `FIX` with exact quotes and replacements — and never edits the file.
3. Tighten `AGENTS.md` once based on anything it missed, then run your normal workflow.

For role-by-role material types, ready-to-use calibration prompts, and recommended public resource categories, see [CALIBRATION-GUIDE.md](CALIBRATION-GUIDE.md).
