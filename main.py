import argparse
import csv
from pathlib import Path

from methods.bisection import bisection
from methods.false_position import false_position
from methods.fixed_point import fixed_point
from methods.secant import secant
from methods.newton import newton
from methods.muller import muller
from problems import PROBLEMS, MULLER_EXTRA_START
from plot import generate_plots, steps


def run_experiments():
    results = []
    for problem, d in PROBLEMS.items():
        f, a, b, x0 = d["f"], d["a"], d["b"], d["x0"]
        runs = [
            bisection(f, a, b, problem=problem),
            false_position(f, a, b, problem=problem),
            fixed_point(f, d["g"], x0, problem=problem),
            secant(f, a, b, problem=problem),
            newton(f, d["df"], x0, problem=problem),
            muller(f, a, (a+b)/2, b, problem=problem),
        ]
        for result in runs:
            result["run"] = "standard"
        results.extend(runs)
        if problem == "P1":
            extra = muller(f, *MULLER_EXTRA_START, problem=problem)
            extra["run"] = "extra"
            results.append(extra)
    return results


def export_csv(results, path):
    fields = ["problem", "method", "run", "root", "iterations", "final_step", "residual", "status"]
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for r in results:
            root = r["root"]
            try:
                residual = abs(PROBLEMS[r["problem"]]["f"](root)) if root is not None else "-"
            except (ArithmeticError, ValueError):
                residual = "-"
            history_steps = steps(r)
            row = {k: r[k] for k in ("problem", "method", "run", "status")}
            row.update(root=root if root is not None else "-", iterations=len(r["approximations"]),
                       final_step=history_steps[-1] if history_steps and history_steps[-1] is not None else "-",
                       residual=residual)
            writer.writerow(row)
            print(" | ".join(str(row[k]) for k in fields))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--show", action="store_true", help="Open interactive plot window")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    results = run_experiments()
    print("Problem | Method | Run | Root | Iterations | Final step | Residual | Status")
    export_csv(results, base / "results.csv")
    generate_plots(results, base / "plots", show=args.show)
    print(f"Generated {len(results)} runs, results.csv and five PNG plots.")


if __name__ == "__main__":
    main()
