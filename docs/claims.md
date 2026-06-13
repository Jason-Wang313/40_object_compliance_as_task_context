# Claims

## Core claim
Compliance in contact-rich manipulation is not just an object attribute or nuisance parameter; it is a task-context variable that emerges from the action-conditioned interaction history and should be inferred as such.

## Supporting claims
- Object-only compliance estimates lose information needed for downstream manipulation.
- Different manipulation subtasks can induce different effective compliance contexts on the same object.
- Action-conditioned inference can improve control decisions compared with static stiffness estimation.
- A latent context model provides a better bridge between tactile sensing and manipulation policy than a single scalar modulus.
- The same object can legitimately support different compliance interpretations depending on the action sequence and task goal.

## Claims that need careful wording
- "Generalizes across objects" should only be claimed if backed by tests on multiple materials and geometries.
- "Task context" should be defined operationally, not philosophically.
- "Improves manipulation" should refer to a measured downstream task, not just prediction metrics.
- "Better bridge" should remain a mechanistic claim unless a real-robot study is added.

## Unsupported until proven
- Universality across all contact-rich tasks.
- Superior performance over every adaptive control baseline.
- Causal interpretation of the latent without intervention/ablation evidence.
- Any claim that the method is sufficient without action-conditioning.
- V2 boundary: the full task-action interaction gives the best synthetic result, but task-label noise degrades it. At 30% task-label flips, RMSE rises to 0.706 and threshold accuracy falls to 0.883.
