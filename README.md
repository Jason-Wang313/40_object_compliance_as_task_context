# Object Compliance as Task Context

Paper 40 in the robotics 60-paper batch.

This repository contains an ICLR-style paper arguing that compliance should often be modeled as an action-conditioned task context rather than only as a static object property. A small synthetic study compares an object-only estimator against a task-context estimator.

Main artifacts:
- `paper/main.tex` and `paper/main.pdf`: paper source and compiled PDF.
- `paper/experiments.py`: deterministic synthetic experiment.
- `paper/task_context_results.csv`: core result table.
- `paper/task_context_effect.png`: generated figure.
- `docs/`: literature sweep, novelty analysis, claims, reviewer attacks, and final audit.

Build:

```powershell
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
