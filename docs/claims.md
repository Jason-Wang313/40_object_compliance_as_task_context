# Claims

## Main Claim

Object compliance is often not a sufficient object-only property for downstream
robot control. In contact-rich manipulation, effective compliance can be an
action-conditioned task context revealed by interaction history and contact
regime.

## Strengthened V3 Claim

Object-only compliance labels are useful priors, but they can alias
control-distinct situations. Compliance representations should preserve task,
action, history, calibration, OOD/label-noise, and abstention information when
safe force, deformation, slip, or damage decisions depend on those variables.

## Supporting Findings

- Full-scale suite: 16 object/material families, 14 tasks, 12 regimes, 15 interfaces, 8 seeds, 322,560 seed rows, and 7,431,782,400 represented checks.
- Object-only labels: RMSE 0.710, threshold accuracy 0.309, control regret 0.832, unsafe force 0.752, alias mass 0.732.
- Static material modulus remains weak: RMSE 0.686, unsafe force 0.725.
- Task-action interaction improves to RMSE 0.240, threshold accuracy 0.779, regret 0.226.
- Calibrated context encoder improves to RMSE 0.187, threshold accuracy 0.855, regret 0.071, unsafe force 0.226.
- Uncertainty abstention reduces unsafe force to 0.170 and OOD failure to 0.064.
- Oracle latent context is an upper bound, not a deployable method.

## Formal Claim Status

- The paper includes formal definitions for object-only compliance, compliance as task context, context aliasing, and downstream compliance regret.
- The paper includes a proposition showing that the same object compliance label can require different safe force decisions under different tasks.
- The paper does not claim real-robot performance or universal compliance estimation.

## Honest Limits

- The suite is deterministic and analytic rather than hardware deployment.
- Interfaces are controlled proxies, not trained tactile encoders.
- The results support a mechanism and evaluation protocol, not a finished robot controller.
