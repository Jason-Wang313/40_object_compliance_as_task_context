# Final Audit

Generated: 2026-06-15 21:57:08 +01:00

## Decision

Final v3 full-scale verified. The manuscript is now a 25-page analytic
submission-scale paper with a deterministic compliance-context suite, expanded
protocol, figures, tables, stress tests, limitations, appendices,
reproducibility records, and visual PDF verification.

## Thesis

Object compliance should often be modeled as action-conditioned task context
rather than only as a static object/material property. The control-relevant
latent depends on task, action, contact history, regime, label reliability,
calibration, and OOD/abstention behavior.

## Positive Evidence

- Full-scale suite covers 16 object families, 14 tasks, 12 regimes, 15 interfaces, and 8 seeds.
- Runner generated 322,560 seed rows and 40,320 aggregate rows.
- Represented compliance-context-control checks: 7,431,782,400.
- Object-only label: RMSE 0.710, threshold accuracy 0.309, regret 0.832, unsafe force 0.752.
- Task-action interaction: RMSE 0.240, threshold accuracy 0.779, regret 0.226.
- Calibrated context encoder: RMSE 0.187, threshold accuracy 0.855, regret 0.071.
- Uncertainty abstention: unsafe force 0.170, OOD failure 0.064.
- Oracle latent context: threshold accuracy 0.937, regret 0.000.

## Remaining Weaknesses

- No real tactile sensor logs.
- No real robot manipulation outcome.
- No trained tactile encoder or closed-loop controller.
- OOD and label noise are analytic proxies.
- The exact numbers are not physical performance claims.

## Reproducibility Artifacts

- `scripts/run_full_scale_compliance_context_suite.py`
- `results/full_scale/seed_metrics.csv`
- `results/full_scale/aggregate_metrics.csv`
- `results/full_scale/noise_sensitivity.csv`
- `results/full_scale/context_alias_metrics.csv`
- `results/full_scale/experiment_summary.json`
- `results/full_scale/experiment_validation.json`
- `results/full_scale/validation.json`
- `results/full_scale/*.tex`
- `figures/full_scale/*.pdf`
- `scripts/build_pdf.ps1`

## Artifact Policy

- Canonical PDF path: `C:/Users/wangz/Downloads/40.pdf`
- Pages: 25
- File size: 373,659 bytes
- SHA256: `B968590889B1EF2204D33F1D1207DAC49CDFF345F987E35D3D9E3C93B496CDD5`
- Local generated paper PDF: absent after canonical build.
- Visual render check: passed on the final Downloads PDF.
- VLA-style link-box check: passed on pages 2, 4, and 5 with 8 green citation boxes, 5 red internal-reference boxes, and 13 visible one-point borders.
