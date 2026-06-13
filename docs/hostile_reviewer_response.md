# Hostile Reviewer Response

## Short Response

The paper is a mechanism note. It claims that the task-action interaction can define effective compliance in a synthetic contact-rich setting. It does not claim a universal compliance estimator.

## Strongest Objection

The full model may win only because it receives clean task labels and more features.

## Response

Accepted and tested. Object + task improves RMSE to 0.489, object + action reaches 0.777, and task + action without interaction reaches 0.334. The full task-action interaction reaches 0.156. Under task-label noise, the advantage degrades: 30% task-label flips raise RMSE to 0.706 and lower threshold accuracy to 0.883.

## Revised Claim

Action-conditioned task context is useful when the task/context label and action trace are reliable. Unknown or noisy task contexts require calibration, abstention, or another inference layer.

