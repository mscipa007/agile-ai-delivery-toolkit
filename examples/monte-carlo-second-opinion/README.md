# Monte Carlo Sprint Forecast + Explainable "Second Opinion" Demo

A lightweight, zero-dependency Python 3 script that turns an anonymized Jira CSV export into:
1. A **10,000-run Monte Carlo throughput forecast** (P50 / P70 / P85 / P95 capacity and sprint count).
2. An **Explainable Second Opinion** table placed *alongside* the team's Sprint Planning estimates — flagging historically underestimated categories, oversized stories (`>= 8 SP`), external dependencies, and scope-creep risk with explicit historical evidence.

Zero assignee names, zero chat/sentiment surveillance — strictly work-item flow metrics.

## Run locally (10 seconds)

```bash
python3 examples/monte-carlo-second-opinion/forecast_and_second_opinion.py
```

Or pass your own anonymized CSV exports:

```bash
python3 examples/monte-carlo-second-opinion/forecast_and_second_opinion.py \
  --history path/to/your_history.csv \
  --candidates path/to/upcoming_sprint.csv \
  --trials 10000
```

## Pairing with the Agent Skill

Pipe or paste the generated Markdown report into [`skills/sprint-estimate-second-opinion/SKILL.md`](../../skills/sprint-estimate-second-opinion/SKILL.md) before Sprint Planning to get tailored facilitation questions and a confirmation-bias counter-check for your team.
