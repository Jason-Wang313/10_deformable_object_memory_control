Current stage: Stage 4 build complete; Stage 5 release next.

Commands/actions completed:
- Wrote `plan.md`.
- Wrote `child_status.md`.
- Ran `rg --files`, `git status --short`, and tool availability checks.
- Inspected `scripts/build_literature.py`, `experiments/run_memory_control.py`, `scripts/write_paper.py`, `scripts/fetch_iclr_template.py`, `scripts/build_paper.ps1`, and `scripts/write_final_audit.py`.
- Ran `python scripts\build_literature.py` with timeout 300000 ms.
- Ran `python experiments\run_memory_control.py` with timeout 300000 ms.
- Ran `python scripts\fetch_iclr_template.py` once; it failed because the script assumed root-level template files.
- Patched `scripts/fetch_iclr_template.py` to support official `iclrYYYY/` folders and zip fallback.
- Reran `python scripts\fetch_iclr_template.py` with timeout 300000 ms.
- Ran `python scripts\write_paper.py` with timeout 300000 ms.
- Checked generated LaTeX/BibTeX for non-ASCII characters.
- Ran `powershell -ExecutionPolicy Bypass -File scripts\build_paper.ps1`; first wrapper attempt failed because `pdflatex` received no arguments.
- Patched `scripts/build_paper.ps1` to avoid PowerShell `$Args` collision.
- Reran build; wrapper stopped after pass 1 because function output included LaTeX text.
- Patched `scripts/build_paper.ps1` so build steps return only integer exit codes.
- Reran `powershell -ExecutionPolicy Bypass -File scripts\build_paper.ps1` successfully.
- Added `README.md`.

Current facts:
- Literature matrix: `docs/related_work_matrix.csv`, 1300 data rows plus header.
- Serious skim tier: 300 rows.
- Deep-read tier: 225 rows.
- Hostile prior-work tier: 100 rows.
- Chosen thesis from generated novelty docs: material memory should be a controlled state variable for deformable-object manipulation.
- Evidence summary: geometry-only mean final relaxed-shape error 0.14627; memory-state mean final relaxed-shape error 0.03781; relative reduction 0.7415.
- Evidence outputs: `experiments/results/episode_results.csv`, `experiments/results/ambiguity_counterexample.csv`, `experiments/results/summary.json`, LaTeX tables, and `figures/memory_control_results.png` if matplotlib was available.
- ICLR template: fetched `iclr2026_conference` from `https://github.com/ICLR/Master-Template/tree/master/iclr2026`; 2027 was checked first and unavailable.
- Manuscript: `paper/main.tex` with 70 generated BibTeX references.
- Claim docs generated: `docs/claims.md` and `docs/reviewer_attacks.md`.
- Build status: `paper/build_status.json` complete; copied PDF to `C:/Users/wangz/Downloads/10.pdf` with 230190 bytes; local `paper/main.pdf` removed.
- Required final PDF: `C:/Users/wangz/Downloads/10.pdf`.
- Required public repo: `10_deformable_object_memory_control`.

Failures:
- Previous attempt status showed an OpenAlex HTTP 400 on a page request; retry succeeded without patching.
- Initial ICLR fetch failed due repo layout mismatch; patched and recovered.
- Initial LaTeX wrapper failed twice due PowerShell argument/output handling; patched and recovered.

Recovery steps:
- Continue with existing generated literature artifacts.
- If later tooling fails, record failure and use cached artifacts where possible.

Exit code: 999
End time: 2026-06-11 11:20:23 +01:00
PDF exists: True

## Submission-Hardening v2

End time: 2026-06-12 22:19:49 +01:00
Stage: terminal workshop-only / revise

Added facts:
- Added a no-probe `history_state` baseline. Mean final relaxed-shape error is 0.06364 versus 0.14627 for geometry-only and 0.03781 for probed memory-state control.
- Added release-probe estimator-noise stress. Mean final error is 0.04752 at sigma 0.20 and 0.05891 at sigma 0.35.
- Added bounded-action stress. Mean final error is 0.12190 at action limit 0.4 and 0.17138 at action limit 0.3.
- Generated `experiments/results/estimator_noise_summary.csv`, `experiments/results/action_limit_summary.csv`, and matching LaTeX tables under `paper/tables/`.
- Updated manuscript abstract, experiments, results, limitations, and v2 marker.
- Added submission attack/version/readiness/reproducibility/rigor docs.
- Rebuilt the PDF with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
- Copied canonical PDF to `C:/Users/wangz/Downloads/10.pdf` (236,694 bytes).
- Removed local `paper/main.pdf` after copying the canonical PDF.
- No new Desktop PDF copy was created during v2 hardening.

Latest terminal decision:
- Workshop-only / revise. The mechanism is reproducible, but evidence remains a scalar toy simulator without hardware, high-fidelity deformable physics, learned perception, or trained recurrent-policy comparisons.
