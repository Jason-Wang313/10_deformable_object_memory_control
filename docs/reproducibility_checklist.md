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
- [x] No versioned PDF should remain in Downloads.
- [x] No new Desktop PDF copy is required for the final pass.
- [ ] External dependency versions are pinned.
- [ ] Raw real-robot data exists.
- [ ] Learned model checkpoints exist.
