# Final Audit

1. **Chosen thesis:** Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance hidden inside geometry, reset protocols, or process noise.

2. **Field assumption broken:** Instantaneous visible geometry is a sufficient Markov state for cloth, rope, and soft-object control.

3. **New central mechanism:** Memory-Augmented Deformable Control (MADC): estimate retained memory from action-conditioned relaxation, then choose bounded actions that write, erase, or preserve memory before final shape release.

4. **Genuine novelty:** The novelty is not hysteresis itself, learned latent state, or deformable manipulation. The defensible novelty is the intervention-level manipulation formulation where object material memory is an explicit task state and control target. Identical visible geometry with different retained memory is used as the adversarial test.

5. **Closest hostile prior work:** Modeling inelastic deformation. More broadly, the hostile set includes soft-robot hysteresis/viscoelastic control, cloth/rope manipulation, learned latent dynamics, tactile deformation estimation, and deformable simulation.

6. **Literature coverage:** `docs/related_work_matrix.csv` has 1300 entries; the serious skim marks 300 papers, the deep-read tier marks 225 papers, and the hostile set marks 100 papers. Row-level extractions are automated and should be manually tightened before a real submission.

7. **Proof/formal-claim status:** Proposition 1 is proved for a one-dimensional hysteretic counterexample. It establishes non-Markov aliasing for geometry-only control when retained memory changes action effects. No broad theorem for real cloth, rope, tissue, or soft solids is claimed.

8. **Strongest evidence:** Runnable toy simulator in `experiments/run_memory_control.py`. Mean final relaxed-shape error: geometry-only `0.14627`, history-state `0.06364`, memory-state `0.03781`; relative reduction `0.7415` versus geometry-only. V2 stresses: probe-noise sigma 0.20 gives mean error `0.04752`; action limit 0.4 gives `0.12190`; action limit 0.3 gives `0.17138`. PDF build status: `complete` with template `iclr2026_conference`.

9. **Biggest weaknesses:** No hardware validation; scalar toy memory; no trained recurrent-policy baseline; no real material identification; automated literature annotations; safety/damage constraints are only bounded-action proxies. The bounded-action stress shows the method needs safe authority to write retained memory.

10. **Paper-readiness judgment:** workshop. The mechanism is crisp and runnable, but ICLR submission would need real robot or high-fidelity simulation evidence plus tighter manually curated related work.

11. **Exact Downloads PDF path:** C:\Users\wangz\Downloads\10.pdf (236,694 bytes)

12. **GitHub URL:** https://github.com/Jason-Wang313/10_deformable_object_memory_control

13. **Desktop PDF copy:** visible Desktop PDF exists at C:/Users/wangz/OneDrive/Desktop/10.pdf (230190 bytes), copied by orchestrator after Downloads PDF verification

## Submission-Hardening v2

Checked: 2026-06-12 22:19:49 +01:00
Action: Added a no-probe history-state baseline, release-probe noise stress, bounded-action stress, generated CSV/table artifacts, and manuscript claim-boundary text.
Decision: Workshop-only / revise before main-conference submission.
Reason: The mechanism is crisp and reproducible, but evidence remains a scalar toy simulator without hardware, high-fidelity deformable physics, learned perception, or trained recurrent benchmark comparisons.
Downloads PDF: C:/Users/wangz/Downloads/10.pdf (236,694 bytes)
Desktop policy: no new Desktop copy created during v2 hardening.
