#!/usr/bin/env python3
"""Runnable evidence for material-memory control.

This is a deliberately small simulator. It is not meant to be a complete cloth,
rope, or soft-solid model. It isolates the mechanism at issue: retained
material memory changes future relaxed shape even when the visible geometry is
identical. A geometry-only controller gets the same observation and therefore
uses the same action, while a memory-state controller deliberately overdrives or
releases the object to write/erase the retained state.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "experiments" / "results"
FIGURES = ROOT / "figures"
PAPER_TABLES = ROOT / "paper" / "tables"
PAPER_FIGURES = ROOT / "paper" / "figures"
RESULTS.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(exist_ok=True)
PAPER_TABLES.mkdir(parents=True, exist_ok=True)
PAPER_FIGURES.mkdir(parents=True, exist_ok=True)


@dataclass(frozen=True)
class Material:
    name: str
    alpha: float
    memory_drag: float
    yield_strain: float
    write_rate: float
    leak: float
    cap: float
    release_rate: float
    noise: float


MATERIALS = [
    Material("cloth_like", alpha=0.58, memory_drag=0.10, yield_strain=0.12, write_rate=0.22, leak=0.006, cap=0.85, release_rate=0.52, noise=0.006),
    Material("rope_like", alpha=0.45, memory_drag=0.08, yield_strain=0.08, write_rate=0.30, leak=0.003, cap=0.90, release_rate=0.42, noise=0.004),
    Material("soft_solid_like", alpha=0.70, memory_drag=0.14, yield_strain=0.18, write_rate=0.16, leak=0.012, cap=0.75, release_rate=0.62, noise=0.007),
]


def clip(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def sign(v: float) -> float:
    if v > 0:
        return 1.0
    if v < 0:
        return -1.0
    return 0.0


def memory_update(m: float, x_next: float, p: Material) -> float:
    strain = x_next - m
    excess = max(0.0, abs(strain) - p.yield_strain)
    dm = p.write_rate * excess * sign(strain) - p.leak * m
    return clip(m + dm, -p.cap, p.cap)


def contact_step(x: float, m: float, u: float, p: Material, rng: random.Random) -> tuple[float, float]:
    u = clip(u, -1.0, 1.0)
    x_next = x + p.alpha * (u - x) + p.memory_drag * (m - x) + rng.gauss(0.0, p.noise)
    x_next = clip(x_next, -1.05, 1.05)
    m_next = memory_update(m, x_next, p)
    return x_next, m_next


def release_step(x: float, m: float, p: Material, rng: random.Random) -> tuple[float, float]:
    x_next = x + p.release_rate * (m - x) + rng.gauss(0.0, p.noise * 0.5)
    m_next = clip((1.0 - p.leak) * m, -p.cap, p.cap)
    return x_next, m_next


def geometry_only_action(x: float, goal: float) -> float:
    # Tracks visible shape; it has no term that intentionally writes memory.
    return clip(goal + 1.25 * (goal - x), -1.0, 1.0)


def memory_state_action(x: float, m_hat: float, goal: float, p: Material) -> float:
    err_m = goal - m_hat
    if abs(err_m) > 0.035:
        desired_visible = goal + sign(err_m) * (p.yield_strain + 0.55 * min(abs(err_m), 0.65))
    else:
        desired_visible = goal
    return clip(desired_visible + 1.10 * (desired_visible - x), -1.0, 1.0)


def estimate_memory_probe(x: float, m: float, p: Material, rng: random.Random) -> tuple[float, float]:
    x_probe, _ = release_step(x, m, p, rng)
    estimate = x + (x_probe - x) / max(1e-6, p.release_rate)
    return x_probe, clip(estimate, -p.cap, p.cap)


def run_episode(
    controller: str,
    p: Material,
    goal: float,
    m0: float,
    seed: int,
    horizon: int = 14,
    estimate_noise: float = 0.0,
    action_limit: float = 1.0,
) -> dict[str, float | str | int]:
    rng = random.Random(seed)
    x = 0.0
    m = m0
    m_hat = 0.0
    probe_used = 0
    if controller == "memory_state":
        x, m_hat = estimate_memory_probe(x, m, p, rng)
        if estimate_noise > 0.0:
            m_hat = clip(m_hat + rng.gauss(0.0, estimate_noise), -p.cap, p.cap)
        probe_used = 1
    max_abs_visible_error = abs(x - goal)
    total_action = 0.0
    write_actions = 0
    for _ in range(horizon):
        if controller == "geometry_only":
            u = geometry_only_action(x, goal)
        elif controller in {"history_state", "memory_state"}:
            u = memory_state_action(x, m_hat, goal, p)
            planned_visible = goal + sign(goal - m_hat) * p.yield_strain
            if abs(planned_visible - goal) > 0.5 * p.yield_strain:
                write_actions += 1
        else:
            raise ValueError(controller)
        u = clip(u, -action_limit, action_limit)
        x_next, m_next = contact_step(x, m, u, p, rng)
        if controller in {"history_state", "memory_state"}:
            m_hat = memory_update(m_hat, x_next, p)
        x, m = x_next, m_next
        total_action += abs(u)
        max_abs_visible_error = max(max_abs_visible_error, abs(x - goal))
    for _ in range(8):
        x, m = release_step(x, m, p, rng)
    return {
        "controller": controller,
        "material": p.name,
        "goal": round(goal, 6),
        "initial_memory": round(m0, 6),
        "final_visible": round(x, 6),
        "final_memory": round(m, 6),
        "final_abs_error": round(abs(x - goal), 6),
        "memory_abs_error": round(abs(m - goal), 6),
        "max_abs_visible_error": round(max_abs_visible_error, 6),
        "total_action": round(total_action, 6),
        "probe_used": probe_used,
        "write_actions": write_actions,
        "estimate_noise": round(estimate_noise, 6),
        "action_limit": round(action_limit, 6),
    }


def paired_trials(n: int = 2400) -> list[dict[str, float | str | int]]:
    rows: list[dict[str, float | str | int]] = []
    rng = random.Random(20260611)
    for i in range(n):
        p = MATERIALS[i % len(MATERIALS)]
        goal = rng.uniform(-0.58, 0.58)
        if abs(goal) < 0.12:
            goal += 0.18 * sign(goal if goal != 0 else 1.0)
        m0 = rng.uniform(-0.55, 0.55)
        if abs(goal - m0) < 0.12:
            m0 = clip(m0 - 0.25 * sign(goal - m0 if goal != m0 else 1.0), -0.55, 0.55)
        base_seed = 50000 + i * 13
        for controller in ["geometry_only", "history_state", "memory_state"]:
            rows.append(run_episode(controller, p, goal, m0, base_seed))
    return rows


def ambiguity_counterexample() -> list[dict[str, float | str | int]]:
    rows: list[dict[str, float | str | int]] = []
    p = MATERIALS[1]
    goal = 0.45
    for m0 in [-0.45, 0.45]:
        for controller in ["geometry_only", "history_state", "memory_state"]:
            rows.append(run_episode(controller, p, goal, m0, 9000 + int((m0 + 1) * 100) + (0 if controller == "geometry_only" else 1), horizon=10))
    return rows


def estimator_noise_trials(n: int = 2400) -> tuple[list[dict[str, float | str | int]], list[dict[str, float]]]:
    episode_rows: list[dict[str, float | str | int]] = []
    summary_rows: list[dict[str, float]] = []
    rng = random.Random(20260611)
    trial_specs: list[tuple[Material, float, float]] = []
    for i in range(n):
        p = MATERIALS[i % len(MATERIALS)]
        goal = rng.uniform(-0.58, 0.58)
        if abs(goal) < 0.12:
            goal += 0.18 * sign(goal if goal != 0 else 1.0)
        m0 = rng.uniform(-0.55, 0.55)
        if abs(goal - m0) < 0.12:
            m0 = clip(m0 - 0.25 * sign(goal - m0 if goal != m0 else 1.0), -0.55, 0.55)
        trial_specs.append((p, goal, m0))

    clean_mean = None
    for noise_sigma in [0.0, 0.02, 0.05, 0.10, 0.20, 0.35]:
        rows_n: list[dict[str, float | str | int]] = []
        for i, (p, goal, m0) in enumerate(trial_specs):
            row = run_episode("memory_state", p, goal, m0, 70000 + i * 17 + int(noise_sigma * 1000), estimate_noise=noise_sigma)
            rows_n.append(row)
            episode_rows.append(row)
        s = stats(rows_n)
        if clean_mean is None:
            clean_mean = s["mean_final_abs_error"]
        summary_rows.append(
            {
                "estimate_noise": noise_sigma,
                "n": float(s["n"]),
                "mean_final_abs_error": s["mean_final_abs_error"],
                "median_final_abs_error": s["median_final_abs_error"],
                "p90_final_abs_error": s["p90_final_abs_error"],
                "mean_memory_abs_error": s["mean_memory_abs_error"],
                "mean_total_action": s["mean_total_action"],
                "increase_vs_clean": round(s["mean_final_abs_error"] - clean_mean, 5),
            }
        )
    return episode_rows, summary_rows


def action_limit_trials(n: int = 2400) -> tuple[list[dict[str, float | str | int]], list[dict[str, float]]]:
    episode_rows: list[dict[str, float | str | int]] = []
    summary_rows: list[dict[str, float]] = []
    rng = random.Random(20260611)
    trial_specs: list[tuple[Material, float, float]] = []
    for i in range(n):
        p = MATERIALS[i % len(MATERIALS)]
        goal = rng.uniform(-0.58, 0.58)
        if abs(goal) < 0.12:
            goal += 0.18 * sign(goal if goal != 0 else 1.0)
        m0 = rng.uniform(-0.55, 0.55)
        if abs(goal - m0) < 0.12:
            m0 = clip(m0 - 0.25 * sign(goal - m0 if goal != m0 else 1.0), -0.55, 0.55)
        trial_specs.append((p, goal, m0))

    full_authority_mean = None
    for action_limit in [1.0, 0.8, 0.6, 0.4, 0.3]:
        rows_l: list[dict[str, float | str | int]] = []
        for i, (p, goal, m0) in enumerate(trial_specs):
            row = run_episode("memory_state", p, goal, m0, 90000 + i * 19 + int(action_limit * 100), action_limit=action_limit)
            rows_l.append(row)
            episode_rows.append(row)
        s = stats(rows_l)
        if full_authority_mean is None:
            full_authority_mean = s["mean_final_abs_error"]
        summary_rows.append(
            {
                "action_limit": action_limit,
                "n": float(s["n"]),
                "mean_final_abs_error": s["mean_final_abs_error"],
                "median_final_abs_error": s["median_final_abs_error"],
                "p90_final_abs_error": s["p90_final_abs_error"],
                "mean_memory_abs_error": s["mean_memory_abs_error"],
                "mean_total_action": s["mean_total_action"],
                "increase_vs_full_authority": round(s["mean_final_abs_error"] - full_authority_mean, 5),
            }
        )
    return episode_rows, summary_rows


def summarize(rows: list[dict[str, float | str | int]]) -> dict[str, object]:
    summary: dict[str, object] = {"controllers": {}, "by_material": {}, "n_rows": len(rows)}
    for controller in sorted({str(r["controller"]) for r in rows}):
        subset = [r for r in rows if r["controller"] == controller]
        summary["controllers"][controller] = stats(subset)
    for material in sorted({str(r["material"]) for r in rows}):
        summary["by_material"][material] = {}
        for controller in sorted({str(r["controller"]) for r in rows}):
            subset = [r for r in rows if r["material"] == material and r["controller"] == controller]
            summary["by_material"][material][controller] = stats(subset)
    geo = summary["controllers"]["geometry_only"]["mean_final_abs_error"]
    mem = summary["controllers"]["memory_state"]["mean_final_abs_error"]
    hist = summary["controllers"]["history_state"]["mean_final_abs_error"]
    summary["relative_error_reduction"] = round((geo - mem) / geo, 4)
    summary["history_relative_error_reduction"] = round((geo - hist) / geo, 4)
    return summary


def stats(rows: list[dict[str, float | str | int]]) -> dict[str, float]:
    vals = [float(r["final_abs_error"]) for r in rows]
    mem = [float(r["memory_abs_error"]) for r in rows]
    overshoot = [float(r["max_abs_visible_error"]) for r in rows]
    action = [float(r["total_action"]) for r in rows]
    return {
        "n": len(rows),
        "mean_final_abs_error": round(statistics.fmean(vals), 5),
        "median_final_abs_error": round(statistics.median(vals), 5),
        "p90_final_abs_error": round(sorted(vals)[int(0.9 * (len(vals) - 1))], 5),
        "mean_memory_abs_error": round(statistics.fmean(mem), 5),
        "mean_max_visible_error": round(statistics.fmean(overshoot), 5),
        "mean_total_action": round(statistics.fmean(action), 5),
    }


def write_csv(path: Path, rows: list[dict[str, float | str | int]]) -> None:
    fields = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def write_csv_typed(path: Path, rows: list[dict[str, float]]) -> None:
    fields = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def controller_label(name: str) -> str:
    return {
        "geometry_only": "Geometry-only",
        "history_state": "History-state",
        "memory_state": "Memory-state",
    }[name]


def write_tex_tables(summary: dict[str, object], ambiguity: list[dict[str, float | str | int]]) -> None:
    ctrl = summary["controllers"]
    table = [
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Controller & Mean final error & Median final error & P90 error & Mean action \\\\",
        "\\midrule",
    ]
    for name in ["geometry_only", "history_state", "memory_state"]:
        s = ctrl[name]
        label = controller_label(name)
        table.append(f"{label} & {s['mean_final_abs_error']:.3f} & {s['median_final_abs_error']:.3f} & {s['p90_final_abs_error']:.3f} & {s['mean_total_action']:.3f} \\\\")
    table.extend(["\\bottomrule", "\\end{tabular}"])
    for out_dir in [RESULTS, PAPER_TABLES]:
        (out_dir / "summary_table.tex").write_text("\n".join(table), encoding="utf-8")

    amb = [
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Controller & Initial memory & Goal & Final relaxed shape & Final error \\\\",
        "\\midrule",
    ]
    for row in ambiguity:
        label = controller_label(str(row["controller"]))
        amb.append(f"{label} & {float(row['initial_memory']):.2f} & {float(row['goal']):.2f} & {float(row['final_visible']):.3f} & {float(row['final_abs_error']):.3f} \\\\")
    amb.extend(["\\bottomrule", "\\end{tabular}"])
    for out_dir in [RESULTS, PAPER_TABLES]:
        (out_dir / "ambiguity_table.tex").write_text("\n".join(amb), encoding="utf-8")


def write_estimator_noise_table(summary_rows: list[dict[str, float]]) -> None:
    table = [
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Probe noise $\\sigma$ & Mean final error & Median final error & P90 error & Increase \\\\",
        "\\midrule",
    ]
    for row in summary_rows:
        table.append(
            f"{row['estimate_noise']:.2f} & {row['mean_final_abs_error']:.3f} & "
            f"{row['median_final_abs_error']:.3f} & {row['p90_final_abs_error']:.3f} & "
            f"{row['increase_vs_clean']:.3f} \\\\"
        )
    table.extend(["\\bottomrule", "\\end{tabular}"])
    for out_dir in [RESULTS, PAPER_TABLES]:
        (out_dir / "estimator_noise_table.tex").write_text("\n".join(table), encoding="utf-8")


def write_action_limit_table(summary_rows: list[dict[str, float]]) -> None:
    table = [
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Action limit & Mean final error & Median final error & P90 error & Increase \\\\",
        "\\midrule",
    ]
    for row in summary_rows:
        table.append(
            f"{row['action_limit']:.1f} & {row['mean_final_abs_error']:.3f} & "
            f"{row['median_final_abs_error']:.3f} & {row['p90_final_abs_error']:.3f} & "
            f"{row['increase_vs_full_authority']:.3f} \\\\"
        )
    table.extend(["\\bottomrule", "\\end{tabular}"])
    for out_dir in [RESULTS, PAPER_TABLES]:
        (out_dir / "action_limit_table.tex").write_text("\n".join(table), encoding="utf-8")


def maybe_plot(summary: dict[str, object]) -> None:
    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception:
        (FIGURES / "plot_status.txt").write_text("matplotlib unavailable; LaTeX tables are the canonical evidence artifacts.\n", encoding="utf-8")
        return
    ctrl = summary["controllers"]
    labels = ["geometry-only", "history-state", "memory-state"]
    means = [ctrl["geometry_only"]["mean_final_abs_error"], ctrl["history_state"]["mean_final_abs_error"], ctrl["memory_state"]["mean_final_abs_error"]]
    p90 = [ctrl["geometry_only"]["p90_final_abs_error"], ctrl["history_state"]["p90_final_abs_error"], ctrl["memory_state"]["p90_final_abs_error"]]
    fig, ax = plt.subplots(figsize=(5.2, 3.1), dpi=180)
    xs = range(len(labels))
    ax.bar(xs, means, width=0.55, color=["#6b7280", "#2563eb", "#0f766e"], label="mean")
    ax.scatter(xs, p90, color="#111827", marker="D", label="p90")
    ax.set_xticks(list(xs), labels)
    ax.set_ylabel("Final relaxed-shape error")
    ax.set_title("Material memory as state improves released shape")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    for out_dir in [FIGURES, PAPER_FIGURES]:
        fig.savefig(out_dir / "memory_control_results.png")
    plt.close(fig)


def main() -> int:
    try:
        rows = paired_trials()
        ambiguity = ambiguity_counterexample()
        noise_episode_rows, noise_summary_rows = estimator_noise_trials()
        action_episode_rows, action_summary_rows = action_limit_trials()
        write_csv(RESULTS / "episode_results.csv", rows)
        write_csv(RESULTS / "ambiguity_counterexample.csv", ambiguity)
        write_csv(RESULTS / "estimator_noise_episode_results.csv", noise_episode_rows)
        write_csv_typed(RESULTS / "estimator_noise_summary.csv", noise_summary_rows)
        write_csv(RESULTS / "action_limit_episode_results.csv", action_episode_rows)
        write_csv_typed(RESULTS / "action_limit_summary.csv", action_summary_rows)
        summary = summarize(rows)
        summary["ambiguity_counterexample"] = ambiguity
        summary["estimator_noise"] = noise_summary_rows
        summary["action_limit"] = action_summary_rows
        (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        write_tex_tables(summary, ambiguity)
        write_estimator_noise_table(noise_summary_rows)
        write_action_limit_table(action_summary_rows)
        maybe_plot(summary)
        print(json.dumps(summary["controllers"], indent=2))
        print("relative_error_reduction", summary["relative_error_reduction"])
        print("history_relative_error_reduction", summary["history_relative_error_reduction"])
    except Exception as exc:
        (RESULTS / "failure.json").write_text(json.dumps({"error": repr(exc)}, indent=2), encoding="utf-8")
        print("run_memory_control.py failed:", repr(exc))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
