import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from methods.fixed_point import fixed_point
from methods.secant import secant

SET_F = {
    "P1": dict(f=lambda x: x**3 - 5*x**2 + 9*x - 5,
               g=lambda x: x - (x**3 - 5*x**2 + 9*x - 5) / 2,
               a=-0.5, b=3, x0=2.2),
    "P2": dict(f=lambda x: math.exp(-x) - 6*x,
               g=lambda x: math.exp(-x) / 6, a=0, b=1, x0=0.5),
    "P3": dict(f=lambda x: (x - 6)**3,
               g=lambda x: x - (x - 6)**3, a=5, b=7.5, x0=7.5),
    "P4": dict(f=lambda x: math.atan(x + 3),
               g=lambda x: x - math.atan(x + 3), a=-7, b=3, x0=-1),
}
KEYS = {"problem", "method", "initial", "approximations", "root", "status"}


class TestOpenMethods(unittest.TestCase):
    def test_all_set_f_runs(self):
        for p, d in SET_F.items():
            r1 = fixed_point(d["f"], d["g"], d["x0"], problem=p)
            r2 = secant(d["f"], d["a"], d["b"], problem=p)
            for r, name in ((r1, "Fixed-point"), (r2, "Secant")):
                self.assertEqual(set(r), KEYS)
                self.assertEqual(r["method"], name)
                self.assertEqual(r["problem"], p)
                self.assertLessEqual(len(r["approximations"]), 200)
                if r["approximations"]:
                    self.assertEqual(r["root"], r["approximations"][-1])
            self.assertEqual(r1["initial"], [d["x0"]])
            self.assertEqual(r2["initial"], [d["a"], d["b"]])

    def test_known_results(self):
        d = SET_F["P2"]
        r = fixed_point(d["f"], d["g"], d["x0"], problem="P2")
        self.assertEqual(r["status"], "converged")
        self.assertAlmostEqual(d["f"](r["root"]), 0, places=7)
        r = secant(d["f"], d["a"], d["b"], problem="P2")
        self.assertEqual(r["status"], "converged")
        self.assertAlmostEqual(r["root"], 0.1445, places=3)

    def test_exact_start_root(self):
        f = lambda x: x - 2
        r = fixed_point(f, lambda x: x, 2, problem="P1")
        self.assertEqual((r["status"], r["approximations"], r["root"]),
                         ("converged", [], 2))
        r = secant(f, 2, 5, problem="P1")
        self.assertEqual((r["status"], r["approximations"], r["root"]),
                         ("converged", [], 2))
        r = secant(f, 5, 2, problem="P1")
        self.assertEqual((r["status"], r["approximations"], r["root"]),
                         ("converged", [], 2))

    def test_zero_denominator(self):
        r = secant(lambda x: 1.0, 0, 1, problem="P1")
        self.assertEqual((r["status"], r["approximations"], r["root"]),
                         ("failed", [], None))
        r = secant(lambda x: x * x - 4, -3, 3, problem="P1")
        self.assertEqual(r["status"], "failed")
        self.assertEqual(r["approximations"], [])

    def test_divergence_recorded_once(self):
        r = fixed_point(lambda x: x, lambda x: 10 * x + 1, 1, problem="P1")
        self.assertEqual(r["status"], "diverged")
        self.assertGreater(abs(r["approximations"][-1]), 1e12)
        self.assertTrue(all(abs(v) <= 1e12 for v in r["approximations"][:-1]))
        self.assertEqual(r["root"], r["approximations"][-1])

    def test_nonfinite_and_overflow(self):
        r = fixed_point(lambda x: 1, lambda x: float("inf"), 1, problem="P1")
        self.assertEqual((r["status"], len(r["approximations"])), ("diverged", 1))
        r = fixed_point(lambda x: 1, lambda x: math.exp(1000), 1, problem="P1")
        self.assertEqual((r["status"], r["approximations"]), ("diverged", []))

    def test_small_max_iter(self):
        d = SET_F["P1"]
        r = fixed_point(d["f"], d["g"], d["x0"], problem="P1", max_iter=2)
        self.assertEqual((r["status"], len(r["approximations"])), ("max_iter", 2))
        r = secant(d["f"], d["a"], d["b"], problem="P1", max_iter=1)
        self.assertEqual((r["status"], len(r["approximations"])), ("max_iter", 1))

    def test_strict_tolerance(self):
        r = fixed_point(lambda x: 1, lambda x: x + 0.5, 0, problem="P1",
                        tol=0.5, max_iter=3)
        self.assertEqual((r["status"], len(r["approximations"])), ("max_iter", 3))


if __name__ == "__main__":
    unittest.main()
