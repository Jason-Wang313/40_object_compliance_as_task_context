# Object Compliance as Task Context

Paper 40 in the robotics 60-paper batch, v2-hardened.

This repository contains an ICLR-style paper arguing that compliance should often be modeled as an action-conditioned task context rather than only as a static object property. A small synthetic study compares an object-only estimator against a task-context estimator.

Main artifacts:
- `paper/main.tex`: paper source.
- `C:/Users/wangz/Downloads/40.pdf`: canonical compiled PDF.
- `paper/experiments.py`: deterministic synthetic experiment.
- `paper/task_context_results.csv`: core result table.
- `docs/context_ablation_stress.csv`: v2 feature-ablation stress.
- `docs/task_label_noise_stress.csv`: v2 task/context label-noise stress.
- `paper/task_context_effect.png`: generated figure.
- `docs/`: literature sweep, novelty analysis, claims, reviewer attacks, and final audit.

Build:

```powershell
python paper/experiments.py
python paper/experiments.py --stress-only
powershell -ExecutionPolicy Bypass -File scripts/build_pdf.ps1
```
