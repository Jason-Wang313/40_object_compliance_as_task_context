# Reproducibility Checklist

- [x] Full-scale command: `python scripts/run_full_scale_compliance_context_suite.py`
- [x] Build command: `powershell -ExecutionPolicy Bypass -File scripts/build_pdf.ps1`
- [x] Seed-level CSV: `results/full_scale/seed_metrics.csv`
- [x] Aggregate CSV: `results/full_scale/aggregate_metrics.csv`
- [x] Noise/OOD CSV: `results/full_scale/noise_sensitivity.csv`
- [x] Alias CSV: `results/full_scale/context_alias_metrics.csv`
- [x] Representative trace CSV: `results/full_scale/representative_interaction_trace.csv`
- [x] Summary JSON: `results/full_scale/experiment_summary.json`
- [x] Runner validation JSON: `results/full_scale/experiment_validation.json`
- [x] Final artifact validation JSON: `results/full_scale/validation.json`
- [x] LaTeX tables: `results/full_scale/full_scale_*.tex`
- [x] Figures: `figures/full_scale/*.pdf`
- [x] Canonical PDF path: `C:/Users/wangz/Downloads/40.pdf`
- [x] Canonical PDF page count: 25
- [x] Canonical PDF SHA256: `C911F798D4C04F65867FAE19A200248D81ED9FEA9002A04089F02863C62D12B3`
- [x] Local generated `paper/main.pdf` removed after build.
- [x] Final PDF rendered to PNGs and visually checked.
- [x] Log scan passed for fatal errors, undefined references, unresolved citations, citation-change warnings, and overfull boxes.
- [ ] Pinned package environment.
- [ ] Continuous integration.

The experiment is deterministic and RAM-light: seed rows are streamed to disk,
aggregate accumulators are kept compact, and dense traces are stored only for
the representative interaction figure.
