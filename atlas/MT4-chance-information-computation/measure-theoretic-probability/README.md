# Modern probability theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Modern probability theory

Kolmogorov's 1933 axioms put probability on the footing of measure theory. Limit theorems, martingales and random structures are the modern core of the subject.

4 concepts · 10 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_probability_theory["Probability theory on Kolmogorov’s axioms"]
  c_large_deviations["Large deviations"]
  c_martingales["Martingales"]
  c_random_matrix_theory["Random matrix theory"]
  c_atoms_and_heat_unification(["Heat is motion the unification of…"])
  c_bell_theorem(["Bell’s theorem"])
  c_binomial_coefficients_pascal_triangle(["Binomial coefficients and Pascal’…"])
  c_boltzmann_entropy(["Boltzmann entropy S = k log W"])
  c_born_rule(["Born rule"])
  c_central_limit_theorem(["Central limit theorem"])
  c_ito_calculus(["Itô calculus stochastic integrati…"])
  c_kl_divergence_relative_entropy(["Relative entropy Kullback-Leibler…"])
  c_law_of_large_numbers(["Law of large numbers"])
  c_statistical_inference(["Statistical inference"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_stochastic_processes(["Stochastic processes"])
  c_probability_theory --> c_large_deviations
  c_probability_theory --> c_martingales
  c_probability_theory --> c_random_matrix_theory
  c_binomial_coefficients_pascal_triangle --> c_probability_theory
  c_central_limit_theorem --> c_large_deviations
  c_central_limit_theorem --> c_random_matrix_theory
  c_kl_divergence_relative_entropy --> c_large_deviations
  c_large_deviations --> c_kl_divergence_relative_entropy
  c_large_deviations --> c_statistical_mechanics
  c_law_of_large_numbers --> c_large_deviations
  c_law_of_large_numbers --> c_probability_theory
  c_martingales --> c_ito_calculus
  c_martingales --> c_statistical_inference
  c_probability_theory --> c_atoms_and_heat_unification
  c_probability_theory --> c_bell_theorem
  c_probability_theory --> c_boltzmann_entropy
  c_probability_theory --> c_born_rule
  c_probability_theory --> c_ito_calculus
  c_probability_theory --> c_statistical_inference
  c_probability_theory --> c_statistical_mechanics
  c_probability_theory --> c_stochastic_processes
  c_stochastic_processes --> c_martingales
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_large_deviations,c_martingales,c_probability_theory,c_random_matrix_theory here
  class c_atoms_and_heat_unification,c_bell_theorem,c_binomial_coefficients_pascal_triangle,c_boltzmann_entropy,c_born_rule,c_central_limit_theorem,c_ito_calculus,c_kl_divergence_relative_entropy,c_law_of_large_numbers,c_statistical_inference,c_statistical_mechanics,c_stochastic_processes ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Grundbegriffe der Wahrscheinlichkeitsrechnung (Foundations of the Theory of Probability)](https://doi.org/10.1007/978-3-642-49888-6) — Kolmogorov | 1933 | grad | historical-text | [Probability theory on Kolmogorov's axioms](probability-theory.md) |
| 2 | Probability with Martingales — Williams | 1991 | grad | textbook | [Martingales](martingales.md) |
| 3 | Probability and Measure (3rd edition) — Billingsley | 1995 | grad | textbook | [Probability theory on Kolmogorov's axioms](probability-theory.md) |
| 4 | Large Deviations Techniques and Applications (2nd edition) — Dembo and Zeitouni | 1998 | grad | textbook | [Large deviations](large-deviations.md) |
| 5 | An Introduction to Random Matrices — Anderson et al. | 2010 | grad | textbook | [Random matrix theory](random-matrix-theory.md) |
| 6 | ✅ [Probability: Theory and Examples (5th edition)](https://sites.math.duke.edu/~rtd/PTE/pte.html) — Durrett | 2019 | grad | textbook | [Probability theory on Kolmogorov's axioms](probability-theory.md), [Martingales](martingales.md) |
| 7 | ✅ Stochastic Processes — Doob | 1953 | research | textbook | [Martingales](martingales.md) |
| 8 | ✅ [Characteristic Vectors of Bordered Matrices With Infinite Dimensions](https://doi.org/10.2307/1970079) — Wigner | 1955 | research | paper | [Random matrix theory](random-matrix-theory.md) |
| 9 | ✅ [Statistical Theory of the Energy Levels of Complex Systems. I](https://doi.org/10.1063/1.1703773) — Dyson | 1962 | research | paper | [Random matrix theory](random-matrix-theory.md) |
| 10 | ✅ [Asymptotic probabilities and differential equations](https://doi.org/10.1002/cpa.3160190303) — Varadhan | 1966 | research | paper | [Large deviations](large-deviations.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Probability theory on Kolmogorov's axioms](probability-theory.md) | framework | 1933 | ★★★★☆ | settled | 3 | 21 |
| [Martingales](martingales.md) | structure | 1953 | ★★★★☆ | settled | 3 | 4 |
| [Random matrix theory](random-matrix-theory.md) | theory | 1955 | ★★★★☆ | active-research | 3 | 8 |
| [Large deviations](large-deviations.md) | theory | 1966 | ★★★★☆ | settled | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
