# Reviewer Attacks

1. This is just compliance estimation with different words.
2. Task context is vague and not formally operationalized.
3. Action-conditioning may be an implementation detail, not a mechanism.
4. The paper may confuse object compliance with controller compliance.
5. Any gains may come from more sensors or a better encoder.
6. The downstream task may be too narrow to justify the thesis.
7. The method may collapse to existing adaptive impedance control.
8. There may be no evidence that the latent context is needed.
9. The work may not transfer beyond the training grasp family.
10. The result could be benchmark-specific and not a field-level shift.
11. The synthetic experiment might be too simple to support the philosophical framing.
12. The paper might be guilty of redefining an old concept without changing the mechanism.
13. The task-context model may simply be using more features or a clean task label.

## Best responses the paper will need
- Clear formal definition of task-context compliance.
- Strong ablations against object-only and action-agnostic baselines.
- Downstream control evidence.
- Honest limitation on the scope of generalization.
- A direct statement that the evidence is mechanistic and not yet a broad real-robot claim.
- Add v2 ablations: object+task, object+action, task+action without interaction, full task-action interaction, and task-label noise.
