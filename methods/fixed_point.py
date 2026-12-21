import cmath
import math

_LIMIT = 1e12


def _finite(v):
    return cmath.isfinite(v) if isinstance(v, complex) else math.isfinite(v)


def _result(problem, x0, history, root, status):
    return {
        "problem": problem,
        "method": "Fixed-point",
        "initial": [x0],
        "approximations": history,
        "root": root,
        "status": status,
    }

def fixed_point(f, g, x0, *, problem, tol=1e-9, max_iter=200):
    history = []

    try:
        if f(x0) == 0:
            return _result(problem, x0, history, x0, "converged")
    except OverflowError:
        return _result(problem, x0, history, None, "diverged")
    except (ZeroDivisionError, ValueError):
        return _result(problem, x0, history, None, "failed")

    x = x0
    for _ in range(max_iter):

        try:
            x_new = g(x)
        except OverflowError:
            status = "diverged"
            break
        except (ZeroDivisionError, ValueError):
            status = "failed"
            break
        history.append(x_new)


        if not _finite(x_new) or abs(x_new) > _LIMIT:
            status = "diverged"
            break
        try:
            if f(x_new) == 0 or abs(x_new - x) < tol:
                status = "converged"
                break
        except OverflowError:
            status = "diverged"
            break
        except (ZeroDivisionError, ValueError):
            status = "failed"
            break


        x = x_new
    else:
        status = "max_iter"

    root = history[-1] if history else None
    return _result(problem, x0, history, root, status)
