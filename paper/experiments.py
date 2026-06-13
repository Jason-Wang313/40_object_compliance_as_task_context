from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
FIG = ROOT / "task_context_effect.png"
CSV = ROOT / "task_context_results.csv"
DOCS = ROOT.parent / "docs"
N_OBJECTS = 40
N_TASKS = 3
N = 2400


def fit_linear(x, y):
    x_ = np.c_[np.ones(len(x)), x]
    beta, *_ = np.linalg.lstsq(x_, y, rcond=None)
    return beta


def predict(beta, x):
    return np.c_[np.ones(len(x)), x] @ beta


def fmt3(value):
    return f"{value + 1e-12:.3f}"


def make_dataset():
    rng = np.random.default_rng(7)
    obj = rng.integers(0, N_OBJECTS, N)
    task = rng.integers(0, N_TASKS, N)
    action = rng.normal(size=N)
    action2 = rng.normal(size=N)

    base_compliance = rng.normal(0.0, 1.0, N_OBJECTS)
    task_effect = np.array([-0.9, 0.0, 0.8])
    interaction = np.array([0.5, -0.2, 0.9])

    y = (
        base_compliance[obj]
        + task_effect[task]
        + interaction[task] * np.tanh(action)
        + 0.25 * action2
        + 0.15 * rng.normal(size=N)
    )

    idx = rng.permutation(N)
    train = idx[:1600]
    test = idx[1600:]
    return {
        "obj": obj,
        "task": task,
        "action": action,
        "action2": action2,
        "y": y,
        "train": train,
        "test": test,
    }


def feature_matrix(data, variant, task_obs=None):
    obj = data["obj"]
    task = data["task"] if task_obs is None else task_obs
    action = data["action"]
    action2 = data["action2"]
    obj_oh = np.eye(N_OBJECTS)[obj]
    task_oh = np.eye(N_TASKS)[task]
    action_term = np.tanh(action)[:, None]
    action2_term = action2[:, None]
    if variant == "object_only":
        return np.c_[obj_oh, np.zeros((len(obj), 1))]
    if variant == "object_task":
        return np.c_[obj_oh, task_oh]
    if variant == "object_action":
        return np.c_[obj_oh, action_term, action2_term]
    if variant == "task_action_no_interaction":
        return np.c_[obj_oh, task_oh, action_term, action2_term]
    if variant == "full_task_action_interaction":
        return np.c_[obj_oh, task_oh, action_term, action2_term, task_oh * action_term]
    raise ValueError(variant)


def evaluate_variant(data, variant, task_obs=None, beta=None):
    y = data["y"]
    train = data["train"]
    test = data["test"]
    x = feature_matrix(data, variant, task_obs=task_obs)
    if beta is None:
        beta = fit_linear(x[train], y[train])
    pred = predict(beta, x[test])
    rmse = float(np.sqrt(np.mean((pred - y[test]) ** 2)))
    target = (y[test] > 0.2).astype(int)
    acc = float(np.mean((pred > 0.2).astype(int) == target))
    return rmse, acc, beta


def corrupt_tasks(task, flip_rate):
    rng = np.random.default_rng(40000 + int(flip_rate * 1000))
    observed = task.copy()
    mask = rng.random(len(task)) < flip_rate
    random_offsets = rng.integers(0, N_TASKS - 1, len(task))
    for idx in np.where(mask)[0]:
        choices = [candidate for candidate in range(N_TASKS) if candidate != task[idx]]
        observed[idx] = choices[random_offsets[idx]]
    return observed


