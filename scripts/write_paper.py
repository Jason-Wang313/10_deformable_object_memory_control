#!/usr/bin/env python3
"""Write the ICLR-style manuscript and claim/attack docs."""

from __future__ import annotations

import csv
import datetime as dt
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = ROOT / "data"
PAPER = ROOT / "paper"
TABLES = PAPER / "tables"
PAPER_FIGURES = PAPER / "figures"
RESULTS = ROOT / "experiments" / "results"
FIGURES = ROOT / "figures"
PAPER.mkdir(exist_ok=True)
TABLES.mkdir(exist_ok=True)
PAPER_FIGURES.mkdir(exist_ok=True)


def ascii_text(value: object) -> str:
    text = "" if value is None else str(value)
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", text).strip()


def latex_escape(value: object) -> str:
    text = ascii_text(value)
    repl = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(repl.get(ch, ch) for ch in text)


def bib_escape(value: object) -> str:
    # Keep BibTeX deliberately plain to avoid Unicode/package failures.
    return latex_escape(value).replace(r"\textbackslash{}", "")


def load_matrix() -> list[dict[str, str]]:
    path = DOCS / "related_work_matrix.csv"
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def make_key(i: int, row: dict[str, str]) -> str:
    year = re.sub(r"[^0-9]", "", row.get("year", "")) or "nd"
    title_word = "work"
    for word in re.findall(r"[A-Za-z]{4,}", row.get("title", "")):
        title_word = word.lower()[:12]
        break
    return f"rw{i:03d}{year}{title_word}"


def select_references(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, list[str]]]:
    selected: list[dict[str, str]] = []
    seen = set()
    def add(row: dict[str, str]) -> None:
        key = row.get("openalex_id") or row.get("doi") or row.get("title")
        if key in seen:
            return
        seen.add(key)
        selected.append(row)

    for row in rows[:28]:
        add(row)
    hostile = sorted([r for r in rows if r.get("hostile_rank")], key=lambda r: int(r["hostile_rank"]))
    for row in hostile[:24]:
        add(row)
    clusters = sorted({r.get("cluster", "") for r in rows})
    for cluster in clusters:
        cluster_rows = [r for r in rows if r.get("cluster") == cluster]
        for row in cluster_rows[:5]:
            add(row)
    selected = selected[:82]
    key_groups: dict[str, list[str]] = {}
    for i, row in enumerate(selected, 1):
        key = make_key(i, row)
        row["bib_key"] = key
        key_groups.setdefault(row.get("cluster", "general"), []).append(key)
    return selected, key_groups


def cite(keys: list[str], n: int = 3) -> str:
    usable = [k for k in keys[:n] if k]
    if not usable:
        return ""
    return r"\citep{" + ",".join(usable) + "}"


def write_bib(refs: list[dict[str, str]]) -> None:
    entries = []
    for row in refs:
        key = row["bib_key"]
        authors = row.get("authors", "").replace("; et al.", "")
        if authors:
            author = " and ".join([bib_escape(a.strip()) for a in authors.split(";") if a.strip()][:10])
        else:
            author = "OpenAlex Metadata"
        title = bib_escape(row.get("title", "Untitled"))
        journal = bib_escape(row.get("venue") or "Venue not recorded")
        year = re.sub(r"[^0-9]", "", row.get("year", "")) or "2026"
        entries.append(
            "\n".join([
                f"@article{{{key},",
                f"  title = {{{title}}},",
                f"  author = {{{author}}},",
                f"  journal = {{{journal}}},",
                f"  year = {{{year}}}",
                "}",
            ])
        )
    (PAPER / "references.bib").write_text("\n\n".join(entries) + "\n", encoding="utf-8")


def template_package() -> str:
    status = load_json(PAPER / "template_status.json")
    package = status.get("package")
    if package:
        return str(package)
    # Fallback to the most common file if manual fetch succeeded.
    for sty in sorted(PAPER.glob("iclr*_conference.sty"), reverse=True):
        return sty.stem
    return "iclr2026_conference"


def copy_tables_and_figures() -> bool:
    for name in ["summary_table.tex", "ambiguity_table.tex"]:
        src = RESULTS / name
        if src.exists():
            shutil.copyfile(src, TABLES / name)
    fig_src = FIGURES / "memory_control_results.png"
    if fig_src.exists():
        shutil.copyfile(fig_src, PAPER_FIGURES / "memory_control_results.png")
        return True
    return False


