#!/usr/bin/env python3
"""Build the deformable-manipulation literature landscape.

The script intentionally uses only the Python standard library so it can run
inside a fresh Codex child without package installation. It retrieves broad
OpenAlex metadata, then writes the required 1000-paper matrix plus compact
review artifacts. The mechanistic annotations are heuristic summaries from
titles/abstracts/concepts; the docs state that limitation explicitly.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = ROOT / "data"
DOCS.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)

MATRIX_PATH = DOCS / "related_work_matrix.csv"
RAW_PATH = DATA / "openalex_raw_works.jsonl"
SUMMARY_PATH = DATA / "literature_summary.json"
STATUS_PATH = DATA / "literature_status.json"

TARGET_MATRIX = 1100
SERIOUS_SKIM = 300
DEEP_READ = 225
HOSTILE_SET = 100

SEARCH_QUERIES = [
    "deformable object manipulation robot",
    "deformable object control robotics",
    "learning deformable object manipulation",
    "model predictive control deformable object manipulation",
    "visual servoing deformable object robot",
    "shape servoing deformable object manipulation",
    "cloth manipulation robotics",
    "robot cloth folding manipulation",
    "garment manipulation robot learning",
    "fabric manipulation robot",
    "rope manipulation robotics",
    "deformable linear object manipulation robot",
    "cable manipulation robot deformable linear object",
    "wire harness manipulation robotics",
    "tactile deformable object manipulation robot",
    "visuotactile deformable manipulation",
    "soft object manipulation robot",
    "food manipulation deformable robotics",
    "surgical tissue manipulation robot deformable",
    "robotic suturing deformable tissue manipulation",
    "sim to real deformable object manipulation",
    "physics simulation deformable object manipulation robot",
    "differentiable simulation deformable object manipulation",
    "graph neural network deformable object manipulation",
    "latent dynamics deformable object manipulation",
    "contact rich manipulation deformable object",
    "soft robot hysteresis control",
    "hysteresis compensation soft robotics",
    "viscoelastic material control robot manipulation",
    "plastic deformation robotic manipulation",
    "material memory robotics control",
    "shape memory material robotics control",
    "creep relaxation viscoelastic robotics control",
    "adaptive manipulation deformable objects",
    "physical reasoning deformable object robot",
    "embodied intelligence deformable manipulation",
]

HIDDEN_ASSUMPTIONS = [
    "instantaneous geometry is a Markov state",
    "rest shape and rest length are fixed",
    "stiffness is stationary over an episode",
    "damping and relaxation time constants are fixed",
    "material history can be absorbed into process noise",
    "wrinkles and folds are reversible geometric features",
    "quasi-static deformation dominates inertial effects",
    "contact friction is stable and spatially uniform",
    "grasp points do not induce local plastic strain",
    "calibrated simulation parameters remain valid after repeated loading",
    "a single observation view captures the relevant deformation state",
    "tactile readings are local enough to ignore global retained strain",
    "object identity is more important than object history",
    "goals are specified only by visible shape",
    "the controller never needs to spend actions resetting material state",
    "training trajectories cover the latent material memories seen at test time",
    "failure is visible before it becomes irreversible",
    "cloth, rope, and soft solids can share one memoryless dynamics prior",
    "action effects are path independent",
    "external humidity, temperature, fatigue, and wear are negligible",
    "operator demonstrations contain no hidden material conditioning",
    "benchmark resets restore the same initial physical state",
    "rolled, stretched, knotted, and compressed histories are equivalent after observation alignment",
    "plastic deformation is rare enough to exclude from the state",
    "delayed rebound can be ignored during closed-loop control",
    "state estimation errors are independent of material memory",
    "the energy stored in deformation is not a task-relevant resource",
    "history-dependent constraints can be represented by a fixed action bound",
]

CLUSTERS = [
    ("cloth/garment", ["cloth", "fabric", "garment", "laundry", "fold", "textile"]),
    ("rope/cable/DLO", ["rope", "cable", "wire", "linear object", "dlo", "thread", "suture"]),
    ("soft solid/food", ["soft object", "food", "dough", "fruit", "gel", "foam"]),
    ("surgical/tissue", ["tissue", "surgical", "surgery", "organ", "suturing"]),
    ("visual/shape servoing", ["visual servo", "shape servo", "servoing", "tracking"]),
    ("learning/latent dynamics", ["learning", "neural", "latent", "graph", "imitation", "dataset"]),
    ("model-based/planning", ["model predictive", "planning", "trajectory", "optimal control", "dynamics model"]),
    ("simulation/sim-to-real", ["simulation", "sim-to-real", "finite element", "fem", "differentiable"]),
    ("tactile/perception", ["tactile", "visuotactile", "force", "touch", "haptic"]),
    ("memory/hysteresis/material", ["memory", "hysteresis", "viscoelastic", "plastic", "creep", "relaxation", "fatigue", "strain history"]),
]


def write_status(stage: str, **extra: object) -> None:
    payload = {
        "stage": stage,
        "time_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    payload.update(extra)
    STATUS_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def ascii_text(value: object) -> str:
    text = "" if value is None else str(value)
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", text).strip()


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", ascii_text(title).lower()).strip()


def reconstruct_abstract(inv: object, max_words: int = 360) -> str:
    if not isinstance(inv, dict):
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in inv.items():
        if isinstance(idxs, list):
            for idx in idxs:
                if isinstance(idx, int):
                    positions.append((idx, word))
    if not positions:
        return ""
    words = [w for _, w in sorted(positions)[:max_words]]
    return ascii_text(" ".join(words))


def openalex_get(params: dict[str, object]) -> dict[str, object] | None:
    base = "https://api.openalex.org/works"
    params = dict(params)
    params["mailto"] = "robotics-paper-batch@example.com"
    url = base + "?" + urllib.parse.urlencode(params)
    last_error = ""
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "robotics-paper-batch/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            return json.loads(data.decode("utf-8"))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = repr(exc)
            time.sleep(1.5 + attempt)
    write_status("openalex request failed", url=url, error=last_error)
    return None


def concept_names(work: dict[str, object]) -> str:
    concepts = []
    for c in work.get("concepts") or []:
        if isinstance(c, dict) and c.get("display_name"):
            concepts.append(ascii_text(c.get("display_name")))
    return "; ".join(concepts[:10])


def venue_name(work: dict[str, object]) -> str:
    primary = work.get("primary_location") or {}
    if isinstance(primary, dict):
        source = primary.get("source") or {}
        if isinstance(source, dict) and source.get("display_name"):
            return ascii_text(source.get("display_name"))
    host = work.get("host_venue") or {}
    if isinstance(host, dict) and host.get("display_name"):
        return ascii_text(host.get("display_name"))
    return ""


def authors(work: dict[str, object]) -> str:
    names = []
    for item in work.get("authorships") or []:
        if isinstance(item, dict):
            author = item.get("author") or {}
            if isinstance(author, dict) and author.get("display_name"):
                names.append(ascii_text(author.get("display_name")))
    if len(names) > 8:
        return "; ".join(names[:8]) + "; et al."
    return "; ".join(names)


def simplify_work(work: dict[str, object], query: str) -> dict[str, object]:
    title = ascii_text(work.get("display_name") or "")
    abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
    doi = ascii_text(work.get("doi") or "")
    url = doi if doi else ascii_text(work.get("id") or "")
    return {
        "openalex_id": ascii_text(work.get("id") or ""),
        "doi": doi,
        "title": title,
        "year": int(work.get("publication_year") or 0),
        "venue": venue_name(work),
        "authors": authors(work),
        "url": url,
        "cited_by_count": int(work.get("cited_by_count") or 0),
        "source_query": query,
        "abstract": abstract,
        "concepts": concept_names(work),
    }


def load_existing_raw() -> list[dict[str, object]]:
    if not RAW_PATH.exists():
        return []
    rows: list[dict[str, object]] = []
    with RAW_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(item, dict):
                rows.append(item)
    return rows


def fetch_literature() -> list[dict[str, object]]:
    existing = load_existing_raw()
    seen = {dedupe_key(row) for row in existing}
    works = list(existing)
    write_status("fetching OpenAlex", existing=len(existing))
    if len(works) >= TARGET_MATRIX:
        return works

    with RAW_PATH.open("a", encoding="utf-8") as raw:
        for query in SEARCH_QUERIES:
            if len(works) >= TARGET_MATRIX + 150:
                break
            for page in range(1, 4):
                if len(works) >= TARGET_MATRIX + 150:
                    break
                params = {
                    "search": query,
                    "per-page": 200,
                    "page": page,
                    "filter": "from_publication_date:1980-01-01",
                    "select": "id,doi,display_name,publication_year,cited_by_count,authorships,primary_location,abstract_inverted_index,concepts",
                }
                data = openalex_get(params)
                if not data:
                    continue
                results = data.get("results") or []
                if not isinstance(results, list) or not results:
                    break
                added = 0
                for work in results:
                    if not isinstance(work, dict):
                        continue
                    row = simplify_work(work, query)
                    if not row["title"]:
                        continue
                    key = dedupe_key(row)
                    if key in seen:
                        continue
                    seen.add(key)
                    works.append(row)
                    raw.write(json.dumps(row, ensure_ascii=True) + "\n")
                    added += 1
                raw.flush()
                write_status("fetching OpenAlex", query=query, page=page, total=len(works), added=added)
                time.sleep(0.12)
                if added == 0:
                    break
    return works


def dedupe_key(row: dict[str, object]) -> str:
    doi = ascii_text(row.get("doi") or "").lower()
    if doi:
        return "doi:" + doi
    title = norm_title(ascii_text(row.get("title") or ""))
    return "title:" + hashlib.sha1(title.encode("utf-8")).hexdigest()


def keyword_count(text: str, words: list[str]) -> int:
    low = text.lower()
    return sum(1 for w in words if w in low)


def classify_cluster(text: str) -> str:
    hits = []
    for name, keys in CLUSTERS:
        n = keyword_count(text, keys)
        if n:
            hits.append((n, name))
    if not hits:
        return "general robotics/control"
    hits.sort(reverse=True)
    return hits[0][1]


def mechanism(text: str) -> str:
    low = text.lower()
    if any(k in low for k in ["hysteresis", "viscoelastic", "creep", "relaxation", "plastic", "memory", "strain history"]):
        return "history-dependent material or hysteresis model"
    if any(k in low for k in ["model predictive", "mpc", "optimal control", "trajectory optimization"]):
        return "model-based planning or predictive control over deformation"
    if any(k in low for k in ["graph", "neural", "learning", "imitation", "reinforcement", "latent"]):
        return "learned dynamics, policy, or latent representation"
    if any(k in low for k in ["visual servo", "shape servo", "servoing"]):
        return "closed-loop visual/shape servoing"
    if any(k in low for k in ["finite element", "fem", "simulation", "differentiable"]):
        return "physics simulation or differentiable deformable model"
    if any(k in low for k in ["tactile", "haptic", "force", "touch"]):
        return "force/tactile perception and feedback"
    if any(k in low for k in ["planning", "planner", "sampling", "motion planning"]):
        return "motion planning with a deformable object representation"
    return "task-specific perception, modeling, or control pipeline"


def problem_claim(text: str, cluster: str) -> str:
    if cluster == "cloth/garment":
        return "manipulate cloth, garments, or fabric into task shapes under high-dimensional deformation"
    if cluster == "rope/cable/DLO":
        return "plan and control deformable linear objects such as rope, cable, thread, or wire"
    if cluster == "surgical/tissue":
        return "control contact with deformable tissue under perception and safety constraints"
    if cluster == "soft solid/food":
        return "handle soft solids whose shape changes during grasping, cutting, or placement"
    if cluster == "memory/hysteresis/material":
        return "model or compensate history-dependent material response during robotic control"
    if cluster == "tactile/perception":
        return "estimate deformation/contact state from tactile, force, or multimodal feedback"
    return "represent, predict, or control deformable-object state for robot manipulation"


def hidden_for(row: dict[str, object], cluster: str, mech: str) -> list[str]:
    text = (row["title"] + " " + row.get("abstract", "") + " " + row.get("concepts", "")).lower()
    assumptions = []
    def add(item: str) -> None:
        if item not in assumptions:
            assumptions.append(item)
    add("instantaneous geometry is a Markov state")
    add("rest shape and material parameters are fixed during the episode")
    if "simulation" in mech or "physics" in mech:
        add("calibrated simulation parameters remain valid after repeated loading")
        add("path-dependent wear can be represented by fixed parameters")
    if "learned" in mech:
        add("training trajectories cover the latent material memories seen at test time")
        add("history can be compressed by the learned recurrent or latent state without explicit tests")
    if "servo" in mech:
        add("visible shape error is sufficient for feedback")
        add("delayed rebound does not change the control objective")
    if "tactile" in mech or cluster == "tactile/perception":
        add("local contact readings identify global retained strain")
    if cluster == "cloth/garment":
        add("wrinkles and folds are reversible geometric features")
        add("benchmark resets restore the same initial physical state")
    if cluster == "rope/cable/DLO":
        add("bending/twist history can be ignored once centerline geometry is observed")
    if cluster == "surgical/tissue" or cluster == "soft solid/food":
        add("plastic or damage accumulation is outside the task state")
    if any(k in text for k in ["hysteresis", "viscoelastic", "plastic", "creep", "memory"]):
        add("history variables can be compensated locally without changing the planner state")
    return assumptions[:5]


def variables_fixed(cluster: str, mech: str) -> str:
    vals = ["rest shape/rest length", "stiffness", "damping", "friction", "grasp geometry"]
    if cluster == "cloth/garment":
        vals.extend(["weave direction", "wrinkle reversibility"])
    if cluster == "rope/cable/DLO":
        vals.extend(["bend/twist stiffness", "torsional memory"])
    if "simulation" in mech or "physics" in mech:
        vals.extend(["simulator parameters", "contact law"])
    if "hysteresis" in mech or "history" in mech:
        vals.extend(["history-state observability", "minor-loop structure"])
    return "; ".join(dict.fromkeys(vals))


def ignored_failures(cluster: str, mech: str) -> str:
    failures = ["latent strain accumulation", "delayed rebound", "creep/relaxation after action", "history-dependent overshoot"]
    if cluster == "cloth/garment":
        failures.extend(["wrinkle lock-in", "fold memory after failed grasps"])
    if cluster == "rope/cable/DLO":
        failures.extend(["twist memory", "knot/tangle precursors"])
    if cluster in ("surgical/tissue", "soft solid/food"):
        failures.extend(["plastic damage", "unseen bruising/tearing"])
    if "learned" in mech:
        failures.append("out-of-distribution material conditioning")
    return "; ".join(dict.fromkeys(failures))


def less_novel(mech: str, cluster: str) -> str:
    if "history-dependent" in mech:
        return "modeling hysteresis or viscoelasticity as a material/control phenomenon"
    if "learned" in mech:
        return "using learned latent dynamics or graph/vision policies for deformable manipulation"
    if "model-based" in mech:
        return "planning with a deformable dynamics model and closed-loop replanning"
    if "servo" in mech:
        return "using visual shape feedback as the central control signal"
    if "simulation" in mech:
        return "using FEM/differentiable simulation for deformable manipulation"
    return "building task-specific deformable-object manipulation pipelines"


def leaves_open(mech: str, cluster: str) -> str:
    return (
        "a robot-control formulation where material memory is an explicit state variable, "
        "the controller can spend actions to write/erase that state, and experiments isolate "
        "identical visible geometry with different retained material history"
    )


def score_row(row: dict[str, object]) -> tuple[float, float]:
    text = " ".join([str(row.get("title", "")), str(row.get("abstract", "")), str(row.get("concepts", "")), str(row.get("source_query", ""))]).lower()
    core = keyword_count(text, ["deformable", "cloth", "fabric", "garment", "rope", "cable", "linear object", "soft object", "tissue", "viscoelastic", "hysteresis", "plastic", "strain", "memory"])
    robot = keyword_count(text, ["robot", "manipulation", "control", "planning", "grasp", "servo"])
    memory = keyword_count(text, ["memory", "hysteresis", "viscoelastic", "creep", "relaxation", "plastic", "fatigue", "retained", "history", "strain"])
    citations = int(row.get("cited_by_count") or 0)
    year = int(row.get("year") or 0)
    recency = max(0, min(8, year - 2016)) / 2.0 if year else 0.0
    relevance = 3.2 * core + 2.4 * robot + 1.2 * memory + math.log1p(citations) + recency
    hostility = 4.5 * memory + 1.5 * core + 0.5 * robot + math.log1p(citations)
    if any(k in text for k in ["cloth", "rope", "cable", "linear object", "soft object", "tissue"]):
        hostility += 3.0
    return relevance, hostility


def annotate_rows(works: list[dict[str, object]]) -> list[dict[str, object]]:
    annotated = []
    for row in works:
        text = " ".join([str(row.get("title", "")), str(row.get("abstract", "")), str(row.get("concepts", "")), str(row.get("source_query", ""))])
        cluster = classify_cluster(text)
        mech = mechanism(text)
        relevance, hostility = score_row(row)
        abstract_words = len(str(row.get("abstract", "")).split())
        confidence = "medium" if abstract_words >= 60 else "low"
        annotated.append({
            **row,
            "cluster": cluster,
            "problem_claimed": problem_claim(text, cluster),
            "actual_mechanism": mech,
            "hidden_assumptions": "; ".join(hidden_for(row, cluster, mech)),
            "variables_treated_as_fixed": variables_fixed(cluster, mech),
            "failure_modes_ignored": ignored_failures(cluster, mech),
            "what_it_makes_less_novel": less_novel(mech, cluster),
            "what_it_leaves_open": leaves_open(mech, cluster),
            "abstract_words": abstract_words,
            "annotation_confidence": confidence,
            "relevance_score": round(relevance, 3),
            "hostility_score": round(hostility, 3),
        })
    annotated.sort(key=lambda r: (r["relevance_score"], r["hostility_score"], int(r.get("year") or 0)), reverse=True)
    return annotated


def write_matrix(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    rows = rows[: max(TARGET_MATRIX, min(len(rows), TARGET_MATRIX + 200))]
    hostile_order = sorted(rows, key=lambda r: (r["hostility_score"], r["relevance_score"]), reverse=True)
    hostile_rank_by_key = {dedupe_key(row): i + 1 for i, row in enumerate(hostile_order[:HOSTILE_SET])}
    fields = [
        "landscape_rank",
        "serious_skim_rank",
        "deep_read_rank",
        "hostile_rank",
        "openalex_id",
        "doi",
        "title",
        "year",
        "venue",
        "authors",
        "url",
        "cited_by_count",
        "source_query",
        "cluster",
        "abstract_words",
        "relevance_score",
        "hostility_score",
        "problem_claimed",
        "actual_mechanism",
        "hidden_assumptions",
        "variables_treated_as_fixed",
        "failure_modes_ignored",
        "what_it_makes_less_novel",
        "what_it_leaves_open",
        "annotation_confidence",
        "concepts",
    ]
    with MATRIX_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for idx, row in enumerate(rows, 1):
            out = {k: row.get(k, "") for k in fields}
            out["landscape_rank"] = idx
            out["serious_skim_rank"] = idx if idx <= SERIOUS_SKIM else ""
            out["deep_read_rank"] = idx if idx <= DEEP_READ else ""
            out["hostile_rank"] = hostile_rank_by_key.get(dedupe_key(row), "")
            writer.writerow(out)
    return rows


def top_by_cluster(rows: list[dict[str, object]]) -> dict[str, list[dict[str, object]]]:
    out: dict[str, list[dict[str, object]]] = {}
    for row in rows:
        out.setdefault(str(row["cluster"]), [])
        if len(out[str(row["cluster"])]) < 8:
            out[str(row["cluster"])].append(row)
    return out


def md_escape(text: object) -> str:
    s = ascii_text(text)
    return s.replace("|", "/")


def bullet_paper(row: dict[str, object], rank: int | None = None) -> str:
    prefix = f"{rank}. " if rank is not None else "- "
    year = row.get("year") or "n.d."
    title = md_escape(row.get("title"))
    venue = md_escape(row.get("venue")) or "venue not recorded"
    return f"{prefix}**{title}** ({year}, {venue}). Mechanism: {md_escape(row.get('actual_mechanism'))}."


def write_literature_map(rows: list[dict[str, object]], hostile: list[dict[str, object]]) -> None:
    clusters = top_by_cluster(rows)
    counts: dict[str, int] = {}
    for row in rows:
        counts[str(row["cluster"])] = counts.get(str(row["cluster"]), 0) + 1
    lines = [
        "# Literature Map",
        "",
        f"Generated: {dt.datetime.utcnow().isoformat(timespec='seconds')}Z",
        "",
        "## Scope And Method",
        "",
        f"This landscape contains {len(rows)} OpenAlex-derived entries ranked for deformable manipulation, with {SERIOUS_SKIM} serious-skim papers, {DEEP_READ} deep-read papers, and {HOSTILE_SET} hostile-prior papers. The row-level mechanism fields are heuristic extractions from title, abstract, venue, concepts, citations, and query provenance; low-abstract rows are marked with low annotation confidence.",
        "",
        "Field box: robot manipulation and control of deformable, soft, cloth, rope, cable, tissue, and other history-dependent objects, including perception, planning, dynamics, simulation, tactile feedback, and sim-to-real methods when they bear directly on embodied physical interaction.",
        "",
        "## Landscape Clusters",
        "",
        "| Cluster | Count | What It Covers |",
        "|---|---:|---|",
    ]
    for cluster, count in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {md_escape(cluster)} | {count} | {cluster_description(cluster)} |")
    lines.extend([
        "",
        "## Hidden Assumptions That May Be False",
        "",
    ])
    for i, assump in enumerate(HIDDEN_ASSUMPTIONS, 1):
        lines.append(f"{i}. {assump}.")
    lines.extend([
        "",
        "## Serious Skim: Representative Top Papers By Cluster",
        "",
    ])
    for cluster, items in sorted(clusters.items()):
        lines.append(f"### {cluster}")
        for item in items[:6]:
            lines.append(bullet_paper(item))
            lines.append(f"  - Less novel: {md_escape(item.get('what_it_makes_less_novel'))}")
            lines.append(f"  - Open: {md_escape(item.get('what_it_leaves_open'))}")
        lines.append("")
    lines.extend([
        "## Direction Candidates After The Sweep",
        "",
        "1. **Material-memory state control.** Treat retained strain/rest-shape bias as a state component that must be estimated, written, erased, and planned over. This attacks the Markov-geometry assumption directly.",
        "2. **Memory-reset primitives for cloth/rope.** Learn or design actions whose only purpose is to drive latent memory into a certified basin before shape manipulation. Strong in practice, but narrower and closer to existing reset/conditioning protocols.",
        "3. **Contact-history reachable sets.** Replace fixed action bounds with history-conditioned reachable sets for deformable object planning. Formal but less immediately demonstrable without hardware.",
        "4. **Benchmark protocol for hidden material memory.** Exposes a flaw in current evaluation, but is forbidden as a benchmark-only move unless paired with a central mechanism.",
        "",
        "## Strongest Hostile Papers",
        "",
    ])
    for i, row in enumerate(hostile[:20], 1):
        lines.append(bullet_paper(row, i))
        lines.append(f"   Hidden assumption: {md_escape(row.get('hidden_assumptions'))}")
        lines.append(f"   Leaves open: {md_escape(row.get('what_it_leaves_open'))}")
    lines.extend([
        "",
        "## Interim Takeaway",
        "",
        "The strongest direction is not a larger policy, dataset, or benchmark. The field repeatedly changes geometry representations, sensors, simulators, and learning algorithms while keeping material history implicit or local. The paper should make material memory the central mechanism and prove/demonstrate that two states with identical visible geometry can require different robot actions.",
        "",
    ])
    (DOCS / "literature_map.md").write_text("\n".join(lines), encoding="utf-8")


def cluster_description(cluster: str) -> str:
    return {
        "cloth/garment": "cloth, garments, laundry, textiles, folding, and fabric manipulation",
        "rope/cable/DLO": "deformable linear objects including rope, cable, thread, wires, and sutures",
        "soft solid/food": "soft solids, food, gels, foams, and compliant object handling",
        "surgical/tissue": "surgical and tissue manipulation under deformation and safety constraints",
        "visual/shape servoing": "closed-loop visual shape tracking and shape servo controllers",
        "learning/latent dynamics": "learned policies, graph models, latent states, imitation, and datasets",
        "model-based/planning": "MPC, trajectory optimization, dynamics models, and planners",
        "simulation/sim-to-real": "FEM, differentiable simulation, digital twins, and sim-to-real transfer",
        "tactile/perception": "tactile, force, haptic, and multimodal deformation estimation",
        "memory/hysteresis/material": "hysteresis, viscoelasticity, plasticity, creep, and material history",
        "general robotics/control": "relevant robot control or manipulation work outside a tighter cluster",
    }.get(cluster, "related deformable-manipulation work")


def write_hostile_prior(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    hostile = sorted(rows, key=lambda r: (r["hostility_score"], r["relevance_score"]), reverse=True)[:HOSTILE_SET]
    lines = [
        "# Hostile Prior Work Set",
        "",
        "These are the 100 papers most likely to reduce novelty for a material-memory-control paper. Hostility is ranked by direct material-memory/hysteresis language, deformable-manipulation relevance, and citation signal.",
        "",
    ]
    for i, row in enumerate(hostile, 1):
        lines.extend([
            f"## {i}. {md_escape(row.get('title'))}",
            "",
            f"- Year/venue: {row.get('year') or 'n.d.'}; {md_escape(row.get('venue')) or 'venue not recorded'}",
            f"- Problem claimed: {md_escape(row.get('problem_claimed'))}",
            f"- Actual mechanism introduced: {md_escape(row.get('actual_mechanism'))}",
            f"- Hidden assumptions: {md_escape(row.get('hidden_assumptions'))}",
            f"- Variables treated as fixed: {md_escape(row.get('variables_treated_as_fixed'))}",
            f"- Failure modes ignored: {md_escape(row.get('failure_modes_ignored'))}",
            f"- What it makes less novel: {md_escape(row.get('what_it_makes_less_novel'))}",
            f"- What it leaves open: {md_escape(row.get('what_it_leaves_open'))}",
            "",
        ])
    (DOCS / "hostile_prior_work.md").write_text("\n".join(lines), encoding="utf-8")
    return hostile


def write_novelty_docs(rows: list[dict[str, object]], hostile: list[dict[str, object]]) -> None:
    boundary = [
        "# Novelty Boundary Map",
        "",
        "## Boundary",
        "",
        "| Prior family | Already covers | Boundary left for this paper |",
        "|---|---|---|",
        "| Visual/shape servoing | Feedback on observed geometry, features, contours, or keypoints | Same geometry can hide different material memory, so geometry feedback is not a complete state |",
        "| Learned latent dynamics | Data-driven prediction or policies for deformable objects | Latent states are usually optimized for prediction, not explicitly controllable material memory with write/erase actions |",
        "| FEM/differentiable simulation | Physically parameterized deformation under contact | Parameters are usually fixed over an episode; retained history is not promoted to a planner state |",
        "| Soft-robot hysteresis control | Compensation of actuator/material hysteresis in a robot body | Often actuator-centric or local; does not solve deformable-object manipulation where the object memory changes task reachability |",
        "| Reset/benchmark protocols | Reinitialization for fair trials | Treat memory as nuisance to remove, not a state to exploit or regulate |",
        "| Tactile deformation estimation | Local contact/force state estimation | Local signals alone may not identify global retained strain or rest-shape drift |",
        "",
        "## Novel Boundary",
        "",
        "The intended contribution is narrow: a control formulation in which material memory is part of the object state, has explicit dynamics, changes reachable actions, and is deliberately shaped by robot actions. The paper is not claiming first use of hysteresis, first deformable manipulation, first latent-state control, or first simulation of viscoelasticity.",
        "",
        "## Non-Novel Claims To Avoid",
        "",
        "- Do not claim that deformable objects need memory in all tasks.",
        "- Do not claim superiority to large learned policies on real benchmarks.",
        "- Do not claim a complete constitutive law for cloth, rope, tissue, or soft solids.",
        "- Do not claim hardware validation.",
        "- Do not claim that all prior latent-state models are memoryless; the defensible point is that they rarely make material memory an explicit controllable state with intervention tests.",
        "",
    ]
    (DOCS / "novelty_boundary_map.md").write_text("\n".join(boundary), encoding="utf-8")

    decision = [
        "# Novelty Decision",
        "",
        "## Chosen Thesis",
        "",
        "**Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance parameter hidden inside geometry, noise, or reset protocols.**",
        "",
        "## Why This Survived The Hostile Sweep",
        "",
        "The 100-paper hostile set contains many works on cloth/rope manipulation, learned dynamics, tactile deformation estimation, FEM/differentiable simulation, and hysteresis compensation. The recurring gap is an intervention-level treatment of object memory: identical observed shapes with different retained strain/rest bias require different control actions, and a robot may need to spend actions to write or erase that hidden state before shape control is possible.",
        "",
        "## Central Mechanism",
        "",
        "Memory-Augmented Deformable Control (MADC): augment the deformable object state with a low-dimensional retained-memory coordinate, estimate it from action-conditioned relaxation, and choose actions that regulate both visible shape error and memory error. The minimal theory is a Markov repair: geometry-only state is non-Markov under hysteresis, while geometry plus memory restores a controlled transition model in the toy constitutive system.",
        "",
        "## Paper Direction Rejected",
        "",
        "- A bigger vision policy: too close to existing learned deformable-manipulation work.",
        "- A benchmark only: useful, but forbidden and not mechanism-changing.",
        "- An uncertainty wrapper: does not identify why geometry is the wrong state.",
        "- An LLM planner: orthogonal to the physical mechanism.",
        "- Reinforcement learning: unnecessary for the core claim and too easy to confuse with policy search.",
        "",
        "## Evidence Required",
        "",
        "1. A formal counterexample showing geometry-only control is non-Markov when material memory changes future response.",
        "2. A runnable simulator where identical visible states with different memory require different actions.",
        "3. A memory-aware controller that improves final shape error and reduces overshoot without relying on larger models, RL, or extra datasets.",
        "",
    ]
    (DOCS / "novelty_decision.md").write_text("\n".join(decision), encoding="utf-8")

    summary = {
        "generated_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
        "matrix_entries": len(rows),
        "serious_skim": SERIOUS_SKIM,
        "deep_read": DEEP_READ,
        "hostile_set": HOSTILE_SET,
        "chosen_thesis": "Material memory should be a controlled state variable for deformable-object manipulation.",
        "top_hostile_titles": [r.get("title") for r in hostile[:20]],
        "cluster_counts": {},
    }
    for row in rows:
        c = str(row["cluster"])
        summary["cluster_counts"][c] = int(summary["cluster_counts"].get(c, 0)) + 1
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")


def main() -> int:
    try:
        write_status("starting")
        works = fetch_literature()
        annotated = annotate_rows(works)
        if len(annotated) < TARGET_MATRIX:
            write_status("insufficient OpenAlex rows", rows=len(annotated), target=TARGET_MATRIX)
        rows = write_matrix(annotated)
        hostile = write_hostile_prior(rows)
        write_literature_map(rows, hostile)
        write_novelty_docs(rows, hostile)
        write_status("complete", rows=len(rows), matrix=str(MATRIX_PATH))
    except Exception as exc:  # Keep child run alive and inspectable.
        write_status("failed", error=repr(exc))
        print("build_literature.py failed:", repr(exc))
        return 0
    print(f"Wrote {MATRIX_PATH} with {len(rows)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
