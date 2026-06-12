# Material Memory as a State Variable for Deformable Object Control

This repository contains paper 10 from the robotics/embodied-intelligence batch:
`deformable_object_memory_control`.

## Thesis

Deformable-object controllers often treat visible geometry as the state. This
project argues that retained material memory, such as strain history, rest-shape
bias, creep, or hysteretic branch, should sometimes be an explicit control state.
The runnable evidence isolates a state-aliasing failure where identical visible
geometry hides different material memory and therefore requires different robot
actions.

## Reproduce

From the repository root:

```powershell
python scripts\build_literature.py
python experiments\run_memory_control.py
python scripts\fetch_iclr_template.py
python scripts\write_paper.py
powershell -ExecutionPolicy Bypass -File scripts\build_paper.ps1
```

The final build script writes the PDF to:

```text
C:/Users/wangz/Downloads/10.pdf
```

## Key Artifacts

- `docs/related_work_matrix.csv`: 1300-row literature landscape with serious-skim,
  deep-read, and hostile-prior ranks.
- `docs/literature_map.md`: field map, hidden assumptions, and direction selection.
- `docs/hostile_prior_work.md`: 100-paper hostile prior-work set.
- `docs/novelty_boundary_map.md`: novelty boundaries and non-novel claims to avoid.
- `docs/novelty_decision.md`: selected thesis and rejected alternatives.
- `docs/claims.md`: supported and unsupported claims.
- `docs/reviewer_attacks.md`: likely reviewer objections.
- `experiments/run_memory_control.py`: toy simulator for memory-aware control.
- `experiments/results/estimator_noise_summary.csv`: v2 release-probe noise stress.
- `experiments/results/action_limit_summary.csv`: v2 bounded-action stress.
- `paper/main.tex`: anonymous ICLR-style manuscript.
- `docs/final_audit.md`: final readiness and artifact audit.

## Evidence Snapshot

The paired Monte Carlo simulator reports:

- geometry-only mean final relaxed-shape error: `0.14627`
- history-state mean final relaxed-shape error: `0.06364`
- memory-state mean final relaxed-shape error: `0.03781`
- relative reduction: `0.7415`

This is mechanism evidence, not hardware validation. The final audit marks the
paper as workshop-ready rather than full ICLR-ready.

## Submission-Hardening v2

The v2 pass adds two controls around the original result. A no-probe history-state baseline reduces mean final error to `0.06364`, showing that action history helps but does not match the probed memory-state controller. A release-probe noise stress keeps MADC below `0.04752` mean final error at sigma `0.20`, while the bounded-action stress shows the real boundary: mean error rises to `0.12190` at action limit `0.4` and `0.17138` at action limit `0.3`.
