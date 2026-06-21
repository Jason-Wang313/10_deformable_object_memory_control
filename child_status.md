# Child Status: 10_deformable_object_memory_control

Stage: VLA-style boxed-link hardening complete; final artifact exported and verified.

Current facts:
- `plan.md` was written first for the original artifact.
- `docs/full_scale_execution_plan.md` was written before the final full-scale Paper 10 pass.
- Literature collection completed with a 1300-row related-work matrix.
- The original retained-memory simulator remains available at `experiments/run_memory_control.py`.
- The final full-scale runner is `experiments/full_scale_memory_control.py`.
- Full-scale progress is `complete` in `experiments/results/full_scale/progress.json`.
- Final full-scale artifacts include main, aliasing, estimator, action/damage, horizon/budget, reset-carryover, spatial-memory, and ablation trial/summary CSVs.
- The final manuscript was rebuilt with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
- Added explicit VLA-style hyperref policy to `paper/main.tex`: green citation/URL boxes, red internal-reference boxes, and one-point PDF borders.
- Copied final verified PDF to `C:/Users/wangz/Downloads/10.pdf` (25 pages, 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`).
- Final link inventory: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; colors green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
- Rendered and visually inspected pages 2, 4, 5, and 7; highlighted boxes are crisp and aligned.
- Local `paper/main.pdf` removed after canonical copy.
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
- Commit, push, and verify `HEAD == @{u}` with clean status before starting Paper 9.
