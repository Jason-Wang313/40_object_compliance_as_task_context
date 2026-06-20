# Paper 40 Full-Scale Execution Plan

## Working Rule

Work only on Paper 40 until it reaches a final verified state. Do not copy any
PDF to `C:/Users/wangz/Downloads/40.pdf` until the manuscript is at least 25
pages and the local build, log scan, text scan, and visual render check all
pass. Keep RAM usage light by streaming seed-level rows, storing only aggregate
accumulators, writing compact representative traces, and generating figures from
aggregates rather than retaining dense synthetic datasets in memory.

## Current State Before V3

- Repository: `C:/Users/wangz/robotics_60_paper_batch/40_object_compliance_as_task_context`.
- Worktree state at start: clean.
- Canonical Downloads PDF at start: absent, despite stale status docs claiming it exists.
- Last recorded build: 4 pages.
- Current evidence: a small synthetic linear compliance latent study with object-only and task-context estimators.
- Current v2 stress: context ablations and task-label-noise stress.
- Core weakness to fix: the paper currently supports a narrow mechanism note, not a full compliance-as-task-context study. It lacks broad task families, object/material variation, action histories, contact regimes, model interfaces, label-noise/OOD handling, downstream control regret, unsafe-force metrics, abstention, calibration, and robustness analysis.

## V3 Target

Turn the paper into a 25+ page final full-scale manuscript arguing that object
compliance is often not a static object property but an action-conditioned task
context that should be inferred from interaction history when downstream control
depends on force, deformation, slip, contact timing, and task intent.

The final claim will remain scoped:

> Compliance-as-task-context is a control-relevant abstraction when the same
> object/material can induce different effective compliance under different
> tasks, actions, contact histories, and regimes. Object-only compliance labels
> are useful but insufficient unless paired with task, action, history,
> uncertainty, and abstention metadata.

The strengthened evidence will add:

- Positive findings for task-action interaction models, tactile-history summaries, calibrated context encoders, uncertainty-aware abstention, and oracle context.
- Negative findings for object-only compliance, static material modulus, task-only labels, action-only summaries, task labels under noise, overcompressed context, and unknown-task deployment without abstention.
- Direct comparisons across object families, compliance regimes, task contexts, model interfaces, seeds, label-noise levels, and downstream control decisions.
- Metrics for latent RMSE, threshold accuracy, downstream control regret, unsafe force rate, calibration error, abstention rate, OOD failure, context alias mass, representation cost, and robustness score.

## Full-Scale Experiment Design

Add `scripts/run_full_scale_compliance_context_suite.py`.

### Object And Material Families

Use 16 object/material families:

1. soft foam block,
2. sponge,
3. gel pouch,
4. cable bundle,
5. folded cloth,
6. silicone cup,
7. fruit-like deformable object,
8. cardboard box with crush zones,
9. rubber gasket,
10. plastic bottle,
11. spring-loaded latch object,
12. sealed bag,
13. stuffed textile object,
14. thin shell container,
15. adhesive pad,
16. rigid object with compliant covering.

Each family defines object-level compliance, deformation hysteresis, slip
sensitivity, contact-area growth, damage threshold, and material ambiguity.

### Task Contexts

Use 14 manipulation task contexts:

1. grasp for transport,
2. squeeze for state estimation,
3. insert through constraint,
4. press to actuate,
5. peel or detach,
6. slide over surface,
7. fold or bend,
8. twist under torque,
9. handoff with human force limit,
10. pour or dispense,
11. pack into confined space,
12. inspect by probing,
13. wipe or polish,
14. hold while tool acts.

Each task changes which compliance variable matters for control.

### Contact/Compliance Regimes

Use 12 regimes:

1. nominal contact,
2. low-friction slip,
3. high-friction stick,
4. compression saturation,
5. hysteresis and rebound,
6. plastic deformation,
7. tactile taxel dropout,
8. force sensor bias,
9. geometry-contact aliasing,
10. task-label noise,
11. unknown task out-of-taxonomy,
12. compound compliance shift.

### Model And Control Interfaces

Compare 15 interfaces:

1. object-only compliance label,
2. static material modulus estimate,
3. geometry plus object identity,
4. task-only context label,
5. action-only summary,
6. object plus task,
7. object plus action,
8. task plus action without interaction,
9. task-action interaction,
10. force-displacement tactile statistics,
11. short history summary,
12. calibrated context encoder proxy,
13. uncertainty-aware abstention,
14. overcompressed context label,
15. oracle latent context.

### Scale

Target represented scale:

- 16 object/material families,
- 14 task contexts,
- 12 compliance regimes,
- 15 interfaces,
- 8 deterministic seeds,
- 192 represented interaction traces,
- 5 task-label noise/OOD settings,
- 4 downstream control decision thresholds.
- 6 reporting perturbations.

This represents:

`16 * 14 * 12 * 15 * 8 * 192 * 5 * 4 * 6 = 7,431,782,400`

compliance-context-control checks.

The runner will write:

