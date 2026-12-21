import math


def newton(f, df, x0, *, problem, tol=1e-9, max_iter=200):
    history = []
    x = x0
    status = "max_iter"
    try:
        if f(x) == 0:
            status = "converged"
        else:
            for _ in range(max_iter):
                y = x - f(x) / df(x)
                history.append(y)
                if not math.isfinite(y) or abs(y) > 1e12:
                    status = "diverged"
                    break
                if f(y) == 0 or abs(y - x) < tol:
                    status = "converged"
                    break
                x = y
    except OverflowError:
        status = "diverged"
    except (ZeroDivisionError, ValueError):
        status = "failed"
    return dict(problem=problem, method="Newton", initial=[x0],
                approximations=history, root=history[-1] if history else x0,
                status=status)
