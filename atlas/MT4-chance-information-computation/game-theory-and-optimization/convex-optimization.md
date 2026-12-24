# Convex optimisation

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Convex optimisation

_Also known as:_ convex programming, semidefinite programming, gradient descent

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★☆☆ | 1951 | Kuhn, Harold; Tucker, Albert; Nesterov, Yurii; Nemirovski, Arkadi; Boyd, Stephen; Vandenberghe, Lieven |

**Origin work:** [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) (Boyd and Vandenberghe, 2004)

## What it is

Convex optimisation minimises a bowl-shaped function over a region with no dents, so any local best answer is the global best answer. This makes such problems reliably solvable, even with millions of variables.

## Why it matters in the big picture

Rooted in Lagrange multipliers and the Kuhn-Tucker conditions (1951), it was unified by interior-point theory and popularised by Boyd and Vandenberghe's free textbook (2004). It powers machine learning, control, signal processing and finance, and semidefinite relaxations (Goemans-Williamson 1995) give the best known approximation algorithms for hard combinatorial problems.

## Builds on

- [Approximation algorithms and hardness of approximation](../algorithms-and-complexity/approximation-algorithms.md) _(Algorithms and computational complexity)_
- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Interior-point methods and polynomial-time optimisation](interior-point-methods.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Linear programming and duality](linear-programming.md)

## Leads to

- [Approximation algorithms and hardness of approximation](../algorithms-and-complexity/approximation-algorithms.md) _(Algorithms and computational complexity)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. **Convex Optimization**. Boyd, Stephen; Vandenberghe, Lieven, 2004. _Cambridge University Press (free PDF)_. `grad · textbook · textbook`. [link](https://web.stanford.edu/~boyd/cvxbook/)
   The standard, freely available textbook on recognising and solving convex optimisation problems.
2. **EE364a: Convex Optimization I (Stanford, with video lectures)**. Boyd, Stephen, 2004. _Stanford University_. `grad · course · learning`. [link](https://web.stanford.edu/class/ee364a/)
   Boyd's course built around the textbook, with lecture videos and exercises.

## SHOULD read/watch

1. ✅ **A new polynomial-time algorithm for linear programming**. Karmarkar, Narendra, 1984. _Combinatorica_. `research · paper · milestone`. [DOI 10.1007/bf02579150](https://doi.org/10.1007/bf02579150)
   Introduces an interior-point method that cuts through the inside of the feasible region rather than walking its edges, and is both provably fast and fast in practice. It launched the interior-point revolution in optimisation.
2. **On the Shannon capacity of a graph**. Lovász, László, 1979. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.1979.1055985](https://doi.org/10.1109/tit.1979.1055985)
   Introduces the Lovász theta function to compute how many error-free messages a confusable channel can carry; a forerunner of semidefinite programming in combinatorics (Lovász Abel Prize 2021).
3. **The Design of Approximation Algorithms**. Williamson, David P.; Shmoys, David B., 2011. _Cambridge University Press (free electronic edition)_. `grad · textbook · textbook`
   The standard text on approximation algorithms, organised by technique (greedy, LP rounding, semidefinite programming).

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
