# Hostile Reviewer Response

## Short Response

The paper is no longer a small synthetic ablation. V3 evaluates
compliance-as-task-context across 16 object families, 14 tasks, 12 regimes, 15
interfaces, 8 seeds, label-noise/OOD stress, context aliasing, downstream regret,
unsafe force, calibration, abstention, and cost.

## Strongest Objection

"The context model only wins because it receives extra information."

## Response

Accepted and tested. V3 compares object-only, static modulus, task-only,
action-only, object-task, object-action, task-action without interaction,
task-action interaction, tactile statistics, history summaries, calibrated
context, abstention, overcompressed context, and oracle context. The paper does
not claim extra information is free; it measures representation cost,
calibration, abstention, OOD failure, and unsafe-force reduction.

## Revised Claim

Compliance context is useful when it preserves control-relevant distinctions
that object-only labels collapse. The final claim is scoped to deterministic
analytic evidence and explicitly requires reliable task context, calibration, or
abstention under unknown tasks.
