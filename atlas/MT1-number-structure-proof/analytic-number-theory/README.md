# Analytic number theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Analytic number theory

Using calculus and complex functions to count primes. Its centrepiece is the Riemann zeta function and the Riemann hypothesis, the most famous unsolved problem in mathematics, about how evenly primes are spread.

11 concepts · 24 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_dirichlet_primes_in_progressions["Dirichlet’s theorem on primes in arithmet…"]
  c_prime_number_theorem["Prime number theorem"]
  c_riemann_zeta_function["Riemann zeta function and the Euler produ…"]
  c_hardy_littlewood_circle_method["Hardy-Littlewood circle method"]
  c_riemann_hypothesis["Riemann hypothesis"]
  c_sieve_methods["Sieve methods"]
  c_goldbach_conjecture["Goldbach conjecture strong and weak"]
  c_random_matrix_theory_and_zeta["Zeta zeros and random matrices Montgomery…"]
  c_bounded_gaps_between_primes["Bounded gaps between primes and the twin…"]
  c_diophantine_approximation_and_transcendence["Diophantine approximation and transcenden…"]
  c_green_tao_theorem["Green-Tao theorem primes in arithmetic pr…"]
  c_abc_conjecture(["abc conjecture"])
  c_birch_swinnerton_dyer_conjecture(["Birch and Swinnerton-Dyer conject…"])
  c_chaos(["Deterministic chaos and the butte…"])
  c_class_field_theory(["Class field theory and Artin reci…"])
  c_class_number_problem(["Gauss class number problem"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_diophantine_equations(["Diophantine equations"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_fundamental_theorem_of_arithmetic(["Fundamental theorem of arithmetic"])
  c_integer_partitions(["Integer partitions"])
  c_prime_numbers(["Prime numbers and their infinitude"])
  c_weil_conjectures(["Weil conjectures"])
  c_bounded_gaps_between_primes --> c_goldbach_conjecture
  c_dirichlet_primes_in_progressions --> c_green_tao_theorem
  c_dirichlet_primes_in_progressions --> c_sieve_methods
  c_goldbach_conjecture --> c_sieve_methods
  c_green_tao_theorem --> c_bounded_gaps_between_primes
  c_hardy_littlewood_circle_method --> c_goldbach_conjecture
  c_hardy_littlewood_circle_method --> c_green_tao_theorem
  c_prime_number_theorem --> c_bounded_gaps_between_primes
  c_prime_number_theorem --> c_dirichlet_primes_in_progressions
  c_prime_number_theorem --> c_riemann_hypothesis
  c_prime_number_theorem --> c_sieve_methods
  c_riemann_hypothesis --> c_prime_number_theorem
  c_riemann_hypothesis --> c_random_matrix_theory_and_zeta
  c_riemann_zeta_function --> c_dirichlet_primes_in_progressions
  c_riemann_zeta_function --> c_prime_number_theorem
  c_riemann_zeta_function --> c_random_matrix_theory_and_zeta
  c_riemann_zeta_function --> c_riemann_hypothesis
  c_sieve_methods --> c_bounded_gaps_between_primes
  c_sieve_methods --> c_goldbach_conjecture
  c_complex_analysis --> c_hardy_littlewood_circle_method
  c_complex_analysis --> c_prime_number_theorem
  c_complex_analysis --> c_riemann_zeta_function
  c_diophantine_approximation_and_transcendence --> c_abc_conjecture
  c_diophantine_approximation_and_transcendence --> c_class_number_problem
  c_diophantine_equations --> c_diophantine_approximation_and_transcendence
  c_dirichlet_primes_in_progressions --> c_birch_swinnerton_dyer_conjecture
  c_dirichlet_primes_in_progressions --> c_class_field_theory
  c_fourier_analysis --> c_hardy_littlewood_circle_method
  c_fundamental_theorem_of_arithmetic --> c_riemann_zeta_function
  c_hardy_littlewood_circle_method --> c_integer_partitions
  c_prime_numbers --> c_goldbach_conjecture
  c_prime_numbers --> c_green_tao_theorem
  c_prime_numbers --> c_prime_number_theorem
  c_prime_numbers --> c_riemann_zeta_function
  c_prime_numbers --> c_sieve_methods
  c_random_matrix_theory_and_zeta --> c_chaos
  c_riemann_hypothesis --> c_weil_conjectures
  c_riemann_zeta_function --> c_weil_conjectures
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_bounded_gaps_between_primes,c_diophantine_approximation_and_transcendence,c_dirichlet_primes_in_progressions,c_goldbach_conjecture,c_green_tao_theorem,c_hardy_littlewood_circle_method,c_prime_number_theorem,c_random_matrix_theory_and_zeta,c_riemann_hypothesis,c_riemann_zeta_function,c_sieve_methods here
  class c_abc_conjecture,c_birch_swinnerton_dyer_conjecture,c_chaos,c_class_field_theory,c_class_number_problem,c_complex_analysis,c_diophantine_equations,c_fourier_analysis,c_fundamental_theorem_of_arithmetic,c_integer_partitions,c_prime_numbers,c_weil_conjectures ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Prime Numbers and the Riemann Hypothesis](https://doi.org/10.1017/CBO9781316182277) — Mazur and Stein | 2016 | intro | popular-book | [Riemann hypothesis](riemann-hypothesis.md) |
| 2 | ✅ [Variae observationes circa series infinitas (E72)](https://scholarlycommons.pacific.edu/euler-works/72/) — Euler | 1737 | undergrad | historical-text | [Riemann zeta function and the Euler product](riemann-zeta-function.md) |
| 3 | ✅ [Über die Zahl pi](https://doi.org/10.1007/BF01446522) — Lindemann | 1882 | undergrad | paper | [Diophantine approximation and transcendental numbers](diophantine-approximation-and-transcendence.md) |
| 4 | ✅ [Introduction to Analytic Number Theory](https://doi.org/10.1007/978-1-4757-5579-4) — Apostol | 1976 | undergrad | textbook | [Prime number theorem](prime-number-theorem.md) |
| 5 | 🔗 [Beweis des Satzes, dass jede unbegrenzte arithmetische Progression ... unendlich viele Primzahlen enthält](https://arxiv.org/abs/0808.1408) — Dirichlet | 1837 | grad | historical-text | [Dirichlet's theorem on primes in arithmetic progressions and L-functions](dirichlet-primes-in-progressions.md) |
| 6 | 🔗 [Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse (On the Number of Prime Numbers less than a Given Quantity)](https://www.claymath.org/wp-content/uploads/2023/04/Wilkins-translation.pdf) — Riemann | 1859 | grad | historical-text | [Riemann hypothesis](riemann-hypothesis.md), [Riemann zeta function and the Euler product](riemann-zeta-function.md) |
| 7 | Riemann's Zeta Function — Edwards | 1974 | grad | textbook | [Riemann zeta function and the Euler product](riemann-zeta-function.md) |
| 8 | ✅ [Multiplicative Number Theory](https://doi.org/10.1007/978-1-4757-5927-3) — Davenport | 1980 | grad | textbook | [Dirichlet's theorem on primes in arithmetic progressions and L-functions](dirichlet-primes-in-progressions.md) |
| 9 | ✅ [The Hardy-Littlewood Method](https://doi.org/10.1017/CBO9780511470929) — Vaughan | 1997 | grad | textbook | [Hardy-Littlewood circle method](hardy-littlewood-circle-method.md) |
| 10 | ✅ [Zeroes of zeta functions and symmetry](https://doi.org/10.1090/S0273-0979-99-00766-1) — Katz and Sarnak | 1999 | grad | survey | [Zeta zeros and random matrices (Montgomery-Dyson)](random-matrix-theory-and-zeta.md) |
| 11 | 🔗 [The Riemann Hypothesis (official Clay Millennium Problem description)](https://www.claymath.org/millennium/riemann-hypothesis/) — Bombieri | 2000 | grad | survey | [Riemann hypothesis](riemann-hypothesis.md) |
| 12 | ✅ [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) — Tao and Vu | 2006 | grad | textbook | [Green-Tao theorem (primes in arithmetic progressions)](green-tao-theorem.md) |
| 13 | Recherches analytiques sur la théorie des nombres premiers — de la Vallée Poussin | 1896 | research | paper | [Prime number theorem](prime-number-theorem.md) |
| 14 | ✅ [Sur la distribution des zéros de la fonction zeta(s) et ses conséquences arithmétiques](https://doi.org/10.24033/bsmf.545) — Hadamard | 1896 | research | paper | [Prime number theorem](prime-number-theorem.md) |
| 15 | ✅ [Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes](https://doi.org/10.1007/BF02403921) — Hardy and Littlewood | 1923 | research | paper | [Hardy-Littlewood circle method](hardy-littlewood-circle-method.md) |
| 16 | Representation of an odd number as a sum of three primes — Vinogradov | 1937 | research | paper | [Goldbach conjecture (strong and weak)](goldbach-conjecture.md) |
| 17 | ✅ [Rational approximations to algebraic numbers](https://doi.org/10.1112/S0025579300000644) — Roth | 1955 | research | paper | [Diophantine approximation and transcendental numbers](diophantine-approximation-and-transcendence.md) |
| 18 | 🔗 [The pair correlation of zeros of the zeta function](https://public.websites.umich.edu/~hlm/paircor1.pdf) — Montgomery | 1973 | research | paper | [Zeta zeros and random matrices (Montgomery-Dyson)](random-matrix-theory-and-zeta.md) |
| 19 | ✅ [On the Distribution of Spacings Between Zeros of the Zeta Function](https://doi.org/10.1090/S0025-5718-1987-0866115-0) — Odlyzko | 1987 | research | paper | [Zeta zeros and random matrices (Montgomery-Dyson)](random-matrix-theory-and-zeta.md) |
| 20 | ✅ [The primes contain arbitrarily long arithmetic progressions](https://doi.org/10.4007/annals.2008.167.481) — Green and Tao | 2008 | research | paper | [Green-Tao theorem (primes in arithmetic progressions)](green-tao-theorem.md) |
| 21 | ✅ [Opera de Cribro](https://doi.org/10.1090/coll/057) — Friedlander and Iwaniec | 2010 | research | textbook | [Sieve methods](sieve-methods.md) |
| 22 | ✅ [The ternary Goldbach conjecture is true](https://arxiv.org/abs/1312.7748) — Helfgott | 2013 | research | paper | [Goldbach conjecture (strong and weak)](goldbach-conjecture.md) |
| 23 | ✅ [Bounded gaps between primes](https://doi.org/10.4007/annals.2014.179.3.7) — Zhang | 2014 | research | paper | [Bounded gaps between primes and the twin prime conjecture](bounded-gaps-between-primes.md) |
| 24 | ✅ [Small gaps between primes](https://doi.org/10.4007/annals.2015.181.1.7) — Maynard | 2015 | research | paper | [Sieve methods](sieve-methods.md), [Bounded gaps between primes and the twin prime conjecture](bounded-gaps-between-primes.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Goldbach conjecture (strong and weak)](goldbach-conjecture.md) | problem | 1742 | ★★☆☆☆ | open-problem | 2 | 7 |
| [Dirichlet's theorem on primes in arithmetic progressions and L-functions](dirichlet-primes-in-progressions.md) | theorem | 1837 | ★★★☆☆ | settled | 2 | 6 |
| [Riemann hypothesis](riemann-hypothesis.md) | problem | 1859 | ★★★☆☆ | open-problem | 3 | 10 |
| [Riemann zeta function and the Euler product](riemann-zeta-function.md) | structure | 1859 | ★★★☆☆ | settled | 3 | 9 |
| [Diophantine approximation and transcendental numbers](diophantine-approximation-and-transcendence.md) | theorem | 1882 | ★★★☆☆ | active-research | 2 | 2 |
| [Prime number theorem](prime-number-theorem.md) | theorem | 1896 | ★★★☆☆ | settled | 3 | 11 |
| [Sieve methods](sieve-methods.md) | technique | 1919 | ★★★★☆ | active-research | 2 | 12 |
| [Hardy-Littlewood circle method](hardy-littlewood-circle-method.md) | technique | 1923 | ★★★★☆ | settled | 2 | 3 |
| [Zeta zeros and random matrices (Montgomery-Dyson)](random-matrix-theory-and-zeta.md) | discovery | 1973 | ★★★★☆ | active-research | 3 | 5 |
| [Green-Tao theorem (primes in arithmetic progressions)](green-tao-theorem.md) | theorem | 2008 | ★★★★☆ | settled | 2 | 5 |
| [Bounded gaps between primes and the twin prime conjecture](bounded-gaps-between-primes.md) | theorem | 2014 | ★★★★☆ | active-research | 2 | 10 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
