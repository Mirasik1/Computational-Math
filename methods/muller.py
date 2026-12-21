import cmath


def muller(f, x0, x1, x2, *, problem, tol=1e-9, max_iter=200):
    initial = [x0, x1, x2]
    history = []
    a, b, c = map(complex, initial)
    root = c
    status = "max_iter"
    try:
        for x in (a, b, c):
            if f(x) == 0:
                root, status = x, "converged"
                break
        else:
            for _ in range(max_iter):
                h1, h2 = b - a, c - b
                fa, fb, fc = f(a), f(b), f(c)
                d1, d2 = (fb - fa) / h1, (fc - fb) / h2
                q = (d2 - d1) / (h1 + h2)
                linear = d2 + h2 * q
                disc = cmath.sqrt(linear**2 - 4*q*fc)
                denominator = max((linear + disc, linear - disc), key=abs)
                root = c - 2*fc / denominator
                history.append(root)
                if not cmath.isfinite(root) or abs(root) > 1e12:
                    status = "diverged"
                    break
                if f(root) == 0 or abs(root - c) < tol:
                    status = "converged"
                    break
                a, b, c = b, c, root
    except OverflowError:
        status = "diverged"
    except (ZeroDivisionError, ValueError):
        status = "failed"
    return dict(problem=problem, method="Muller", initial=initial,
                approximations=history, root=root, status=status)
