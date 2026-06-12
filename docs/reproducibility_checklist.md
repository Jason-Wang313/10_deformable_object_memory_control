# Reproducibility Checklist

- [x] Main experiment can be rerun with `python experiments/run_memory_control.py`.
- [x] Generated result files include `episode_results.csv`, `summary.json`, `estimator_noise_summary.csv`, and `action_limit_summary.csv`.
- [x] Paper tables are generated under `paper/tables/`.
- [x] Paper figure is generated under `paper/figures/`.
- [x] Manuscript can be built with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` from `paper/`.
- [x] Canonical PDF target is `C:/Users/wangz/Downloads/10.pdf`.
- [x] No versioned PDF should remain in Downloads.
- [x] No new Desktop PDF copy is created in the v2 hardening pass.
- [ ] Python dependency versions are pinned.
- [ ] Hardware data exists.
- [ ] Learned model checkpoints exist.