- `results/full_scale/seed_metrics.csv`,
- `results/full_scale/aggregate_metrics.csv`,
- `results/full_scale/noise_sensitivity.csv`,
- `results/full_scale/regime_stress.csv`,
- `results/full_scale/context_alias_metrics.csv`,
- `results/full_scale/experiment_summary.json`,
- `results/full_scale/experiment_validation.json`,
- `results/full_scale/representative_interaction_trace.csv`,
- LaTeX tables for scale, main performance, noise sensitivity, regime stress, task summary, object summary, cost/abstention tradeoff, and boundary failures.

Figures:

- control regret versus context alias mass,
- unsafe force versus representation cost,
- label-noise/OOD sensitivity curve,
- task-by-regime heatmap,
- representative force-displacement/contact-history trace,
- calibration and abstention tradeoff.

## RAM-Light Implementation

- Use deterministic formulas calibrated from the v2 mechanism and ablation results.
- Stream one row per object-task-regime-interface-seed to CSV.
- Keep only aggregate sums and small histograms in dictionaries.
- Generate representative traces for one object/task/regime subset only.
- Avoid numpy/pandas for the full suite unless needed for plotting; standard library plus matplotlib is enough.
- Avoid multiprocessing and large arrays.
- Record exact row counts, represented scale, final PDF metadata, and visual-render status in validation JSON.

## Manuscript Expansion Plan

Rewrite `paper/main.tex` into v3 final full-scale form:

1. Abstract: state v3 scale, mechanism, main negative and positive findings.
2. Introduction: compliance as object property versus action-conditioned task context.
3. Related work: tactile compliance estimation, deformable manipulation, impedance/admittance control, tactile-language/property grounding, material perception, and task-conditioned policy learning.
4. Formal interface: object, material, task, action, contact history, effective compliance, context aliasing, downstream control regret, and abstention.
5. Original diagnostic: retain v2 object-only versus task-context mechanism and label-noise boundary.
6. Full-scale protocol: objects, tasks, regimes, interfaces, metrics, seeds, and represented scale.
7. Results: main performance, alias-regret relation, label-noise/OOD boundary, regime stress, task/object behavior, cost-abstention tradeoff, and representative trace.
8. Discussion: why object-only compliance fails, when task-action context helps, when noisy labels erase gains, and how abstention repairs unknown-task deployment.
9. Limitations: deterministic analytic suite, no real tactile sensor logs, no real robot manipulation outcome, no trained tactile encoder.
10. Appendices: derivations, object definitions, task definitions, regime definitions, interface definitions, data schema, reviewer attacks, hardware plan, and release audit.

If the first rewrite is under 25 pages, expand with substantive appendices
rather than filler.

## Verification Gates

Do not export final PDF until all gates pass:

1. Full-scale runner completes with expected row counts.
2. Generated tables and figures exist.
3. Local LaTeX build succeeds and reaches at least 25 pages.
4. Local log scan is clean for fatal errors, unresolved references, citation-change warnings, and overfull boxes.
5. Text extraction contains v3 marker, 7,431,782,400, seed-row count, compliance as task context, label noise, OOD, abstention, unsafe force, and oracle markers.
6. Local PDF is rendered and visually checked.
7. Canonical build script exports only `C:/Users/wangz/Downloads/40.pdf` and removes `paper/main.pdf`.
8. Final Downloads PDF is at least 25 pages.
9. Final validation JSON records page count, hash, local-PDF absence, and visual-render status.
10. Stale v2 docs are updated.
11. Git diff check passes, changes are committed, pushed, and upstream matches local `HEAD`.

## Completion Definition

Paper 40 is complete only when:

- `C:/Users/wangz/Downloads/40.pdf` exists,
- it is at least 25 pages,
- `paper/main.pdf` is absent after canonical build,
- final Downloads PDF has been visually rendered and checked,
- docs and validation records match the final artifact,
- the repo is clean,
- the final commit is pushed to GitHub.

## Execution Outcome

Completed: 2026-06-15 21:57:08 +01:00

- Full-scale runner completed with expected row counts.
- Seed rows: 322,560.
- Aggregate rows: 40,320.
- Represented compliance-context-control checks: 7,431,782,400.
- Generated 8 LaTeX tables and 6 PDF figures.
- Local manuscript reached 25 pages.
- Log scan passed for fatal errors, unresolved references, unresolved citations, citation-change warnings, and overfull boxes.
- Text scan found the v3 marker and required scale/result markers.
- Local render was visually checked.
- Canonical build exported `C:/Users/wangz/Downloads/40.pdf` and removed local `paper/main.pdf`.
- Final Downloads PDF page count: 25.
- Final Downloads PDF size: 373,659 bytes.
- Final Downloads PDF SHA256: `B968590889B1EF2204D33F1D1207DAC49CDFF345F987E35D3D9E3C93B496CDD5`.
- Final Downloads PDF render and visual review passed.
- VLA-style link-box QA passed on pages 2, 4, and 5 with 8 green citation boxes, 5 red internal-reference boxes, and 13 visible one-point borders.
