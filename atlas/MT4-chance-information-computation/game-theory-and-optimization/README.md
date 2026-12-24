# Game theory and optimisation

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Game theory and optimisation

How to choose the best option: linear programming, convex optimisation and the mathematics of strategic decisions between rational players, from von Neumann to Nash.

8 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_linear_programming["Linear programming and duality"]
  c_convex_optimization["Convex optimisation"]
  c_interior_point_methods["Interior-point methods and polynomial-tim…"]
  c_minimax_theorem["Von Neumann’s minimax theorem and zero-su…"]
  c_nash_equilibrium["Nash equilibrium"]
  c_algorithmic_game_theory["Algorithmic game theory"]
  c_simplex_method["The simplex method"]
  c_stable_matching["Stable matching Gale-Shapley"]
  c_algorithm_analysis(["Algorithms and their analysis"])
  c_approximation_algorithms(["Approximation algorithms and hard…"])
  c_calculus(["Calculus differential and integral"])
  c_computational_complexity(["Computational complexity theory"])
  c_linear_algebra(["Linear algebra"])
  c_network_flows_and_matching(["Network flows, matchings and the…"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_topology(["Topology"])
  c_interior_point_methods --> c_convex_optimization
  c_linear_programming --> c_convex_optimization
  c_linear_programming --> c_interior_point_methods
  c_linear_programming --> c_simplex_method
  c_minimax_theorem --> c_linear_programming
  c_minimax_theorem --> c_nash_equilibrium
  c_nash_equilibrium --> c_algorithmic_game_theory
  c_nash_equilibrium --> c_stable_matching
  c_simplex_method --> c_interior_point_methods
  c_stable_matching --> c_algorithmic_game_theory
  c_approximation_algorithms --> c_convex_optimization
  c_calculus --> c_convex_optimization
  c_calculus --> c_interior_point_methods
  c_computational_complexity --> c_algorithmic_game_theory
  c_convex_optimization --> c_approximation_algorithms
  c_linear_algebra --> c_convex_optimization
  c_linear_algebra --> c_linear_programming
  c_linear_algebra --> c_minimax_theorem
  c_linear_programming --> c_approximation_algorithms
  c_linear_programming --> c_network_flows_and_matching
  c_network_flows_and_matching --> c_stable_matching
  c_probability_theory --> c_minimax_theorem
  c_simplex_method --> c_algorithm_analysis
  c_topology --> c_nash_equilibrium
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_algorithmic_game_theory,c_convex_optimization,c_interior_point_methods,c_linear_programming,c_minimax_theorem,c_nash_equilibrium,c_simplex_method,c_stable_matching here
  class c_algorithm_analysis,c_approximation_algorithms,c_calculus,c_computational_complexity,c_linear_algebra,c_network_flows_and_matching,c_probability_theory,c_topology ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [College Admissions and the Stability of Marriage](https://doi.org/10.2307/2312726) — Gale and Shapley | 1962 | undergrad | paper | [Stable matching (Gale-Shapley)](stable-matching.md) |
| 2 | Introduction to Linear Optimization — Bertsimas and Tsitsiklis | 1997 | undergrad | textbook | [Linear programming and duality](linear-programming.md) |
| 3 | ✅ [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) — Boyd and Vandenberghe | 2004 | undergrad | textbook | [Convex optimisation](convex-optimization.md), [Interior-point methods and polynomial-time optimisation](interior-point-methods.md) |
| 4 | ✅ [Algorithm Design](https://www.pearson.com/en-us/subject-catalog/p/algorithm-design/P200000003259) — Kleinberg and Tardos | 2005 | undergrad | textbook | [Stable matching (Gale-Shapley)](stable-matching.md) |
| 5 | Linear Programming and Extensions — Dantzig | 1963 | grad | textbook | [Linear programming and duality](linear-programming.md), [The simplex method](simplex-method.md) |
| 6 | ✅ [A Course in Game Theory](https://arielrubinstein.tau.ac.il/books.html) — Osborne and Rubinstein | 1994 | grad | textbook | [Nash equilibrium](nash-equilibrium.md) |
| 7 | ✅ [EE364a: Convex Optimization I (Stanford, with video lectures)](https://web.stanford.edu/class/ee364a/) — Boyd | 2004 | grad | course | [Convex optimisation](convex-optimization.md) |
| 8 | 🔗 [Algorithmic Game Theory](https://www.cs.cmu.edu/~sandholm/cs15-892F13/algorithmic-game-theory.pdf) — Nisan et al. | 2007 | grad | textbook | [Algorithmic game theory](algorithmic-game-theory.md) |
| 9 | ✅ [Zur Theorie der Gesellschaftsspiele](https://doi.org/10.1007/BF01448847) — von Neumann | 1928 | research | paper | [Von Neumann's minimax theorem and zero-sum games](minimax-theorem.md) |
| 10 | Theory of Games and Economic Behavior — von Neumann and Morgenstern | 1944 | research | book | [Von Neumann's minimax theorem and zero-sum games](minimax-theorem.md) |
| 11 | ✅ [Equilibrium points in n-person games](https://doi.org/10.1073/pnas.36.1.48) — Nash | 1950 | research | paper | [Nash equilibrium](nash-equilibrium.md) |
| 12 | ✅ [Mathematical Methods of Organizing and Planning Production](https://doi.org/10.1287/mnsc.6.4.366) — Kantorovich | 1960 | research | paper | [Linear programming and duality](linear-programming.md) |
| 13 | ✅ [A new polynomial-time algorithm for linear programming](https://doi.org/10.1007/BF02579150) — Karmarkar | 1984 | research | paper | [Interior-point methods and polynomial-time optimisation](interior-point-methods.md) |
| 14 | ✅ [Smoothed analysis of algorithms: Why the simplex algorithm usually takes polynomial time](https://doi.org/10.1145/990308.990310) — Spielman and Teng | 2004 | research | paper | [The simplex method](simplex-method.md) |
| 15 | ✅ [The Complexity of Computing a Nash Equilibrium](https://doi.org/10.1137/070699652) — Daskalakis et al. | 2009 | research | paper | [Algorithmic game theory](algorithmic-game-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Von Neumann's minimax theorem and zero-sum games](minimax-theorem.md) | theorem | 1928 | ★★☆☆☆ | settled | 2 | 4 |
| [Linear programming and duality](linear-programming.md) | framework | 1939 | ★★☆☆☆ | settled | 3 | 5 |
| [The simplex method](simplex-method.md) | technique | 1947 | ★★☆☆☆ | settled | 2 | 2 |
| [Nash equilibrium](nash-equilibrium.md) | theorem | 1950 | ★★☆☆☆ | settled | 2 | 5 |
| [Convex optimisation](convex-optimization.md) | framework | 1951 | ★★★☆☆ | settled | 2 | 5 |
| [Stable matching (Gale-Shapley)](stable-matching.md) | theorem | 1962 | ★☆☆☆☆ | settled | 2 | 1 |
| [Interior-point methods and polynomial-time optimisation](interior-point-methods.md) | technique | 1984 | ★★★★☆ | settled | 2 | 4 |
| [Algorithmic game theory](algorithmic-game-theory.md) | framework | 2002 | ★★★★☆ | active-research | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
