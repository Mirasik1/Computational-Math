import cmath
import math

_LIMIT = 1e12


def _finite(v):
    return cmath.isfinite(v) if isinstance(v, complex) else math.isfinite(v)


def _result(problem, a, b, history, root, status):
    return {
        "problem": problem,
        "method": "Secant",
        "initial": [a, b],
        "approximations": history,
        "root": root,
        "status": status,
    }


def secant(f, a, b, *, problem, tol=1e-9, max_iter=200):
    history = []


    x_prev, x = a, b
    try:
        f_prev = f(x_prev)
        if f_prev == 0:
            return _result(problem, a, b, history, a, "converged")
        f_x = f(x)
        if f_x == 0:
            return _result(problem, a, b, history, b, "converged")
    except OverflowError:
        return _result(problem, a, b, history, None, "diverged")
    except (ZeroDivisionError, ValueError):
        return _result(problem, a, b, history, None, "failed")

    for _ in range(max_iter):

        denom = f_x - f_prev
        if denom == 0:
            status = "failed"
            break


        try:
            x_new = x - f_x * (x - x_prev) / denom
        except OverflowError:
            status = "diverged"
            break
        except ZeroDivisionError:
            status = "failed"
            break
        history.append(x_new)


        if not _finite(x_new) or abs(x_new) > _LIMIT:
            status = "diverged"
            break
        try:
            f_new = f(x_new)
        except OverflowError:
            status = "diverged"
            break
        except (ZeroDivisionError, ValueError):
            status = "failed"
            break
        if f_new == 0 or abs(x_new - x) < tol:
            status = "converged"
            break

        
        x_prev, x = x, x_new
        f_prev, f_x = f_x, f_new
    else:
        status = "max_iter"

    root = history[-1] if history else None
    return _result(problem, a, b, history, root, status)
