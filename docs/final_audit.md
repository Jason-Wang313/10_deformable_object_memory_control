# Final Audit

1. **Chosen thesis:** Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance hidden inside geometry, reset protocols, or process noise.
2. **Field assumption broken:** Instantaneous visible geometry is always a sufficient Markov state for cloth, rope, and soft-object control.
3. **New central mechanism:** Memory-Augmented Deformable Control (MADC): estimate retained memory from action-conditioned relaxation, then choose bounded actions that write, erase, or preserve memory before final shape release.
4. **Genuine novelty:** The novelty is not hysteresis itself, learned latent state, or deformable manipulation. The defensible novelty is the intervention-level manipulation formulation where object material memory is an explicit task state and control target.
5. **Closest hostile prior work:** Modeling inelastic deformation, soft-robot hysteresis/viscoelastic control, cloth/rope manipulation, learned latent dynamics, tactile deformation estimation, and deformable simulation.
6. **Literature coverage:** `docs/related_work_matrix.csv` has the literature sweep; `docs/hostile_prior_work.md` has the hostile prior set.
7. **Proof/formal-claim status:** The paper proves a one-dimensional non-Markov counterexample and a release-loss proposition. These are mechanism claims, not broad real-material theorems.
8. **Strongest evidence:** Final full-scale simulator in `experiments/full_scale_memory_control.py`. Balanced-profile mean final error: geometry-only 0.15452, action-history 0.06950, MADC 0.03701, oracle memory 0.03638.
9. **Stress evidence:** Probe noise sigma 0.20 gives MADC mean error 0.04947; 30% probe dropout gives 0.04846; action limit 0.4 gives 0.12777; spatial zone-probe memory reduces mean zone error from 0.16380 to 0.03415.
10. **Biggest weaknesses:** No hardware validation; simplified material memory; no learned memory estimator; no trained recurrent-policy benchmark; safety/damage constraints are proxy metrics.
11. **Paper-readiness judgment:** Final full-scale symbolic/simulation mechanism paper. It is submission-ready for the scoped state-aliasing and memory-control claim, with explicit residual risk for venues requiring hardware or high-fidelity deformable physics.
12. **Exact Downloads PDF path:** `C:/Users/wangz/Downloads/10.pdf` (25 pages, 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`)
13. **VLA-style boxed-link audit:** 58 link annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; colors green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
14. **Visual link audit:** pages 2, 4, 5, and 7 rendered after export; green citation/URL boxes and red internal-reference boxes are crisp and aligned.
15. **GitHub URL:** https://github.com/Jason-Wang313/10_deformable_object_memory_control
16. **Final local manuscript target:** `paper/main.pdf` is temporary and was removed after the verified Downloads copy was made.

## Final Full-Scale Pass

Checked: 2026-06-14
Action: Added `experiments/full_scale_memory_control.py`, generated full-scale CSV/table/figure artifacts, rewrote the manuscript into a 25-page full version, and updated audit docs.
Decision: Final current-paper version, bounded to the material-memory state/control mechanism claim.
Reason: The artifact now has a large deterministic experiment suite, generated figures/tables, explicit ablations, estimator and authority boundaries, reset-carryover analysis, spatial-memory analysis, and a full manuscript. Remaining weaknesses require hardware, high-fidelity simulation, or learned-estimator evidence.

## VLA-Style Link Hardening

Checked: 2026-06-21
Action: Added explicit VLA-style `\hypersetup` policy, rebuilt with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`, copied the final PDF to Downloads, and removed local `paper/main.pdf`.
Decision: Final link styling matches the visible VLA-v4 role model.
Downloads PDF: C:/Users/wangz/Downloads/10.pdf (25 pages, 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`)
Link audit: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
Visual audit: rendered pages 2, 4, 5, and 7; boxes are crisp and aligned.
