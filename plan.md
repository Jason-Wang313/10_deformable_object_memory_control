Stage 0 - Run Discipline
- Keep all work inside the assigned repository.
- Maintain a compact `child_status.md` with current stage, commands, failures, and recovery steps.
- Use non-interactive, bounded commands with explicit timeouts for long work.
- Reuse any existing artifacts if present; do not delete useful caches.

Stage 1 - Literature Landscape
- Build a broad robotics/deformable-manipulation literature corpus of at least 1000 entries.
- Serious-skim 300 entries and deep-read/select 200-250 entries using titles, abstracts, venues, and citations.
- Construct a hostile prior-work set of 100 papers.
- Save `docs/related_work_matrix.csv`, `docs/literature_map.md`, `docs/hostile_prior_work.md`, `docs/novelty_boundary_map.md`, and `docs/novelty_decision.md`.

Stage 2 - Direction Selection
- Define the field box and enumerate at least 20 hidden assumptions.
- Propose candidate paper directions that break assumptions without relying on forbidden weak moves.
- Choose the strongest direction only after hostile novelty analysis.
- Write honest claims, reviewer attacks, and unsupported-claim notes.

Stage 3 - Evidence
- Implement runnable evidence for the selected central mechanism.
- Prefer a small, reproducible deformable-memory control simulation that can run locally and produce figures/tables.
- Cache intermediate data and make scripts resumable where practical.

Stage 4 - Paper
- Obtain or recreate the latest official ICLR-style LaTeX template available at runtime.
- Write a complete anonymous ICLR-style paper with sanitized BibTeX and pdfLaTeX-safe text.
- Compile with direct `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` commands and explicit generous timeout.
- Save the final PDF to `C:/Users/wangz/Downloads/10.pdf` only.

Stage 5 - Release
- Ensure the repository is runnable and documented.
- Commit all relevant artifacts.
- Create/push the public GitHub repository named `10_deformable_object_memory_control`, or document any authenticated push failure.
- Write `docs/final_audit.md` answering all required audit questions, including Desktop-copy status.
