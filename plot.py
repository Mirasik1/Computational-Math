import math
from pathlib import Path

import matplotlib.pyplot as plt


COLORS = dict(zip(
    ("Bisection", "False position", "Fixed-point", "Newton", "Secant", "Muller"),
    ("tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple", "tab:brown"),
))
TITLES = {"P1": "Cubic", "P2": "Exponential", "P3": "Repeated root", "P4": "Arctangent"}


def steps(result):
    history = result["approximations"]
    if not history:
        return []
    first = None if result["method"] in ("Bisection", "False position") else abs(history[0] - result["initial"][-1])
    return [first] + [abs(b-a) for a, b in zip(history, history[1:])]


def draw(ax, results, problem):
    for result in results:
        if result["problem"] != problem:
            continue
        method = result["method"]
        extra = result.get("run") == "extra"
        values = [s if s is not None and s > 0 and math.isfinite(s) else math.nan for s in steps(result)]
        ax.plot(range(1, len(values)+1), values, marker=".", markersize=3,
                linewidth=1, linestyle="--" if extra else "-",
                color=COLORS[method], label=method + (" (extra)" if extra else ""))
    ax.axhline(1e-9, color="gray", linestyle=":", linewidth=1)
    ax.set_yscale("log")
    ax.set_title(f"{problem}: {TITLES[problem]}")
    ax.set_xlabel("New updates")
    ax.set_ylabel("Absolute step")
    ax.grid(True, which="major", alpha=0.18)


def generate_plots(results, output="plots", show=False):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for problem, ax in zip(TITLES, axes.flat):
        draw(ax, results, problem)
        single, single_ax = plt.subplots(figsize=(8, 5))
        draw(single_ax, results, problem)
        single_ax.legend(fontsize=8)
        single.tight_layout()
        single.savefig(output / f"{problem}.png", dpi=200)
        plt.close(single)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, fontsize=9)
    fig.suptitle("Set F / Team T6 - Root-finding convergence")
    fig.tight_layout(rect=(0, 0.08, 1, 0.95))
    fig.savefig(output / "comparison.png", dpi=200)
    if show:
        plt.show()
    plt.close(fig)