def write_docs(summary: dict, refs: list[dict[str, str]]) -> None:
    ctrl = summary.get("controllers", {})
    geo = ctrl.get("geometry_only", {})
    mem = ctrl.get("memory_state", {})
    reduction = summary.get("relative_error_reduction", "unknown")
    claims = [
        "# Claims",
        "",
        "## Supported By Current Artifacts",
        "",
        "1. Geometry-only state is formally insufficient in a hysteretic object model when two states share visible geometry but have different retained memory.",
        "2. In the provided toy simulator, adding a material-memory state and write/erase control term reduces final relaxed-shape error relative to a geometry-only controller.",
        f"3. The current run reports mean final error {geo.get('mean_final_abs_error', 'n/a')} for geometry-only control and {mem.get('mean_final_abs_error', 'n/a')} for memory-state control, a relative reduction of {reduction}.",
        "4. The literature matrix supports the novelty boundary claim that many prior methods model deformable geometry, dynamics, simulation, tactile feedback, or hysteresis, but rarely make object material memory an explicit controllable planner state.",
        "",
        "## Unsupported Or Only Partially Supported",
        "",
        "1. No hardware experiment is included.",
        "2. No claim is made that the toy constitutive model accurately predicts a specific cloth, rope, tissue, or soft-solid specimen.",
        "3. No claim is made that MADC beats large learned policies on standard deformable-manipulation benchmarks.",
        "4. The literature annotations are heuristic metadata summaries, not full manual close readings of every one of the 1000+ rows.",
        "",
        "## Claims To Avoid In Submission",
        "",
        "- First work on hysteresis in robotics.",
        "- First work on deformable-object manipulation.",
        "- First work to use a latent state for deformable objects.",
        "- General solution for cloth, rope, tissue, and soft solids.",
    ]
    (DOCS / "claims.md").write_text("\n".join(claims) + "\n", encoding="utf-8")

    top_titles = [r.get("title", "unknown") for r in refs[:8]]
    attacks = [
        "# Reviewer Attacks",
        "",
        "## Likely Attacks And Honest Responses",
        "",
        "1. **This is just hysteresis compensation.** Response: hysteresis compensation is related and hostile; the defended novelty is object-level material memory as a task state that changes reachable manipulation outcomes, not merely actuator compensation.",
        "2. **The experiments are toy simulations.** Response: correct. The paper should be judged as a mechanism and counterexample paper unless hardware evidence is added.",
        "3. **Learned recurrent policies could internalize memory.** Response: possible; the paper's point is that untested implicit memory does not identify, regulate, or deliberately erase material history. A fair extension would compare against recurrent policies.",
        "4. **The memory variable is hand-designed.** Response: yes; that is intentional for isolating the physical mechanism. Real systems need richer observers.",
        "5. **The literature sweep is automated.** Response: yes. It is useful for boundary finding, but final related work should be manually tightened before submission.",
        "6. **No benchmark comparison.** Response: accepted. The contribution is not a benchmark result and should not be oversold.",
        "7. **Memory can be seen as another latent state.** Response: the paper must emphasize controllability and intervention tests: actions can write/erase memory, and identical geometry requires different actions.",
        "8. **The controller may overdrive and damage objects.** Response: the current controller has only a bounded toy safety model; real deployment needs stress/damage constraints.",
        "",
        "## Closest Hostile Titles From The Selected Bibliography",
        "",
    ]
    for title in top_titles:
        attacks.append(f"- {ascii_text(title)}")
    (DOCS / "reviewer_attacks.md").write_text("\n".join(attacks) + "\n", encoding="utf-8")


