# Submission Version Log

## v1

- Initial anonymous ICLR-style artifact.
- Scalar retained-memory simulator with geometry-only and memory-state controllers.
- Canonical PDF target: `C:/Users/wangz/Downloads/10.pdf`.

## v2 - 2026-06-12

- Added no-probe `history_state` baseline.
- Added release-probe noise stress and bounded-action stress.
- Updated paper tables, figure, abstract, results, and limitations.
- Added submission attack, readiness, rigor, and reproducibility docs.
- Decision at that time remained limited-scope; the final full-scale pass supersedes it.

## Final-link-hardening - 2026-06-21

- Added explicit VLA-style `\hypersetup` policy for boxed PDF links.
- Rebuilt from `paper/` with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
- Canonical PDF: `C:/Users/wangz/Downloads/10.pdf` (25 pages, 402,304 bytes).
- SHA256: `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`.
- Link inventory: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
- Rendered pages 2, 4, 5, and 7 after export and confirmed crisp green citation/URL boxes and red internal-reference boxes.
- Local `paper/main.pdf` removed after the canonical copy.

## Final Full-Scale Pass - 2026-06-14

- Added `experiments/full_scale_memory_control.py`.
- Generated full-scale trial CSVs, summary CSVs, LaTeX tables, and figures.
- Expanded the manuscript to 25 pages with main results, estimator stress, action/damage boundaries, reset carryover, spatial memory, ablations, and extensive appendices.
- Updated audit, claims, reviewer-response, readiness, novelty, and reproducibility docs.
- Terminal decision: final current-paper version for the scoped material-memory state/control mechanism claim.
