# Combinatorics

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Combinatorics

The art of counting and arranging: binomial coefficients, partitions, Ramsey theory and the probabilistic method, where randomness proves that certain structures must exist.

10 concepts · 19 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_extremal_combinatorics["Extremal combinatorics"]
  c_generating_functions["Generating functions and analytic combina…"]
  c_integer_partitions["Integer partitions"]
  c_probabilistic_method["The probabilistic method"]
  c_ramsey_theory["Ramsey theory"]
  c_additive_combinatorics["Additive combinatorics"]
  c_binomial_coefficients_pascal_triangle["Binomial coefficients and Pascal’s triang…"]
  c_cap_set_problem["The cap set problem and the polynomial me…"]
  c_szemeredi_theorem["Szemerédi’s theorem and the regularity le…"]
  c_inclusion_exclusion["Inclusion-exclusion and Möbius inversion"]
  c_algorithm_analysis(["Algorithms and their analysis"])
  c_calculus(["Calculus differential and integral"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_dynamical_systems(["Dynamical systems"])
  c_expander_graphs(["Expander graphs"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_graph_theory(["Graph theory and the Königsberg b…"])
  c_hardy_littlewood_circle_method(["Hardy-Littlewood circle method"])
  c_linear_algebra(["Linear algebra"])
  c_prime_numbers(["Prime numbers and their infinitude"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_randomness_and_derandomization(["Randomized algorithms and derando…"])
  c_additive_combinatorics --> c_cap_set_problem
  c_binomial_coefficients_pascal_triangle --> c_extremal_combinatorics
  c_binomial_coefficients_pascal_triangle --> c_generating_functions
  c_binomial_coefficients_pascal_triangle --> c_inclusion_exclusion
  c_cap_set_problem --> c_extremal_combinatorics
  c_extremal_combinatorics --> c_cap_set_problem
  c_extremal_combinatorics --> c_ramsey_theory
  c_extremal_combinatorics --> c_szemeredi_theorem
  c_generating_functions --> c_integer_partitions
  c_inclusion_exclusion --> c_generating_functions
  c_ramsey_theory --> c_extremal_combinatorics
  c_ramsey_theory --> c_probabilistic_method
  c_ramsey_theory --> c_szemeredi_theorem
  c_szemeredi_theorem --> c_additive_combinatorics
  c_additive_combinatorics --> c_randomness_and_derandomization
  c_algorithm_analysis --> c_generating_functions
  c_binomial_coefficients_pascal_triangle --> c_probability_theory
  c_calculus --> c_generating_functions
  c_fourier_analysis --> c_additive_combinatorics
  c_generating_functions --> c_algorithm_analysis
  c_generating_functions --> c_complex_analysis
  c_graph_theory --> c_extremal_combinatorics
  c_graph_theory --> c_ramsey_theory
  c_hardy_littlewood_circle_method --> c_integer_partitions
  c_inclusion_exclusion --> c_prime_numbers
  c_integer_partitions --> c_prime_numbers
  c_linear_algebra --> c_cap_set_problem
  c_prime_numbers --> c_additive_combinatorics
  c_probabilistic_method --> c_expander_graphs
  c_probabilistic_method --> c_randomness_and_derandomization
  c_probability_theory --> c_probabilistic_method
  c_szemeredi_theorem --> c_dynamical_systems
  c_szemeredi_theorem --> c_prime_numbers
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_additive_combinatorics,c_binomial_coefficients_pascal_triangle,c_cap_set_problem,c_extremal_combinatorics,c_generating_functions,c_inclusion_exclusion,c_integer_partitions,c_probabilistic_method,c_ramsey_theory,c_szemeredi_theorem here
  class c_algorithm_analysis,c_calculus,c_complex_analysis,c_dynamical_systems,c_expander_graphs,c_fourier_analysis,c_graph_theory,c_hardy_littlewood_circle_method,c_linear_algebra,c_prime_numbers,c_probability_theory,c_randomness_and_derandomization ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Traité du triangle arithmétique](https://archive.org/details/bub_gb_UqgUAAAAQAAJ) — Pascal | 1665 | intro | historical-text | [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md) |
| 2 | Concrete Mathematics: A Foundation for Computer Science — Graham et al. | 1989 | undergrad | textbook | [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md) |
| 3 | 🔒 [generatingfunctionology](https://www2.math.upenn.edu/~wilf/DownldGF.html) — Wilf | 1990 | undergrad | textbook | [Generating functions and analytic combinatorics](generating-functions.md) |
| 4 | ✅ [The Theory of Partitions](https://doi.org/10.1017/CBO9780511608650) — Andrews | 1976 | grad | textbook | [Integer partitions](integer-partitions.md) |
| 5 | Ramsey Theory — Graham et al. | 1980 | grad | textbook | [Ramsey theory](ramsey-theory.md) |
| 6 | The Probabilistic Method — Alon and Spencer | 1992 | grad | textbook | [Extremal combinatorics](extremal-combinatorics.md), [The probabilistic method](probabilistic-method.md) |
| 7 | ✅ [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) — Tao and Vu | 2006 | grad | textbook | [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md), [Additive combinatorics](additive-combinatorics.md) |
| 8 | 🔗 [Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book.pdf) — Flajolet and Sedgewick | 2009 | grad | textbook | [Generating functions and analytic combinatorics](generating-functions.md) |
| 9 | 🔗 [Enumerative Combinatorics, Volume 1 (2nd ed.)](https://math.mit.edu/~rstan/ec/) — Stanley | 2011 | grad | textbook | [Generating functions and analytic combinatorics](generating-functions.md), [Inclusion-exclusion and Möbius inversion](inclusion-exclusion.md) |
| 10 | Extremal Combinatorics: With Applications in Computer Science (2nd ed.) — Jukna | 2011 | grad | textbook | [Extremal combinatorics](extremal-combinatorics.md) |
| 11 | Polynomial Methods in Combinatorics — Guth | 2016 | grad | textbook | [The cap set problem and the polynomial method](cap-set-problem.md) |
| 12 | ✅ [Asymptotic formulae in combinatory analysis](https://doi.org/10.1112/plms/s2-17.1.75) — Hardy and Ramanujan | 1918 | research | paper | [Integer partitions](integer-partitions.md) |
| 13 | ✅ [On a Problem of Formal Logic](https://doi.org/10.1112/plms/s2-30.1.264) — Ramsey | 1930 | research | paper | [Ramsey theory](ramsey-theory.md) |
| 14 | ✅ [Some remarks on the theory of graphs](https://doi.org/10.1090/S0002-9904-1947-08785-1) — Erdős | 1947 | research | paper | [The probabilistic method](probabilistic-method.md) |
| 15 | ✅ [On the foundations of combinatorial theory I. Theory of Möbius Functions](https://doi.org/10.1007/BF00531932) — Rota | 1964 | research | paper | [Inclusion-exclusion and Möbius inversion](inclusion-exclusion.md) |
| 16 | ✅ [On sets of integers containing no k elements in arithmetic progression](https://doi.org/10.4064/aa-27-1-199-245) — Szemerédi | 1975 | research | paper | [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md) |
| 17 | ✅ [The primes contain arbitrarily long arithmetic progressions](https://doi.org/10.4007/annals.2008.167.481) — Green and Tao | 2008 | research | paper | [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md), [Additive combinatorics](additive-combinatorics.md) |
| 18 | ✅ [On large subsets of F_q^n with no three-term arithmetic progression](https://doi.org/10.4007/annals.2017.185.1.8) — Ellenberg and Gijswijt | 2017 | research | paper | [The cap set problem and the polynomial method](cap-set-problem.md) |
| 19 | ✅ [An exponential improvement for diagonal Ramsey](https://doi.org/10.48550/arXiv.2303.09521) — Campos et al. | 2023 | research | paper | [Ramsey theory](ramsey-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md) | theorem | 1665 | ★☆☆☆☆ | settled | 2 | 4 |
| [Generating functions and analytic combinatorics](generating-functions.md) | technique | 1748 | ★★★☆☆ | settled | 3 | 7 |
| [Integer partitions](integer-partitions.md) | theorem | 1748 | ★★★☆☆ | settled | 2 | 5 |
| [Extremal combinatorics](extremal-combinatorics.md) | theory | 1928 | ★★★☆☆ | active-research | 2 | 8 |
| [Ramsey theory](ramsey-theory.md) | theory | 1930 | ★★★☆☆ | active-research | 3 | 6 |
| [The probabilistic method](probabilistic-method.md) | technique | 1947 | ★★★☆☆ | settled | 2 | 4 |
| [Inclusion-exclusion and Möbius inversion](inclusion-exclusion.md) | technique | 1964 | ★★☆☆☆ | settled | 2 | 2 |
| [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md) | theorem | 1975 | ★★★★☆ | settled | 3 | 7 |
| [Additive combinatorics](additive-combinatorics.md) | theory | 2001 | ★★★★☆ | active-research | 2 | 8 |
| [The cap set problem and the polynomial method](cap-set-problem.md) | problem | 2016 | ★★★★☆ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
