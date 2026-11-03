"""AMC 10 technique drills: the single source of truth.

Every problem carries:
  q        statement (TeX inside $...$)
  choices  five answer choices (TeX; a leading '#' marks plain text)
  ans      the answer worked out by hand (must equal one choice exactly)
  sol      a worked solution
  check    an independent computation (brute force, coordinates, numeric
           integration, ...) whose result must match `ans` and no other choice

build.py refuses to write any output unless every check passes.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt, sqrt, pi, floor, log, hypot, degrees, radians, cos, sin
import math
import random

import numpy as np

from mathcheck import (solve_linear, lagrange, poly_divmod, shoelace, line_intersection,
                       bisect_root, angle_deg)

DOMAINS = [
    ("alg", "Algebra"),
    ("nt", "Number Theory"),
    ("cp", "Counting & Probability"),
    ("geo", "Geometry"),
    ("misc", "Statistics & Logic"),
]

CATEGORIES = []
PROBLEMS = []


def cat(code, domain, name, idea):
    CATEGORIES.append(dict(code=code, domain=domain, name=name, idea=idea))


def prob(pid, tier, q, choices, ans, sol, check, tol=None):
    assert len(choices) == 5, pid
    PROBLEMS.append(dict(id=pid, cat=pid.split(".")[0], tier=tier, q=q, choices=choices,
                         ans=ans, sol=sol, check=check, tol=tol))


# =============================================================== ALGEBRA

cat("A1", "alg", "Linear Equations & Word Problems",
    "Name the unknowns, turn each sentence into an equation, and solve the system. Rates add; amount = rate × time.")


def _a11():
    x = (F(4, 10) * 30 - F(2, 10) * 30) / (1 - F(4, 10))
    assert F(2, 10) * 30 + x == F(4, 10) * (30 + x)
    return x


prob("A1.1", 1,
     r"A chemist has $30$ liters of a solution that is $20\%$ acid. How many liters of pure acid must be added to make a solution that is $40\%$ acid?",
     ["10", "12", "15", "18", "20"], "10",
     r"The acid goes from $0.2\cdot 30 = 6$ liters to $6 + x$ liters, and the volume goes from $30$ to $30 + x$. Set $6 + x = 0.4(30 + x)$. Then $0.6x = 6$, so $x = 10$.",
     _a11)


def _a12():
    a, b, c = solve_linear([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [F(1, 6), F(1, 10), F(2, 15)])
    assert a > 0 and b > 0 and c > 0
    return 1 / a


prob("A1.2", 2,
     r"Pipes A and B together fill a tank in $6$ hours. Pipes B and C together fill it in $10$ hours. Pipes A and C together fill it in $7.5$ hours. How many hours would pipe A alone take to fill the tank?",
     ["6", r"\frac{15}{2}", "8", "9", "10"], "10",
     r"Let $a, b, c$ be the fraction of the tank each pipe fills per hour. Then $a+b=\tfrac16$, $b+c=\tfrac1{10}$, and $a+c=\tfrac{2}{15}$. Adding all three gives $2(a+b+c) = \tfrac{5+3+4}{30} = \tfrac25$, so $a+b+c=\tfrac15$. Then $a = \tfrac15 - \tfrac1{10} = \tfrac1{10}$, and pipe A alone takes $10$ hours.",
     _a12)


def _a13():
    # N = 30 + 30k and N = 40 + 20k, k = escalator steps per Ann-step
    N, k = solve_linear([[1, -30], [1, -20]], [30, 40])
    # physical replay: Ann 1 step/s, escalator k steps/s, Ben 2 steps/s
    t_ann = N / (1 + k)
    t_ben = N / (2 + k)
    assert t_ann * 1 == 30 and t_ben * 2 == 40
    return N


prob("A1.3", 3,
     r"An escalator moves down at a constant speed. Ann walks down it at a steady pace and takes $30$ steps from top to bottom. Ben walks down the same escalator taking steps twice as fast as Ann, and he takes $40$ steps from top to bottom. How many steps are visible on the escalator when it is stopped?",
     ["54", "60", "64", "70", "72"], "60",
     r"Let $N$ be the number of visible steps, and say the escalator moves $k$ steps for each step Ann takes. Ann takes $30$ steps, so the escalator moves $30k$ steps during her trip and $N = 30 + 30k$. Ben takes $40$ steps in the time Ann takes $20$, so $N = 40 + 20k$. Subtracting gives $10k = 10$, so $k = 1$ and $N = 60$.",
     _a13)

cat("A2", "alg", "Quadratics & Polynomials",
    "Use relations among the roots (Vieta's formulas) and the Remainder Theorem instead of finding the roots.")


def _a21():
    r, s = np.roots([1, -7, 3])
    return float(r * r + s * s)


prob("A2.1", 1,
     r"Let $r$ and $s$ be the roots of $x^2 - 7x + 3 = 0$. What is $r^2 + s^2$?",
     ["37", "40", "41", "43", "49"], "43",
     r"By Vieta's formulas, $r+s=7$ and $rs=3$. So $r^2+s^2=(r+s)^2-2rs=49-6=43$. You never need the roots themselves.",
     _a21)


def _a22():
    # an arbitrary cubic through (1,5) and (-2,-4); extra points chosen freely
    P = lagrange([(1, 5), (-2, -4), (0, 7), (3, -11)])
    _, rem = poly_divmod(P, [F(-2), F(1), F(1)])  # x^2 + x - 2
    rem = rem + [F(0)] * (2 - len(rem))
    b, a = rem[0], rem[1]
    assert a.denominator == 1 and b.denominator == 1
    a, b = int(a), int(b)
    lead = {1: "", -1: "-"}.get(a, str(a)) + "x"
    return lead + (f"+{b}" if b > 0 else f"{b}" if b < 0 else "")


prob("A2.2", 2,
     r"When the polynomial $P(x)$ is divided by $x-1$, the remainder is $5$. When $P(x)$ is divided by $x+2$, the remainder is $-4$. What is the remainder when $P(x)$ is divided by $x^2+x-2$?",
     ["x+4", "2x+3", "3x-2", "-3x+8", "3x+2"], "3x+2",
     r"Since $x^2+x-2=(x-1)(x+2)$ has degree $2$, the remainder has the form $ax+b$, and $P(x) = (x-1)(x+2)Q(x) + ax + b$. Setting $x=1$ gives $a+b=5$. Setting $x=-2$ gives $-2a+b=-4$. Subtracting, $3a=9$, so $a=3$ and $b=2$. The remainder is $3x+2$. (Each wrong choice satisfies at most one of the two conditions.)",
     _a22)


def _a23():
    good = []
    for b in range(-300, 301):
        roots = np.roots([1, -14, b, -64])
        if np.all(np.abs(roots.imag) < 1e-9) and np.all(roots.real > 0):
            r = sorted(roots.real)
            if abs(r[0] * r[2] - r[1] ** 2) < 1e-7:
                good.append(b)
    assert good == [56], good
    return 56


prob("A2.3", 3,
     r"The polynomial $x^3 - 14x^2 + bx - 64$ has three positive real roots that form a geometric sequence. What is $b$?",
     ["40", "44", "48", "52", "56"], "56",
     r"Write the roots as $\tfrac{r}{q}, r, rq$. Their product is $r^3 = 64$, so $r = 4$. Their sum is $\tfrac4q + 4 + 4q = 14$, so $4q^2 - 10q + 4 = 0$ and $q = 2$ or $\tfrac12$. Either way the roots are $2, 4, 8$. The coefficient $b$ is the sum of the products of the roots two at a time: $2\cdot4 + 2\cdot8 + 4\cdot8 = 56$.",
     _a23)

cat("A3", "alg", "Functions",
    "Evaluate compositions from the inside out, substitute to turn a functional equation into a system, and work out what a recursive rule actually computes.")


def _a31():
    f = lambda x: 2 * x + 3
    g = lambda x: x * x - 1
    return f(g(3)) - g(f(1))


prob("A3.1", 1,
     r"Let $f(x) = 2x+3$ and $g(x) = x^2 - 1$. What is $f(g(3)) - g(f(1))$?",
     ["-7", "-5", "-3", "3", "5"], "-5",
     r"$g(3)=8$, so $f(g(3))=f(8)=19$. Also $f(1)=5$, so $g(f(1))=g(5)=24$. The difference is $19-24=-5$.",
     _a31)


def _a32():
    u, v = solve_linear([[1, 2], [2, 1]], [27, 12])  # u = f(3), v = f(-2)
    f = lambda x: 2 * (1 - x) ** 2 - x ** 2  # the unique solution, derived independently
    for x in [F(-7), F(1, 3), F(5, 2), F(11)]:
        assert f(x) + 2 * f(1 - x) == 3 * x * x
    assert f(F(3)) == u
    return u


prob("A3.2", 2,
     r"A function $f$ satisfies $f(x) + 2f(1-x) = 3x^2$ for all real numbers $x$. What is $f(3)$?",
     ["-1", "1", "3", "7", "9"], "-1",
     r"Set $x=3$: $f(3) + 2f(-2) = 27$. Set $x=-2$, so that $1-x=3$: $f(-2) + 2f(3) = 12$. Doubling the second equation gives $4f(3) + 2f(-2) = 24$. Subtract the first equation to get $3f(3) = -3$, so $f(3) = -1$. Swapping $x$ with $1-x$ turns one equation into a system of two.",
     _a32)


def _a33():
    memo = {1: 1}

    def f(n):
        if n not in memo:
            memo[n] = f(n // 2) if n % 2 == 0 else f(n // 2) + 1
        return memo[n]

    return sum(1 for n in range(1, 101) if f(n) == 3)


prob("A3.3", 3,
     r"A function $f$ on the positive integers satisfies $f(1)=1$, $f(2n)=f(n)$, and $f(2n+1)=f(n)+1$ for every positive integer $n$. For how many integers $n$ with $1 \le n \le 100$ is $f(n)=3$?",
     ["20", "28", "30", "33", "35"], "33",
     r"Doubling $n$ appends a $0$ to its binary form, and $2n+1$ appends a $1$. So $f(n)$ counts the $1$s in the binary form of $n$, and we want numbers up to $100$ with exactly three $1$s. Below $64$ (six binary digits) there are $\binom63 = 20$. From $64$ to $100$ we need $64 + m$, where $m$ has two $1$s and $m \le 36$. Writing $m = 2^i + 2^j$ with $i < j$: every $i$ works for $j = 1, 2, 3, 4$ (that is $1+2+3+4 = 10$ values), and $i = 0, 1, 2$ work for $j = 5$ ($3$ more). The total is $20 + 13 = 33$.",
     _a33)

cat("A4", "alg", "Sequences & Series",
    "Find the common difference or ratio, telescope with partial fractions, and sum geometric series with $\\frac{a}{1-r}$.")


def _a41():
    a1, d = solve_linear([[1, 4], [1, 11]], [23, 58])
    return a1 + 19 * d


prob("A4.1", 1,
     r"The $5$th term of an arithmetic sequence is $23$, and the $12$th term is $58$. What is the $20$th term?",
     ["88", "90", "93", "96", "98"], "98",
     r"Going from the $5$th term to the $12$th is $7$ steps and adds $58-23=35$, so the common difference is $5$. The $20$th term is $58 + 8\cdot5 = 98$.",
     _a41)


def _a42():
    return sum(F(1, k * (k + 2)) for k in range(1, 50, 2))


prob("A4.2", 2,
     r"What is $\dfrac{1}{1\cdot3} + \dfrac{1}{3\cdot5} + \dfrac{1}{5\cdot7} + \cdots + \dfrac{1}{49\cdot51}$?",
     [r"\frac{24}{49}", r"\frac{49}{100}", r"\frac{25}{51}", r"\frac12", r"\frac{26}{51}"], r"\frac{25}{51}",
     r"Each term splits as $\dfrac{1}{k(k+2)} = \dfrac12\left(\dfrac1k - \dfrac1{k+2}\right)$. Summing over $k = 1, 3, 5, \dots, 49$, everything cancels except $\dfrac12\left(1 - \dfrac1{51}\right) = \dfrac{25}{51}$.",
     _a42)


def _a43():
    sols = []
    for k in range(1, 24 * 12):  # first term a = k/12 in (0, 24), since |r| < 1
        a = F(k, 12)
        r = 1 - a / 12
        if -1 < r < 1 and a * a / (1 - r * r) == 48:
            sols.append(a)
    assert len(sols) == 1, sols
    a = sols[0]
    r = 1 - a / 12
    assert abs(sum(float(a * r ** n) for n in range(200)) - 12) < 1e-9
    return a


prob("A4.3", 3,
     r"An infinite geometric series has sum $12$. The series formed by squaring each of its terms has sum $48$. What is the first term of the original series?",
     ["4", "6", "8", "9", "12"], "6",
     r"With first term $a$ and ratio $r$: $\dfrac{a}{1-r}=12$ and $\dfrac{a^2}{1-r^2}=48$. Factor the second as $\dfrac{a}{1-r}\cdot\dfrac{a}{1+r} = 48$, so $\dfrac{a}{1+r} = 4$. Now $a = 12(1-r) = 4(1+r)$ gives $r = \tfrac12$ and $a = 6$.",
     _a43)

cat("A5", "alg", "Exponents, Radicals & Logarithms",
    "Rewrite in a common base, denest radicals by matching $(a+b\\sqrt{k})^2$, and turn logarithms into exponents.")


def _a51():
    x = log(5, 2)
    return 4 ** (x + 1)


prob("A5.1", 1,
     r"If $2^x = 5$, what is $4^{x+1}$?",
     ["20", "25", "50", "100", "125"], "100",
     r"$4^{x+1} = 4\cdot 4^x = 4\cdot (2^x)^2 = 4\cdot 25 = 100$.",
     _a51)


def _a52():
    return sqrt(11 + 6 * sqrt(2)) - sqrt(11 - 6 * sqrt(2))


prob("A5.2", 2,
     r"What is $\sqrt{11+6\sqrt2} - \sqrt{11-6\sqrt2}$?",
     [r"2\sqrt2", "3", r"2\sqrt3", "4", "6"], r"2\sqrt2",
     r"Look for $(a+b\sqrt2)^2 = a^2 + 2b^2 + 2ab\sqrt2$ equal to $11 + 6\sqrt2$. The values $a = 3$, $b = 1$ work: $(3+\sqrt2)^2 = 11+6\sqrt2$. Likewise $(3-\sqrt2)^2 = 11 - 6\sqrt2$, and $3 - \sqrt2 > 0$. The difference is $(3+\sqrt2)-(3-\sqrt2) = 2\sqrt2$.",
     _a52)


def _a53():
    def g(a):
        b = 81 / a
        if log(b) == 0:  # b = 1, where log_b a is undefined (a pole of g)
            return float("inf")
        return log(b) / log(a) + log(a) / log(b) - 10 / 3

    roots = []
    xs = np.exp(np.linspace(log(9.0001), log(1e6), 200001))
    vals = [g(x) if abs(x - 81) > 1e-9 else float("nan") for x in xs]
    for x0, x1, v0, v1 in zip(xs, xs[1:], vals, vals[1:]):
        if np.isfinite(v0) and np.isfinite(v1) and (v0 > 0) != (v1 > 0):
            r = bisect_root(g, x0, x1)
            if abs(g(r)) < 1e-9:  # skip the sign flip across the pole at a = 81
                roots.append(r)
    assert len(roots) == 1, roots
    return roots[0]


prob("A5.3", 3,
     r"Positive real numbers $a$ and $b$ satisfy $ab = 81$, $a > b$, and $\log_a b + \log_b a = \dfrac{10}{3}$. What is $a$?",
     ["3", "9", "12", "18", "27"], "27",
     r"Let $t = \log_a b$, so $\log_b a = \tfrac1t$ and $t + \tfrac1t = \tfrac{10}{3}$. Then $t = 3$ or $t = \tfrac13$. Since $t > 0$, $a$ and $b$ are on the same side of $1$, and $ab = 81 > 1$ means both exceed $1$. With $a > b > 1$ we get $\log_a b < 1$, so $t = \tfrac13$ and $b = a^{1/3}$. Then $ab = a^{4/3} = 81$, so $a = 81^{3/4} = 27$ (and $b = 3$).",
     _a53, tol=1e-8)

cat("A6", "alg", "Inequalities & Optimization",
    "Complete the square, use AM–GM, or turn \"largest possible\" into \"when does a real solution exist?\"")


def _a61():
    xs = np.linspace(-10, 10, 2001)
    X, Y = np.meshgrid(xs, xs)
    grid_min = float(np.min(X ** 2 + Y ** 2 - 6 * X + 4 * Y + 20))
    exact = F(3) ** 2 + F(-2) ** 2 - 6 * 3 + 4 * (-2) + 20
    assert abs(grid_min - float(exact)) < 1e-9  # the grid contains (3, -2)
    return exact


prob("A6.1", 1,
     r"What is the minimum value of $x^2 + y^2 - 6x + 4y + 20$ over all real numbers $x$ and $y$?",
     ["7", "9", "11", "16", "20"], "7",
     r"Complete the square in each variable: $(x-3)^2 + (y+2)^2 + 20 - 9 - 4 = (x-3)^2 + (y+2)^2 + 7$. The minimum is $7$, reached at $(3, -2)$.",
     _a61)


def _a62():
    f = lambda x: 3 * x + 4 * (12 / x)
    lo, hi = 0.01, 100.0
    for _ in range(300):  # ternary search on a convex function
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    return f((lo + hi) / 2)


prob("A6.2", 2,
     r"Positive real numbers $x$ and $y$ satisfy $xy = 12$. What is the minimum possible value of $3x + 4y$?",
     ["14", "16", "20", "24", "28"], "24",
     r"By AM–GM, $3x + 4y \ge 2\sqrt{3x\cdot 4y} = 2\sqrt{144} = 24$. Equality holds when $3x = 4y$, which together with $xy = 12$ gives $x = 4$ and $y = 3$.",
     _a62, tol=1e-9)


def _a63():
    c = np.array([2.0, 2.0, 2.0])
    u = np.array([1.0, -1.0, 0.0]) / sqrt(2)
    v = np.array([1.0, 1.0, -2.0]) / sqrt(6)
    rad = sqrt(14 - 12)
    th = np.linspace(0, 2 * pi, 400001)
    pts = c[:, None] + rad * (np.cos(th) * u[:, None] + np.sin(th) * v[:, None])
    assert np.allclose(pts.sum(axis=0), 6) and np.allclose((pts ** 2).sum(axis=0), 14)
    return float(pts[2].max())


prob("A6.3", 3,
     r"Real numbers $x, y, z$ satisfy $x+y+z = 6$ and $x^2+y^2+z^2 = 14$. What is the largest possible value of $z$?",
     ["3", r"2+\frac{2\sqrt3}{3}", r"2+\sqrt3", "4", r"2+\sqrt6"], r"2+\frac{2\sqrt3}{3}",
     r"Fix $z$. Then $x + y = 6 - z$ and $x^2 + y^2 = 14 - z^2$. Real numbers $x$ and $y$ with a given sum and sum of squares exist exactly when $(x+y)^2 \le 2(x^2+y^2)$, which is the same as $(x-y)^2 \ge 0$. So we need $(6-z)^2 \le 2(14 - z^2)$, which simplifies to $3z^2 - 12z + 8 \le 0$. The larger root is $z = \dfrac{12 + \sqrt{48}}{6} = 2 + \dfrac{2\sqrt3}{3}$.",
     _a63, tol=1e-9)

cat("A7", "alg", "Absolute Value & Floor",
    "Split into cases at the breakpoints. For $\\lfloor x\\rfloor$, set $n = \\lfloor x\\rfloor$ and use $n \\le x < n+1$.")


def _a71():
    return sum(1 for x in range(-1000, 1001) if abs(2 * x - 7) < 9)


prob("A7.1", 1,
     r"How many integers $x$ satisfy $|2x - 7| < 9$?",
     ["8", "9", "10", "16", "17"], "8",
     r"The inequality means $-9 < 2x - 7 < 9$, so $-2 < 2x < 16$ and $-1 < x < 8$. The integers are $0, 1, \dots, 7$. There are $8$ of them.",
     _a71)


def _a72():
    h = 0.005
    xs = np.arange(-7, 7, h) + h / 2
    ys = np.arange(-4, 4, h) + h / 2
    X, Y = np.meshgrid(xs, ys)
    grid_area = float(np.count_nonzero(np.abs(X) + np.abs(2 * Y) <= 6)) * h * h
    exact = shoelace([(F(6), F(0)), (F(0), F(3)), (F(-6), F(0)), (F(0), F(-3))])
    assert abs(grid_area - float(exact)) < 0.05, grid_area
    return exact


prob("A7.2", 2,
     r"What is the area of the region of points $(x, y)$ in the coordinate plane that satisfy $|x| + |2y| \le 6$?",
     ["12", "18", "24", "30", "36"], "36",
     r"In the first quadrant the boundary is the segment $x + 2y = 6$ from $(6,0)$ to $(0,3)$. The region is symmetric across both axes, so it is a rhombus with vertices $(\pm6, 0)$ and $(0, \pm3)$. Its diagonals are $12$ and $6$, so its area is $\tfrac12\cdot12\cdot6 = 36$.",
     _a72)


def _a73():
    sols = set()
    for n in range(-100, 101):
        v = 5 * n - 4
        if v < 0:
            continue
        r = isqrt(v)
        cands = [F(r), F(-r)] if r * r == v else [sqrt(v), -sqrt(v)]
        for x in cands:
            if math.floor(x) == n:
                assert abs(float(x) ** 2 - 5 * n + 4) < 1e-9
                sols.add(float(x))
    return len(sols)


prob("A7.3", 3,
     r"How many real numbers $x$ satisfy $x^2 - 5\lfloor x\rfloor + 4 = 0$? (Here $\lfloor x\rfloor$ is the greatest integer less than or equal to $x$.)",
     ["1", "2", "3", "4", "5"], "4",
     r"Let $n = \lfloor x\rfloor$, an integer. Then $x^2 = 5n - 4 \ge 0$ forces $n \ge 1$, so $x > 0$ and $x = \sqrt{5n-4}$. The condition $n \le \sqrt{5n-4} < n+1$ becomes $n^2 \le 5n - 4$, which means $1 \le n \le 4$, and $5n - 4 < n^2 + 2n + 1$, which is always true. So $n = 1, 2, 3, 4$ give the four solutions $x = 1, \sqrt6, \sqrt{11}, 4$.",
     _a73)

# =========================================================== NUMBER THEORY

cat("N1", "nt", "Divisors & Prime Factorization",
    "Factor into primes first. Divisor counts, factorial exponents (Legendre's formula), and divisor products all follow from the exponents.")

prob("N1.1", 1,
     r"How many positive divisors does $360$ have?",
     ["18", "20", "22", "24", "30"], "24",
     r"$360 = 2^3\cdot3^2\cdot5$. A divisor chooses an exponent of $2$ ($4$ ways), of $3$ ($3$ ways), and of $5$ ($2$ ways), for $4\cdot3\cdot2 = 24$ divisors.",
     lambda: sum(1 for d in range(1, 361) if 360 % d == 0))


def _n12():
    f, k = factorial(30), 0
    while f % 12 == 0:
        f //= 12
        k += 1
    return k


prob("N1.2", 2,
     r"What is the largest integer $k$ such that $12^k$ divides $30!$?",
     ["10", "12", "13", "14", "15"], "13",
     r"$12^k = 2^{2k}3^k$. By Legendre's formula, the exponent of $2$ in $30!$ is $15+7+3+1 = 26$, and the exponent of $3$ is $10+3+1 = 14$. We need $2k \le 26$ and $k \le 14$, so $k = 13$. The prime $2$ is the bottleneck here, not $3$.",
     _n12)


def _n13():
    target = 2 ** 30 * 3 ** 15
    found = []
    for a in range(31):
        for b in range(16):
            n = 2 ** a * 3 ** b
            prod_d = 1
            for i in range(a + 1):
                for j in range(b + 1):
                    prod_d *= 2 ** i * 3 ** j
            if prod_d == target:
                found.append(n)
    assert found == [144], found
    return sum(1 for d in range(1, 145) if 144 % d == 0)


prob("N1.3", 3,
     r"The product of all the positive divisors of a positive integer $n$ is $2^{30}\cdot 3^{15}$. How many positive divisors does $n$ have?",
     ["10", "12", "15", "18", "20"], "15",
     r"Pair each divisor $d$ with $n/d$. The product of all $\tau(n)$ divisors is $n^{\tau(n)/2}$. Only the primes $2$ and $3$ appear, so $n = 2^a3^b$ with $\tau = (a+1)(b+1)$. Matching exponents, $a\tau/2 = 30$ and $b\tau/2 = 15$, so $a = 2b$ and $b(2b+1)(b+1) = 30$. That gives $b = 2$ and $a = 4$, so $n = 144$ and $\tau(n) = 5\cdot 3 = 15$.",
     _n13)

cat("N2", "nt", "GCD & LCM",
    "Write $a = gx$ and $b = gy$ with $\\gcd(x, y) = 1$, and use the Euclidean algorithm: $\\gcd(a, b) = \\gcd(a, b - ka)$.")

prob("N2.1", 1,
     r"What is the smallest integer greater than $1$ that leaves a remainder of $1$ when divided by each of $4$, $5$, and $6$?",
     ["61", "91", "121", "181", "241"], "61",
     r"$n - 1$ must be a common multiple of $4$, $5$, and $6$, so it is a multiple of $\operatorname{lcm}(4,5,6) = 60$. The smallest $n > 1$ is $61$.",
     lambda: next(n for n in range(2, 10000) if n % 4 == 1 and n % 5 == 1 and n % 6 == 1))


def _n22():
    return sum(1 for a in range(1, 361) for b in range(a + 1, 361)
               if gcd(a, b) == 12 and a * b // gcd(a, b) == 360)


prob("N2.2", 2,
     r"Positive integers $a < b$ satisfy $\gcd(a,b) = 12$ and $\operatorname{lcm}(a,b) = 360$. How many such pairs $(a, b)$ are there?",
     ["4", "6", "8", "12", "16"], "4",
     r"Write $a = 12x$ and $b = 12y$ with $\gcd(x,y)=1$. Since $ab = \gcd(a,b)\cdot\operatorname{lcm}(a,b)$, we get $144xy = 12\cdot 360$, so $xy = 30 = 2\cdot3\cdot5$. Because $x$ and $y$ are coprime, each prime goes entirely to $x$ or entirely to $y$: $2^3 = 8$ ordered pairs, half of which have $x<y$. The answer is $4$: $(12,360)$, $(24,180)$, $(36,120)$, $(60,72)$.",
     _n22)


def _n23():
    return max(gcd(n * n + 3, (n + 1) ** 2 + 3) for n in range(1, 200001))


prob("N2.3", 3,
     r"What is the largest possible value of $\gcd\!\left(n^2+3,\ (n+1)^2+3\right)$ as $n$ ranges over the positive integers?",
     ["1", "3", "4", "7", "13"], "13",
     r"Let $d$ divide both numbers. Then $d$ divides their difference, $(n+1)^2+3 - (n^2+3) = 2n+1$. Since $4(n^2+3) = (2n+1)(2n-1) + 13$, $d$ also divides $13$. So $d \le 13$, and $n = 6$ gives $\gcd(39, 52) = 13$.",
     _n23)

cat("N3", "nt", "Modular Arithmetic",
    "Reduce early and often. Powers cycle. Combine congruences one at a time (Chinese Remainder Theorem), and test residues instead of numbers.")

prob("N3.1", 1,
     r"What is the units digit of $7^{2026}$?",
     ["1", "3", "5", "7", "9"], "9",
     r"The units digits of powers of $7$ cycle through $7, 9, 3, 1$, with period $4$. Since $2026 \equiv 2 \pmod 4$, the units digit matches that of $7^2 = 49$, which is $9$.",
     lambda: pow(7, 2026, 10))

prob("N3.2", 2,
     r"What is the smallest positive integer that leaves a remainder of $2$ when divided by $3$, a remainder of $3$ when divided by $5$, and a remainder of $4$ when divided by $7$?",
     ["23", "38", "53", "68", "158"], "53",
     r"The numbers that are $2 \bmod 3$ and $3 \bmod 5$ are $8, 23, 38, 53, 68, \dots$ (start at $8$, step $15$). Check each one mod $7$: $8 \to 1$, $23 \to 2$, $38 \to 3$, $53 \to 4$. The answer is $53$, and every solution has the form $53 + 105k$.",
     lambda: next(n for n in range(1, 10000) if n % 3 == 2 and n % 5 == 3 and n % 7 == 4))

prob("N3.3", 3,
     r"For how many integers $n$ with $1 \le n \le 2026$ is $n^2 + n + 1$ divisible by $7$?",
     ["289", "290", "577", "578", "579"], "579",
     r"Only $n \bmod 7$ matters. Testing $n \equiv 0, 1, \dots, 6$ shows that $7$ divides $n^2+n+1$ exactly when $n \equiv 2$ or $n \equiv 4 \pmod 7$. Since $2026 = 7\cdot289 + 3$, the numbers $1$ through $2023$ contain $289$ of each residue, and $2024, 2025, 2026$ have residues $1, 2, 3$, which adds one more $n \equiv 2$. The total is $289 + 290 = 579$.",
     lambda: sum(1 for n in range(1, 2027) if (n * n + n + 1) % 7 == 0))

cat("N4", "nt", "Bases & Digits",
    "Expand place values into an equation, like $\\underline{a}\\,\\underline{b}\\,\\underline{c}_{\\,k} = ak^2 + bk + c$, and remember that every digit is less than the base.")


def _n41():
    n, digits = 2026, ""
    while n:
        digits = str(n % 8) + digits
        n //= 8
    assert int(digits, 8) == 2026
    return digits + "_8"


prob("N4.1", 1,
     r"What is $2026$ written in base $8$?",
     ["2573_8", "3572_8", "3725_8", "3752_8", "3762_8"], "3752_8",
     r"Divide by $8$ repeatedly: $2026 = 8\cdot253 + 2$, $253 = 8\cdot31 + 5$, $31 = 8\cdot3 + 7$, and $3 = 8\cdot0+3$. Reading the remainders from last to first gives $3752_8$. Check: $3\cdot512 + 7\cdot64 + 5\cdot8 + 2 = 2026$.",
     _n41)


def _n42():
    good = [b for b in range(2, 100) if b > 7 and (5 * b + 2) * 3 == b * b + 7 * b + 6]
    assert len(good) == 1, good
    return good[0]


prob("N4.2", 2,
     r"In base $b$, the multiplication $52_b \times 3 = 176_b$ is correct. What is $b$?",
     ["7", "8", "9", "11", "12"], "8",
     r"In base ten the equation says $3(5b+2) = b^2 + 7b + 6$, so $15b + 6 = b^2 + 7b + 6$ and $b^2 = 8b$. Thus $b = 8$, which is allowed because the digit $7$ needs $b \ge 8$. Check: $52_8 = 42$, and $42\cdot3 = 126 = 176_8$.",
     _n42)


def _n43():
    def digits(n, b):
        out = []
        while n:
            out.append(n % b)
            n //= b
        return out[::-1]

    good = [n for n in range(1, 5000)
            if len(digits(n, 7)) == 3 and len(digits(n, 9)) == 3 and digits(n, 7) == digits(n, 9)[::-1]]
    assert len(good) == 1, good
    return good[0]


prob("N4.3", 3,
     r"A positive integer $N$ has three digits $\underline{a}\,\underline{b}\,\underline{c}$ when written in base $7$, and the same digits in reverse order, $\underline{c}\,\underline{b}\,\underline{a}$, when written in base $9$. What is $N$?",
     ["248", "254", "286", "300", "312"], "248",
     r"The condition is $49a + 7b + c = 81c + 9b + a$, that is, $48a = 2b + 80c$, or $24a = b + 40c$. Every digit is at most $6$ (base $7$), and $a, c \ge 1$ because they are leading digits. Since $24a$ and $40c$ are multiples of $8$, so is $b$, which forces $b = 0$. Then $3a = 5c$, so $a = 5$ and $c = 3$, and $N = 5\cdot49 + 3 = 248$. Check: $248 = 3\cdot81 + 0\cdot9 + 5 = 305_9$.",
     _n43)

cat("N5", "nt", "Integer Equations",
    "Use divisibility, factoring (Simon's Favorite Factoring Trick), difference of squares, and bounds to cut the search down to finitely many cases.")

prob("N5.1", 1,
     r"How many ordered pairs of positive integers $(x, y)$ satisfy $3x + 5y = 100$?",
     ["5", "6", "7", "8", "9"], "6",
     r"Reduce mod $3$: $5y \equiv 100$, that is, $2y \equiv 1$, so $y \equiv 2 \pmod 3$. Also $5y < 100$, so $y \le 19$. The values $y = 2, 5, 8, 11, 14, 17$ each give a positive integer $x$ (from $30$ down to $5$). That is $6$ pairs.",
     lambda: sum(1 for x in range(1, 101) for y in range(1, 101) if 3 * x + 5 * y == 100))


def _n52():
    count = 0
    for x in range(1, 200001):
        if x > 6 and (6 * x) % (x - 6) == 0:
            count += 1  # y = 6x/(x-6) is a positive integer
    return count


prob("N5.2", 2,
     r"How many ordered pairs of positive integers $(x, y)$ satisfy $\dfrac1x + \dfrac1y = \dfrac16$?",
     ["9", "10", "12", "16", "18"], "9",
     r"Clearing denominators gives $6y + 6x = xy$, so $xy - 6x - 6y + 36 = 36$, that is, $(x-6)(y-6) = 36$. (This is Simon's Favorite Factoring Trick.) Both $x$ and $y$ exceed $6$, because $\tfrac1x < \tfrac16$. So $x - 6$ and $y - 6$ are positive, and $x - 6$ can be any of the $9$ positive divisors of $36$.",
     _n52)


def _n53():
    count = 0
    for n in range(-200000, 200001):
        v = n * n + 20 * n + 4
        if v >= 0 and isqrt(v) ** 2 == v:
            count += 1
    return count


prob("N5.3", 3,
     r"For how many integers $n$ (positive, negative, or zero) is $n^2 + 20n + 4$ a perfect square?",
     ["4", "6", "8", "10", "12"], "8",
     r"Set $n^2 + 20n + 4 = m^2$ with $m \ge 0$. Completing the square, $(n+10)^2 - m^2 = 96$, so $(n+10-m)(n+10+m) = 96$. The two factors differ by $2m$, so they have the same parity, and since their product is even, both are even: $(2,48)$, $(4,24)$, $(6,16)$, $(8,12)$, or the negatives of these. Then $n + 10$ is half their sum, $\pm25, \pm14, \pm11, \pm10$, so $n = 15, 4, 1, 0, -35, -24, -21, -20$. That is $8$ integers.",
     _n53)

# ================================================== COUNTING & PROBABILITY

cat("C1", "cp", "Permutations & Combinations",
    "Multiply independent choices. Divide out orderings that don't matter, such as repeated letters.")

prob("C1.1", 1,
     r"A club has $8$ members. In how many ways can it choose a president, a vice-president, and a treasurer, if no one may hold two offices?",
     ["56", "112", "168", "336", "512"], "336",
     r"The offices are different, so order matters: $8 \cdot 7 \cdot 6 = 336$. Compare $\binom83 = 56$, which counts unlabeled three-person committees.",
     lambda: len(list(permutations(range(8), 3))))

prob("C1.2", 2,
     r"How many distinct arrangements of the letters in the word BANANAS are there?",
     ["210", "420", "840", "1260", "2520"], "420",
     r"There are $7$ letters, with A appearing $3$ times and N appearing twice. The count is $\dfrac{7!}{3!\,2!} = \dfrac{5040}{12} = 420$.",
     lambda: len(set(permutations("BANANAS"))))


def _c13():
    V = [(cos(2 * pi * k / 12), sin(2 * pi * k / 12)) for k in range(12)]
    count = 0
    for a, b, c in combinations(range(12), 3):
        for p, q, r in ((a, b, c), (b, a, c), (c, a, b)):
            d = (V[q][0] - V[p][0]) * (V[r][0] - V[p][0]) + (V[q][1] - V[p][1]) * (V[r][1] - V[p][1])
            if d < -1e-9:
                count += 1
                break
    return count


prob("C1.3", 3,
     r"Three distinct vertices of a regular $12$-gon are chosen. How many of the $\binom{12}{3} = 220$ possible choices form an obtuse triangle?",
     ["100", "110", "120", "132", "160"], "120",
     r"A triangle inscribed in a circle is obtuse exactly when all three vertices lie inside some open semicircle, that is, within an arc of less than $180^\circ$. For the $12$-gon, that means the three vertices fit within $5$ consecutive steps of $30^\circ$. (Six steps would put two of them at opposite ends of a diameter, which makes a right angle.) For each obtuse triangle, take its vertex $P$ that comes first going counterclockwise along that short arc. The other two vertices are among the $5$ vertices that follow $P$. So the count is $12\cdot\binom52 = 120$. As a check, there are $60$ right triangles and $40$ acute ones, and $120 + 60 + 40 = 220$.",
     _c13)

cat("C2", "cp", "Complementary Counting & Inclusion–Exclusion",
    "Count what you don't want and subtract it from the total. When sets overlap, add and subtract the overlaps in turn.")

prob("C2.1", 1,
     r"How many integers from $1$ to $100$, inclusive, are divisible by $2$ or $3$?",
     ["50", "63", "66", "67", "83"], "67",
     r"There are $50$ multiples of $2$ and $33$ multiples of $3$, but the $16$ multiples of $6$ are counted twice. The total is $50 + 33 - 16 = 67$.",
     lambda: sum(1 for n in range(1, 101) if n % 2 == 0 or n % 3 == 0))

prob("C2.2", 2,
     r"How many four-digit positive integers have at least one digit equal to $7$?",
     ["2916", "3168", "3240", "3439", "3600"], "3168",
     r"Count the complement. A four-digit number with no $7$ has $8$ choices for its first digit (1–9 except 7) and $9$ choices for each other digit: $8\cdot 9^3 = 5832$. So the answer is $9000 - 5832 = 3168$.",
     lambda: sum(1 for n in range(1000, 10000) if "7" in str(n)))


def _c23():
    count = 0
    for p in permutations(range(8)):
        pos = [0] * 8
        for seat, person in enumerate(p):
            pos[person] = seat
        if all(abs(pos[2 * i] - pos[2 * i + 1]) != 1 for i in range(4)):
            count += 1
    return count


prob("C2.3", 3,
     r"Four married couples sit in a row of $8$ chairs. In how many seatings does no couple sit in adjacent chairs?",
     ["10080", "11520", "12960", "13440", "13824"], "13824",
     r"Use inclusion–exclusion on the couples who do sit together. If $k$ particular couples each sit together, glue each into a block with $2$ internal orders: $2^k(8-k)!$ seatings. So the count is $\sum_{k=0}^{4} (-1)^k\binom4k 2^k (8-k)! = 40320 - 40320 + 17280 - 3840 + 384 = 13824$.",
     _c23)

cat("C3", "cp", "Stars & Bars",
    "For identical objects in distinct boxes, transform each constraint (at least 1, odd, at most 9) until you have a plain sum of nonnegative integers.")

prob("C3.1", 1,
     r"In how many ways can $10$ identical candies be given to $3$ children so that each child gets at least one candy?",
     ["36", "45", "55", "66", "72"], "36",
     r"Line up the $10$ candies and choose $2$ of the $9$ gaps between them for dividers: $\binom92 = 36$.",
     lambda: sum(1 for a in range(1, 11) for b in range(1, 11) if 10 - a - b >= 1))

prob("C3.2", 2,
     r"How many ordered quadruples $(a, b, c, d)$ of positive odd integers satisfy $a + b + c + d = 20$?",
     ["84", "120", "126", "150", "165"], "165",
     r"Write each variable as $2k+1$ with $k \ge 0$. Then $2(k_1+k_2+k_3+k_4) + 4 = 20$, so $k_1 + k_2 + k_3 + k_4 = 8$. By stars and bars there are $\binom{8+3}{3} = \binom{11}3 = 165$ solutions.",
     lambda: sum(1 for t in product(range(1, 20, 2), repeat=4) if sum(t) == 20))

prob("C3.3", 3,
     r"How many four-digit positive integers have digits that sum to $20$?",
     ["561", "597", "615", "633", "670"], "597",
     r"Call the digits $d_1 \ge 1$ and $d_2, d_3, d_4 \ge 0$, each at most $9$. Substitute $e_1 = d_1 - 1$, so $0 \le e_1 \le 8$ and $e_1 + d_2 + d_3 + d_4 = 19$. Without the upper bounds there are $\binom{22}{3} = 1540$ solutions. Subtract those with $e_1 \ge 9$ ($\binom{13}{3} = 286$) and those with some $d_i \ge 10$ ($3\binom{12}{3} = 660$). Add back the overlaps: $e_1 \ge 9$ together with one $d_i \ge 10$ leaves a sum of $0$, which happens $3$ ways. (Two digits $\ge 10$ is impossible.) The total is $1540 - 286 - 660 + 3 = 597$.",
     lambda: sum(1 for n in range(1000, 10000) if sum(map(int, str(n))) == 20))

cat("C4", "cp", "Casework",
    "Split on the one feature that changes the count, such as a digit, the longest side, or a particular chair. Count each case, then add.")

prob("C4.1", 1,
     r"How many three-digit even numbers have three different digits?",
     ["256", "288", "300", "320", "328"], "328",
     r"Split on the units digit. If it is $0$, the hundreds digit has $9$ choices and the tens digit $8$: $72$. If it is $2$, $4$, $6$, or $8$, the hundreds digit has $8$ choices (not $0$, not the units digit) and the tens digit $8$: $4\cdot 8\cdot 8 = 256$. The total is $328$. The split is needed because the hundreds digit can never be $0$, so its number of choices depends on whether the units digit already used the $0$.",
     lambda: sum(1 for n in range(100, 1000) if n % 2 == 0 and len(set(str(n))) == 3))

prob("C4.2", 2,
     r"How many non-congruent triangles with integer side lengths have perimeter $20$?",
     ["8", "9", "10", "12", "14"], "8",
     r"Let the sides be $a \le b \le c$. The triangle inequality $a + b > c$ means $c < 10$, and $c \ge \tfrac{20}{3}$ means $c \ge 7$. If $c = 7$, then $a + b = 13$ with $b \le 7$: only $(6,7)$. If $c = 8$: $(4,8)$, $(5,7)$, $(6,6)$. If $c = 9$: $(2,9)$, $(3,8)$, $(4,7)$, $(5,6)$. The total is $1 + 3 + 4 = 8$.",
     lambda: sum(1 for a in range(1, 21) for b in range(a, 21) for c in range(b, 21)
                 if a + b + c == 20 and a + b > c))

prob("C4.3", 3,
     r"Twelve chairs are arranged in a circle. In how many ways can $4$ of the chairs be chosen so that no two chosen chairs are next to each other?",
     ["70", "84", "105", "126", "140"], "105",
     r"Split on chair $1$. If chair $1$ is chosen, chairs $2$ and $12$ are excluded, and we need $3$ non-adjacent chairs from the row of chairs $3$–$11$ ($9$ chairs). If chair $1$ is not chosen, we need $4$ non-adjacent chairs from the row $2$–$12$ ($11$ chairs). Choosing $k$ non-adjacent chairs from a row of $m$ can be done in $\binom{m-k+1}{k}$ ways: remove one chair from each of the $k-1$ required gaps, choose freely, then put them back. The total is $\binom73 + \binom84 = 35 + 70 = 105$.",
     lambda: sum(1 for s in combinations(range(12), 4)
                 if all((x + 1) % 12 not in s for x in s)))

cat("C5", "cp", "Recursion",
    "Define $a_n$, sort the objects by their last step, and build up from small cases.")


def _c51():
    def ways(n):
        if n == 0:
            return [[]]
        out = [[1] + w for w in ways(n - 1)]
        if n >= 2:
            out += [[2] + w for w in ways(n - 2)]
        return out

    return len(ways(10))


prob("C5.1", 1,
     r"Ana climbs a staircase of $10$ steps, taking either $1$ or $2$ steps at a time. In how many different ways can she reach the top?",
     ["55", "89", "144", "512", "1024"], "89",
     r"Let $w_n$ be the number of ways to climb $n$ steps. The last move is either a $1$-step or a $2$-step, so $w_n = w_{n-1} + w_{n-2}$, with $w_1 = 1$ and $w_2 = 2$. Continuing: $3, 5, 8, 13, 21, 34, 55, 89$. So $w_{10} = 89$.",
     _c51)

prob("C5.2", 2,
     r"How many strings of $8$ letters, each letter A, B, or C, contain no two consecutive A's?",
     ["2816", "3344", "3528", "4096", "6561"], "3344",
     r"Let $s_n$ count the good strings of length $n$. A good string either ends in B or C (any good string of length $n-1$, then $2$ choices), or ends in A, in which case the letter before that A is B or C ($2 s_{n-2}$ ways). So $s_n = 2s_{n-1} + 2s_{n-2}$, with $s_1 = 3$ and $s_2 = 8$. Then $s_3 = 22$, $s_4 = 60$, $s_5 = 164$, $s_6 = 448$, $s_7 = 1224$, and $s_8 = 3344$.",
     lambda: sum(1 for s in product("ABC", repeat=8) if "AA" not in "".join(s)))


def _c53():
    count = 0
    for moves in product((0, 1), repeat=8):
        pos = 0
        for m in moves:
            others = [v for v in range(3) if v != pos]
            pos = others[m]
        count += pos == 0
    return count


prob("C5.3", 3,
     r"A bug starts at vertex $A$ of triangle $ABC$. Each minute it crawls along an edge to one of the other two vertices. How many of the $2^8$ possible $8$-minute routes end back at $A$?",
     ["42", "64", "84", "85", "86"], "86",
     r"Let $a_n$ be the number of $n$-move routes that end at $A$. A route ends at $A$ exactly when it was not at $A$ one move earlier, and from there exactly one move leads to $A$. So $a_n = 2^{n-1} - a_{n-1}$, with $a_0 = 1$. This gives $a_1, \dots, a_8 = 0, 2, 2, 6, 10, 22, 42, 86$.",
     _c53)

cat("C6", "cp", "Probability",
    "Count equally likely outcomes. For \"given that\" problems, shrink the sample space and reweight (Bayes' rule).")

prob("C6.1", 1,
     r"Two fair six-sided dice are rolled. What is the probability that the sum is $8$?",
     [r"\frac19", r"\frac{5}{36}", r"\frac16", r"\frac{7}{36}", r"\frac14"], r"\frac{5}{36}",
     r"The rolls $(2,6), (3,5), (4,4), (5,3), (6,2)$ are $5$ of the $36$ equally likely outcomes, so the probability is $\tfrac{5}{36}$.",
     lambda: F(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 8), 36))


def _c62():
    marbles = "RRRRRBBB"
    draws = list(combinations(range(8), 3))
    good = sum(1 for d in draws if sum(marbles[i] == "R" for i in d) == 2)
    return F(good, len(draws))


prob("C6.2", 2,
     r"A bag holds $5$ red marbles and $3$ blue marbles. Three marbles are drawn at random without replacement. What is the probability that exactly two of them are red?",
     [r"\frac{15}{56}", r"\frac{5}{14}", r"\frac38", r"\frac{15}{28}", r"\frac58"], r"\frac{15}{28}",
     r"$\dfrac{\binom52\binom31}{\binom83} = \dfrac{10\cdot3}{56} = \dfrac{15}{28}$.",
     _c62)


def _c63():
    coins = [("H", "H"), ("T", "T"), ("H", "T"), ("H", "T")]
    p_hh = p_hhh = F(0)
    for coin in coins:
        for flips in product(coin, repeat=3):  # each face equally likely per flip
            p = F(1, 4) * F(1, 8)
            if flips[:2] == ("H", "H"):
                p_hh += p
                if flips[2] == "H":
                    p_hhh += p
    return p_hhh / p_hh


prob("C6.3", 3,
     r"A jar holds four coins: one with heads on both sides, one with tails on both sides, and two fair coins. A coin is drawn at random and flipped twice, landing heads both times. If the same coin is flipped a third time, what is the probability that it lands heads?",
     [r"\frac23", r"\frac34", r"\frac79", r"\frac56", r"\frac78"], r"\frac56",
     r"The prior probabilities are: two-headed $\tfrac14$, two-tailed $\tfrac14$, fair $\tfrac12$. The probability of two heads is $\tfrac14\cdot1 + \tfrac14\cdot0 + \tfrac12\cdot\tfrac14 = \tfrac38$. Given two heads, the coin is two-headed with probability $\tfrac{1/4}{3/8} = \tfrac23$ and fair with probability $\tfrac13$. So the third flip is heads with probability $\tfrac23\cdot1 + \tfrac13\cdot\tfrac12 = \tfrac56$.",
     _c63)

cat("C7", "cp", "Geometric Probability",
    "Represent the random choices as a point in a region. The probability is the favorable area divided by the total area.")


def _monte_carlo(pred, n=2_000_000, seed=2026):
    rng = np.random.default_rng(seed)
    x, y = rng.random(n), rng.random(n)
    return float(np.mean(pred(x, y)))


def _c71():
    # integrate the exact chord length of {y in [-1,1] : x^2 + y^2 < 1}, divided by the square's area
    n = 2_000_000
    xs = np.linspace(-1, 1, n + 1)
    lens = np.minimum(2.0, 2 * np.sqrt(np.clip(1 - xs ** 2, 0, None)))
    h = 2 / n
    integral = h / 3 * (lens[0] + lens[-1] + 4 * lens[1:-1:2].sum() + 2 * lens[2:-1:2].sum())
    p = float(integral / 4)
    mc = _monte_carlo(lambda x, y: (2 * x - 1) ** 2 + (2 * y - 1) ** 2 < 1)
    assert abs(mc - p) < 0.002, (mc, p)
    return p


prob("C7.1", 1,
     r"A point is chosen at random inside a square of side length $2$. What is the probability that it is within distance $1$ of the center of the square?",
     [r"\frac{\pi}{16}", r"\frac{\pi}{8}", r"\frac12", r"\frac{\pi}{6}", r"\frac{\pi}{4}"], r"\frac{\pi}{4}",
     r"The favorable points form a disk of radius $1$, which fits inside the square. The probability is $\dfrac{\pi\cdot1^2}{2^2} = \dfrac{\pi}{4}$.",
     _c71, tol=1e-6)


def _c72():
    w = F(1, 4)
    length = lambda x: min(F(1), x + w) - max(F(0), x - w)
    bps = [F(0), F(1, 4), F(3, 4), F(1)]  # length is linear between these points
    exact = sum((b - a) * (length(a) + length(b)) / 2 for a, b in zip(bps, bps[1:]))
    mc = _monte_carlo(lambda x, y: np.abs(x - y) <= 0.25)
    assert abs(mc - float(exact)) < 0.002, (mc, exact)
    return exact


prob("C7.2", 2,
     r"Two friends each arrive at a café at a random time between 1:00 and 2:00, independently. Each waits up to $15$ minutes for the other, so they meet exactly when their arrival times differ by at most $15$ minutes. What is the probability that they meet?",
     [r"\frac14", r"\frac38", r"\frac{7}{16}", r"\frac12", r"\frac{9}{16}"], r"\frac{7}{16}",
     r"Measure the arrival times $x$ and $y$ in hours after 1:00, so $(x,y)$ is a uniform point in the unit square. They meet when $|x - y| \le \tfrac14$. The other points form two corner triangles with legs $\tfrac34$, of total area $\left(\tfrac34\right)^2 = \tfrac9{16}$. So the probability is $1 - \tfrac9{16} = \tfrac7{16}$.",
     _c72)


def _c73():
    def obtuse(x, y):
        a, b, c = np.sort(np.stack([x, y, np.ones_like(x)]), axis=0)
        return (a + b > c) & (c * c > a * a + b * b)

    n = 4000
    g = (np.arange(n) + 0.5) / n
    X, Y = np.meshgrid(g, g)
    grid_p = float(np.mean(obtuse(X.ravel(), Y.ravel())))
    mc = _monte_carlo(obtuse)
    assert abs(mc - grid_p) < 0.002, (mc, grid_p)
    return grid_p


prob("C7.3", 3,
     r"Numbers $x$ and $y$ are chosen independently and uniformly at random from the interval $[0, 1]$. What is the probability that $x$, $y$, and $1$ are the side lengths of an obtuse triangle?",
     [r"\frac{4-\pi}{4}", r"\frac14", r"\frac{\pi-2}{4}", r"\frac{\pi}{8}", r"\frac{\pi-1}{4}"], r"\frac{\pi-2}{4}",
     r"Since $x, y \le 1$, the side of length $1$ is the longest. The triangle exists when $x + y > 1$, and it is obtuse when the angle opposite the side of length $1$ is obtuse, which means $x^2 + y^2 < 1$. In the unit square, these points lie inside the quarter disk $x^2+y^2<1$ (area $\tfrac\pi4$) and above the line $x+y=1$. The triangle below that line (area $\tfrac12$) lies entirely inside the quarter disk, so the area is $\tfrac\pi4 - \tfrac12 = \tfrac{\pi-2}{4}$.",
     _c73, tol=1e-3)

cat("C8", "cp", "Expected Value",
    "Weight each outcome by its probability, use linearity of expectation (add up the expectations of simple indicators), or set up equations over states.")

prob("C8.1", 1,
     r"A fair six-sided die is rolled once, and you win $n^2$ dollars, where $n$ is the number rolled. What is the expected value of your winnings, in dollars?",
     [r"\frac{49}{4}", "15", r"\frac{91}{6}", r"\frac{31}{2}", "18"], r"\frac{91}{6}",
     r"$\dfrac{1+4+9+16+25+36}{6} = \dfrac{91}{6}$. This is not $3.5^2 = \tfrac{49}{4}$: the expected value of a square is not the square of the expected value.",
     lambda: F(sum(n * n for n in range(1, 7)), 6))


def _c82():
    total = F(0)
    arrangements = list(combinations(range(10), 5))  # positions of the boys
    for boys in arrangements:
        line = ["G"] * 10
        for i in boys:
            line[i] = "B"
        total += sum(line[i] != line[i + 1] for i in range(9))
    return total / len(arrangements)


prob("C8.2", 2,
     r"Five boys and five girls stand in a line in random order. What is the expected number of pairs of neighbors that consist of one boy and one girl?",
     ["4", r"\frac92", "5", r"\frac{11}{2}", "6"], "5",
     r"There are $9$ pairs of neighbors. Each pair is mixed with probability $2\cdot\tfrac{5}{10}\cdot\tfrac59 = \tfrac59$. By linearity of expectation (no independence needed), the expected number of mixed pairs is $9\cdot\tfrac59 = 5$.",
     _c82)


def _expected_wait(pattern):
    """Exact expected flips until `pattern` appears, from an automatically built automaton."""
    m = len(pattern)

    def step(state, ch):  # longest suffix of pattern[:state]+ch that is a prefix of pattern
        s = pattern[:state] + ch
        for k in range(min(len(s), m), -1, -1):
            if s.endswith(pattern[:k]):
                return k
        return 0

    # E[s] - 1/2 E[step(s,H)] - 1/2 E[step(s,T)] = 1 for s < m, with E[m] = 0
    A = [[F(0)] * m for _ in range(m)]
    for s in range(m):
        A[s][s] += 1
        for ch in "HT":
            t = step(s, ch)
            if t < m:
                A[s][t] -= F(1, 2)
    return solve_linear(A, [1] * m)[0]


def _c83():
    assert _expected_wait("HHT") == 8  # the solution quotes this
    return _expected_wait("HTH")


prob("C8.3", 3,
     r"A fair coin is flipped repeatedly until the pattern heads, tails, heads (HTH) appears in three consecutive flips. What is the expected number of flips?",
     ["6", "7", "8", "9", "10"], "10",
     r"Track how much of HTH you have built so far. Let $E_0$, $E_1$, $E_2$ be the expected number of remaining flips when you have nothing, when you have H, and when you have HT. Then $E_2 = 1 + \tfrac12\cdot0 + \tfrac12E_0$ (a T after HT leaves nothing useful), $E_1 = 1 + \tfrac12E_1 + \tfrac12E_2$ (an H keeps you at H), and $E_0 = 1 + \tfrac12E_1 + \tfrac12E_0$. These give $E_1 = 2 + E_2$ and $E_0 = 2 + E_1 = 5 + \tfrac12E_0$, so $E_0 = 10$. For comparison, HHT takes $8$ flips on average.",
     _c83)

# ================================================================ GEOMETRY

cat("G1", "geo", "Angle Chasing",
    "Label one unknown angle and propagate it with isosceles triangles, exterior angles, polygon angle sums, and symmetry.")

prob("G1.1", 1,
     r"Each interior angle of a regular polygon measures $156^\circ$. How many sides does the polygon have?",
     ["15", "16", "18", "20", "24"], "15",
     r"Each exterior angle is $180^\circ - 156^\circ = 24^\circ$. The exterior angles add up to $360^\circ$, so there are $360/24 = 15$ sides.",
     lambda: next(n for n in range(3, 1000) if (n - 2) * 180 == 156 * n))


def _g12():
    def h(xdeg):
        x = radians(xdeg)
        B, C = (1.0, 0.0), (cos(x), sin(x))  # AB = AC = 1, A at the origin
        bc = hypot(B[0] - C[0], B[1] - C[1])
        D = (bc * cos(x), bc * sin(x))  # on AC with AD = BC
        return hypot(B[0] - D[0], B[1] - D[1]) - bc

    roots = []
    xs = np.linspace(1, 59.9, 5000)
    for a, b in zip(xs, xs[1:]):
        if (h(a) > 0) != (h(b) > 0):
            roots.append(bisect_root(h, a, b))
    assert len(roots) == 1, roots
    return roots[0]


prob("G1.2", 2,
     r"In triangle $ABC$, $AB = AC$. Point $D$ lies on side $\overline{AC}$ so that $AD = BD = BC$. What is the degree measure of $\angle BAC$?",
     ["30", "32", "36", "40", "45"], "36",
     r"Let $\angle BAC = x$. Since $AD = BD$, $\angle ABD = x$, and the exterior angle $\angle BDC = 2x$. Since $BD = BC$, $\angle BCD = \angle BDC = 2x$. Since $AB = AC$, $\angle ABC = \angle ACB = 2x$. The angles of triangle $ABC$ add to $x + 2x + 2x = 180^\circ$, so $x = 36^\circ$.",
     _g12, tol=1e-7)


def _g13():
    P = [(cos(radians(-90 - 36 + 72 * k)), sin(radians(-90 - 36 + 72 * k))) for k in range(5)]
    A, B, C, D, E = P  # counterclockwise; AB is the bottom edge
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    s = hypot(B[0] - A[0], B[1] - A[1])
    Fp = (mx, my + s * sqrt(3) / 2)  # apex toward the interior
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):  # F inside: left of every ccw edge
        assert (x2 - x1) * (Fp[1] - y1) - (y2 - y1) * (Fp[0] - x1) > 0
    return angle_deg(Fp, E, D)


prob("G1.3", 3,
     r"Regular pentagon $ABCDE$ has an equilateral triangle $ABF$ drawn inside it. What is the degree measure of $\angle EFD$?",
     ["72", "78", "80", "84", "90"], "84",
     r"Each angle of the pentagon is $108^\circ$, so $\angle FAE = 108^\circ - 60^\circ = 48^\circ$. Since $AF = AB = AE$, triangle $AFE$ is isosceles and $\angle AFE = \tfrac12(180^\circ - 48^\circ) = 66^\circ$. Likewise $\angle BFC = 66^\circ$. The angles around $F$ add to $360^\circ$, so $\angle EFC = 360^\circ - 60^\circ - 66^\circ - 66^\circ = 168^\circ$. The figure is symmetric about the perpendicular bisector of $\overline{AB}$, which passes through $F$ and $D$, so $\angle EFD = \tfrac12\cdot168^\circ = 84^\circ$.",
     _g13, tol=1e-9)

cat("G2", "geo", "Right Triangles",
    "Look for Pythagorean triples and the $45$-$45$-$90$ and $30$-$60$-$90$ ratios. Drop an altitude to create right triangles.")


def _g21():
    top0 = sqrt(25 ** 2 - 7 ** 2)
    top1 = top0 - 4
    return sqrt(25 ** 2 - top1 ** 2) - 7


prob("G2.1", 1,
     r"A $25$-foot ladder leans against a vertical wall with its foot $7$ feet from the wall. The top of the ladder slides $4$ feet down the wall. How many feet does the foot of the ladder slide away from the wall?",
     ["4", "5", "6", "8", "9"], "8",
     r"At first the top is $\sqrt{25^2 - 7^2} = 24$ feet up the wall. After sliding it is $20$ feet up, so the foot is $\sqrt{25^2 - 20^2} = 15$ feet from the wall. It moved $15 - 7 = 8$ feet.",
     _g21, tol=1e-9)

prob("G2.2", 2,
     r"In triangle $ABC$, $\angle B = 45^\circ$, $\angle C = 30^\circ$, and $AB = 6\sqrt2$. What is $BC$?",
     ["12", r"6+6\sqrt2", r"6+6\sqrt3", r"12\sqrt2", "18"], r"6+6\sqrt3",
     r"Drop the altitude from $A$ to the point $H$ on $\overline{BC}$. Triangle $ABH$ is a $45$-$45$-$90$ triangle, so $AH = BH = 6$. Triangle $AHC$ is a $30$-$60$-$90$ triangle whose short leg $AH = 6$ is opposite the $30^\circ$ angle, so $HC = 6\sqrt3$. Angles $B$ and $C$ are acute, so $H$ lies between them and $BC = 6 + 6\sqrt3$.",
     lambda: 6 * sqrt(2) * sin(radians(105)) / sin(radians(30)), tol=1e-9)


def _g23():
    A, Cc = (0.0, 0.0), (8.0, 6.0)
    M = (4.0, 3.0)
    d = (-6.0, 8.0)  # perpendicular to AC
    pts = []
    # intersect the line M + t d with the four sides of the rectangle
    for axis, val in ((0, 0.0), (0, 8.0), (1, 0.0), (1, 6.0)):
        t = (val - M[axis]) / d[axis]
        p = (M[0] + t * d[0], M[1] + t * d[1])
        if -1e-12 <= p[0] <= 8 + 1e-12 and -1e-12 <= p[1] <= 6 + 1e-12:
            pts.append(p)
    assert len(pts) == 2
    for p in pts:  # each crease endpoint is equidistant from A and C
        assert abs(hypot(p[0] - A[0], p[1] - A[1]) - hypot(p[0] - Cc[0], p[1] - Cc[1])) < 1e-12
    return hypot(pts[0][0] - pts[1][0], pts[0][1] - pts[1][1])


prob("G2.3", 3,
     r"Rectangle $ABCD$ has $AB = 8$ and $BC = 6$. The rectangle is folded so that vertex $A$ lands on vertex $C$. What is the length of the crease?",
     ["7", r"\frac{15}{2}", "8", r"\frac{25}{3}", "9"], r"\frac{15}{2}",
     r"The crease is the part of the perpendicular bisector of $\overline{AC}$ inside the rectangle. Put $A=(0,0)$ and $C = (8,6)$. The midpoint of $\overline{AC}$ is $M = (4,3)$. The crease meets $\overline{AB}$ at a point $P=(p,0)$ with $PA = PC$: $p^2 = (8-p)^2 + 36$, so $p = \tfrac{25}{4}$. Then $PM = \sqrt{(\tfrac{25}{4} - 4)^2 + 3^2} = \sqrt{\tfrac{81}{16} + 9} = \tfrac{15}{4}$. By symmetry about $M$, the crease has length $2\cdot\tfrac{15}{4} = \tfrac{15}{2}$.",
     _g23, tol=1e-9)

cat("G3", "geo", "Similar Triangles & Area Ratios",
    "Parallel lines create similar triangles. Areas scale with the square of the ratio, and triangles with the same height compare by their bases.")

prob("G3.1", 1,
     r"At the same time of day, a $6$-foot-tall person casts a $4$-foot shadow and a tree casts a $30$-foot shadow. How tall is the tree, in feet?",
     ["45", "48", "50", "54", "60"], "45",
     r"The sun's rays make similar right triangles, so height divided by shadow is the same for both: $\tfrac64 = \tfrac{h}{30}$, which gives $h = 45$.",
     lambda: F(6, 4) * 30)


def _g32():
    A, B, C = (F(0), F(0)), (F(10), F(0)), (F(2), F(10))
    assert shoelace([A, B, C]) == 50
    D = (A[0] + F(2, 5) * (B[0] - A[0]), A[1] + F(2, 5) * (B[1] - A[1]))
    E = (A[0] + F(2, 5) * (C[0] - A[0]), A[1] + F(2, 5) * (C[1] - A[1]))
    return shoelace([D, B, C, E])


prob("G3.2", 2,
     r"In triangle $ABC$, point $D$ lies on $\overline{AB}$ with $AD:DB = 2:3$, and point $E$ lies on $\overline{AC}$ with $AE:EC = 2:3$. The area of triangle $ABC$ is $50$. What is the area of quadrilateral $DBCE$?",
     ["30", "32", "40", "42", "45"], "42",
     r"Since $\tfrac{AD}{AB} = \tfrac{AE}{AC} = \tfrac25$, triangle $ADE$ is similar to triangle $ABC$ with ratio $\tfrac25$. Its area is $\left(\tfrac25\right)^2\cdot 50 = 8$, so the quadrilateral has area $50 - 8 = 42$.",
     _g32)


def _g33():
    results = set()
    for A in [(F(1), F(8)), (F(-3), F(8)), (F(5), F(8))]:  # three different shapes, area 24 each
        B, C = (F(0), F(0)), (F(6), F(0))
        assert shoelace([A, B, C]) == 24
        D = (F(2), F(0))
        E = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
        Fp = line_intersection(B, E, A, C)
        results.add(shoelace([E, D, C, Fp]))
    assert len(results) == 1
    return results.pop()


prob("G3.3", 3,
     r"Triangle $ABC$ has area $24$. Point $D$ lies on $\overline{BC}$ with $BD:DC = 1:2$, and $E$ is the midpoint of $\overline{AD}$. Line $BE$ meets $\overline{AC}$ at $F$. What is the area of quadrilateral $EDCF$?",
     ["8", "10", "12", "13", "14"], "14",
     r"First find $AF:FC$. Draw the line through $D$ parallel to $BF$, meeting $\overline{AC}$ at $G$. In triangle $ADG$, $E$ is the midpoint of $\overline{AD}$ and $EF \parallel DG$, so $AF = FG$. In triangle $CBF$, $DG \parallel BF$ and $CD:DB = 2:1$, so $CG:GF = 2:1$. Thus $AF : FG : GC = 1 : 1 : 2$, so $AF:FC = 1:3$. Now $[BFC] = \tfrac34\cdot24 = 18$ and $[BED] = \tfrac12[ABD] = \tfrac12\cdot\tfrac13\cdot24 = 4$. Triangle $BFC$ is made of triangle $BED$ and quadrilateral $EDCF$, so $[EDCF] = 18 - 4 = 14$.",
     _g33)

cat("G4", "geo", "Circles",
    "Inscribed angles on the same arc are equal. Use power of a point. The center lies on the perpendicular bisector of every chord.")


def _g41():
    answers = set()
    for arcAB in (120, 50, 160):  # arcs BC = 60 and DA = 100 are fixed by the givens
        arcCD = 360 - arcAB - 60 - 100
        angs = [0, arcAB, arcAB + 60, arcAB + 60 + arcCD]
        A, B, C, D = [(cos(radians(t)), sin(radians(t))) for t in angs]
        assert abs(angle_deg(A, B, C) - 30) < 1e-9 and abs(angle_deg(C, A, D) - 50) < 1e-9
        P = line_intersection(A, C, B, D)
        answers.add(round(angle_deg(P, B, C), 9))
    assert len(answers) == 1
    return answers.pop()


prob("G4.1", 1,
     r"Points $A, B, C, D$ lie on a circle in that order. Chords $\overline{AC}$ and $\overline{BD}$ meet at $P$. If $\angle BAC = 30^\circ$ and $\angle ACD = 50^\circ$, what is $\angle BPC$?",
     ["80", "85", "90", "100", "110"], "80",
     r"Angles $\angle ABD$ and $\angle ACD$ are inscribed in the same arc $AD$, so $\angle ABD = 50^\circ$. In triangle $ABP$, $\angle BPC$ is the exterior angle at $P$, so $\angle BPC = \angle BAP + \angle ABP = 30^\circ + 50^\circ = 80^\circ$.",
     _g41, tol=1e-8)

prob("G4.2", 2,
     r"From a point $P$ outside a circle, a tangent segment $\overline{PT}$ has length $12$. The line through $P$ and the center of the circle meets the circle first at a point $A$ with $PA = 8$. What is the radius of the circle?",
     ["5", "6", "8", "9", "10"], "5",
     r"Let the line meet the circle again at $B$. By power of a point, $PT^2 = PA\cdot PB$, so $144 = 8\cdot PB$ and $PB = 18$. Then $AB = 10$ is a diameter, and the radius is $5$.",
     # P is 8 + r from the center, and the tangent length is sqrt(d^2 - r^2)
     lambda: bisect_root(lambda r: sqrt((8 + r) ** 2 - r ** 2) - 12, 0.001, 1000), tol=1e-9)


def _g43():
    A, B, C, D = (-2.0, 0.0), (6.0, 0.0), (0.0, -3.0), (0.0, 4.0)
    # circumcenter of A, B, C from two perpendicular-bisector equations
    (ux, uy) = solve_linear([[2 * (B[0] - A[0]), 2 * (B[1] - A[1])], [2 * (C[0] - A[0]), 2 * (C[1] - A[1])]],
                            [F(B[0] ** 2 + B[1] ** 2 - A[0] ** 2 - A[1] ** 2),
                             F(C[0] ** 2 + C[1] ** 2 - A[0] ** 2 - A[1] ** 2)])
    r = hypot(float(ux) - A[0], float(uy) - A[1])
    assert abs(hypot(float(ux) - D[0], float(uy) - D[1]) - r) < 1e-12  # D is on the same circle
    return r


prob("G4.3", 3,
     r"Two chords of a circle are perpendicular and intersect at $P$. One chord is split by $P$ into segments of lengths $2$ and $6$, and the other into segments of lengths $3$ and $4$. What is the radius of the circle?",
     [r"\frac72", "4", r"\frac{\sqrt{65}}{2}", r"\sqrt{17}", r"\frac92"], r"\frac{\sqrt{65}}{2}",
     r"Place $P$ at the origin with the chords along the axes, so their endpoints are $(-2,0)$, $(6,0)$ and $(0,-3)$, $(0,4)$. The center lies on the perpendicular bisector of each chord, so it is $\left(2, \tfrac12\right)$. The radius is the distance to $(6,0)$: $\sqrt{4^2 + \left(\tfrac12\right)^2} = \tfrac{\sqrt{65}}{2}$. (As a check, $2\cdot6 = 3\cdot4$, as intersecting chords require.)",
     _g43, tol=1e-9)

cat("G5", "geo", "Areas",
    "Decompose or subtract. Split regular polygons into triangles, treat odd shapes as a box minus corners, and treat curved regions as sectors and triangles.")

prob("G5.1", 1,
     r"What is the area of a regular hexagon with side length $4$?",
     ["24", r"16\sqrt3", r"24\sqrt3", r"32\sqrt3", r"48\sqrt3"], r"24\sqrt3",
     r"The hexagon splits into $6$ equilateral triangles of side $4$, each with area $\tfrac{\sqrt3}{4}\cdot 16 = 4\sqrt3$. The total is $24\sqrt3$.",
     lambda: shoelace([(4 * cos(pi * k / 3), 4 * sin(pi * k / 3)) for k in range(6)]), tol=1e-9)


def _g52():
    A, B, C, D = (F(0), F(0)), (F(10), F(0)), (F(10), F(6)), (F(0), F(6))
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    N = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2)
    return shoelace([A, M, N])


prob("G5.2", 2,
     r"Rectangle $ABCD$ has $AB = 10$ and $BC = 6$. Let $M$ be the midpoint of $\overline{BC}$, and let $N$ be the midpoint of $\overline{CD}$. What is the area of triangle $AMN$?",
     ["20", r"\frac{45}{2}", "24", "25", "30"], r"\frac{45}{2}",
     r"Subtract the three corner right triangles from the rectangle: $[ABM] = \tfrac12\cdot10\cdot3 = 15$, $[MCN] = \tfrac12\cdot3\cdot5 = \tfrac{15}{2}$, and $[NDA] = \tfrac12\cdot5\cdot6 = 15$. So $[AMN] = 60 - \tfrac{75}{2} = \tfrac{45}{2}$.",
     _g52)


def _g53():
    def height(x):  # vertical extent at x of {0<=y<=10, inside both disks}
        top = np.minimum(10.0, np.minimum(np.sqrt(np.clip(100 - x ** 2, 0, None)),
                                          np.sqrt(np.clip(100 - (x - 10) ** 2, 0, None))))
        return np.clip(top, 0, None)

    total = 0.0
    n = 1_000_000
    for a, b in ((0.0, 5.0), (5.0, 10.0)):  # split at the kink x = 5
        xs = np.linspace(a, b, n + 1)
        ys = height(xs)
        h = (b - a) / n
        total += h / 3 * (ys[0] + ys[-1] + 4 * ys[1:-1:2].sum() + 2 * ys[2:-1:2].sum())
    rng = np.random.default_rng(7)
    px, py = rng.random(2_000_000) * 10, rng.random(2_000_000) * 10
    mc = 100 * float(np.mean((px ** 2 + py ** 2 <= 100) & ((px - 10) ** 2 + py ** 2 <= 100)))
    assert abs(mc - total) < 0.3, (mc, total)
    return float(total)


prob("G5.3", 3,
     r"Square $ABCD$ has side length $10$. Two quarter circles of radius $10$ are drawn inside the square, one centered at $A$ and one centered at $B$. What is the area of the region inside the square that lies inside both quarter circles?",
     [r"\frac{100\pi}{3}-50\sqrt3", r"\frac{50\pi}{3}-\frac{25\sqrt3}{2}", r"\frac{50\pi}{3}",
      r"\frac{100\pi}{3}-25\sqrt3", r"50\pi-50\sqrt3"], r"\frac{100\pi}{3}-25\sqrt3",
     r"Let the arcs cross at $X$. Then $AX = BX = AB = 10$, so triangle $ABX$ is equilateral, with area $25\sqrt3$. The region is the union of the $60^\circ$ sector centered at $A$ (bounded by $\overline{AB}$, $\overline{AX}$, and arc $BX$) and the $60^\circ$ sector centered at $B$, and these two sectors overlap in exactly triangle $ABX$. Each sector has area $\tfrac16\cdot100\pi = \tfrac{50\pi}{3}$, so the region has area $\tfrac{100\pi}{3} - 25\sqrt3$.",
     _g53, tol=1e-6)

cat("G6", "geo", "Coordinate Geometry",
    "Use slopes and intercepts, the shoelace formula, and reflections that turn a bent path into a straight line.")


def _g61():
    (x1, y1), (x2, y2) = (F(2), F(5)), (F(6), F(-3))
    m = (y2 - y1) / (x2 - x1)
    return y1 - m * x1


prob("G6.1", 1,
     r"What is the $y$-intercept of the line through $(2, 5)$ and $(6, -3)$?",
     ["1", "3", "5", "7", "9"], "9",
     r"The slope is $\tfrac{-3 - 5}{6 - 2} = -2$. Moving $2$ units left from $(2,5)$ to $x = 0$ raises $y$ by $4$, so the $y$-intercept is $9$.",
     _g61)

prob("G6.2", 2,
     r"What is the area of the triangle with vertices $(1, 2)$, $(7, 5)$, and $(4, 9)$?",
     ["15", r"\frac{33}{2}", "18", "21", "33"], r"\frac{33}{2}",
     r"By the shoelace formula, the area is $\tfrac12\left|1\cdot5 - 7\cdot2 + 7\cdot9 - 4\cdot5 + 4\cdot2 - 1\cdot9\right| = \tfrac12\left|-9 + 43 - 1\right| = \tfrac{33}{2}$. Or: the enclosing $6\times7$ box has area $42$; subtract three right triangles with areas $9$, $6$, and $\tfrac{21}{2}$.",
     lambda: shoelace([(F(1), F(2)), (F(7), F(5)), (F(4), F(9))]))


def _g63():
    P, Q = np.array([3.0, 1.0]), np.array([2.0, 5.0])

    def L(X, Y):
        return (np.hypot(P[0] - X, P[1]) + np.hypot(X, Y) + np.hypot(Q[0], Q[1] - Y))

    cx, cy, half = 0.0, 0.0, 20.0
    for _ in range(40):  # zooming grid search; L is convex in (X, Y)
        g = np.linspace(-half, half, 401)
        X, Y = np.meshgrid(cx + g, cy + g)
        vals = L(X, Y)
        i = np.unravel_index(np.argmin(vals), vals.shape)
        cx, cy = X[i], Y[i]
        half *= 0.25
    return float(L(cx, cy))


prob("G6.3", 3,
     r"An ant starts at $(3, 1)$. It walks in a straight line to a point on the $x$-axis, then in a straight line to a point on the $y$-axis, then in a straight line to $(2, 5)$. What is the shortest possible total length of its path?",
     [r"5\sqrt2", r"\sqrt{61}", "8", r"\sqrt{65}", r"\sqrt{74}"], r"\sqrt{61}",
     r"Reflect the start across the $x$-axis to $P' = (3,-1)$, and reflect the end across the $y$-axis to $Q' = (-2, 5)$. The first leg is as long as the segment from $P'$ to the same point, and the last leg is as long as the segment from the same point to $Q'$. So the path is at least $P'Q' = \sqrt{5^2 + 6^2} = \sqrt{61}$. This is achieved, because segment $P'Q'$ crosses the $x$-axis at $\left(\tfrac{13}{6}, 0\right)$ before it crosses the $y$-axis at $\left(0, \tfrac{13}{5}\right)$, which is the required order.",
     _g63, tol=1e-6)

cat("G7", "geo", "3D Geometry",
    "Use the 3D Pythagorean theorem and similar solids (volume scales with the cube of the ratio). Coordinates make cross-sections manageable.")

prob("G7.1", 1,
     r"What is the length of a space diagonal of a $3 \times 4 \times 12$ rectangular box?",
     ["13", "14", "15", "16", "19"], "13",
     r"$\sqrt{3^2 + 4^2 + 12^2} = \sqrt{169} = 13$.",
     lambda: sqrt(3 ** 2 + 4 ** 2 + 12 ** 2), tol=1e-12)


def _g72():
    water = pi * 3 ** 2 * 8
    R = H = 9.0
    assert pi * R ** 2 * H / 3 >= water  # the cup does not overflow
    vol = lambda h: pi * (R * h / H) ** 2 * h / 3
    return bisect_root(lambda h: vol(h) - water, 0.0, H)


prob("G7.2", 2,
     r"A cylindrical glass with radius $3$ cm and height $8$ cm is full of water. All of the water is poured into an empty cone-shaped cup, held vertex down, whose height and top radius are both $9$ cm. How deep, in cm, is the water in the cup?",
     ["4", "5", "6", "7", "8"], "6",
     r"The water has volume $\pi\cdot 3^2\cdot 8 = 72\pi$. In the cup, water of depth $h$ forms a cone similar to the cup, with radius $h$ (the cup's radius equals its height). So $\tfrac13\pi h^2\cdot h = 72\pi$, $h^3 = 216$, and $h = 6$. (The cup holds $243\pi$, so nothing spills.)",
     _g72, tol=1e-9)


def _g73():
    verts = list(product((0.0, 2.0), repeat=3))
    edges = [(a, b) for a, b in combinations(verts, 2) if sum(x != y for x, y in zip(a, b)) == 1]
    assert len(edges) == 12
    pts = []
    for a, b in edges:  # plane x + y + z = 3
        sa, sb = sum(a) - 3, sum(b) - 3
        if sa * sb < 0:
            t = sa / (sa - sb)
            pts.append(np.array(a) + t * (np.array(b) - np.array(a)))
    pts = np.array(pts)
    c = pts.mean(axis=0)
    n = np.array([1.0, 1.0, 1.0]) / sqrt(3)
    u = (pts[0] - c) / np.linalg.norm(pts[0] - c)
    v = np.cross(n, u)
    order = np.argsort(np.arctan2((pts - c) @ v, (pts - c) @ u))
    poly = pts[order]
    area_vec = sum(np.cross(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))) / 2
    assert len(poly) == 6
    return float(np.linalg.norm(area_vec))


prob("G7.3", 3,
     r"A cube has edge length $2$. A plane passes through the center of the cube and is perpendicular to one of its space diagonals. What is the area of the cross-section?",
     [r"2\sqrt3", r"3\sqrt2", r"3\sqrt3", r"4\sqrt2", "6"], r"3\sqrt3",
     r"Place the cube at $[0,2]^3$ with the diagonal from $(0,0,0)$ to $(2,2,2)$. The plane is $x + y + z = 3$. It passes through the midpoints of the six edges that touch neither end of that diagonal: $(2,1,0)$, $(1,2,0)$, $(0,2,1)$, $(0,1,2)$, $(1,0,2)$, $(2,0,1)$. These form a regular hexagon with side $\sqrt{1^2+1^2} = \sqrt2$, so the area is $\tfrac{3\sqrt3}{2}\cdot(\sqrt2)^2 = 3\sqrt3$.",
     _g73, tol=1e-9)

# ====================================================== STATISTICS & LOGIC

cat("S1", "misc", "Mean, Median & Mode",
    "Work with totals instead of averages. For median and mode questions, write out the sorted list and push the values to extremes.")

prob("S1.1", 1,
     r"The mean of five numbers is $12$. When a sixth number is added, the mean of all six numbers is $13$. What is the sixth number?",
     ["13", "15", "17", "18", "20"], "18",
     r"Work with totals. The five numbers add to $5\cdot12 = 60$, and the six add to $6\cdot13 = 78$. The sixth number is $78 - 60 = 18$.",
     lambda: 6 * 13 - 5 * 12)


def _s12():
    best = 0

    def gen(prefix, remaining, slots, lo):
        nonlocal best
        if slots == 0:
            if remaining == 0:
                lst = prefix
                if lst[3] != 5:
                    return
                counts = {v: lst.count(v) for v in set(lst)}
                top = max(counts.values())
                if counts.get(8, 0) == top and sum(1 for c in counts.values() if c == top) == 1:
                    best = max(best, lst[-1])
            return
        for v in range(lo, remaining - (slots - 1) * lo + 1):
            if v * slots > remaining:
                break
            gen(prefix + [v], remaining - v, slots - 1, v)

    gen([], 42, 7, 1)
    return best


prob("S1.2", 2,
     r"A list of seven positive integers has median $5$, a unique mode of $8$, and mean $6$. What is the largest possible value of the largest number in the list?",
     ["15", "16", "17", "18", "20"], "15",
     r"The numbers add to $7\cdot 6 = 42$, and the middle (fourth) number is $5$. To make the largest number big, make the others small. The mode $8$ appears at least twice, and since $8 > 5$, those $8$s are above the median. If $8$ appears exactly twice, no other value may repeat, so the three numbers below the median are distinct; the smallest choice is $1, 2, 3$. (A second $5$ would tie the mode.) That gives $1, 2, 3, 5, 8, 8, x$ with $x = 42 - 27 = 15$. If $8$ appeared three times, the top three numbers would all be $8$. So the maximum is $15$.",
     _s12)


def _s13():
    good = []
    for n in range(2, 200):
        diffs = set()
        for m in (F(0), F(30), F(-7, 3)):  # the difference should not depend on the mean
            L = n * m - (n - 1) * (m - 2)  # from (sum - L)/(n - 1) = m - 2
            s = n * m - (n - 1) * (m + 3)  # from (sum - s)/(n - 1) = m + 3
            diffs.add(L - s)
        assert len(diffs) == 1
        if diffs.pop() == 45:
            good.append(n)
    assert len(good) == 1, good
    ex = [3] + [31] * 7 + [32, 48]  # the example quoted in the solution
    m = F(sum(ex), len(ex))
    assert F(sum(ex) - 48, 9) == m - 2 and F(sum(ex) - 3, 9) == m + 3 and 48 - 3 == 45
    return good[0]


prob("S1.3", 3,
     r"When the largest number is removed from a list of numbers, the mean of the list decreases by $2$. When instead the smallest number is removed, the mean increases by $3$. The largest number is $45$ more than the smallest. How many numbers are in the list?",
     ["8", "9", "10", "12", "15"], "10",
     r"Say the list has $n$ numbers with mean $m$, so their sum is $nm$. Removing the largest number $L$: $nm - L = (n-1)(m-2)$, so $L = m + 2(n-1)$. Removing the smallest number $s$: $nm - s = (n-1)(m+3)$, so $s = m - 3(n-1)$. Then $L - s = 5(n-1) = 45$, so $n = 10$. One example is $3$, seven $31$s, $32$, and $48$, which has mean $30$.",
     _s13)

cat("L1", "misc", "Logic, Invariants & Games",
    "Test cases until one survives, find a quantity that never changes, or work backward from the end of a game.")


def _l11():
    consistent = []
    for kA, kB, kC in product((True, False), repeat=3):
        knaves = [not kA, not kB, not kC].count(True)
        claims = [knaves == 1, knaves == 2, knaves == 3]
        if [kA, kB, kC] == claims:
            consistent.append((kA, kB, kC))
    assert len(consistent) == 1, consistent
    return sum(consistent[0])


prob("L1.1", 1,
     r"Each of three people, A, B, and C, is either a knight, who always tells the truth, or a knave, who always lies. A says, “Exactly one of us is a knave.” B says, “Exactly two of us are knaves.” C says, “All three of us are knaves.” How many of the three are knights?",
     ["0", "1", "2", "3", "#Cannot be determined"], "1",
     r"C cannot be a knight, because a knight would never claim to be a knave. So C is a knave, and C's statement is false: not all three are knaves. A and B make contradictory claims, so at most one of them is a knight, and since not all are knaves, exactly one is. If A were the knight, there would be exactly one knave, which would make B a knight as well, a contradiction. So B is the only knight, and indeed exactly two people (A and C) are knaves.",
     _l11)


def _l12():
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def finals(state):
        if len(state) == 1:
            return frozenset(state)
        out = set()
        for i, j in combinations(range(len(state)), 2):
            rest = [state[k] for k in range(len(state)) if k not in (i, j)]
            out |= finals(tuple(sorted(rest + [abs(state[i] - state[j])])))
        return frozenset(out)

    reachable = finals(tuple(range(1, 11)))
    # replay the sequence given in the solution
    board = list(range(1, 11))
    for a, b in [(9, 6), (8, 7), (5, 4), (3, 2), (1, 1), (1, 1), (0, 0), (3, 0), (10, 3)]:
        board.remove(a)
        board.remove(b)
        board.append(abs(a - b))
    assert board == [7]
    hits = [c for c in (0, 2, 4, 7, 10) if c in reachable]
    assert hits == [7], (hits, sorted(reachable))
    return 7


prob("L1.2", 2,
     r"The integers $1, 2, 3, \dots, 10$ are written on a board. A move consists of erasing two numbers $a$ and $b$ and writing $|a - b|$ in their place. After $9$ moves a single number remains. Which of the following could it be?",
     ["0", "2", "4", "7", "10"], "7",
     r"Replacing $a$ and $b$ with $|a-b|$ changes the sum by $a + b - |a-b| = 2\min(a,b)$, which is even. So the parity of the sum never changes. The starting sum is $55$, which is odd, so the final number is odd. Only $7$ is odd, and it can be reached: $9-6=3$, $8-7=1$, $5-4=1$, $3-2=1$; pair the four $1$s down to $0$; then $3-0 = 3$ and finally $10-3 = 7$.",
     _l12)


def _l13():
    win = [False] * 51
    for n in range(1, 51):
        win[n] = any(n - m >= 0 and not win[n - m] for m in (1, 3, 4))
    return sum(win[1:])


prob("L1.3", 3,
     r"Two players take turns removing stones from a pile. On each turn a player must remove $1$, $3$, or $4$ stones, and the player who takes the last stone wins. For how many starting pile sizes $N$ with $1 \le N \le 50$ can the first player guarantee a win?",
     ["28", "30", "32", "34", "36"], "36",
     r"Work backward. Call a pile size losing if the player about to move loses with best play; $0$ is losing. A size is winning if some move reaches a losing size. Then $1$ is winning, $2$ is losing (its only move goes to $1$), $3$, $4$, $5$, $6$ are winning, $7$ is losing (its moves reach $6$, $4$, $3$), $8$ is winning, and $9$ is losing. From here the pattern repeats with period $7$: a size is losing exactly when $N \equiv 0$ or $2 \pmod 7$. Between $1$ and $50$ there are $7$ multiples of $7$ and $7$ numbers $\equiv 2 \pmod 7$ ($2, 9, \dots, 44$). That makes $14$ losing sizes and $50 - 14 = 36$ winning ones.",
     _l13)

cat("L2", "misc", "Pigeonhole Principle",
    "To guarantee something, identify the boxes and count the objects. Then show that one fewer object is not enough.")


def _l21():
    limits = (10, 8, 6)  # red, blue, green
    for k in range(1, sum(limits) + 1):
        draws = [(r, b, k - r - b) for r in range(limits[0] + 1) for b in range(limits[1] + 1)
                 if 0 <= k - r - b <= limits[2]]
        if all(max(d) >= 3 for d in draws):
            return k


prob("L2.1", 1,
     r"A drawer contains $10$ red socks, $8$ blue socks, and $6$ green socks. Taking socks out in the dark, what is the smallest number you must take to be sure of having at least $3$ socks of the same color?",
     ["7", "9", "12", "19", "21"], "7",
     r"The three colors are the boxes. With $6$ socks you could have exactly $2$ of each color, so $6$ is not enough. With $7$ socks, three colors holding at most $2$ each account for only $6$, so some color has at least $3$. The answer is $7$.",
     _l21)


def _l22():
    nums = np.arange(1 << 20, dtype=np.int64)
    bad = np.zeros(nums.shape, dtype=bool)
    for a in range(1, 11):  # bit i stands for the integer i+1
        pm = (1 << (a - 1)) | (1 << (20 - a))
        bad |= (nums & pm) == pm
    pop = np.zeros(nums.shape, dtype=np.int64)
    for i in range(20):
        pop += (nums >> i) & 1
    return int(pop[~bad].max()) + 1  # largest pair-free set, plus one


prob("L2.2", 2,
     r"What is the smallest number of integers that must be chosen from $\{1, 2, 3, \dots, 20\}$ to guarantee that two of the chosen integers have a sum of $21$?",
     ["10", "11", "12", "20", "21"], "11",
     r"Split $\{1, 2, \dots, 20\}$ into the $10$ pairs $\{1,20\}, \{2,19\}, \dots, \{10,11\}$, each with sum $21$. Any $11$ chosen numbers must include two from the same pair. Ten is not enough: $\{1, 2, \dots, 10\}$ contains no two numbers with sum $21$. The answer is $11$.",
     _l22)


def _l23():
    # fifteen numbers with no divisor pair, so the answer is more than 15
    top = list(range(16, 31))
    assert not any(b % a == 0 for a, b in combinations(top, 2))
    # fifteen chains (one per odd part) cover 1..30, and each chain is totally ordered by divisibility,
    # so any 16 numbers put two in one chain
    chains = {}
    for n in range(1, 31):
        m = n
        while m % 2 == 0:
            m //= 2
        chains.setdefault(m, []).append(n)
    assert len(chains) == 15 and sum(map(len, chains.values())) == 30
    assert all(b % a == 0 for ch in chains.values() for a, b in combinations(sorted(ch), 2))
    return 16


prob("L2.3", 3,
     r"What is the smallest $n$ such that every $n$-element subset of $\{1, 2, 3, \dots, 30\}$ contains two different numbers, one of which divides the other?",
     ["10", "11", "15", "16", "20"], "16",
     r"Write each number as $2^k\cdot m$ with $m$ odd. There are $15$ possible odd parts, $m = 1, 3, \dots, 29$, and the numbers with the same odd part form a chain such as $3, 6, 12, 24$, where each number divides the next. Among any $16$ numbers, two share an odd part, and the smaller one divides the larger. Fifteen is not enough: no number in $\{16, 17, \dots, 30\}$ divides another, because the smallest multiple of any of them other than itself is at least $32$. The answer is $16$.",
     _l23)
