# Reproducibility Checklist

- [x] Code, data, figures, tables, and manuscript are in one repository.
- [x] Original experiment can be rerun with `python experiments/run_memory_control.py`.
- [x] Final experiment can be rerun with `python experiments/full_scale_memory_control.py`.
- [x] Final progress file is `experiments/results/full_scale/progress.json`.
- [x] Final trial and summary files are under `experiments/results/full_scale/`.
- [x] Final figures are under `paper/figures/full_scale_*`.
- [x] Final tables are under `paper/tables/full_scale_*`.
- [x] Manuscript can be built with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` from `paper/`.
- [x] Canonical PDF target is `C:/Users/wangz/Downloads/10.pdf`.
- [x] Canonical PDF export verified: 25 pages, 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`.
- [x] VLA-style boxed-link inventory verified: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
- [x] Visual render audit checked pages 2, 4, 5, and 7 after export.
- [x] Local build artifact `paper/main.pdf` removed after export.
- [x] No versioned PDF should remain in Downloads.
- [x] No new Desktop PDF copy is required for the final pass.
- [ ] External dependency versions are pinned.
- [ ] Raw real-robot data exists.
- [ ] Learned model checkpoints exist.