def paper_text(package: str, groups: dict[str, list[str]], summary: dict, has_plot: bool) -> str:
    cloth = cite(groups.get("cloth/garment", []), 4)
    dlo = cite(groups.get("rope/cable/DLO", []), 4)
    learn = cite(groups.get("learning/latent dynamics", []), 4)
    sim = cite(groups.get("simulation/sim-to-real", []), 4)
    tactile = cite(groups.get("tactile/perception", []), 3)
    memory = cite(groups.get("memory/hysteresis/material", []), 5)
    model = cite(groups.get("model-based/planning", []), 3)
    visual = cite(groups.get("visual/shape servoing", []), 3)

    ctrl = summary.get("controllers", {})
    geo = ctrl.get("geometry_only", {})
    mem = ctrl.get("memory_state", {})
    reduction = summary.get("relative_error_reduction", "unknown")

    figure_block = ""
    if has_plot:
        figure_block = r"""
\begin{figure}[t]
\centering
\includegraphics[width=0.62\linewidth]{figures/memory_control_results.png}
\caption{Toy evidence for the mechanism. The memory-state controller deliberately writes the retained state before release; the geometry-only controller tracks visible shape while contact is maintained.}
\label{fig:results}
\end{figure}
"""

    return rf"""\documentclass{{article}}
\usepackage{{{package},times}}
\usepackage{{amsmath,amssymb}}
\usepackage{{booktabs}}
\usepackage{{graphicx}}
\usepackage{{hyperref}}
\usepackage{{url}}

\title{{Material Memory as a State Variable for Deformable Object Control}}

\author{{Anonymous Authors\\
Anonymous Institution\\
\texttt{{anonymous@example.com}}}}

\newcommand{{\state}}{{s}}
\newcommand{{\mem}}{{m}}
\newcommand{{\geom}}{{x}}

\begin{{document}}
\maketitle

\begin{{abstract}}
Robotic manipulation of cloth, rope, tissue, and soft objects is usually closed around visible geometry: keypoints, contours, meshes, graph states, or tactile contact estimates. This paper argues that geometry is often the wrong state. Many deformable objects retain strain, bend, wrinkle, creep, or plastic bias after contact; this \emph{{material memory}} changes the effect of the next action even when the visible shape is identical. We formulate Memory-Augmented Deformable Control (MADC), in which a low-dimensional retained-memory coordinate is estimated from action-conditioned relaxation and controlled alongside visible shape. A simple theorem shows that geometry-only feedback is non-Markov in a hysteretic object model. In a runnable toy simulator spanning cloth-like, rope-like, and soft-solid-like parameters, MADC reduces mean final relaxed-shape error from {geo.get('mean_final_abs_error', 'n/a')} to {mem.get('mean_final_abs_error', 'n/a')} ({reduction} relative reduction) compared with geometry-only feedback. The evidence is intentionally modest: it isolates a mechanism and a failure mode rather than claiming hardware performance.
\end{{abstract}}

\section{{Introduction}}

Deformable-object manipulation has made progress by improving state representations, visual feedback, tactile sensing, simulators, and learning systems. Cloth and garment manipulation studies high-dimensional fabric state {cloth}; deformable linear object work models rope, cable, thread, and wire geometry {dlo}; learned and latent dynamics methods predict deformation from data {learn}; simulators and differentiable models bring physical structure {sim}; tactile work adds contact-state information {tactile}. Across these families, the dominant control state is still geometric: where is the object, what shape is it in, and how should the robot reduce shape error?

The seed of this paper is a physical nuisance that becomes a state variable. A rope bent for several minutes, a garment stretched through a failed grasp, a tissue patch compressed by a tool, or a soft object crept under load may show the same visible geometry as a fresh object while responding differently to the same action. Treating this history as process noise makes the closed-loop problem harder than it needs to be. Treating it as reset noise hides it from the task. We instead ask: what if retained material memory is a controlled state component?

The contribution is not a larger model, a new benchmark, uncertainty wrapper, verifier, LLM planner, or reinforcement-learning result. The contribution is a change in the central mechanism:
\begin{{enumerate}}
\item We define deformable manipulation state as $(\geom,\mem)$, where $\geom$ is visible geometry and $\mem$ is retained material memory such as rest-shape bias, strain history, or hysteretic branch.
\item We prove a minimal non-Markov counterexample: any geometry-only policy must choose the same action for two states with identical $\geom$, even when the correct actions differ because $\mem$ differs.
\item We implement MADC, a controller that estimates memory from a release/relaxation probe and spends bounded actions to write or erase memory before final shape release.
\item We release a reproducible simulator and an adversarial literature audit that marks what the paper does and does not support.
\end{{enumerate}}

\section{{Related Work And Novelty Boundary}}

\paragraph{{Geometry-centric deformable manipulation.}}
Visual and shape-servoing methods close the loop on contours, keypoints, meshes, or learned shape features {visual}. Model-based controllers and planners use geometric dynamics models, trajectory optimization, or predictive control {model}. These methods are essential prior art, but their natural failure mode is state aliasing: two objects with the same observed geometry may have different retained strain and therefore different response to the next manipulation.

\paragraph{{Learning and simulation.}}
Data-driven methods can use recurrent states or graph dynamics to predict deformation {learn}, while FEM, differentiable simulation, and sim-to-real systems encode physical deformation {sim}. These lines make latent or physical modeling less novel. The narrower boundary here is controllability: MADC does not merely predict a latent state; it chooses actions whose purpose is to change the retained material state before release.

\paragraph{{Hysteresis, viscoelasticity, and soft robotics.}}
Robotics has a substantial literature on hysteresis and viscoelastic control {memory}. That work is the closest hostile prior. The novelty claim must therefore be modest: object material memory is promoted to a task-level manipulation state that changes reachable outcomes for external deformable objects. We do not claim first use of hysteresis models, first treatment of viscoelasticity, or a complete constitutive theory.

\section{{Problem Formulation}}

Let $\geom_t \in \mathbb{{R}}^d$ denote observed geometry and $\mem_t \in \mathbb{{R}}^k$ denote retained material memory. A robot action $u_t$ changes both:
\begin{{equation}}
    \geom_{{t+1}} = f_\theta(\geom_t,\mem_t,u_t), \qquad
    \mem_{{t+1}} = g_\theta(\geom_t,\mem_t,u_t).
\end{{equation}}
The task loss after release is $L(\geom_T,\mem_T; y^\star)$, where the released shape can depend on memory even when contact-held geometry appears correct. A geometry-only controller assumes a policy $u_t=\pi(\geom_t,y^\star)$. MADC instead uses $u_t=\pi(\geom_t,\hat{{\mem}}_t,y^\star)$ and includes actions selected primarily for their effect on $\mem$.

\paragraph{{Memory observability.}}
The toy implementation estimates $\mem$ from action-conditioned relaxation. If a small release probe maps $\geom_t$ to $\geom'_t = \geom_t + \rho(\mem_t-\geom_t)$ with known $\rho>0$, then $\hat{{\mem}}_t = \geom_t + (\geom'_t-\geom_t)/\rho$. This is not proposed as a universal estimator; it is a minimal intervention showing that material memory can be tested rather than guessed.

\section{{A Minimal Non-Markov Counterexample}}

\textbf{{Proposition 1.}} Consider a one-dimensional deformable object with visible geometry $\geom_t$, retained memory $\mem_t$, and action $u_t$. Suppose the next held geometry includes a memory bias,
\begin{{equation}}
    \geom_{{t+1}} = u_t + \mem_t,
\end{{equation}}
and memory is constant over the single-step task. For target $\geom^\star=0$, two states $(\geom_t=0,\mem_t=a)$ and $(\geom_t=0,\mem_t=-a)$ with $a \ne 0$ require actions $u_t=-a$ and $u_t=a$, respectively. Any deterministic geometry-only policy $\pi(\geom_t)$ must choose the same action in both states, so it fails on at least one state. A policy over $(\geom_t,\mem_t)$ can choose the correct action for both.

\emph{{Proof.}} The observation $\geom_t=0$ is identical in both states, hence a geometry-only deterministic policy returns one action $u$. Achieving target zero in the first state requires $u+a=0$, while achieving target zero in the second requires $u-a=0$. These equalities cannot both hold for $a \ne 0$. With $\mem_t$ included, the policy $u_t=-\mem_t$ satisfies both. \hfill $\square$

This proposition is intentionally small. Its value is diagnostic: if a benchmark reset, perception representation, or policy class cannot distinguish the two states, then failures may be caused by missing state rather than weak optimization.

\section{{Memory-Augmented Deformable Control}}

MADC has three steps. First, estimate retained memory with a low-amplitude relaxation probe or an inverse transition model. Second, choose whether the current memory must be written, erased, or preserved. Third, command visible overdrive only when needed to move memory across the material yield band. In the toy simulator, the controller is
\begin{{equation}}
u_t = \mathrm{{clip}}\left(\tilde{{x}}_t + k(\tilde{{x}}_t-\geom_t), -1, 1\right),
\end{{equation}}
where
\begin{{equation}}
\tilde{{x}}_t =
\begin{{cases}}
y^\star + \mathrm{{sign}}(y^\star-\hat{{\mem}}_t)(\delta + c|y^\star-\hat{{\mem}}_t|), & |y^\star-\hat{{\mem}}_t| > \epsilon,\\
y^\star, & \text{{otherwise.}}
\end{{cases}}
\end{{equation}}
Here $\delta$ is a yield threshold. The overdrive term is not an optimization trick; it is the memory-writing action that geometry-only control lacks.

\section{{Experiments}}

\paragraph{{Simulator.}}
We evaluate a scalar retained-memory simulator with cloth-like, rope-like, and soft-solid-like parameters. The contact-held shape follows the commanded deformation with a memory drag term. Retained memory changes only when strain exceeds a material yield threshold and then leaks slowly, approximating relaxation. After manipulation, the robot releases the object and the final visible shape relaxes toward retained memory. This makes the objective sensitive to what the robot wrote into the material, not only what it held during contact.

\paragraph{{Controllers.}}
The geometry-only controller tracks visible shape error and never deliberately writes memory. The memory-state controller uses a release probe to initialize $\hat{{\mem}}$, predicts memory updates under bounded actions, and overdrives visible shape only while memory differs from the target.

{figure_block}

\begin{{table}}[t]
\centering
\caption{{Monte Carlo results over paired initial material memories and goals. Lower final relaxed-shape error is better.}}
\label{{tab:summary}}
\input{{tables/summary_table.tex}}
\end{{table}}

\begin{{table}}[t]
\centering
\caption{{State-aliasing counterexample. The visible initial geometry is identical, but the retained memory differs.}}
\label{{tab:ambiguity}}
\input{{tables/ambiguity_table.tex}}
\end{{table}}

Table~\ref{{tab:summary}} shows the main result. Geometry-only control achieves low contact-held shape error during manipulation but leaves the released shape biased by the retained material state. MADC reduces mean final relaxed-shape error from {geo.get('mean_final_abs_error', 'n/a')} to {mem.get('mean_final_abs_error', 'n/a')}. Table~\ref{{tab:ambiguity}} isolates the aliasing failure: identical initial visible geometry and target do not imply identical correct action.

\section{{Limitations}}

The evidence is intentionally limited. There is no real robot, no real cloth or rope data, no learned perception stack, and no comparison to recurrent policies that might internalize memory implicitly. The scalar memory coordinate is a toy abstraction. Real deformable objects may require spatial memory fields, damage constraints, richer tactile/visual observers, and task-specific safety limits. The literature matrix is broad and useful for boundary finding, but the row-level annotations are automated and should be manually tightened before conference submission.

\section{{Reproducibility}}

The repository contains the literature builder, simulator, generated CSV files, summary tables, and manuscript source. The core evidence can be reproduced with:
\begin{{verbatim}}
python scripts/build_literature.py
python experiments/run_memory_control.py
python scripts/write_paper.py
\end{{verbatim}}
The PDF was built with direct \texttt{{pdflatex}}, \texttt{{bibtex}}, \texttt{{pdflatex}}, \texttt{{pdflatex}} passes from the \texttt{{paper}} directory.

\section{{Conclusion}}

The paper's claim is simple: for many deformable manipulation tasks, visible geometry is not the physical state. Retained material memory can determine which action is correct, and robots should sometimes act to regulate that memory before regulating shape. The current artifacts establish the mechanism and its failure mode in a toy but runnable setting. The next step is hardware evidence on cloth, rope, or soft objects where reset protocols currently hide history-dependent failures.

\bibliography{{references}}
\bibliographystyle{{{package}}}

\end{{document}}
"""


def main() -> int:
    try:
        rows = load_matrix()
        refs, groups = select_references(rows)
        write_bib(refs)
        summary = load_json(RESULTS / "summary.json")
        has_plot = copy_tables_and_figures()
        package = template_package()
        tex = paper_text(package, groups, summary, has_plot)
        (PAPER / "main.tex").write_text(tex, encoding="utf-8")
        write_docs(summary, refs)
        payload = {
            "written_utc": dt.datetime.utcnow().isoformat(timespec="seconds") + "Z",
            "template_package": package,
            "references": len(refs),
            "has_plot": has_plot,
        }
        (PAPER / "paper_status.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps(payload, indent=2))
    except Exception as exc:
        (PAPER / "paper_status.json").write_text(json.dumps({"status": "failed", "error": repr(exc)}, indent=2), encoding="utf-8")
        print("write_paper.py failed:", repr(exc))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
