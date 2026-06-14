# Child Status: 10_deformable_object_memory_control

Stage: final full-scale pass complete pending final copy/commit checks

Current facts:
- `plan.md` was written first for the original artifact.
- `docs/full_scale_execution_plan.md` was written before the final full-scale Paper 10 pass.
- Literature collection completed with a 1300-row related-work matrix.
- The original retained-memory simulator remains available at `experiments/run_memory_control.py`.
- The final full-scale runner is `experiments/full_scale_memory_control.py`.
- Full-scale progress is `complete` in `experiments/results/full_scale/progress.json`.
- Final full-scale artifacts include main, aliasing, estimator, action/damage, horizon/budget, reset-carryover, spatial-memory, and ablation trial/summary CSVs.
- The final manuscript was rebuilt with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
- Built PDF: `paper/main.pdf` (25 pages, 402,306 bytes at latest local build check).
- Public GitHub repo exists:
  - `https://github.com/Jason-Wang313/10_deformable_object_memory_control`

Key final results:
- Balanced geometry-only mean final relaxed-shape error: 0.15452.
- Balanced action-history state mean final relaxed-shape error: 0.06950.
- Balanced MADC release-probe memory mean final relaxed-shape error: 0.03701.
- Balanced oracle-memory mean final relaxed-shape error: 0.03638.
- Probe noise sigma 0.20 gives MADC mean error 0.04947.
- Probe dropout 0.30 gives MADC mean error 0.04846.
- Action limit 0.4 gives MADC mean error 0.12777.
- Spatial aggregate-geometry mean zone error is 0.16380; zone-probe memory is 0.03415.

Recent final-pass commands:
- `python experiments/full_scale_memory_control.py`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `bibtex main`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdfinfo paper/main.pdf`

Failures and recovery:
- The first full manuscript build was only 16 pages; expanded the appendix with mechanism details.
- The second build was 22 pages; added detailed result synthesis and deployment/control framing.
- Long equation and artifact-table overfull warnings were fixed by splitting the equation and shortening table labels.

Remaining finalization steps:
- Copy the verified final PDF to `C:/Users/wangz/Downloads/10.pdf`.
- Verify Downloads PDF page count and file size.
- Remove local `paper/main.pdf` after the Downloads copy is verified.
- Commit, push, and verify `HEAD == @{u}` with clean status.
