# Approximation algorithms and hardness of approximation

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Approximation algorithms and hardness of approximation

_Also known as:_ inapproximability, unique games conjecture, heuristics

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 1974 | Johnson, David; Christofides, Nicos; Goemans, Michel; Williamson, David; Khot, Subhash |

**Origin work:** ✅ [The Design of Approximation Algorithms](https://www.designofapproxalgs.com/) (Williamson and Shmoys, 2011)

## What it is

When a problem is NP-hard, an approximation algorithm runs fast and guarantees an answer within a known factor of the best one. Hardness of approximation proves that, for some problems, even getting close is as hard as solving them exactly.

## Why it matters in the big picture

Starting in the 1970s with Johnson's and Christofides's guarantees, the field turned NP-hardness from a dead end into a quantitative map of what can be done. The PCP theorem (1992) and Håstad's optimal results (1997) showed many such guarantees are best possible, and Khot's unique games conjecture (2002) would settle many more.

## Builds on

- [Convex optimisation](../game-theory-and-optimization/convex-optimization.md) _(Game theory and optimisation)_
- [Linear programming and duality](../game-theory-and-optimization/linear-programming.md) _(Game theory and optimisation)_
- [NP-completeness and reductions](np-completeness.md)
- [The P versus NP problem](p-vs-np.md)
- [The PCP theorem](pcp-theorem.md)

## Leads to

- [Convex optimisation](../game-theory-and-optimization/convex-optimization.md) _(Game theory and optimisation)_
- [The PCP theorem](pcp-theorem.md)

## MUST read/watch

1. ✅ **The Design of Approximation Algorithms**. Williamson, David P.; Shmoys, David B., 2011. _Cambridge University Press (free electronic edition)_. `undergrad · textbook · textbook`. [link](https://www.designofapproxalgs.com/)
   The standard textbook, free online, on algorithms that provably find near-optimal answers to NP-hard problems, through greedy methods, linear programming rounding and semidefinite programming.
2. ✅ **Proof verification and the hardness of approximation problems**. Arora, Sanjeev; Lund, Carsten; Motwani, Rajeev et al., 1998. _Journal of the ACM_. `research · paper · origin`. [DOI 10.1145/278298.278306](https://doi.org/10.1145/278298.278306)
   Completes the PCP theorem: every proof can be rewritten so a checker reading only a few random bits catches any error. As a consequence many optimisation problems cannot even be approximately solved fast unless P equals NP; Gödel Prize 2001.

## SHOULD read/watch

1. ✅ **Some optimal inapproximability results**. Håstad, Johan, 2001. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/502090.502098](https://doi.org/10.1145/502090.502098)
   Uses the PCP theorem to prove exactly how well problems like MAX-3SAT can be approximated: a random guess is essentially the best possible. Gödel Prize 2011.
2. **Approximation Algorithms**. Vazirani, Vijay V., 2001. _Springer_. `grad · textbook · textbook`
   A concise, classic textbook on approximation algorithms and LP duality.
3. ✅ **Optimization by Simulated Annealing**. Kirkpatrick, Scott; Gelatt, C. D.; Vecchi, Mario P., 1983. _Science_. `research · paper · origin`. [DOI 10.1126/science.220.4598.671](https://doi.org/10.1126/science.220.4598.671)
   Borrows the physics of slowly cooling metal to search huge combinatorial spaces such as chip layouts and travelling-salesman tours. A bridge between statistical mechanics and optimisation.
4. 🔒 **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
5. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.
6. ✅ **The PCP theorem - Irit Dinur**. Dinur, Irit, 2019. _Institute for Advanced Study (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=eIEWMuxt2c8)
   The author of the combinatorial proof of the PCP theorem explains it: any proof can be rewritten so that checking a few random bits suffices, which is why many problems are hard even to approximate.
7. **17. Complexity: Approximation Algorithms**. MIT OpenCourseWare, 2016. _MIT OpenCourseWare 6.046J (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=MEz1J9wY2iM)
   An MIT algorithms lecture on approximation ratios and simple approximation algorithms for vertex cover and set cover.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
