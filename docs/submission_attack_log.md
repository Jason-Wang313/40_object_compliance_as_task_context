# Submission Attack Log

Generated: 2026-06-15 21:57:08 +01:00

## Attack Rounds

1. The original result was too small.
   - Action: expanded to 16 object families, 14 tasks, 12 regimes, 15 interfaces, 8 seeds, 322,560 seed rows, and 7,431,782,400 represented checks.
2. The context model just gets extra features.
   - Action: compared object-only, task-only, action-only, object-task, object-action, task-action, history, calibrated, abstention, overcompressed, and oracle interfaces.
3. RMSE is not control.
   - Action: added downstream regret and unsafe force metrics.
4. Task labels can be noisy.
   - Action: added label-noise and OOD sensitivity.
5. Unknown tasks require safety behavior.
   - Action: added uncertainty abstention and OOD failure metrics.
6. Static material properties are still useful.
   - Action: retained object-only and static modulus baselines and framed them as useful priors, not sufficient contexts.
7. Cost can reverse rankings.
   - Action: added representation cost and cost/abstention tradeoff.
8. Visual/layout defects could hide problems.
   - Action: rendered the final Downloads PDF to PNGs and inspected contact sheet and figure pages.

## Final Stopping Point

The paper is final under the requested analytic full-scale standard. Remaining
future work is real tactile logs, hardware manipulation outcomes, trained
context encoders, and physical OOD validation, all named as limitations.
