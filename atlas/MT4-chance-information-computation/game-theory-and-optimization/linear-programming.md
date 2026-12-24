# Linear programming and duality

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Linear programming and duality

_Also known as:_ LP, LP duality, optimal transport (Kantorovich)

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★☆☆☆ | 1939 | Kantorovich, Leonid; Koopmans, Tjalling; Dantzig, George; von Neumann, John; Khachiyan, Leonid |

**Origin work:** ✅ [Mathematical Methods of Organizing and Planning Production](https://doi.org/10.1287/mnsc.6.4.366) (Kantorovich, 1960)

## What it is

Linear programming finds the best value of a linear quantity (profit, cost) subject to linear constraints (budgets, capacities). Every such problem has a "dual" problem whose best value is the same, which gives a certificate that a solution is optimal.

## Why it matters in the big picture

Kantorovich (1939) and Koopmans, then Dantzig (1947) created it to plan production and military logistics; Kantorovich and Koopmans won the 1975 Nobel Memorial Prize. LP is the workhorse of operations research, its duality explains the minimax theorem and max-flow min-cut, and Khachiyan's 1979 ellipsoid method proved it solvable in polynomial time.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Von Neumann's minimax theorem and zero-sum games](minimax-theorem.md)

## Leads to

- [Approximation algorithms and hardness of approximation](../algorithms-and-complexity/approximation-algorithms.md) _(Algorithms and computational complexity)_
- [Convex optimisation](convex-optimization.md)
- [Interior-point methods and polynomial-time optimisation](interior-point-methods.md)
- [Network flows, matchings and the max-flow min-cut theorem](../graph-theory/network-flows-and-matching.md) _(Graph theory)_
- [The simplex method](simplex-method.md)

## MUST read/watch

1. ✅ **Mathematical Methods of Organizing and Planning Production**. Kantorovich, Leonid V., 1960. _Management Science (English translation of 1939 Russian booklet)_. `research · paper · origin`. [DOI 10.1287/mnsc.6.4.366](https://doi.org/10.1287/mnsc.6.4.366)
   The 1939 work that first posed and solved linear programming problems for planning factory production, translated into English in 1960. Contributed to Kantorovich's 1975 Nobel Memorial Prize in economics.
2. **Linear Programming and Extensions**. Dantzig, George B., 1963. _Princeton University Press_. `grad · textbook · origin`
   Dantzig's own comprehensive account of linear programming and the simplex method, with its history.
3. **Introduction to Linear Optimization**. Bertsimas, Dimitris; Tsitsiklis, John N., 1997. _Athena Scientific_. `undergrad · textbook · textbook`
   A clear standard text on linear programming, duality, simplex and interior-point methods.

## SHOULD read/watch

1. **A polynomial algorithm in linear programming**. Khachiyan, Leonid G., 1979. _Doklady Akademii Nauk SSSR_. `research · paper · milestone`
   The ellipsoid method, which proved for the first time that linear programs can be solved in polynomial time. Slow in practice, but theoretically decisive, and a tool for combinatorial optimisation (Grötschel-Lovász-Schrijver).
2. **Theory of Linear and Integer Programming**. Schrijver, Alexander, 1986. _Wiley_. `research · textbook · textbook`
   The authoritative reference on the theory and history of linear and integer programming, including the ellipsoid method.
3. ✅ **Maximum matching and a polyhedron with 0,1-vertices**. Edmonds, Jack, 1965. _Journal of Research of the National Bureau of Standards B_. `research · paper · origin`. [DOI 10.6028/jres.069b.013](https://doi.org/10.6028/jres.069b.013)
   Describes the matching problem as a linear program over a polytope, founding polyhedral combinatorics.
4. ✅ **A new polynomial-time algorithm for linear programming**. Karmarkar, Narendra, 1984. _Combinatorica_. `research · paper · milestone`. [DOI 10.1007/bf02579150](https://doi.org/10.1007/bf02579150)
   Introduces an interior-point method that cuts through the inside of the feasible region rather than walking its edges, and is both provably fast and fast in practice. It launched the interior-point revolution in optimisation.
5. **Maximization of a linear function of variables subject to linear inequalities**. Dantzig, George B., 1951. _Activity Analysis of Production and Allocation (Koopmans, ed.), Wiley_. `research · paper · origin`
   The first published account of the simplex method, which Dantzig devised in 1947 for US Air Force planning.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
