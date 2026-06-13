# Novelty Decision

## Chosen direction
Treat compliance as an action-conditioned task context variable inferred from interaction traces, and use that context to switch or reshape the robot's manipulation policy.

## Why this direction wins
- It breaks the default assumption that compliance is a fixed object property.
- It is closer to embodied reasoning than pure material classification.
- It can be tested with control-relevant downstream impact, not just estimation accuracy.
- It is distinct from simply increasing sensor quality or model size.
- It can be falsified by action ablation, which makes the claim honest rather than hand-wavy.

## What it is not
- Not a generic uncertainty model.
- Not an LLM planner.
- Not just a new benchmark.
- Not a pure RL recipe.
- Not a simple fusion of existing compliance estimators and controllers.

## Required evidence
- A hostile comparison against object-only compliance estimation.
- An ablation that removes action-conditioning.
- A demonstration that task-context inference improves a downstream manipulation outcome.
- A failure case showing the object-only view breaks under changing subtask or contact regime.

## Risk
The idea can collapse into "adaptive compliance estimation" if the paper does not clearly show that the latent depends on action/task context and changes the control decision in a way prior work does not capture.

## Final boundary judgment
Proceed only if the manuscript keeps the mechanism central: the interaction history defines the compliance context. If the paper drifts into "better tactile features for stiffness estimation," it loses the novelty boundary.

## V2 boundary

The v2 ablations preserve the mechanism boundary. Task ID alone and action features alone help, but the full task-action interaction is strongest. The paper now also states the deployment boundary: reliable task/context labels are required or the model needs an abstention/unknown-task mechanism.
