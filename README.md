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
python experiments\full_scale_memory_control.py
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The final verified PDF target is:

```text
C:/Users/wangz/Downloads/10.pdf
```

Current final export: 25 pages, 402,304 bytes, SHA256 `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`.

VLA-style boxed-link verification:

- Link annotations: 58 total on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`.
- Annotation colors: green = 49, red = 9, cyan = 0.
- Border widths: `(0, 0, 1)` for all link annotations.
- Visual audit: rendered pages 2, 4, 5, and 7; green citation/URL boxes and red internal-reference boxes are crisp and aligned.

`scripts/write_paper.py` is retained only as a fail-safe legacy marker; it must
not be used to regenerate the final full-scale manuscript.

## Key Artifacts

- `docs/full_scale_execution_plan.md`: paper-specific full-scale plan written before final edits.
- `experiments/full_scale_memory_control.py`: final deterministic experiment runner.
- `experiments/results/full_scale/`: final trial CSVs, summaries, tables, and progress JSON.
- `paper/figures/full_scale_*`: final manuscript figures.
- `paper/tables/full_scale_*`: final generated LaTeX tables.
- `docs/full_scale_results_summary.md`: compact final quantitative summary.
- `docs/related_work_matrix.csv`: 1300-row literature landscape.
- `docs/hostile_prior_work.md`: 100-paper hostile prior-work set.
- `paper/main.tex`: anonymous ICLR-style manuscript.

## Final Full-Scale Pass

The final pass expands the original scalar simulator into five material families,
five operating profiles, six scalar controllers, paired aliasing counterexamples,
probe noise/bias/dropout/calibration stresses, action-authority and damage
sweeps, horizon/write-budget tests, reset-carryover tests, spatial memory fields,
and mechanism ablations.

Balanced-profile mean final relaxed-shape error is `0.15452` for geometry-only
control, `0.06950` for action-history state, `0.03701` for MADC release-probe
memory, and `0.03638` for oracle memory. Spatial zone-probe memory reduces mean
zone error from `0.16380` for aggregate geometry to `0.03415`. The main boundary
is action authority: at action limit `0.4`, MADC error rises to `0.12777`.
