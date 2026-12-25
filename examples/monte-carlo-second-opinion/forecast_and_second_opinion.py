#!/usr/bin/env python3
"""
Monte Carlo Sprint Forecast & Explainable "Second Opinion" Over Jira CSV Exports.

Zero external dependencies (Python 3 standard library only).
Designed for Scrum Masters and Delivery Managers to pair probabilistic forecasting
with explainable planning risk flags — without overriding team ownership or scoring individuals.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path


def percentile(values: list[float], pct: float) -> float:
    """Compute linear-interpolated percentile (0-100) on a non-empty list."""
    if not values:
        return 0.0
    ordered = sorted(values)
    k = (len(ordered) - 1) * (pct / 100.0)
    low = math.floor(k)
    high = math.ceil(k)
    if low == high:
        return float(ordered[int(k)])
    return ordered[low] + (ordered[high] - ordered[low]) * (k - low)


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def run_monte_carlo_sprints(
    sprint_throughputs: list[int],
    backlog_size: int,
    trials: int,
    seed: int,
) -> tuple[dict[int, int], dict[int, int]]:
    """
    Returns:
      - capacity_percentiles: how many items fit in 1 sprint at confidence P50/P70/P85/P95
      - sprints_needed_percentiles: how many sprints to finish `backlog_size` items at P50/P70/P85/P95
    """
    rng = random.Random(seed)
    one_sprint_samples: list[int] = []
    sprints_needed_samples: list[int] = []

    for _ in range(trials):
        one_sprint_samples.append(rng.choice(sprint_throughputs))

        remaining = backlog_size
        sprints = 0
        while remaining > 0:
            remaining -= rng.choice(sprint_throughputs)
            sprints += 1
        sprints_needed_samples.append(sprints)

    # For 1-sprint capacity, 85% confidence means "at least X items in 85% of runs" -> 15th percentile.
    capacity_percentiles = {
        50: int(round(percentile([float(x) for x in one_sprint_samples], 50))),
        70: int(round(percentile([float(x) for x in one_sprint_samples], 30))),
        85: int(round(percentile([float(x) for x in one_sprint_samples], 15))),
        95: int(round(percentile([float(x) for x in one_sprint_samples], 5))),
    }

    # For sprints needed, 85% confidence means "finished within X sprints in 85% of runs" -> 85th percentile.
    sprints_needed_percentiles = {
        50: int(math.ceil(percentile([float(x) for x in sprints_needed_samples], 50))),
        70: int(math.ceil(percentile([float(x) for x in sprints_needed_samples], 70))),
        85: int(math.ceil(percentile([float(x) for x in sprints_needed_samples], 85))),
        95: int(math.ceil(percentile([float(x) for x in sprints_needed_samples], 95))),
    }
    return capacity_percentiles, sprints_needed_percentiles


def analyze(history_path: Path, candidate_path: Path, trials: int, seed: int) -> str:
    history = load_csv(history_path)
    candidates = load_csv(candidate_path)

    sprint_counts = Counter(row["sprint"] for row in history)
    sprint_throughputs = list(sprint_counts.values())

    cat_cycles: dict[str, list[float]] = defaultdict(list)
    cat_scope_changes: dict[str, list[bool]] = defaultdict(list)
    sp_cycles: dict[int, list[float]] = defaultdict(list)

    for row in history:
        cat = row["category"].strip()
        sp = int(row["story_points"])
        ct = float(row["cycle_time_days"])
        changed = row.get("scope_changed", "no").strip().lower() == "yes"
        cat_cycles[cat].append(ct)
        cat_scope_changes[cat].append(changed)
        sp_cycles[sp].append(ct)

    all_cycles = [float(row["cycle_time_days"]) for row in history]
    overall_p85_ct = percentile(all_cycles, 85)

    cap_pct, sprints_pct = run_monte_carlo_sprints(
        sprint_throughputs=sprint_throughputs,
        backlog_size=len(candidates),
        trials=trials,
        seed=seed,
    )

    lines: list[str] = []
    lines.append("# Sprint Planning: Monte Carlo Forecast & Explainable Second Opinion")
    lines.append("")
    lines.append(
        f"Historical sample: **{len(history)} completed items** across **{len(sprint_counts)} sprints** "
        f"(throughput range: {min(sprint_throughputs)}–{max(sprint_throughputs)} items/sprint; "
        f"overall P85 cycle time: {overall_p85_ct:.1f} days)."
    )
    lines.append("")
    lines.append(f"## 1. Monte Carlo Throughput Forecast ({trials:,} simulations)")
    lines.append("")
    lines.append("| Confidence | 1-Sprint Capacity (items) | Sprints Needed for Candidate Load |")
    lines.append("|---|---|---|")
    for conf in (50, 70, 85, 95):
        lines.append(f"| {conf}% | >= {cap_pct[conf]} items | <= {sprints_pct[conf]} sprint(s) |")

    lines.append("")
    planned_count = len(candidates)
    if planned_count > cap_pct[85]:
        lines.append(
            f"> **Commitment check:** Candidate load is **{planned_count} items**, which exceeds the **85% confidence "
            f"capacity ({cap_pct[85]} items/sprint)**. Consider marking {planned_count - cap_pct[85]} item(s) as explicit stretch scope."
        )
    else:
        lines.append(
            f"> **Commitment check:** Candidate load (**{planned_count} items**) fits within the 85% confidence capacity "
            f"({cap_pct[85]} items/sprint)."
        )

    lines.append("")
    lines.append("## 2. Historical Category Baseline (Cycle Time & Scope Creep)")
    lines.append("")
    lines.append("| Category | Count | Median Cycle Time | P85 Cycle Time | Scope-Change Rate |")
    lines.append("|---|---|---|---|---|")
    for cat in sorted(cat_cycles):
        cts = cat_cycles[cat]
        sc_rate = (sum(cat_scope_changes[cat]) / len(cat_scope_changes[cat])) * 100.0
        lines.append(
            f"| `{cat}` | {len(cts)} | {statistics.median(cts):.1f}d | {percentile(cts, 85):.1f}d | {sc_rate:.0f}% |"
        )

    lines.append("")
    lines.append("## 3. Explainable Second Opinion (Placed Alongside Team Estimates)")
    lines.append("")
    lines.append("| Issue | Category | Team Est. | Risk | Explainable Evidence | Planning Question |")
    lines.append("|---|---|---|---|---|---|")

    flagged_high = 0
    for item in candidates:
        key = item["issue_key"]
        cat = item["category"].strip()
        sp = int(item["team_estimate_sp"])
        ext_dep = item.get("external_dependency", "no").strip().lower() == "yes"

        cat_cts = cat_cycles.get(cat, all_cycles)
        cat_med = statistics.median(cat_cts)
        cat_p85 = percentile(cat_cts, 85)
        sc_list = cat_scope_changes.get(cat, [])
        sc_rate = (sum(sc_list) / len(sc_list) * 100.0) if sc_list else 0.0
        sp_med = statistics.median(sp_cycles[sp]) if sp_cycles.get(sp) else statistics.median(all_cycles)

        reasons: list[str] = []
        risk = "Low"

        if sp >= 8:
            risk = "High"
            reasons.append(f"Oversized story ({sp} SP; historical {sp} SP median is {sp_med:.1f}d)")
        if cat_p85 > 8.0:
            risk = "High"
            reasons.append(f"`{cat}` P85 cycle time is {cat_p85:.1f}d (median {cat_med:.1f}d)")
        if sc_rate >= 40.0:
            risk = "High" if (ext_dep or sp <= 3) else ("Medium" if risk == "Low" else risk)
            reasons.append(f"`{cat}` scope-change rate is {sc_rate:.0f}%")
        if ext_dep and sp <= 3:
            risk = "High"
            reasons.append("External dependency paired with small team estimate (<= 3 SP)")
        elif ext_dep and risk == "Low":
            risk = "Medium"
            reasons.append("External dependency introduces wait-time variance")

        if not reasons:
            reasons.append(f"`{cat}` median {cat_med:.1f}d (P85 {cat_p85:.1f}d), {sc_rate:.0f}% scope-change rate")

        if risk == "High":
            flagged_high += 1
            if sp >= 8:
                question = "Can we slice this oversized story vertically into 2–3 independently testable increments?"
            else:
                question = "Should we split discovery/contract verification into a smaller slice before committing?"
        elif risk == "Medium":
            question = "Is the external dependency unblocked before Sprint Day 1?"
        else:
            question = "Looks aligned with history — confirm acceptance criteria only."

        lines.append(
            f"| {key} | `{cat}` | {sp} SP | **{risk}** | {'; '.join(reasons)} | {question} |"
        )

    lines.append("")
    lines.append("## 4. Human-in-the-Loop & Bias Check")
    lines.append("")
    lines.append(
        f"- **Team owns the final call:** {flagged_high} item(s) triggered High-risk flags as a *second opinion* "
        "to spark conversation — never to overwrite the team's estimates."
    )
    lines.append(
        "- **Confirmation-bias check:** Before splitting or downgrading any flagged story, ask the developers "
        "what has *changed* since the last sprint (e.g., reusable integration adapter already built)."
    )
    lines.append(
        "- **Privacy & governance boundary:** Zero assignee names or chat sentiment metrics are used; all signals "
        "are strictly work-item flow metrics."
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Run Monte Carlo sprint forecast and explainable Second Opinion on Jira CSV exports."
    )
    parser.add_argument(
        "--history",
        type=Path,
        default=base_dir / "sample_jira_history.csv",
        help="Path to historical completed issues CSV.",
    )
    parser.add_argument(
        "--candidates",
        type=Path,
        default=base_dir / "candidate_sprint_7.csv",
        help="Path to upcoming sprint candidate issues CSV.",
    )
    parser.add_argument(
        "--trials",
        type=int,
        default=10_000,
        help="Number of Monte Carlo simulation runs (default: 10000).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible demo output (default: 42).",
    )
    args = parser.parse_args()
    print(analyze(args.history, args.candidates, args.trials, args.seed))


if __name__ == "__main__":
    main()
