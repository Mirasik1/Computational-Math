import math


def false_position(f, a, b, *, problem, tol=1e-9, max_iter=200):
    initial = [a, b]
    history = []

    def result(status, root=None):
        if root is None and history:
            root = history[-1]
        return {
            "problem": problem,
            "method": "False position",
            "initial": initial,
            "approximations": history,
            "root": root,
            "status": status,
        }

    try:
        fa, fb = f(a), f(b)
        if fa == 0:
            return result("converged", a)
        if fb == 0:
            return result("converged", b)
        if math.isnan(fa) or math.isnan(fb):
            return result("failed")
        if (fa > 0) == (fb > 0):
            return result("no_bracket")

        for _ in range(max_iter):
            denominator = fb - fa
            if denominator == 0:
                return result("failed")
            c = b - fb * (b - a) / denominator
            history.append(c)
            if not math.isfinite(c) or abs(c) > 1e12:
                return result("diverged")
            fc = f(c)
            if fc == 0 or (len(history) > 1 and abs(c - history[-2]) < tol):
                return result("converged")
            if math.isnan(fc):
                return result("failed")
            if (fa > 0) != (fc > 0):
                b, fb = c, fc
            else:
                a, fa = c, fc
    except (ArithmeticError, ValueError):
        return result("failed")

    return result("max_iter")
