# Full-Scale Execution Plan

Paper: 10 - Material Memory as a State Variable for Deformable Object Control

Working rule: finish this paper only, do not start Paper 11, and do not copy `10.pdf` to Downloads until the manuscript is verified as final, technically coherent, and at least 25 pages.

## Core Thesis

The final paper should make a sharp mechanism claim: visible deformable-object geometry is sometimes a non-Markov control state because retained material memory changes the effect of the next action and the final relaxed shape. A controller should sometimes estimate, write, erase, or preserve memory before regulating visible shape.

The final paper must stay honest about scope:
- The evidence is simulation and mechanism isolation, not hardware.
- The memory coordinates are simplified state variables, not full cloth/tissue constitutive models.
- The probe estimator is a controlled observation model, not a deployed perception stack.
- Safe action authority and damage limits are real boundaries.
- Recurrent policies and latent world models are strong priors, but the paper's contribution is the intervention-level state/control formulation.

## Current Baseline State

- At plan start, the Downloads PDF was far below the final target length.
- At plan start, the manuscript had an obsolete internal note and limited-scope audit text.
- Existing simulator already supports geometry-only, history-state, and memory-state controllers on scalar materials.
- Existing prior-pass results are useful but too narrow: main mean final errors were geometry-only 0.14627, history-state 0.06364, and memory-state 0.03781.
- Existing stress tests cover probe noise and action limits, but not enough profiles, ablations, multi-zone memory, reset carryover, or reviewer-facing counterexamples.

## Full-Scale Experiment Suites

1. **Main Operating Profiles**
   - Materials: cloth-like, rope-like, soft-solid-like, viscoelastic-tape-like, and plastic-strip-like.
   - Profiles: balanced, high-memory, fast-leak, fragile/damage-limited, and geometry-ambiguous.
   - Controllers: geometry-only, zero-memory reset assumption, action-history memory, fixed-overdrive, release-probe memory, and oracle-memory upper bound.
   - Metrics: final relaxed-shape error, memory-state error, p90 error, damage/yield exceedance, action energy, probe count, and write-step count.

2. **Aliasing Counterexamples**
   - Construct paired states with identical visible geometry and target but opposite retained memory.
   - Include sign-memory, branch-memory, creep-bias, and spatial-memory examples.
   - Report action conflict and final-error gap by controller.

3. **Estimator Quality and Missing Probe**
   - Sweep release-probe noise, bias, dropout, and calibration error.
   - Compare direct probe memory, action-history memory, oracle memory, and no-probe variants.
   - Report where memory control remains useful and where wrong memory estimates harm it.

4. **Action Authority and Damage Budget**
   - Sweep action limits and damage/yield budgets.
   - Show the central boundary: MADC needs enough safe authority to write memory; when authority is capped, advantage can vanish or reverse.
   - Track damage events separately from final error.

5. **Horizon and Write-Budget Stress**
   - Sweep manipulation horizon and maximum number of allowed memory-writing actions.
   - Show that memory control is a resource allocation problem, not just a feedback gain.

6. **Reset Carryover and Hidden History**
   - Simulate repeated trials where memory carries over across episodes.
   - Compare protocols that reset geometry but not material memory with protocols that include memory erasure or probe calibration.
   - This directly attacks benchmark reset assumptions.

7. **Spatial Memory Field**
   - Add a lightweight multi-zone memory model with three or five independent memory coordinates and one visible aggregate geometry.
   - Test partial observability: same aggregate geometry can hide different zone memories.
   - Keep RAM light by streaming CSV rows and summarizing online.

8. **Ablation and Mechanism Audit**
   - Remove probe, remove write overdrive, remove leak modeling, remove damage constraint, and use wrong material parameters.
   - The expected claim is not that MADC always wins, but that each part has an interpretable failure mode.

## Artifacts To Produce

- `experiments/full_scale_memory_control.py`: deterministic final experiment runner.
- `experiments/results/full_scale/`: trial CSVs, summary CSVs, progress JSON, generated LaTeX tables.
- `paper/figures/full_scale_*`: PDF and PNG figures for main comparison, noise/bias, action/damage, horizon/write budget, reset carryover, and spatial memory.
- `docs/full_scale_results_summary.md`: compact final result summary.
- Updated README and audit docs with final numbers.
- Expanded `paper/main.tex` with full results, formal problem statement, limitations, appendices, and artifact map.

## Manuscript Expansion Plan

The final manuscript should include:
- Abstract with final full-scale numbers and honest boundaries.
- Introduction centered on state aliasing and memory-writing actions.
- Related work boundary against deformable manipulation, latent dynamics, recurrent policies, hysteresis/viscoelastic control, and soft robotics.
- Formal non-Markov proposition and an additional proposition about identical geometry requiring different control actions under retained memory.
- MADC algorithm: probe, memory estimate, write/erase/preserve decision, bounded action, release.
- Full-scale experiment design with profiles, material families, controllers, metrics, and failure modes.
- Main results with figures/tables.
- Estimator quality results.
- Action-authority and damage-budget results.
- Horizon/write-budget results.
- Reset carryover results.
- Spatial-memory result.
- Counterexamples and ablations.
- Discussion of what is genuinely positive, what is negative, and what remains future work.
- Appendices for simulator equations, parameter tables, reproducibility, additional tables, reviewer attacks, hardware validation protocol, and artifact map.

Target: at least 25 pages after PDF build, with the goal of a dense final manuscript rather than filler.

## Verification Checklist

- `python -m py_compile experiments/full_scale_memory_control.py`
- `python experiments/full_scale_memory_control.py`
- `experiments/results/full_scale/progress.json` stage is `complete`
- `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` from `paper/`
- `pdfinfo paper/main.pdf` reports at least 25 pages
- LaTeX log scan has no fatal errors, undefined references/citations, or overfull boxes
- Source/PDF scan has no obsolete internal note, unfinished markers, or placeholder text
- Extracted PDF text contains the final headline numbers
- Copy verified final PDF to `C:/Users/wangz/Downloads/10.pdf`
- Verify Downloads PDF page count and file size
- Remove local `paper/main.pdf`
- Commit, push, and verify `HEAD == @{u}` with clean status

## Post-v3 VLA Link-Hardening Acceptance

Checked: 2026-06-21

- Explicit VLA-style `\hypersetup` policy is present in active `paper/main.tex`.
- Final PDF remains 25 pages and is exported to `C:/Users/wangz/Downloads/10.pdf`.
- Final export metadata: 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`.
- Link inventory: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
- Visual audit rendered pages 2, 4, 5, and 7 and confirmed crisp, aligned green citation/URL boxes and red internal-reference boxes.
- Local `paper/main.pdf` was removed after the canonical copy.
