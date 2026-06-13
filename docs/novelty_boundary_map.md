# Novelty Boundary Map

## Center claim under test
Compliance is best treated as task context inferred through action, not as a static nuisance parameter or isolated object attribute.

## Boundary with nearby prior art

### Already-covered territory
- Static compliance estimation from tactile/force/grasp traces.
- Compliance-aware impedance/admittance control.
- Deformable object manipulation with learned policies.
- Property-conditioned grasping.

### Uncovered territory
- Explicitly conditioning compliance inference on task phase or subtask intent.
- Showing that the same object yields different effective compliance under different actions.
- Using compliance as a latent switch for control regime selection.
- Demonstrating failure when one assumes a single compliance scalar across tasks.

### Weak novelty
- Bigger tactile encoder.
- More data from the same grasp setup.
- Another benchmark without a mechanism change.
- Adding a verifier to accept/reject a compliance estimate.

### Strong novelty
- A latent compliance model with action-conditioned state transitions.
- An ablation showing task-context collapse when the latent is forced to be object-only.
- A control loop that changes behavior based on the inferred compliance context.

## Adversarial boundary checks
1. If the method only predicts Young's modulus, it is too close to compliance estimation.
2. If the method only uses contact forces to tune impedance online, it is too close to classical adaptive control.
3. If the method only classifies soft vs hard objects, it is too weak.
4. If the method only conditions on task ID but not on action history, the "task context" claim is thin.
5. If the method only runs on simulation, the claim is not yet robust enough for embodied intelligence.
## Novelty Boundary Map

### Core claim boundary
The paper is novel only if compliance is treated as a latent task context inferred from action-conditioned interaction traces, not as a static object property or a robot-side control gain.

### What is inside the boundary
- Action-conditioned compliance inference.
- Task-context-dependent compliance values for the same object.
- Downstream control or decision changes that depend on the inferred context.
- A mechanistic argument plus a runnable counterexample showing object-only modeling fails.

### What is outside the boundary
- Better stiffness regression.
- More sensors.
- Bigger encoders.
- A new benchmark without mechanism change.
- Generic uncertainty modeling.
- Active learning.
- LLM planning.
- Pure reinforcement learning.
- A controller that simply receives an extra scalar estimate.

### Boundary tests
1. If the method still works when action history is removed, the core thesis is weakened.
2. If the method is equivalent to concatenating more features, the central mechanism is not new.
3. If the downstream gain disappears when the task changes, the claim is too narrow.
4. If the latent cannot be described as task context, the paper collapses back to object compliance estimation.

### Field box
Soft object manipulation and contact-rich manipulation are the field box, but the mechanism shift is about the abstraction boundary for compliance.

## V2 boundary

Inside the claim: action-conditioned task-context compliance in a synthetic setting where the task label and action trace are reliable.

Outside the claim: unknown-task or noisy-task deployment. With 30% task-label flips, the full model's RMSE rises to 0.706 and threshold accuracy falls to 0.883.
