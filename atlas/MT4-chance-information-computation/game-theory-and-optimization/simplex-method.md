# The simplex method

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › The simplex method

_Also known as:_ Dantzig simplex algorithm, Klee-Minty cube, smoothed analysis

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1947 | Dantzig, George; Klee, Victor; Minty, George; Spielman, Daniel; Teng, Shang-Hua |

**Origin work:** Linear Programming and Extensions (Dantzig, 1963)

## What it is

The simplex method solves linear programs by walking from corner to corner of the region of allowed solutions, always improving, until no better neighbouring corner exists. It is usually very fast, although Klee and Minty (1972) built examples where it takes exponentially many steps.

## Why it matters in the big picture

Invented by Dantzig in 1947 and listed among the top ten algorithms of the 20th century, it made large-scale planning practical. The puzzle of why it works so well in practice was answered by Spielman and Teng's smoothed analysis (2001), a new way of judging algorithms between worst and average case.

## Builds on

- [Linear programming and duality](linear-programming.md)

## Leads to

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Interior-point methods and polynomial-time optimisation](interior-point-methods.md)

## MUST read/watch

1. **Linear Programming and Extensions**. Dantzig, George B., 1963. _Princeton University Press_. `grad · textbook · origin`
   Dantzig's own comprehensive account of linear programming and the simplex method, with its history.
2. ✅ **Smoothed analysis of algorithms: Why the simplex algorithm usually takes polynomial time**. Spielman, Daniel A.; Teng, Shang-Hua, 2004. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/990308.990310](https://doi.org/10.1145/990308.990310)
   Explains why the simplex method is fast in practice despite bad worst cases: tiny random perturbations of any input make it efficient. Gödel Prize 2008.

## SHOULD read/watch

1. **Maximization of a linear function of variables subject to linear inequalities**. Dantzig, George B., 1951. _Activity Analysis of Production and Allocation (Koopmans, ed.), Wiley_. `research · paper · origin`
   The first published account of the simplex method, which Dantzig devised in 1947 for US Air Force planning.
2. **Introduction to Linear Optimization**. Bertsimas, Dimitris; Tsitsiklis, John N., 1997. _Athena Scientific_. `undergrad · textbook · textbook`
   A clear standard text on linear programming, duality, simplex and interior-point methods.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
