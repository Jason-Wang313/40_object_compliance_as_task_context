# Literature Map

## Working field box
Soft object manipulation, tactile state inference, contact-rich control, deformable handling, and compliant interaction for grasping/insertion/pressing.

## Working thesis
The strongest direction is not "learn object compliance as a static property" but "treat compliance as task context inferred from the action-conditioned interaction history, then use that inferred context to change the robot's control or estimation regime."

## Anchor prior work

### Static compliance/material estimation
- **Learning Object Compliance via Young's Modulus from Single Grasps using Camera-Based Tactile Sensors**
  - Problem claimed: estimate compliance/material softness from a grasp.
  - Actual mechanism: tactile/proprioceptive/force features mapped to a scalar compliance target.
  - Hidden assumptions: compliance is object-centric, stationary, and summarized by a single scalar.
  - Fixed variables: grasp family, sensor setup, object class mixture.
  - Ignored failures: geometry-compliance entanglement, anisotropy, hysteresis, damage, subtask dependence.
  - Why it matters: this is the closest object-level framing the new thesis must beat.

- **Tactile-sensing-based robotic grasping stability analysis**
  - Problem claimed: infer grasp stability from tactile cues.
  - Actual mechanism: tactile features as indicators of whether the grasp is safe.
  - Hidden assumptions: a local stability label is sufficient, task semantics do not matter.
  - Failure modes ignored: stable grasp does not imply correct task-level compliance for insertion, squeezing, or transport.

- **DeliGrasp**
  - Problem claimed: infer object properties for grasping and downstream queries.
  - Actual mechanism: property recognition from interaction plus semantic prompting.
  - Hidden assumptions: property labels are stable across tasks and semantically transferable.
  - Failure modes ignored: the queried "property" may be a task-dependent interaction regime rather than an object essence.

### Compliance as control structure
- **Impedance / admittance control and variable stiffness work**
  - Problem claimed: make manipulation robust in contact.
  - Actual mechanism: regulate robot compliance parameters.
  - Hidden assumptions: compliance is a robot-side setting, not a world-revealed latent.
  - Failure modes ignored: over-/under-compliance can be task-specific and action-dependent.

- **Compliance-aware assembly and insertion**
  - Problem claimed: complete insertion and assembly under uncertainty.
  - Actual mechanism: force-monitored control and state switching.
  - Hidden assumptions: force signatures are enough, but not explicitly treated as a latent task context.
  - Failure modes ignored: the same object can require distinct compliance regimes for different subtasks.

### Deformable / soft object handling
- **PlasticineLab and deformable manipulation lines**
  - Problem claimed: manipulate deformable objects or shape-servo them.
  - Actual mechanism: policies in simulation or tactile/vision control loops.
  - Hidden assumptions: deformability is object identity, not a context variable modulated by action.
  - Failure modes ignored: path dependence, viscoelastic relaxation, irreversible deformation, and task regime changes.

- **Soft grippers / soft hands / tactile skins**
  - Problem claimed: improve contact affordances.
  - Actual mechanism: compliant hardware and dense sensing.
  - Hidden assumptions: better sensing automatically resolves the abstraction boundary.
  - Failure modes ignored: sensing can improve observability without fixing the wrong latent variable.

### Human softness/compliance perception
- Human perception studies on softness/compliance
  - Problem claimed: softness judgments depend on touch strategy.
  - Actual mechanism: psychophysics.
  - Hidden assumptions for robotics: compliance is not independent of interaction context.
  - Value here: strong analogy, but not a direct robotics method.

## 20 hidden assumptions to challenge
1. Compliance is an intrinsic scalar of the object.
2. Compliance is stationary during an episode.
3. Young's modulus is the right summary variable.
4. One compliance estimate should serve all downstream tasks.
5. Geometry and compliance are separable.
6. Contact history can be compressed without action labels.
7. The controller can treat compliance as a nuisance parameter.
8. Compliance errors matter less than pose errors.
9. Training grasps transfer to insertion, squeezing, and pulling.
10. One sensor modality is enough.
11. First contact is representative.
12. The object response is reversible and elastic.
13. Human softness intuition maps directly to robot sensing.
14. The object is the only source of compliance; tooling is fixed.
15. Action choice does not affect the compliance signal.
16. Compliance is independent of task semantics.
17. Contact forces are informative without state-transition context.
18. Material labels are more fundamental than interaction regimes.
19. The policy can be open-loop after estimation.
20. The same estimator should serve recognition and control.

## 300-paper serious skim verdict
The top 300 papers strongly support a split between:
- object/property estimation papers,
- compliant control papers,
- tactile/contact-rich manipulation papers,
- deformable/soft object manipulation papers.

The gap is not sensing density or model size. The gap is the abstraction boundary: most methods infer a property, a control gain, or a grasp score, but not a task-context latent that changes with action history.

## 200-250-paper deep read verdict
The deep-read set suggests the most defensible novelty is:
- define compliance operationally as a latent task context,
- show that action-conditioned interaction traces identify a different latent than object-only signals,
- demonstrate downstream value in a control-relevant decision.

## 100-paper hostile prior-work set
The hostile set should include:
- classic impedance/admittance control,
- tactile stability estimation,
- object compliance / Young's modulus estimation,
- compliance-aware insertion and assembly,
- deformable manipulation benchmarks,
- tactile-driven soft grippers and skins,
- recent contact-rich tactile policies.

## Boundary
The paper becomes non-novel if it only does any of the following:
- predicts stiffness better,
- adds more sensors,
- wraps a controller around an estimator,
- introduces a new benchmark without a mechanism change,
- treats action conditioning as a superficial feature concatenation.

The strongest boundary is a genuine mechanism shift: compliance is not a nuisance parameter of the object, but a latent task context revealed by interaction.
