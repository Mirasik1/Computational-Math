import unittest

from main import run_experiments
from methods.newton import newton
from methods.muller import muller
from plot import steps
from problems import PROBLEMS


class TestNewtonMuller(unittest.TestCase):
    def test_experiments(self):
        results = run_experiments()
        self.assertEqual(len(results), 25)
        self.assertEqual(len({(r['problem'], r['method'], r['run']) for r in results}), 25)
        for r in results:
            history = r['approximations']
            self.assertLessEqual(len(history), 200)
            self.assertEqual(len(steps(r)), len(history))
            if history:
                self.assertEqual(r['root'], history[-1])
            if r['status'] == 'converged' and history:
                f = PROBLEMS[r['problem']]['f']
                self.assertTrue(f(r['root']) == 0 or steps(r)[-1] < 1e-9)
        for r in results:
            if r['problem'] == 'P1' and r['method'] == 'Muller':
                self.assertLess(abs(r['root'] - (2+1j)), 1e-8)
            if r['problem'] == 'P4' and r['method'] in ('Newton', 'Muller'):
                self.assertEqual(r['status'], 'diverged')

    def test_newton(self):
        r = newton(lambda x: x*x-2, lambda x: 2*x, 1, problem='test')
        self.assertEqual(r['status'], 'converged')
        self.assertAlmostEqual(r['root']**2, 2)
        self.assertEqual(newton(lambda x: x*x+1, lambda x: 2*x, 0, problem='test')['status'], 'failed')

    def test_muller(self):
        r = muller(lambda x: x*x+1, -1, 0, 1, problem='test')
        self.assertEqual(r['status'], 'converged')
        self.assertLess(abs(r['root']**2+1), 1e-9)
        self.assertEqual(muller(lambda x: x*x+1, 0, 0, 1, problem='test')['status'], 'failed')

    def test_step_indexing(self):
        r = dict(method='Bisection', initial=[0, 2], approximations=[1, 0.5, 0.5])
        self.assertEqual(steps(r), [None, 0.5, 0])
        r['method'] = 'Secant'
        self.assertEqual(steps(r), [1, 0.5, 0])
