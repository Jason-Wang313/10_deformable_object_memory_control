# Paper10 VLA Highlight Hardening Plan

Date: 2026-06-21

## Objective

Make `C:/Users/wangz/Downloads/10.pdf` explicitly match the visible VLA-v4
role model's boxed-link behavior while preserving the final 25-page material
memory control paper:

- citation links use green one-point boxes;
- internal figure/table/equation/section links use red one-point boxes;
- URL links use green one-point boxes;
- the final PDF is rebuilt, copied to Downloads, visually checked, and leaves
  no local `paper/main.pdf`.

## Plan-Start Evidence

Baseline artifact:

- Canonical PDF: `C:/Users/wangz/Downloads/10.pdf`
- Pages: 25
- Size: 402,304 bytes
- SHA256: `5141FDD1C41AC440DEF728D6907C563F3B9356405513CD28ABAFBDA4288FB69B`
- Local `paper/main.pdf`: absent
- Repository branch: `master`

Baseline link inventory from the current Downloads PDF:

- Link pages: `[(2, 49), (4, 2), (5, 4), (7, 3)]`
- Annotation colors: green = 49, red = 9, cyan = 0
- Border widths: `(0, 0, 1)` for all 58 link annotations

Source finding:

- `paper/main.tex` is the active manuscript source.
- `paper/iclr2026_conference_official_shell.tex` is an inactive template shell
  and is not the active paper build target.
- The active manuscript preamble loads plain `\usepackage{hyperref}` but does
  not explicitly lock `citebordercolor`, `linkbordercolor`, `urlbordercolor`,
  or `pdfborder`.
- The current PDF already has green citation/URL boxes, red internal-reference
  boxes, and no cyan, but the target is to make that behavior explicit and
  reproducible.
- Use the documented manual LaTeX flow from `paper/`: `pdflatex`, `bibtex`,
  and repeated `pdflatex` passes before export.

## Role-Model Target

Install the same explicit hyperref policy as the visible VLA-v4 role model:

```tex
\usepackage{hyperref}
\hypersetup{
  colorlinks=false,
  pdfborder={0 0 1},
  citebordercolor={0 1 0},
  linkbordercolor={1 0 0},
  urlbordercolor={0 1 0}
}
```

## Execution Plan

1. Add the VLA `\hypersetup` block immediately after `\usepackage{hyperref}`
   in `paper/main.tex`.
2. Rebuild manually from `paper/` with `pdflatex`, `bibtex`, and repeated
   `pdflatex` passes.
3. If the log asks for another pass for cross-references, run the final
   canonical pass before recording metadata.
4. Copy the rebuilt `paper/main.pdf` to `C:/Users/wangz/Downloads/10.pdf`.
5. Remove local `paper/main.pdf` after export.
6. Recompute page count, byte size, SHA256, annotation colors, border widths,
   and link pages from the final Downloads PDF.
7. Render every page that contains link annotations into
   `tmp/pdfs/paper10_after`.
8. Visually inspect rendered affected pages:
   - green citation and URL boxes are crisp and aligned;
   - red internal-reference boxes are crisp and aligned;
   - no cyan boxes appear;
   - layout, figures, tables, headers, and page count remain stable.
9. Update README/status/audit/version/validation metadata with the new hash and
   VLA-style boxed-link inventory.
10. Validate build logs, diff hygiene, final PDF hash, and absence of local
    `paper/main.pdf`.
11. Remove Paper10 temp renders, leaving only the shared role-model render
    directory.
12. Stage only Paper10 source and metadata files, commit, push, and verify a
    clean repository before moving to Paper9.

## Non-Goals

- Do not alter experiment results, claims, figures, tables, bibliography
  content, or page count.
- Do not add or remove citations, references, URLs, or template examples merely
  to change link counts.
- Do not edit inactive template sources.
- Do not leave intermediate PDFs or render folders behind.

## Completion Evidence

- Added the explicit VLA `\hypersetup` block immediately after
  `\usepackage{hyperref}` in active `paper/main.tex`.
- Rebuilt from `paper/` with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
- Exported canonical PDF: `C:/Users/wangz/Downloads/10.pdf`
- Pages: 25
- Size: 402,304 bytes
- SHA256: `4725EDD0D207DA11826D5417E9019E81192B06A9B9A344D31B2C36E7E60C1E95`
- Link inventory: 58 annotations on pages `[(2, 49), (4, 2), (5, 4), (7, 3)]`; green = 49, red = 9, cyan = 0; all borders `(0, 0, 1)`.
- Visual audit: rendered pages 2, 4, 5, and 7; green citation/URL boxes and red internal-reference boxes are crisp and aligned.
- Local `paper/main.pdf`: removed after export.
