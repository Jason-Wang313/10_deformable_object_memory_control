#!/usr/bin/env python3
"""Full-scale deterministic evidence for Paper 10.

The simulator is still intentionally lightweight: it isolates material-memory
state aliasing rather than pretending to be a cloth or tissue engine.  The final
pass broadens the stress tests around profiles, controller assumptions, probe
quality, action authority, reset carryover, spatial memory, and ablations.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "results" / "full_scale"
PAPER_TABLES = ROOT / "paper" / "tables"
PAPER_FIGURES = ROOT / "paper" / "figures"
DOCS = ROOT / "docs"
for path in [OUT, PAPER_TABLES, PAPER_FIGURES, DOCS]:
    path.mkdir(parents=True, exist_ok=True)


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
    damage_threshold: float
    damage_rate: float
    creep: float


@dataclass(frozen=True)
class Profile:
    name: str
    memory_scale: float
    goal_scale: float
    leak_mult: float
    write_mult: float
    noise_mult: float
    action_limit: float
    damage_threshold_mult: float
    description: str


MATERIALS = [
    Material("cloth_like", 0.58, 0.10, 0.12, 0.22, 0.006, 0.85, 0.52, 0.006, 0.92, 0.09, 0.002),
    Material("rope_like", 0.45, 0.08, 0.08, 0.30, 0.003, 0.90, 0.42, 0.004, 0.96, 0.06, 0.001),
    Material("soft_solid_like", 0.70, 0.14, 0.18, 0.16, 0.012, 0.75, 0.62, 0.007, 0.86, 0.12, 0.003),
    Material("viscoelastic_tape_like", 0.50, 0.18, 0.10, 0.26, 0.018, 0.80, 0.55, 0.005, 0.78, 0.11, 0.006),
    Material("plastic_strip_like", 0.64, 0.16, 0.22, 0.11, 0.002, 0.95, 0.38, 0.004, 0.70, 0.18, 0.010),
]

PROFILES = [
    Profile("balanced", 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, "mixed memory and target magnitudes"),
    Profile("high_memory", 1.35, 1.0, 0.75, 1.20, 1.0, 1.0, 1.0, "large retained memory and slower natural erasure"),
    Profile("fast_leak", 0.95, 1.0, 2.50, 0.85, 1.0, 1.0, 1.0, "memory decays quickly during the manipulation"),
    Profile("fragile_limited", 1.15, 1.0, 1.0, 1.0, 1.0, 0.62, 0.70, "safe action authority is capped"),
    Profile("geometry_ambiguous", 1.45, 0.85, 0.85, 1.15, 1.0, 1.0, 1.0, "identical visible geometry hides stronger memory"),
]

CONTROLLERS = [
    "geometry_only",
    "reset_zero_memory",
    "history_state",
    "fixed_overdrive",
    "release_probe_memory",
    "oracle_memory",
]


def clip(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def sign(v: float) -> float:
    if v > 0:
        return 1.0
    if v < 0:
        return -1.0
    return 0.0


def mean(vals: Iterable[float]) -> float:
    vals = list(vals)
    return statistics.fmean(vals) if vals else 0.0


def pquantile(vals: list[float], q: float) -> float:
    if not vals:
        return 0.0
    vals = sorted(vals)
    idx = min(len(vals) - 1, max(0, int(q * (len(vals) - 1))))
    return vals[idx]


def profiled_material(p: Material, profile: Profile) -> Material:
    return replace(
        p,
        leak=p.leak * profile.leak_mult,
        write_rate=p.write_rate * profile.write_mult,
        noise=p.noise * profile.noise_mult,
        damage_threshold=p.damage_threshold * profile.damage_threshold_mult,
    )


def memory_update(m: float, x_next: float, p: Material, u: float) -> float:
    strain = x_next - m
    excess = max(0.0, abs(strain) - p.yield_strain)
    dm = p.write_rate * excess * sign(strain) - p.leak * m + p.creep * sign(u) * min(abs(u), 1.0)
    return clip(m + dm, -p.cap, p.cap)


def contact_step(x: float, m: float, u: float, p: Material, rng: random.Random) -> tuple[float, float]:
    u = clip(u, -1.0, 1.0)
    x_next = x + p.alpha * (u - x) + p.memory_drag * (m - x) + rng.gauss(0.0, p.noise)
    x_next = clip(x_next, -1.10, 1.10)
    return x_next, memory_update(m, x_next, p, u)


def release_step(x: float, m: float, p: Material, rng: random.Random) -> tuple[float, float]:
    x_next = x + p.release_rate * (m - x) + rng.gauss(0.0, p.noise * 0.5)
    m_next = clip((1.0 - p.leak) * m, -p.cap, p.cap)
    return x_next, m_next


def estimate_memory(
    x: float,
    m: float,
    p: Material,
    rng: random.Random,
    noise: float,
    bias: float,
    dropout: float,
    calibration_scale: float,
) -> tuple[float, float, int]:
    if rng.random() < dropout:
        return x, 0.0, 0
    x_probe, m_probe = release_step(x, m, p, rng)
    denom = max(1e-6, p.release_rate * calibration_scale)
    estimate = x + (x_probe - x) / denom
    estimate = clip(estimate + bias + rng.gauss(0.0, noise), -p.cap, p.cap)
    return x_probe, estimate, 1


def geometry_action(x: float, goal: float) -> float:
    return clip(goal + 1.25 * (goal - x), -1.0, 1.0)


def fixed_overdrive_action(x: float, goal: float, p: Material) -> float:
    desired = goal + sign(goal) * (p.yield_strain + 0.22)
    return clip(desired + 0.85 * (desired - x), -1.0, 1.0)


def memory_action(
    x: float,
    m_hat: float,
    goal: float,
    p_model: Material,
    write_allowed: bool = True,
    damage_guard: float | None = None,
) -> tuple[float, int]:
    err_m = goal - m_hat
    writing = int(abs(err_m) > 0.035 and write_allowed)
    if writing:
        desired = goal + sign(err_m) * (p_model.yield_strain + 0.55 * min(abs(err_m), 0.70))
    else:
        desired = goal
    if damage_guard is not None:
        desired = clip(desired, goal - damage_guard, goal + damage_guard)
    return clip(desired + 1.10 * (desired - x), -1.0, 1.0), writing


def update_m_hat(m_hat: float, x_next: float, p_model: Material, u: float, controller: str) -> float:
    if controller in {"history_state", "release_probe_memory", "oracle_memory", "reset_zero_memory"}:
        return memory_update(m_hat, x_next, p_model, u)
    return m_hat


def run_scalar_episode(
    controller: str,
    p_base: Material,
    profile: Profile,
    goal: float,
    m0: float,
    seed: int,
    horizon: int = 16,
    estimate_noise: float = 0.0,
    estimate_bias: float = 0.0,
    dropout: float = 0.0,
    calibration_scale: float = 1.0,
    action_limit: float | None = None,
    write_budget: int = 999,
    damage_guard: float | None = None,
    model_variant: str = "matched",
) -> dict[str, float | str | int]:
    p = profiled_material(p_base, profile)
    p_model = p
    if model_variant == "low_yield_model":
        p_model = replace(p, yield_strain=p.yield_strain * 0.55)
    elif model_variant == "high_yield_model":
        p_model = replace(p, yield_strain=p.yield_strain * 1.55)
    elif model_variant == "wrong_leak_model":
        p_model = replace(p, leak=p.leak * 0.25)

    rng = random.Random(seed)
    x = 0.0
    m = clip(m0, -p.cap, p.cap)
    m_hat = 0.0
    probe_count = 0
    if controller == "release_probe_memory":
        x, m_hat, probe_count = estimate_memory(x, m, p, rng, estimate_noise, estimate_bias, dropout, calibration_scale)
    elif controller == "oracle_memory":
        m_hat = m
    elif controller == "probe_shape_only":
        x, _, probe_count = estimate_memory(x, m, p, rng, estimate_noise, estimate_bias, dropout, calibration_scale)

    limit = profile.action_limit if action_limit is None else min(profile.action_limit, action_limit)
    total_action = 0.0
    damage = 0.0
    write_steps = 0
    max_visible_error = abs(x - goal)

    for _ in range(horizon):
        writing = 0
        if controller == "geometry_only":
            u = geometry_action(x, goal)
        elif controller == "reset_zero_memory":
            u, writing = memory_action(x, 0.0, goal, p_model, write_steps < write_budget, damage_guard)
        elif controller == "history_state":
            u, writing = memory_action(x, m_hat, goal, p_model, write_steps < write_budget, damage_guard)
        elif controller == "fixed_overdrive":
            u = fixed_overdrive_action(x, goal, p_model)
        elif controller in {"release_probe_memory", "oracle_memory"}:
            u, writing = memory_action(x, m_hat, goal, p_model, write_steps < write_budget, damage_guard)
        elif controller == "probe_shape_only":
            u = geometry_action(x, goal)
        else:
            raise ValueError(controller)
        u = clip(u, -limit, limit)
        excess = max(0.0, abs(u) - p.damage_threshold)
        damage += p.damage_rate * excess * excess
        x, m = contact_step(x, m, u, p, rng)
        m_hat = update_m_hat(m_hat, x, p_model, u, controller)
        write_steps += writing
        total_action += abs(u)
        max_visible_error = max(max_visible_error, abs(x - goal))

    for _ in range(8):
        x, m = release_step(x, m, p, rng)

    return {
        "suite": "",
        "profile": profile.name,
        "material": p_base.name,
        "controller": controller,
        "model_variant": model_variant,
        "goal": round(goal, 6),
        "initial_memory": round(m0, 6),
        "final_visible": round(x, 6),
        "final_memory": round(m, 6),
        "final_abs_error": round(abs(x - goal), 6),
        "memory_abs_error": round(abs(m - goal), 6),
        "max_abs_visible_error": round(max_visible_error, 6),
        "total_action": round(total_action, 6),
        "damage": round(damage, 6),
        "probe_count": probe_count,
        "write_steps": write_steps,
        "estimate_noise": round(estimate_noise, 6),
        "estimate_bias": round(estimate_bias, 6),
        "dropout": round(dropout, 6),
        "calibration_scale": round(calibration_scale, 6),
        "action_limit": round(limit, 6),
        "horizon": horizon,
        "write_budget": write_budget,
    }


def generate_specs(n: int, profile: Profile, seed: int) -> list[tuple[Material, float, float]]:
    rng = random.Random(seed)
    specs: list[tuple[Material, float, float]] = []
    for i in range(n):
        p = MATERIALS[i % len(MATERIALS)]
        goal = rng.uniform(-0.58, 0.58) * profile.goal_scale
        if abs(goal) < 0.12:
            goal += 0.18 * sign(goal if goal != 0 else 1.0)
        if profile.name == "geometry_ambiguous":
            m0 = -sign(goal) * rng.uniform(0.30, 0.62) * profile.memory_scale
        else:
            m0 = rng.uniform(-0.55, 0.55) * profile.memory_scale
            if abs(goal - m0) < 0.12:
                m0 = clip(m0 - 0.25 * sign(goal - m0 if goal != m0 else 1.0), -0.70, 0.70)
        specs.append((p, clip(goal, -0.72, 0.72), clip(m0, -0.80, 0.80)))
    return specs


def write_rows(path: Path, rows: list[dict[str, float | str | int]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def summarize_rows(rows: list[dict[str, float | str | int]], keys: list[str]) -> list[dict[str, float | str | int]]:
    groups: dict[tuple[str, ...], list[dict[str, float | str | int]]] = {}
    for row in rows:
        groups.setdefault(tuple(str(row[k]) for k in keys), []).append(row)
    summary: list[dict[str, float | str | int]] = []
    for group_key, subset in sorted(groups.items()):
        vals = [float(r["final_abs_error"]) for r in subset]
        mem = [float(r["memory_abs_error"]) for r in subset]
        action = [float(r["total_action"]) for r in subset]
        damage = [float(r["damage"]) for r in subset]
        probes = [float(r["probe_count"]) for r in subset]
        writes = [float(r["write_steps"]) for r in subset]
        record: dict[str, float | str | int] = {key: group_key[i] for i, key in enumerate(keys)}
        record.update(
            {
                "n": len(subset),
                "mean_final_abs_error": round(mean(vals), 5),
                "median_final_abs_error": round(statistics.median(vals), 5),
                "p90_final_abs_error": round(pquantile(vals, 0.90), 5),
                "mean_memory_abs_error": round(mean(mem), 5),
                "mean_total_action": round(mean(action), 5),
                "mean_damage": round(mean(damage), 6),
                "mean_probe_count": round(mean(probes), 3),
                "mean_write_steps": round(mean(writes), 3),
            }
        )
        summary.append(record)
    return summary


def run_main_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    rows: list[dict[str, float | str | int]] = []
    for pidx, profile in enumerate(PROFILES):
        specs = generate_specs(720, profile, 1000 + pidx)
        for i, (mat, goal, m0) in enumerate(specs):
            base_seed = 200000 + pidx * 20000 + i * 17
            for cidx, controller in enumerate(CONTROLLERS):
                row = run_scalar_episode(controller, mat, profile, goal, m0, base_seed + cidx)
                row["suite"] = "main"
                rows.append(row)
    return rows, summarize_rows(rows, ["suite", "profile", "controller"])


def run_aliasing_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    rows: list[dict[str, float | str | int]] = []
    cases = [
        ("sign_memory", 0.45, [-0.50, 0.50]),
        ("branch_memory", -0.42, [-0.52, 0.52]),
        ("creep_bias", 0.34, [-0.62, 0.62]),
        ("near_zero_geometry", 0.22, [-0.55, 0.55]),
    ]
    profile = PROFILES[4]
    for case_idx, (case, goal, memories) in enumerate(cases):
        for mat_idx, mat in enumerate(MATERIALS):
            for memory in memories:
                for cidx, controller in enumerate(["geometry_only", "history_state", "release_probe_memory", "oracle_memory"]):
                    row = run_scalar_episode(controller, mat, profile, goal, memory, 300000 + case_idx * 1000 + mat_idx * 100 + cidx + int((memory + 1) * 10), horizon=12)
                    row["suite"] = "aliasing"
                    row["alias_case"] = case
                    rows.append(row)
    return rows, summarize_rows(rows, ["suite", "alias_case", "controller"])


def run_estimator_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    conditions = [
        ("clean", 0.0, 0.0, 0.0, 1.0),
        ("noise_0.02", 0.02, 0.0, 0.0, 1.0),
        ("noise_0.05", 0.05, 0.0, 0.0, 1.0),
        ("noise_0.10", 0.10, 0.0, 0.0, 1.0),
        ("noise_0.20", 0.20, 0.0, 0.0, 1.0),
        ("noise_0.35", 0.35, 0.0, 0.0, 1.0),
        ("bias_pos_0.10", 0.02, 0.10, 0.0, 1.0),
        ("bias_neg_0.10", 0.02, -0.10, 0.0, 1.0),
        ("dropout_0.10", 0.02, 0.0, 0.10, 1.0),
        ("dropout_0.30", 0.02, 0.0, 0.30, 1.0),
        ("calib_low_0.80", 0.02, 0.0, 0.0, 0.80),
        ("calib_high_1.20", 0.02, 0.0, 0.0, 1.20),
    ]
    profile = PROFILES[0]
    specs = generate_specs(840, profile, 4100)
    rows: list[dict[str, float | str | int]] = []
    for cond_idx, (condition, noise, bias, dropout, calib) in enumerate(conditions):
        for i, (mat, goal, m0) in enumerate(specs):
            row = run_scalar_episode("release_probe_memory", mat, profile, goal, m0, 400000 + cond_idx * 10000 + i, estimate_noise=noise, estimate_bias=bias, dropout=dropout, calibration_scale=calib)
            row["suite"] = "estimator"
            row["condition"] = condition
            rows.append(row)
    return rows, summarize_rows(rows, ["suite", "condition", "controller"])


def run_action_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    profile = PROFILES[3]
    specs = generate_specs(760, profile, 5200)
    limits = [1.0, 0.8, 0.6, 0.5, 0.4, 0.3]
    guards = [("unguarded", None), ("damage_guard_0.22", 0.22)]
    rows: list[dict[str, float | str | int]] = []
    for limit_idx, limit in enumerate(limits):
        for guard_idx, (guard_name, guard) in enumerate(guards):
            for i, (mat, goal, m0) in enumerate(specs):
                row = run_scalar_episode("release_probe_memory", mat, profile, goal, m0, 500000 + limit_idx * 20000 + guard_idx * 8000 + i, action_limit=limit, damage_guard=guard)
                row["suite"] = "action_damage"
                row["condition"] = f"limit_{limit:.1f}_{guard_name}"
                rows.append(row)
    return rows, summarize_rows(rows, ["suite", "condition", "controller"])


def run_horizon_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    profile = PROFILES[0]
    specs = generate_specs(520, profile, 6200)
    horizons = [4, 8, 12, 16, 24]
    budgets = [0, 2, 4, 8, 999]
    rows: list[dict[str, float | str | int]] = []
    for hidx, horizon in enumerate(horizons):
        for bidx, budget in enumerate(budgets):
            for i, (mat, goal, m0) in enumerate(specs):
                row = run_scalar_episode("release_probe_memory", mat, profile, goal, m0, 600000 + hidx * 30000 + bidx * 5000 + i, horizon=horizon, write_budget=budget)
                row["suite"] = "horizon_budget"
                row["condition"] = f"h{horizon}_b{budget if budget != 999 else 'unlimited'}"
                rows.append(row)
    return rows, summarize_rows(rows, ["suite", "condition", "controller"])


def run_reset_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    profile = PROFILES[1]
    controllers = ["geometry_only", "history_state", "release_probe_memory", "oracle_memory"]
    rows: list[dict[str, float | str | int]] = []
    rng = random.Random(7200)
    for seq in range(210):
        mat = MATERIALS[seq % len(MATERIALS)]
        initial_memory = rng.uniform(-0.55, 0.55)
        goals = [rng.uniform(-0.58, 0.58) for _ in range(8)]
        for cidx, controller in enumerate(controllers):
            m_carry = initial_memory
            for step, goal in enumerate(goals):
                if abs(goal) < 0.12:
                    goal += 0.18 * sign(goal if goal else 1.0)
                row = run_scalar_episode(controller, mat, profile, goal, m_carry, 700000 + seq * 1000 + cidx * 100 + step, horizon=14)
                row["suite"] = "reset_carryover"
                row["sequence_id"] = seq
                row["sequence_step"] = step
                row["condition"] = f"step_{step}"
                m_carry = float(row["final_memory"])
                rows.append(row)
    return rows, summarize_rows(rows, ["suite", "condition", "controller"])


def spatial_contact_step(xs: list[float], ms: list[float], us: list[float], p: Material, rng: random.Random) -> tuple[list[float], list[float]]:
    center_x = mean(xs)
    next_xs: list[float] = []
    next_ms: list[float] = []
    for x, m, u in zip(xs, ms, us):
        coupling = 0.06 * (center_x - x)
        x_next = x + p.alpha * (u - x) + p.memory_drag * (m - x) + coupling + rng.gauss(0.0, p.noise)
        x_next = clip(x_next, -1.10, 1.10)
        next_xs.append(x_next)
        next_ms.append(memory_update(m, x_next, p, u))
    return next_xs, next_ms


def spatial_release(xs: list[float], ms: list[float], p: Material, rng: random.Random) -> tuple[list[float], list[float]]:
    next_xs: list[float] = []
    next_ms: list[float] = []
    for x, m in zip(xs, ms):
        next_xs.append(x + p.release_rate * (m - x) + rng.gauss(0.0, p.noise * 0.5))
        next_ms.append(clip((1.0 - p.leak) * m, -p.cap, p.cap))
    return next_xs, next_ms


def run_spatial_episode(controller: str, p_base: Material, goal: list[float], m0: list[float], seed: int, zones: int = 3) -> dict[str, float | str | int]:
    profile = PROFILES[4]
    p = profiled_material(p_base, profile)
    rng = random.Random(seed)
    xs = [0.0 for _ in range(zones)]
    ms = [clip(v, -p.cap, p.cap) for v in m0]
    if controller == "zone_probe_memory":
        m_hat = [clip(v + rng.gauss(0.0, 0.025), -p.cap, p.cap) for v in ms]
        probes = zones
    elif controller == "oracle_zone_memory":
        m_hat = list(ms)
        probes = zones
    else:
        m_hat = [0.0 for _ in range(zones)]
        probes = 0
    total_action = 0.0
    damage = 0.0
    writes = 0
    for _ in range(16):
        us: list[float] = []
        if controller == "aggregate_geometry_only":
            agg_x = mean(xs)
            agg_goal = mean(goal)
            us = [geometry_action(agg_x, agg_goal) for _ in range(zones)]
        else:
            for x, mh, g in zip(xs, m_hat, goal):
                u, w = memory_action(x, mh, g, p, True)
                us.append(u)
                writes += w
        us = [clip(u, -1.0, 1.0) for u in us]
        for u in us:
            total_action += abs(u)
            damage += p.damage_rate * max(0.0, abs(u) - p.damage_threshold) ** 2
        xs, ms = spatial_contact_step(xs, ms, us, p, rng)
        if controller in {"zone_probe_memory", "oracle_zone_memory"}:
            m_hat = [memory_update(mh, x, p, u) for mh, x, u in zip(m_hat, xs, us)]
    for _ in range(8):
        xs, ms = spatial_release(xs, ms, p, rng)
    errors = [abs(x - g) for x, g in zip(xs, goal)]
    return {
        "suite": "spatial_memory",
        "profile": profile.name,
        "material": p_base.name,
        "controller": controller,
        "zones": zones,
        "goal_mean": round(mean(goal), 6),
        "initial_memory_mean": round(mean(m0), 6),
        "final_abs_error": round(mean(errors), 6),
        "p90_zone_error": round(pquantile(errors, 0.90), 6),
        "memory_abs_error": round(mean(abs(m - g) for m, g in zip(ms, goal)), 6),
        "max_abs_visible_error": round(max(errors), 6),
        "total_action": round(total_action, 6),
        "damage": round(damage, 6),
        "probe_count": probes,
        "write_steps": writes,
    }


def run_spatial_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    rng = random.Random(8200)
    rows: list[dict[str, float | str | int]] = []
    controllers = ["aggregate_geometry_only", "zone_probe_memory", "oracle_zone_memory"]
    for i in range(780):
        mat = MATERIALS[i % len(MATERIALS)]
        zones = 3 if i % 2 == 0 else 5
        base_goal = rng.uniform(-0.45, 0.45)
        goal = [clip(base_goal + rng.uniform(-0.18, 0.18), -0.65, 0.65) for _ in range(zones)]
        m0 = [clip(-g + rng.uniform(-0.20, 0.20), -0.75, 0.75) for g in goal]
        for cidx, controller in enumerate(controllers):
            rows.append(run_spatial_episode(controller, mat, goal, m0, 800000 + i * 13 + cidx, zones))
    return rows, summarize_rows(rows, ["suite", "controller"])


def run_ablation_suite() -> tuple[list[dict[str, float | str | int]], list[dict[str, float | str | int]]]:
    profile = PROFILES[0]
    specs = generate_specs(760, profile, 9200)
    variants = [
        ("full_madc", "release_probe_memory", "matched"),
        ("no_probe_history", "history_state", "matched"),
        ("probe_shape_only", "probe_shape_only", "matched"),
        ("low_yield_model", "release_probe_memory", "low_yield_model"),
        ("high_yield_model", "release_probe_memory", "high_yield_model"),
        ("wrong_leak_model", "release_probe_memory", "wrong_leak_model"),
    ]
    rows: list[dict[str, float | str | int]] = []
    for vidx, (condition, controller, model_variant) in enumerate(variants):
        for i, (mat, goal, m0) in enumerate(specs):
            row = run_scalar_episode(controller, mat, profile, goal, m0, 900000 + vidx * 10000 + i, model_variant=model_variant)
            row["suite"] = "ablation"
            row["condition"] = condition
            rows.append(row)
    return rows, summarize_rows(rows, ["suite", "condition", "controller"])


def save_summary_csv(path: Path, rows: list[dict[str, float | str | int]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def lookup(summary: list[dict[str, float | str | int]], **keys: str) -> dict[str, float | str | int]:
    for row in summary:
        if all(str(row.get(k)) == v for k, v in keys.items()):
            return row
    raise KeyError(keys)


def tex_float(row: dict[str, float | str | int], key: str) -> float:
    return float(row[key])


def write_latex_tables(all_summaries: dict[str, list[dict[str, float | str | int]]]) -> None:
    main = [r for r in all_summaries["main"] if r["profile"] == "balanced"]
    order = CONTROLLERS
    labels = {
        "geometry_only": "Geometry-only",
        "reset_zero_memory": "Zero-memory assumption",
        "history_state": "Action-history state",
        "fixed_overdrive": "Fixed overdrive",
        "release_probe_memory": "MADC probe-memory",
        "oracle_memory": "Oracle memory",
    }
    lines = ["\\begin{tabular}{lrrrrr}", "\\toprule", "Controller & Mean err. & Median err. & P90 err. & Damage & Probes \\\\", "\\midrule"]
    for ctrl in order:
        row = next(r for r in main if r["controller"] == ctrl)
        lines.append(
            f"{labels[ctrl]} & {tex_float(row, 'mean_final_abs_error'):.3f} & {tex_float(row, 'median_final_abs_error'):.3f} & "
            f"{tex_float(row, 'p90_final_abs_error'):.3f} & {tex_float(row, 'mean_damage'):.4f} & {tex_float(row, 'mean_probe_count'):.1f} \\\\"
        )
    lines += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "full_scale_main_table.tex").write_text("\n".join(lines), encoding="utf-8")
    (PAPER_TABLES / "full_scale_main_table.tex").write_text("\n".join(lines), encoding="utf-8")

    profile_lines = ["\\begin{tabular}{lrrrr}", "\\toprule", "Profile & Geometry-only & History-state & MADC & Oracle \\\\", "\\midrule"]
    for profile in [p.name for p in PROFILES]:
        vals = {}
        for ctrl in ["geometry_only", "history_state", "release_probe_memory", "oracle_memory"]:
            vals[ctrl] = tex_float(lookup(all_summaries["main"], suite="main", profile=profile, controller=ctrl), "mean_final_abs_error")
        profile_lines.append(f"{profile.replace('_', '-')} & {vals['geometry_only']:.3f} & {vals['history_state']:.3f} & {vals['release_probe_memory']:.3f} & {vals['oracle_memory']:.3f} \\\\")
    profile_lines += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "full_scale_profile_table.tex").write_text("\n".join(profile_lines), encoding="utf-8")
    (PAPER_TABLES / "full_scale_profile_table.tex").write_text("\n".join(profile_lines), encoding="utf-8")

    noise_order = ["clean", "noise_0.10", "noise_0.20", "noise_0.35", "bias_pos_0.10", "dropout_0.30", "calib_low_0.80", "calib_high_1.20"]
    noise_lines = ["\\begin{tabular}{lrrrr}", "\\toprule", "Condition & Mean err. & Median err. & P90 err. & Probes \\\\", "\\midrule"]
    for cond in noise_order:
        row = lookup(all_summaries["estimator"], suite="estimator", condition=cond, controller="release_probe_memory")
        noise_lines.append(f"{cond.replace('_', '-')} & {tex_float(row, 'mean_final_abs_error'):.3f} & {tex_float(row, 'median_final_abs_error'):.3f} & {tex_float(row, 'p90_final_abs_error'):.3f} & {tex_float(row, 'mean_probe_count'):.2f} \\\\")
    noise_lines += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "full_scale_estimator_table.tex").write_text("\n".join(noise_lines), encoding="utf-8")
    (PAPER_TABLES / "full_scale_estimator_table.tex").write_text("\n".join(noise_lines), encoding="utf-8")

    action_order = ["limit_1.0_unguarded", "limit_0.8_unguarded", "limit_0.6_unguarded", "limit_0.4_unguarded", "limit_0.3_unguarded", "limit_0.6_damage_guard_0.22", "limit_0.4_damage_guard_0.22"]
    action_lines = ["\\begin{tabular}{lrrrr}", "\\toprule", "Condition & Mean err. & P90 err. & Damage & Action \\\\", "\\midrule"]
    for cond in action_order:
        row = lookup(all_summaries["action_damage"], suite="action_damage", condition=cond, controller="release_probe_memory")
        action_lines.append(f"{cond.replace('_', '-')} & {tex_float(row, 'mean_final_abs_error'):.3f} & {tex_float(row, 'p90_final_abs_error'):.3f} & {tex_float(row, 'mean_damage'):.4f} & {tex_float(row, 'mean_total_action'):.2f} \\\\")
    action_lines += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "full_scale_action_table.tex").write_text("\n".join(action_lines), encoding="utf-8")
    (PAPER_TABLES / "full_scale_action_table.tex").write_text("\n".join(action_lines), encoding="utf-8")

    spatial_lines = ["\\begin{tabular}{lrrrr}", "\\toprule", "Controller & Mean err. & P90 err. & Damage & Probes \\\\", "\\midrule"]
    for ctrl in ["aggregate_geometry_only", "zone_probe_memory", "oracle_zone_memory"]:
        row = lookup(all_summaries["spatial_memory"], suite="spatial_memory", controller=ctrl)
        spatial_lines.append(f"{ctrl.replace('_', '-')} & {tex_float(row, 'mean_final_abs_error'):.3f} & {tex_float(row, 'p90_final_abs_error'):.3f} & {tex_float(row, 'mean_damage'):.4f} & {tex_float(row, 'mean_probe_count'):.1f} \\\\")
    spatial_lines += ["\\bottomrule", "\\end{tabular}"]
    (OUT / "full_scale_spatial_table.tex").write_text("\n".join(spatial_lines), encoding="utf-8")
    (PAPER_TABLES / "full_scale_spatial_table.tex").write_text("\n".join(spatial_lines), encoding="utf-8")


def maybe_plot(all_summaries: dict[str, list[dict[str, float | str | int]]]) -> None:
    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception:
        (OUT / "plot_status.txt").write_text("matplotlib unavailable\n", encoding="utf-8")
        return

    def save(fig, name: str) -> None:
        fig.tight_layout()
        for suffix in ["pdf", "png"]:
            fig.savefig(PAPER_FIGURES / f"{name}.{suffix}")
        plt.close(fig)

    main_balanced = [r for r in all_summaries["main"] if r["profile"] == "balanced"]
    order = CONTROLLERS
    labels = ["geom", "zero", "hist", "fixed", "MADC", "oracle"]
    means = [tex_float(next(r for r in main_balanced if r["controller"] == c), "mean_final_abs_error") for c in order]
    p90 = [tex_float(next(r for r in main_balanced if r["controller"] == c), "p90_final_abs_error") for c in order]
    fig, ax = plt.subplots(figsize=(6.2, 3.2), dpi=180)
    xs = list(range(len(order)))
    ax.bar(xs, means, color=["#6b7280", "#9ca3af", "#2563eb", "#f59e0b", "#0f766e", "#111827"])
    ax.scatter(xs, p90, marker="D", color="#111827", label="p90")
    ax.set_xticks(xs, labels)
    ax.set_ylabel("Final relaxed-shape error")
    ax.set_title("Material memory state reduces release error")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    save(fig, "full_scale_main_comparison")

    profiles = [p.name for p in PROFILES]
    geom = [tex_float(lookup(all_summaries["main"], suite="main", profile=p, controller="geometry_only"), "mean_final_abs_error") for p in profiles]
    madc = [tex_float(lookup(all_summaries["main"], suite="main", profile=p, controller="release_probe_memory"), "mean_final_abs_error") for p in profiles]
    hist = [tex_float(lookup(all_summaries["main"], suite="main", profile=p, controller="history_state"), "mean_final_abs_error") for p in profiles]
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=180)
    xs = list(range(len(profiles)))
    ax.plot(xs, geom, marker="o", label="geometry")
    ax.plot(xs, hist, marker="o", label="history")
    ax.plot(xs, madc, marker="o", label="MADC")
    ax.set_xticks(xs, [p.replace("_", "\n") for p in profiles])
    ax.set_ylabel("Mean final error")
    ax.set_title("Profile robustness")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False)
    save(fig, "full_scale_profiles")

    noise_rows = all_summaries["estimator"]
    noise_conditions = ["clean", "noise_0.02", "noise_0.05", "noise_0.10", "noise_0.20", "noise_0.35"]
    noise_x = [0.0, 0.02, 0.05, 0.10, 0.20, 0.35]
    noise_y = [tex_float(lookup(noise_rows, suite="estimator", condition=c, controller="release_probe_memory"), "mean_final_abs_error") for c in noise_conditions]
    fig, ax = plt.subplots(figsize=(5.5, 3.2), dpi=180)
    ax.plot(noise_x, noise_y, marker="o", color="#0f766e")
    ax.set_xlabel("Probe noise sigma")
    ax.set_ylabel("Mean final error")
    ax.set_title("Probe noise boundary")
    ax.grid(alpha=0.25)
    save(fig, "full_scale_estimator_noise")

    action_rows = all_summaries["action_damage"]
    limits = [1.0, 0.8, 0.6, 0.5, 0.4, 0.3]
    action_y = [tex_float(lookup(action_rows, suite="action_damage", condition=f"limit_{v:.1f}_unguarded", controller="release_probe_memory"), "mean_final_abs_error") for v in limits]
    damage_y = [tex_float(lookup(action_rows, suite="action_damage", condition=f"limit_{v:.1f}_unguarded", controller="release_probe_memory"), "mean_damage") for v in limits]
    fig, ax = plt.subplots(figsize=(5.5, 3.2), dpi=180)
    ax.plot(limits, action_y, marker="o", label="error")
    ax.plot(limits, damage_y, marker="s", label="damage")
    ax.invert_xaxis()
    ax.set_xlabel("Action limit")
    ax.set_title("Authority and damage tradeoff")
    ax.grid(alpha=0.25)
    ax.legend(frameon=False)
    save(fig, "full_scale_action_damage")

    reset_rows = all_summaries["reset_carryover"]
    steps = list(range(8))
    fig, ax = plt.subplots(figsize=(5.7, 3.2), dpi=180)
    for ctrl, label in [("geometry_only", "geometry"), ("history_state", "history"), ("release_probe_memory", "MADC")]:
        ys = [tex_float(lookup(reset_rows, suite="reset_carryover", condition=f"step_{s}", controller=ctrl), "mean_final_abs_error") for s in steps]
        ax.plot(steps, ys, marker="o", label=label)
    ax.set_xlabel("Trial index with memory carryover")
    ax.set_ylabel("Mean final error")
    ax.set_title("Geometry reset does not reset material memory")
    ax.grid(alpha=0.25)
    ax.legend(frameon=False)
    save(fig, "full_scale_reset_carryover")

    spatial_rows = all_summaries["spatial_memory"]
    ctrls = ["aggregate_geometry_only", "zone_probe_memory", "oracle_zone_memory"]
    ys = [tex_float(lookup(spatial_rows, suite="spatial_memory", controller=c), "mean_final_abs_error") for c in ctrls]
    fig, ax = plt.subplots(figsize=(5.2, 3.2), dpi=180)
    ax.bar(range(3), ys, color=["#6b7280", "#0f766e", "#111827"])
    ax.set_xticks(range(3), ["aggregate\ngeometry", "zone\nprobe", "oracle\nzone"])
    ax.set_ylabel("Mean zone error")
    ax.set_title("Spatial memory hidden by aggregate shape")
    ax.grid(axis="y", alpha=0.25)
    save(fig, "full_scale_spatial_memory")


def write_results_summary(all_summaries: dict[str, list[dict[str, float | str | int]]]) -> None:
    balanced = {
        ctrl: lookup(all_summaries["main"], suite="main", profile="balanced", controller=ctrl)
        for ctrl in CONTROLLERS
    }
    high = lookup(all_summaries["main"], suite="main", profile="high_memory", controller="release_probe_memory")
    fragile = lookup(all_summaries["main"], suite="main", profile="fragile_limited", controller="release_probe_memory")
    noise20 = lookup(all_summaries["estimator"], suite="estimator", condition="noise_0.20", controller="release_probe_memory")
    dropout30 = lookup(all_summaries["estimator"], suite="estimator", condition="dropout_0.30", controller="release_probe_memory")
    limit04 = lookup(all_summaries["action_damage"], suite="action_damage", condition="limit_0.4_unguarded", controller="release_probe_memory")
    spatial_madc = lookup(all_summaries["spatial_memory"], suite="spatial_memory", controller="zone_probe_memory")
    spatial_geom = lookup(all_summaries["spatial_memory"], suite="spatial_memory", controller="aggregate_geometry_only")
    text = f"""# Full-Scale Results Summary

