from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
FIG = ROOT / "task_context_effect.png"
CSV = ROOT / "task_context_results.csv"


def fit_linear(x, y):
    x_ = np.c_[np.ones(len(x)), x]
    beta, *_ = np.linalg.lstsq(x_, y, rcond=None)
    return beta


def predict(beta, x):
    return np.c_[np.ones(len(x)), x] @ beta


def main():
    rng = np.random.default_rng(7)
    n_objects = 40
    n_tasks = 3
    n = 2400

    obj = rng.integers(0, n_objects, n)
    task = rng.integers(0, n_tasks, n)
    action = rng.normal(size=n)
    action2 = rng.normal(size=n)

    base_compliance = rng.normal(0.0, 1.0, n_objects)
    task_effect = np.array([-0.9, 0.0, 0.8])
    interaction = np.array([0.5, -0.2, 0.9])

    y = (
        base_compliance[obj]
        + task_effect[task]
        + interaction[task] * np.tanh(action)
        + 0.25 * action2
        + 0.15 * rng.normal(size=n)
    )

    idx = rng.permutation(n)
    train = idx[:1600]
    test = idx[1600:]

    # object-only model
    X_obj = np.c_[np.eye(n_objects)[obj], np.zeros((n, 1))]
    beta_obj = fit_linear(X_obj[train], y[train])
    pred_obj = predict(beta_obj, X_obj[test])

    # action-conditioned task context model
    task_oh = np.eye(n_tasks)[task]
    X_ctx = np.c_[np.eye(n_objects)[obj], task_oh, np.tanh(action)[:, None], action2[:, None], task_oh * np.tanh(action)[:, None]]
    beta_ctx = fit_linear(X_ctx[train], y[train])
    pred_ctx = predict(beta_ctx, X_ctx[test])

    rmse_obj = float(np.sqrt(np.mean((pred_obj - y[test]) ** 2)))
    rmse_ctx = float(np.sqrt(np.mean((pred_ctx - y[test]) ** 2)))

    # downstream threshold task
    target = (y[test] > 0.2).astype(int)
    acc_obj = float(np.mean((pred_obj > 0.2).astype(int) == target))
    acc_ctx = float(np.mean((pred_ctx > 0.2).astype(int) == target))

    # plot
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    means = [
        y[task == 0].mean(),
        y[task == 1].mean(),
        y[task == 2].mean(),
    ]
    errs = [
        y[task == 0].std() / np.sqrt(np.sum(task == 0)),
        y[task == 1].std() / np.sqrt(np.sum(task == 1)),
        y[task == 2].std() / np.sqrt(np.sum(task == 2)),
    ]
    ax.bar(["task A", "task B", "task C"], means, yerr=errs, color=["#184e77", "#1e6091", "#34a0a4"])
    ax.set_title("Same objects, different effective compliance by task context")
    ax.set_ylabel("effective compliance latent")
    fig.tight_layout()
    fig.savefig(FIG, dpi=220)

    with CSV.open("w", encoding="utf-8") as f:
        f.write("model,rmse,threshold_acc\n")
        f.write(f"object_only,{rmse_obj:.4f},{acc_obj:.4f}\n")
        f.write(f"task_context,{rmse_ctx:.4f},{acc_ctx:.4f}\n")

    print({"rmse_obj": rmse_obj, "rmse_ctx": rmse_ctx, "acc_obj": acc_obj, "acc_ctx": acc_ctx})


if __name__ == "__main__":
    main()
