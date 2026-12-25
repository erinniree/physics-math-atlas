# Real analysis and rigour

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Real analysis and rigour

In the nineteenth century Cauchy, Weierstrass and Dedekind gave calculus solid foundations with precise definitions of limits, continuity and the real numbers, ending centuries of hand-waving about the infinitely small.

6 concepts · 9 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_limits_and_rigor["Limits and the epsilon-delta rigorization…"]
  c_real_numbers["Construction of the real numbers Dedekind…"]
  c_nonstandard_analysis["Nonstandard analysis"]
  c_riemann_integral["Riemann integral"]
  c_uniform_convergence["Uniform convergence"]
  c_weierstrass_nowhere_differentiable_function["Continuous nowhere-differentiable functio…"]
  c_arithmetization_of_analysis(["Arithmetization of analysis"])
  c_banach_spaces(["Banach spaces and the big theorem…"])
  c_brahmagupta_negative_numbers(["Zero and negative numbers as numb…"])
  c_calculus(["Calculus differential and integral"])
  c_eudoxus_proportion_theory(["Eudoxus’ theory of proportion"])
  c_functional_analysis(["Functional analysis"])
  c_infinite_series(["Infinite series and power series"])
  c_irrational_numbers(["Incommensurable magnitudes irrati…"])
  c_lebesgue_integral(["Lebesgue integral"])
  c_measure_theory(["Measure theory"])
  c_method_of_exhaustion(["Method of exhaustion"])
  c_p_adic_numbers(["p-adic numbers"])
  c_limits_and_rigor --> c_nonstandard_analysis
  c_limits_and_rigor --> c_real_numbers
  c_limits_and_rigor --> c_riemann_integral
  c_limits_and_rigor --> c_uniform_convergence
  c_limits_and_rigor --> c_weierstrass_nowhere_differentiable_function
  c_real_numbers --> c_nonstandard_analysis
  c_weierstrass_nowhere_differentiable_function --> c_uniform_convergence
  c_arithmetization_of_analysis --> c_nonstandard_analysis
  c_arithmetization_of_analysis --> c_real_numbers
  c_brahmagupta_negative_numbers --> c_real_numbers
  c_calculus --> c_limits_and_rigor
  c_calculus --> c_nonstandard_analysis
  c_eudoxus_proportion_theory --> c_limits_and_rigor
  c_eudoxus_proportion_theory --> c_real_numbers
  c_infinite_series --> c_limits_and_rigor
  c_infinite_series --> c_uniform_convergence
  c_infinite_series --> c_weierstrass_nowhere_differentiable_function
  c_irrational_numbers --> c_limits_and_rigor
  c_irrational_numbers --> c_real_numbers
  c_limits_and_rigor --> c_arithmetization_of_analysis
  c_limits_and_rigor --> c_banach_spaces
  c_limits_and_rigor --> c_functional_analysis
  c_limits_and_rigor --> c_measure_theory
  c_limits_and_rigor --> c_p_adic_numbers
  c_method_of_exhaustion --> c_limits_and_rigor
  c_method_of_exhaustion --> c_riemann_integral
  c_nonstandard_analysis --> c_calculus
  c_real_numbers --> c_measure_theory
  c_real_numbers --> c_p_adic_numbers
  c_riemann_integral --> c_lebesgue_integral
  c_riemann_integral --> c_measure_theory
  c_uniform_convergence --> c_functional_analysis
  c_uniform_convergence --> c_lebesgue_integral
  c_weierstrass_nowhere_differentiable_function --> c_measure_theory
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_limits_and_rigor,c_nonstandard_analysis,c_real_numbers,c_riemann_integral,c_uniform_convergence,c_weierstrass_nowhere_differentiable_function here
  class c_arithmetization_of_analysis,c_banach_spaces,c_brahmagupta_negative_numbers,c_calculus,c_eudoxus_proportion_theory,c_functional_analysis,c_infinite_series,c_irrational_numbers,c_lebesgue_integral,c_measure_theory,c_method_of_exhaustion,c_p_adic_numbers ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Cours d'analyse de l'École royale polytechnique. Ire partie: Analyse algébrique](https://archive.org/details/coursdanalysedel00cauc) — Cauchy | 1821 | undergrad | historical-text | [Limits and the epsilon-delta rigorization of analysis](limits-and-rigor.md) |
| 2 | ✅ [Stetigkeit und irrationale Zahlen](https://openlibrary.org/works/OL2409718W) — Dedekind | 1872 | undergrad | historical-text | [Construction of the real numbers (Dedekind cuts, Cauchy sequences)](real-numbers.md) |
| 3 | Über continuirliche Functionen eines reellen Arguments, die für keinen Werth des letzteren einen bestimmten Differentialquotienten besitzen — Weierstrass | 1872 | undergrad | paper | [Continuous nowhere-differentiable functions (Weierstrass function)](weierstrass-nowhere-differentiable-function.md) |
| 4 | 🔒 [Elementary Calculus: An Infinitesimal Approach](https://zbmath.org/?q=an%3A0325.26001) — Keisler | 1976 | undergrad | textbook | [Nonstandard analysis](nonstandard-analysis.md) |
| 5 | 🔒 [Principles of Mathematical Analysis (3rd ed.)](https://zbmath.org/?q=an%3A0052.05301) — Rudin | 1976 | undergrad | textbook | [Limits and the epsilon-delta rigorization of analysis](limits-and-rigor.md), [Uniform convergence](uniform-convergence.md), [Riemann integral](riemann-integral.md) |
| 6 | [A Radical Approach to Real Analysis](https://openlibrary.org/works/OL14861748W) — Bressoud | 1994 | undergrad | textbook | [Uniform convergence](uniform-convergence.md) |
| 7 | ✅ [Understanding Analysis (2nd ed.)](https://doi.org/10.1007/978-1-4939-2712-8) — Abbott | 2015 | undergrad | textbook | [Limits and the epsilon-delta rigorization of analysis](limits-and-rigor.md), [Continuous nowhere-differentiable functions (Weierstrass function)](weierstrass-nowhere-differentiable-function.md) |
| 8 | [Über die Darstellbarkeit einer Function durch eine trigonometrische Reihe (Habilitationsschrift)](https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Papers.html) — Riemann | 1854 | grad | paper | [Riemann integral](riemann-integral.md) |
| 9 | [Non-standard Analysis](https://openlibrary.org/works/OL1308946W) — Robinson | 1966 | research | book | [Nonstandard analysis](nonstandard-analysis.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Limits and the epsilon-delta rigorization of analysis](limits-and-rigor.md) | framework | 1821 | ★★★☆☆ | settled | 3 | 22 |
| [Uniform convergence](uniform-convergence.md) | technique | 1847 | ★★★☆☆ | settled | 2 | 4 |
| [Riemann integral](riemann-integral.md) | technique | 1854 | ★★★☆☆ | settled | 2 | 4 |
| [Construction of the real numbers (Dedekind cuts, Cauchy sequences)](real-numbers.md) | structure | 1872 | ★★★☆☆ | settled | 2 | 14 |
| [Continuous nowhere-differentiable functions (Weierstrass function)](weierstrass-nowhere-differentiable-function.md) | discovery | 1872 | ★★★☆☆ | settled | 2 | 2 |
| [Nonstandard analysis](nonstandard-analysis.md) | framework | 1966 | ★★★★☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
