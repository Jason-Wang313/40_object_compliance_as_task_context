# Submission Version Log

## v1

- Produced literature docs, deterministic experiment, paper source, bibliography, figure, and numbered PDF after manual bibliography recovery.
- Main result: task-context model outperformed object-only estimator on the initial synthetic study.

## v2

- Added context ablations and task-label noise stress.
- Narrowed the claim to reliable action/task context.
- Added canonical Downloads-only PDF build script.

## v3

- Wrote `docs/full_scale_execution_plan.md` before changing the paper.
- Added `scripts/run_full_scale_compliance_context_suite.py`.
- Generated 322,560 seed rows and 40,320 aggregate rows.
- Represented 7,431,782,400 compliance-context-control checks.
- Compared 15 interfaces across 16 objects, 14 tasks, 12 regimes, and 8 seeds.
- Added label-noise/OOD, context alias, regret, unsafe-force, calibration, abstention, task, object, and regime stress artifacts.
- Added full-scale figures and tables under `figures/full_scale/` and `results/full_scale/`.
- Rewrote `paper/main.tex` into a 25-page final manuscript with appendices.
- Exported canonical final PDF to `C:/Users/wangz/Downloads/40.pdf`.
- Verified final PDF hash, page count, log cleanliness, text markers, local `paper/main.pdf` absence, and visual render.

## v3 visual hardening

- Rebuilt the same 25-page manuscript with visible VLA-style red/green link boxes.
- Verified affected pages 2, 4, and 5 by PNG render.

Decision: final v3 full-scale verified.
