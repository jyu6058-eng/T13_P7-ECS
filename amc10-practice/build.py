"""Verify every answer in problems.py, then build the practice page and worksheets.

    python3 build.py           verify, then write index.html, problems.md, solutions.md
    python3 build.py --check   verify only

Nothing is written unless every problem passes.
"""
import json
import sys
import time
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from mathcheck import tex_value
from problems import CATEGORIES, DOMAINS, PROBLEMS

HERE = Path(__file__).resolve().parent
LETTERS = "ABCDE"


def verify(p):
    """Return the answer letter for problem p, or raise AssertionError."""
    pid, choices = p["id"], p["choices"]
    assert len(set(choices)) == 5, f"{pid}: duplicate choices"
    assert p["ans"] in choices, f"{pid}: hand answer {p['ans']!r} is not among the choices"
    vals = [tex_value(c) for c in choices]

    numeric = [(i, v) for i, v in enumerate(vals) if v is not None]
    floats = [v[1] for _, v in numeric]
    if len(numeric) > 1:
        assert all(a < b - 1e-12 for a, b in zip(floats, floats[1:])), \
            f"{pid}: numeric choices are not in increasing order: {floats}"

    t0 = time.perf_counter()
    got = p["check"]()
    secs = time.perf_counter() - t0

    if isinstance(got, str):
        idx = [i for i, c in enumerate(choices) if c.lstrip("#") == got]
    elif isinstance(got, (int, F)) and not isinstance(got, bool):
        got = F(got)
        idx = [i for i, v in numeric if v[0] is not None and v[0] == got]
        # an irrational-looking choice must not coincide with a rational answer either
        assert all(abs(v[1] - float(got)) > 1e-9 for i, v in numeric if i not in idx), f"{pid}: ambiguous"
    else:
        got = float(got)
        tol = p["tol"] or 1e-9
        dist = sorted((abs(v[1] - got), i) for i, v in numeric)
        idx = [i for d, i in dist if d <= tol * max(1.0, abs(got))]
        assert len(dist) < 2 or dist[1][0] > 20 * tol * max(1.0, abs(got)), \
            f"{pid}: second-closest choice is too close to the computed value {got}"
    assert len(idx) == 1, f"{pid}: computed {got!r} matches {len(idx)} choices"
    assert choices[idx[0]] == p["ans"], \
        f"{pid}: computed {got!r} matches {choices[idx[0]]!r}, but the hand answer is {p['ans']!r}"
    return LETTERS[idx[0]], got, secs


def verify_all():
    codes = [c["code"] for c in CATEGORIES]
    assert len(codes) == len(set(codes))
    for c in codes:
        tiers = sorted(p["tier"] for p in PROBLEMS if p["cat"] == c)
        assert tiers == [1, 2, 3], f"category {c} has tiers {tiers}"
    failures, letters = [], {}
    for p in PROBLEMS:
        try:
            letter, got, secs = verify(p)
            letters[p["id"]] = letter
            shown = f"{got:.10g}" if isinstance(got, float) else str(got)
            print(f"  ok  {p['id']:<5} ({letter})  computed {shown:<14} {secs:6.2f}s")
        except AssertionError as e:
            failures.append(str(e))
            print(f"FAIL  {p['id']:<5} {e}")
    print(f"\n{len(PROBLEMS) - len(failures)}/{len(PROBLEMS)} problems verified "
          f"across {len(CATEGORIES)} categories.")
    hist = Counter(letters.values())
    print("Answer letters: " + "  ".join(f"{k}:{hist.get(k, 0)}" for k in LETTERS))
    if failures:
        sys.exit("Verification failed; nothing was written.")
    return letters


if __name__ == "__main__":
    letters = verify_all()
    if "--check" in sys.argv:
        sys.exit(0)
    from render import write_outputs
    # --fragment PATH also writes the page without <!doctype>/<html> wrapper (for hosts that add their own)
    frag = sys.argv[sys.argv.index("--fragment") + 1] if "--fragment" in sys.argv else None
    write_outputs(letters, HERE, frag)
