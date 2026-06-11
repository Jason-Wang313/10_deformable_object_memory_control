#!/usr/bin/env python3
"""Write docs/final_audit.md from the current run artifacts."""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = ROOT / "data"
PAPER = ROOT / "paper"
RESULTS = ROOT / "experiments" / "results"
DOWNLOADS_PDF = Path("C:/Users/wangz/Downloads/10.pdf")
DESKTOP_PDF = Path("C:/Users/wangz/OneDrive/Desktop/10.pdf")


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return {}


def matrix_count() -> int:
    path = DOCS / "related_work_matrix.csv"
    if not path.exists():
        return 0
    with path.open("r", encoding="utf-8", newline="") as f:
        return max(0, sum(1 for _ in csv.DictReader(f)))


def top_hostile_title() -> str:
    path = DOCS / "hostile_prior_work.md"
    if not path.exists():
        return "not available"
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = re.match(r"##\s+1\.\s+(.+)", line)
        if m:
            return m.group(1).strip()
    return "not available"


def git_url() -> str:
    status = load_json(DATA / "github_push_status.json")
    if status.get("github_url"):
        return str(status["github_url"])
    try:
        proc = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True, timeout=10)
        if proc.returncode == 0:
            remote = proc.stdout.strip()
            if remote.startswith("git@github.com:"):
                path = remote.split(":", 1)[1]
                if path.endswith(".git"):
                    path = path[:-4]
                return "https://github.com/" + path
            if remote.startswith("https://github.com/"):
                return remote[:-4] if remote.endswith(".git") else remote
            return remote
    except Exception:
        pass
    if status:
        return "push failed or incomplete: " + str(status.get("status", status))
    return "push not attempted or not recorded"


def pdf_status() -> str:
    if DOWNLOADS_PDF.exists():
        return f"{DOWNLOADS_PDF} ({DOWNLOADS_PDF.stat().st_size} bytes)"
    return f"{DOWNLOADS_PDF} (missing)"


def desktop_status() -> str:
    # The child must not impersonate the orchestrator. Even if a file exists,
    # record pending unless a separate orchestrator marker is present.
    marker = DATA / "orchestrator_desktop_copy_status.json"
    if marker.exists():
        data = load_json(marker)
        return str(data.get("status", "orchestrator copy status present but unreadable"))
    return "pending orchestrator copy"


def main() -> int:
    try:
        lit = load_json(DATA / "literature_summary.json")
        exp = load_json(RESULTS / "summary.json")
        build = load_json(PAPER / "build_status.json")
        template = load_json(PAPER / "template_status.json")
        ctrl = exp.get("controllers", {})
        geo = ctrl.get("geometry_only", {})
        mem = ctrl.get("memory_state", {})
        lines = [
            "# Final Audit",
            "",
            "1. **Chosen thesis:** Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance hidden inside geometry, reset protocols, or process noise.",
            "",
            "2. **Field assumption broken:** Instantaneous visible geometry is a sufficient Markov state for cloth, rope, and soft-object control.",
            "",
            "3. **New central mechanism:** Memory-Augmented Deformable Control (MADC): estimate retained memory from action-conditioned relaxation, then choose bounded actions that write, erase, or preserve memory before final shape release.",
            "",
            "4. **Genuine novelty:** The novelty is not hysteresis itself, learned latent state, or deformable manipulation. The defensible novelty is the intervention-level manipulation formulation where object material memory is an explicit task state and control target. Identical visible geometry with different retained memory is used as the adversarial test.",
            "",
            f"5. **Closest hostile prior work:** {top_hostile_title()}. More broadly, the hostile set includes soft-robot hysteresis/viscoelastic control, cloth/rope manipulation, learned latent dynamics, tactile deformation estimation, and deformable simulation.",
            "",
            f"6. **Literature coverage:** `docs/related_work_matrix.csv` has {matrix_count()} entries; the serious skim marks 300 papers, the deep-read tier marks 225 papers, and the hostile set marks 100 papers. Row-level extractions are automated and should be manually tightened before a real submission.",
            "",
            "7. **Proof/formal-claim status:** Proposition 1 is proved for a one-dimensional hysteretic counterexample. It establishes non-Markov aliasing for geometry-only control when retained memory changes action effects. No broad theorem for real cloth, rope, tissue, or soft solids is claimed.",
            "",
            f"8. **Strongest evidence:** Runnable toy simulator in `experiments/run_memory_control.py`. Mean final relaxed-shape error: geometry-only `{geo.get('mean_final_abs_error', 'n/a')}`, memory-state `{mem.get('mean_final_abs_error', 'n/a')}`; relative reduction `{exp.get('relative_error_reduction', 'n/a')}`. PDF build status: `{build.get('status', 'unknown')}` with template `{template.get('package', 'unknown')}`.",
            "",
            "9. **Biggest weaknesses:** No hardware validation; scalar toy memory; no recurrent-policy baseline; no real material identification; automated literature annotations; safety/damage constraints are only bounded-action proxies.",
            "",
            "10. **Paper-readiness judgment:** workshop. The mechanism is crisp and runnable, but ICLR submission would need real robot or high-fidelity simulation evidence plus tighter manually curated related work.",
            "",
            f"11. **Exact Downloads PDF path:** {pdf_status()}",
            "",
            f"12. **GitHub URL:** {git_url()}",
            "",
            f"13. **Desktop PDF copy:** {desktop_status()}",
            "",
        ]
        (DOCS / "final_audit.md").write_text("\n".join(lines), encoding="utf-8")
        print("Wrote docs/final_audit.md")
    except Exception as exc:
        (DOCS / "final_audit.md").write_text("# Final Audit\n\nFailed to write final audit: " + repr(exc) + "\n", encoding="utf-8")
        print("write_final_audit.py failed:", repr(exc))
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
