# Object Compliance as Task Context

Paper 40 in the robotics 60-paper batch, v3 final full-scale verified.

This repository contains a final 25-page ICLR-style manuscript arguing that
object compliance is often an action-conditioned task context rather than only a
static object/material property. The v3 suite evaluates whether compliance
representations preserve downstream control decisions under task, action,
history, contact-regime, label-noise, OOD, abstention, and unsafe-force stress.

Main artifacts:
- `paper/main.tex`: final manuscript source.
- `C:/Users/wangz/Downloads/40.pdf`: canonical final PDF, 25 pages.
- `scripts/run_full_scale_compliance_context_suite.py`: deterministic full-scale compliance-context runner.
- `results/full_scale/`: seed rows, aggregate rows, stress CSVs, generated tables, validation, and summary metadata.
- `figures/full_scale/`: generated PDF figures used in the manuscript.
- `scripts/build_pdf.ps1`: canonical build/export script that copies only the final PDF to Downloads and removes local `paper/main.pdf`.
- `docs/`: execution plan, claims, audit trail, reviewer attacks, readiness decision, and reproducibility notes.

Build:

```powershell
python scripts/run_full_scale_compliance_context_suite.py
powershell -ExecutionPolicy Bypass -File scripts/build_pdf.ps1
```

Final validation:
- Downloads PDF: `C:/Users/wangz/Downloads/40.pdf`
- Pages: 25
- File size: 373,659 bytes
- SHA256: `C911F798D4C04F65867FAE19A200248D81ED9FEA9002A04089F02863C62D12B3`
- Local `paper/main.pdf`: absent after canonical build
- Visual render check: passed on the final Downloads PDF
