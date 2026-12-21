"""Assignment 1, Set F: equations and starting values."""

import math
import cmath


def f1(x):
    return x**3 - 5*x**2 + 9*x - 5


def f2(x):
    exp = cmath.exp if isinstance(x, complex) else math.exp
    return exp(-x) - 6*x


def f3(x):
    return (x - 6)**3


def f4(x):
    atan = cmath.atan if isinstance(x, complex) else math.atan
    return atan(x + 3)


PROBLEMS = {
    "P1": dict(f=f1, g=lambda x: x-f1(x)/2,
               df=lambda x: 3*x**2-10*x+9, a=-0.5, b=3, x0=2.2),
    "P2": dict(f=f2, g=lambda x: math.exp(-x)/6,
               df=lambda x: -math.exp(-x)-6, a=0, b=1, x0=0.5),
    "P3": dict(f=f3, g=lambda x: x-f3(x),
               df=lambda x: 3*(x-6)**2, a=5, b=7.5, x0=7.5),
    "P4": dict(f=f4, g=lambda x: x-f4(x),
               df=lambda x: 1/(1+(x+3)**2), a=-7, b=3, x0=-1),
}

MULLER_EXTRA_START = (2, 3, 4)
