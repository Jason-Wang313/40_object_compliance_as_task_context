# Plan

## Original Construction

1. Inspect the existing repo and prior artifacts.
2. Build literature and novelty scaffolding around compliance estimation, deformable manipulation, tactile sensing, and compliance-aware control.
3. Draft the initial mechanism paper and deterministic synthetic experiment.
4. Add v2 context ablations and task-label noise stress.
5. Compile a numbered PDF and record recovery notes.

## V3 Full-Scale Execution

1. Write a detailed per-paper execution plan before touching Paper40.
2. Replace the narrow v2 mechanism note with a RAM-light full-scale deterministic compliance-context suite.
3. Evaluate 16 object/material families, 14 task contexts, 12 regimes, 15 interfaces, and 8 seeds.
4. Stream 322,560 seed-level rows and aggregate to 40,320 object-task-regime-interface rows.
5. Generate noise/OOD, regime, alias, cost/abstention, task, object, and boundary-failure artifacts.
6. Generate manuscript figures and LaTeX table snippets under `figures/full_scale/` and `results/full_scale/`.
7. Rewrite `paper/main.tex` into a 25-page final manuscript with protocol, results, discussion, limitations, appendices, and reproducibility details.
8. Build locally, scan logs and text, render the PDF, inspect visual layout, and rebuild/export.
9. Export only the final verified manuscript to `C:/Users/wangz/Downloads/40.pdf`.
10. Update docs, validation files, and status records to match the final artifact.
11. Commit and push before moving to Paper41.

## Final Acceptance State

- Final PDF: `C:/Users/wangz/Downloads/40.pdf`
- Page count: 25
- Represented checks: 7,431,782,400
- Seed rows: 322,560
- Aggregate rows: 40,320
- Local `paper/main.pdf`: absent
- Visual render: passed
