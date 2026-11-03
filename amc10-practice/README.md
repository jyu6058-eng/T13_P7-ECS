# AMC 10 Technique Drills

90 original AMC 10–style multiple-choice problems: **30 techniques × 3 problems**. Each technique gets one problem per tier:

- **Tier 1 (Warm-up):** about AMC 10 problems #1–10
- **Tier 2 (Core):** about #11–18
- **Tier 3 (Stretch):** about #19–25

Tier placements are estimates. All problems were written for this set; none is copied from a past AMC.

| Subject | Techniques |
|---|---|
| **Algebra** | A1 Linear Equations & Word Problems, A2 Quadratics & Polynomials, A3 Functions, A4 Sequences & Series, A5 Exponents, Radicals & Logarithms, A6 Inequalities & Optimization, A7 Absolute Value & Floor |
| **Number Theory** | N1 Divisors & Prime Factorization, N2 GCD & LCM, N3 Modular Arithmetic, N4 Bases & Digits, N5 Integer Equations |
| **Counting & Probability** | C1 Permutations & Combinations, C2 Complementary Counting & Inclusion–Exclusion, C3 Stars & Bars, C4 Casework, C5 Recursion, C6 Probability, C7 Geometric Probability, C8 Expected Value |
| **Geometry** | G1 Angle Chasing, G2 Right Triangles, G3 Similar Triangles & Area Ratios, G4 Circles, G5 Areas, G6 Coordinate Geometry, G7 3D Geometry |
| **Statistics & Logic** | S1 Mean, Median & Mode, L1 Logic, Invariants & Games, L2 Pigeonhole Principle |

## Files

| File | What it is |
|---|---|
| `index.html` | Interactive practice page: click an answer to check it, open worked solutions, filter by subject or tier. Progress is saved in your browser. Needs an internet connection for fonts and math typesetting (MathJax). |
| `problems.md` | Printable worksheet (no answers). |
| `solutions.md` | Answer key and a worked solution for every problem. |
| `problems.py` | Source of truth: statements, choices, hand-worked answers, solutions, and an independent check for each problem. |
| `build.py` | Verifies every answer, then regenerates the three files above. |
| `render.py`, `page_template.html`, `mathcheck.py` | Page/worksheet rendering and small exact-math helpers. |

## How the answers are verified

Every problem has a `check` function that recomputes the answer without reusing the written solution's shortcut. Depending on the problem, it uses brute-force enumeration, exact `Fraction` arithmetic, coordinates, numeric integration cross-checked by Monte Carlo, or a numeric search. `build.py` then confirms that:

1. the computed value matches the hand-worked answer,
2. it matches **exactly one** of the five choices (and no other choice is close),
3. numeric choices are listed in increasing order, as on the real test,
4. every TeX snippet is well formed.

If any check fails, nothing is written. The correct letters are spread evenly: 18 each for A–E.

```bash
python3 build.py --check
```

```bash
python3 build.py
```

Requires Python 3.10+ and `numpy`.