The balanced-profile final pass reports mean final relaxed-shape error {tex_float(balanced['geometry_only'], 'mean_final_abs_error'):.5f} for geometry-only control, {tex_float(balanced['history_state'], 'mean_final_abs_error'):.5f} for action-history state, {tex_float(balanced['release_probe_memory'], 'mean_final_abs_error'):.5f} for MADC release-probe memory, and {tex_float(balanced['oracle_memory'], 'mean_final_abs_error'):.5f} for oracle memory.

MADC remains useful in the high-memory profile with mean final error {tex_float(high, 'mean_final_abs_error'):.5f}. The fragile/action-limited profile is the main boundary, with MADC mean final error {tex_float(fragile, 'mean_final_abs_error'):.5f}.

Estimator stress: at probe noise sigma 0.20, MADC mean final error is {tex_float(noise20, 'mean_final_abs_error'):.5f}; with 30% probe dropout, mean final error is {tex_float(dropout30, 'mean_final_abs_error'):.5f}.

Action-authority stress: at action limit 0.4, MADC mean final error rises to {tex_float(limit04, 'mean_final_abs_error'):.5f}.

Spatial memory: aggregate-geometry control has mean zone error {tex_float(spatial_geom, 'mean_final_abs_error'):.5f}; zone-probe memory has mean zone error {tex_float(spatial_madc, 'mean_final_abs_error'):.5f}.
"""
    (DOCS / "full_scale_results_summary.md").write_text(text, encoding="utf-8")


def main() -> int:
    progress = {"stage": "start"}
    (OUT / "progress.json").write_text(json.dumps(progress, indent=2), encoding="utf-8")
    suites = [
        ("main", run_main_suite),
        ("aliasing", run_aliasing_suite),
        ("estimator", run_estimator_suite),
        ("action_damage", run_action_suite),
        ("horizon_budget", run_horizon_suite),
        ("reset_carryover", run_reset_suite),
        ("spatial_memory", run_spatial_suite),
        ("ablation", run_ablation_suite),
    ]
    all_summaries: dict[str, list[dict[str, float | str | int]]] = {}
    for name, fn in suites:
        rows, summary = fn()
        write_rows(OUT / f"{name}_trials.csv", rows)
        save_summary_csv(OUT / f"{name}_summary.csv", summary)
        all_summaries[name] = summary
        progress[f"{name}_rows"] = len(rows)
        progress[f"{name}_summary_rows"] = len(summary)
        progress["stage"] = name
        (OUT / "progress.json").write_text(json.dumps(progress, indent=2), encoding="utf-8")
    write_latex_tables(all_summaries)
    maybe_plot(all_summaries)
    write_results_summary(all_summaries)
    progress["stage"] = "complete"
    (OUT / "progress.json").write_text(json.dumps(progress, indent=2), encoding="utf-8")
    print(json.dumps(progress, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        (OUT / "failure.json").write_text(json.dumps({"error": repr(exc)}, indent=2), encoding="utf-8")
        print(f"full_scale_memory_control.py failed: {exc!r}", file=sys.stderr)
        raise
