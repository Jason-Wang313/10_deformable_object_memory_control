# Experiment Rigor Checklist

- [x] Original simulator remains runnable: `experiments/run_memory_control.py`.
- [x] Final full-scale simulator is runnable: `experiments/full_scale_memory_control.py`.
- [x] Deterministic seeds are used throughout the final pass.
- [x] Main suite includes five material families and five operating profiles.
- [x] Baselines isolate geometry-only, zero-memory, action-history, fixed-overdrive, release-probe memory, and oracle-memory assumptions.
- [x] Paired aliasing counterexamples test identical visible geometry with different retained memory.
- [x] Probe noise, bias, dropout, and calibration stresses are included.
- [x] Action-authority and damage-guard stresses are included.
- [x] Horizon and memory-write budget stresses are included.
- [x] Reset-carryover protocol tests geometry reset without material reset.
- [x] Spatial memory suite tests aggregate geometry versus zone-level memory.
- [x] Ablations remove probe, write-overdrive use, and material-model accuracy.
- [x] Generated CSV, figure, and LaTeX table artifacts are checked into the repo.
- [ ] Real-robot experiment.
- [ ] High-fidelity deformable simulation.
- [ ] Learned vision/tactile memory estimator.
- [ ] Trained recurrent-policy benchmark comparison.