def write_context_ablation_stress():
    data = make_dataset()
    variants = [
        ("object_only", "Object only"),
        ("object_task", "Object + task"),
        ("object_action", "Object + action"),
        ("task_action_no_interaction", "Task + action"),
        ("full_task_action_interaction", "Task-action interaction"),
    ]
    rows = []
    for variant, label in variants:
        rmse, acc, _ = evaluate_variant(data, variant)
        rows.append({"model": label, "rmse": rmse, "threshold_acc": acc})

    DOCS.mkdir(exist_ok=True)
    with (DOCS / "context_ablation_stress.csv").open("w", encoding="utf-8") as f:
        f.write("model,rmse,threshold_acc\n")
        for row in rows:
            f.write(f"{row['model']},{row['rmse']:.6f},{row['threshold_acc']:.6f}\n")

    table_rows = [
        f"{row['model']} & {fmt3(row['rmse'])} & {fmt3(row['threshold_acc'])} \\\\"
        for row in rows
    ]
    table = (
        "\\begin{table}[t]\n"
        "\\centering\n"
        "\\caption{V2 context ablations. Task ID helps, action features help, and the task-action interaction is needed for the full synthetic gain.}\n"
        "\\label{tab:context-ablation}\n"
        "\\begin{tabular}{lcc}\n"
        "\\toprule\n"
        "Model & RMSE $\\downarrow$ & Threshold Acc. $\\uparrow$ \\\\\n"
        "\\midrule\n"
        + "\n".join(table_rows)
        + "\n\\bottomrule\n"
        "\\end{tabular}\n"
        "\\end{table}\n"
    )
    (DOCS / "context_ablation_stress_table.tex").write_text(table, encoding="utf-8")

    full_x = feature_matrix(data, "full_task_action_interaction")
    beta = fit_linear(full_x[data["train"]], data["y"][data["train"]])
    noise_rows = []
    for flip_rate in [0.0, 0.1, 0.3, 0.5]:
        task_obs = corrupt_tasks(data["task"], flip_rate)
        rmse, acc, _ = evaluate_variant(
            data,
            "full_task_action_interaction",
            task_obs=task_obs,
            beta=beta,
        )
        noise_rows.append({"task_flip_rate": flip_rate, "rmse": rmse, "threshold_acc": acc})

    with (DOCS / "task_label_noise_stress.csv").open("w", encoding="utf-8") as f:
        f.write("task_flip_rate,rmse,threshold_acc\n")
        for row in noise_rows:
            f.write(f"{row['task_flip_rate']:.2f},{row['rmse']:.6f},{row['threshold_acc']:.6f}\n")
    table_rows = [
        f"{row['task_flip_rate']:.2f} & {fmt3(row['rmse'])} & {fmt3(row['threshold_acc'])} \\\\"
        for row in noise_rows
    ]
    table = (
        "\\begin{table}[t]\n"
        "\\centering\n"
        "\\caption{V2 task-label noise stress for the full task-context model. The mechanism depends on reliable task/context labels.}\n"
        "\\label{tab:task-noise}\n"
        "\\begin{tabular}{ccc}\n"
        "\\toprule\n"
        "Task-label flips & RMSE $\\downarrow$ & Threshold Acc. $\\uparrow$ \\\\\n"
        "\\midrule\n"
        + "\n".join(table_rows)
        + "\n\\bottomrule\n"
        "\\end{tabular}\n"
        "\\end{table}\n"
    )
    (DOCS / "task_label_noise_stress_table.tex").write_text(table, encoding="utf-8")

    for row in rows:
        print(row)
    for row in noise_rows:
        print(row)


def main():
    data = make_dataset()
    obj = data["obj"]
    task = data["task"]
    y = data["y"]
    test = data["test"]

    # object-only model
    X_obj = feature_matrix(data, "object_only")
    beta_obj = fit_linear(X_obj[data["train"]], y[data["train"]])
    pred_obj = predict(beta_obj, X_obj[test])

    # action-conditioned task context model
    X_ctx = feature_matrix(data, "full_task_action_interaction")
    beta_ctx = fit_linear(X_ctx[data["train"]], y[data["train"]])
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
    if "--stress-only" in sys.argv:
        write_context_ablation_stress()
    else:
        main()
