"""Small exact-math helpers used by the answer checks (standard library + numpy only)."""
from fractions import Fraction as F
import math
import re

# ---------------------------------------------------------------- TeX choices

def _brace(s, i):
    """Return (content, next_index) for a {...} group or a single char at s[i]."""
    if s[i] != "{":
        return s[i], i + 1
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1 : j], j + 1
    raise ValueError("unbalanced braces in " + s)


def _conv(s):
    out, i = "", 0
    while i < len(s):
        if s.startswith("\\frac", i):
            a, i = _brace(s, i + 5)
            b, i = _brace(s, i)
            out += f"(({_conv(a)})/({_conv(b)}))"
        elif s.startswith("\\sqrt", i):
            i += 5
            a, i = _brace(s, i)
            out += f"sqrt({_conv(a)})"
        elif s.startswith("\\pi", i):
            out += "pi"
            i += 3
        elif s[i] in "0123456789.+-()":
            out += s[i]
            i += 1
        elif s[i] == "{":
            a, i = _brace(s, i)
            out += f"({_conv(a)})"
        else:
            raise ValueError("not numeric")
    return out


def tex_value(tex):
    """Parse a numeric TeX answer choice.

    Returns (exact, approx): exact is a Fraction when the choice is rational,
    approx is a float. Returns None for text choices.
    """
    if tex.startswith("#"):
        return None
    s = tex
    for a, b in (("\\dfrac", "\\frac"), ("\\tfrac", "\\frac"), ("\\left", ""),
                 ("\\right", ""), ("\\,", ""), (" ", "")):
        s = s.replace(a, b)
    try:
        expr = _conv(s)
    except ValueError:
        return None
    # implicit multiplication: 6sqrt(3), 2pi, )(, pi(
    expr = re.sub(r"(?<=[\d\)i])(?=[\(sp])", "*", expr)
    approx = float(eval(expr, {"__builtins__": {}}, {"sqrt": math.sqrt, "pi": math.pi}))
    exact = None
    if "sqrt" not in expr and "pi" not in expr:
        exact_expr = re.sub(r"\d+(\.\d+)?", lambda m: f'F("{m.group()}")', expr)
        exact = eval(exact_expr, {"__builtins__": {}}, {"F": F})
    return exact, approx


# ------------------------------------------------------------- exact algebra

def solve_linear(A, b):
    """Gaussian elimination over Fractions. A is n x n, b length n."""
    n = len(A)
    M = [[F(x) for x in row] + [F(bb)] for row, bb in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def poly_mul(p, q):  # coefficient lists, lowest degree first
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def lagrange(points):
    """Interpolating polynomial through (x, y) points, as Fraction coefficients."""
    total = [F(0)]
    for i, (xi, yi) in enumerate(points):
        term = [F(yi)]
        for j, (xj, _) in enumerate(points):
            if j != i:
                term = poly_mul(term, [F(-xj, xi - xj), F(1, xi - xj)])
        total = poly_add(total, term)
    return total


def poly_divmod(p, d):
    """Long division p / d (lowest degree first). Returns (quotient, remainder)."""
    p = [F(x) for x in p]
    q = [F(0)] * max(1, len(p) - len(d) + 1)
    while len(p) >= len(d) and any(p):
        shift = len(p) - len(d)
        f = p[-1] / d[-1]
        q[shift] = f
        for i, c in enumerate(d):
            p[i + shift] -= f * c
        p.pop()
    return q, p


def shoelace(pts):
    s = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def line_intersection(p1, p2, p3, p4):
    """Intersection of line p1p2 with line p3p4 (works with Fractions)."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = x1 * y2 - y1 * x2
    b = x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / den, (a * (y3 - y4) - (y1 - y2) * b) / den)


def bisect_root(f, lo, hi, iters=200):
    flo = f(lo)
    for _ in range(iters):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def angle_deg(vertex, p, q):
    ax, ay = p[0] - vertex[0], p[1] - vertex[1]
    bx, by = q[0] - vertex[0], q[1] - vertex[1]
    c = (ax * bx + ay * by) / (math.hypot(ax, ay) * math.hypot(bx, by))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))
