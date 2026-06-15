# Novelty Decision

## Chosen Thesis

Compliance in contact-rich manipulation should often be treated as
action-conditioned task context, not only as a static object/material property.

## Field Assumption Broken

The broken assumption is that one object-level compliance estimate can serve
every downstream manipulation task. The paper shows that safe force and
deformation decisions can depend on task, action, history, and regime.

## Central Mechanism

Use context aliasing: two interactions can share an object compliance label but
require different safe control decisions. A representation is evaluated by
whether it preserves the distinctions needed to reduce control regret and unsafe
force.

## Why This Is Novel Enough

Nearby work estimates compliance, uses compliance in controllers, or studies
deformable manipulation. This paper makes the abstraction boundary itself the
object of study: when should compliance be an object property, and when must it
be a task/action/history context?

## Rejected Directions

- Bigger tactile model as the primary contribution.
- Static compliance-estimation benchmark only.
- Hardware claim without hardware evidence.
- Unscoped claim that object compliance labels are useless.
- Final RMSE-only evaluation.

## Final Direction

The final paper is a mechanism and evaluation contribution:
1. Define compliance as task context, context aliasing, and downstream compliance regret.
2. Show why object-only labels can be insufficient for safe force decisions.
3. Evaluate 15 interfaces over a full-scale deterministic compliance-context suite.
4. Identify when task-action interaction, history, calibration, and abstention repair aliasing.
5. Provide reporting checklists and hardware deployment criteria.
