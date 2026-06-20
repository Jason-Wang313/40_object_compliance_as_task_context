# Paper 40 VLA Highlight Hardening Plan

Date: 2026-06-20

## Objective

Harden Paper 40's visible PDF link-box styling so it matches the VLA-v4 role-model PDF's professional red and green boxed link treatment while preserving the final 25-page object-compliance-as-task-context manuscript, its deterministic full-scale experiment, and all scientific claims.

## Plan-Start Evidence

- Canonical PDF at plan start: `C:/Users/wangz/Downloads/40.pdf`.
- Plan-start size: 373659 bytes.
- Plan-start page count: 25.
- Plan-start affected link pages: 2, 4, and 5.
- Plan-start link annotations: 8 green citation/link annotations and 5 red internal-reference annotations.
- Plan-start border state: all 13 link annotations used hidden zero-width borders, so the colored boxes were not visible.
- Plan-start LaTeX source used `\usepackage[hidelinks]{hyperref}` in `paper/main.tex`.
- Build wrapper is `scripts/build_pdf.ps1`; it builds from `paper/`, exports `C:/Users/wangz/Downloads/40.pdf`, writes ignored `data/build_status.json`, and removes local `paper/main.pdf`.
- Plan-start local `paper/main.pdf` was absent.
- The full-scale experiment remains 322,560 deterministic compliance-context rows and 7,431,782,400 represented compliance-context-control checks.

## Role-Model Style Target

Match the VLA-v4 role model's link annotation style:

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

Expected Paper 40 result after rebuild:

- Page count remains 25.
- All 8 citation/link annotations remain green.
- All 5 internal-reference annotations remain red.
- All 13 link annotations use visible border `(0, 0, 1)`.
- No experiment data, figures, tables, claims, captions, or manuscript body text changes.

## Execution Plan

1. Render the current Downloads PDF pages 2, 4, and 5 to a Paper40 baseline folder under `C:/Users/wangz/highlight_box_hardening/tmp/pdfs/`.
2. Replace `\usepackage[hidelinks]{hyperref}` in `paper/main.tex` with plain `\usepackage{hyperref}` plus the VLA-v4 `\hypersetup` block above.
3. Rebuild using `scripts/build_pdf.ps1`, which exports only `C:/Users/wangz/Downloads/40.pdf`, records ignored build metadata, and removes local `paper/main.pdf`.
4. Verify with `pypdf` that the rebuilt PDF has 25 pages, 8 green link annotations, 5 red link annotations, and 13 visible `(0, 0, 1)` borders.
5. Render affected post-change pages 2, 4, and 5 and visually inspect the boxes for role-model-like color, line weight, alignment, spacing, and legibility.
6. Update README, child status, final audit, reproducibility checklist, submission decision, version log, and full-scale execution metadata with the final hash and VLA-style visual QA evidence.
7. Remove Paper40 temporary render folders after QA while preserving the shared `role_model` render.
8. Commit and push the clean repo before moving to Paper39.

## Non-Goals

- Do not rerun the full-scale experiment.
- Do not pad content or alter the 25-page manuscript.
- Do not revise scientific claims, tables, captions, figures, or body text unless visual QA exposes a layout defect that requires a tiny local fix.

## Final QA Result

- Rebuilt canonical PDF: `C:/Users/wangz/Downloads/40.pdf`.
- Final SHA256: `B968590889B1EF2204D33F1D1207DAC49CDFF345F987E35D3D9E3C93B496CDD5`.
- Final size: 373659 bytes.
- Page count remains 25.
- Annotation inventory: 8 green citation/link boxes, 5 red internal-reference boxes, and 13 visible `(0, 0, 1)` borders.
- Visual QA rendered pages 2, 4, and 5 at 160 dpi. The boxes are thin, aligned, legible, and collision-free, matching the VLA-v4 role-model treatment.
- Local `paper/main.pdf` was removed by the build wrapper after export.
