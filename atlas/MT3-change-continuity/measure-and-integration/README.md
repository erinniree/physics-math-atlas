# Measure and integration

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Measure and integration

Lebesgue's modern theory of length, area and integration, which handles wild functions and infinite processes. It is the foundation of modern probability and of quantum mechanics' function spaces.

3 concepts · 5 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_measure_theory["Measure theory"]
  c_lebesgue_integral["Lebesgue integral"]
  c_lp_spaces["Lp spaces and the Riesz-Fischer theorem"]
  c_banach_spaces(["Banach spaces and the big theorem…"])
  c_banach_tarski_paradox(["Banach–Tarski paradox"])
  c_carleson_theorem(["Carleson’s theorem almost-everywh…"])
  c_ergodic_hypothesis(["Ergodic hypothesis and ergodic th…"])
  c_ergodic_theorem(["Ergodic theorems Birkhoff and von…"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_fractals(["Fractals and fractal dimension"])
  c_functional_analysis(["Functional analysis"])
  c_fundamental_theorem_of_calculus(["Fundamental theorem of calculus"])
  c_hilbert_space(["Hilbert space"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_riemann_integral(["Riemann integral"])
  c_lebesgue_integral --> c_lp_spaces
  c_measure_theory --> c_lebesgue_integral
  c_measure_theory --> c_lp_spaces
  c_banach_tarski_paradox --> c_measure_theory
  c_fundamental_theorem_of_calculus --> c_lebesgue_integral
  c_lebesgue_integral --> c_carleson_theorem
  c_lebesgue_integral --> c_fourier_analysis
  c_lebesgue_integral --> c_hilbert_space
  c_lebesgue_integral --> c_probability_theory
  c_lp_spaces --> c_banach_spaces
  c_lp_spaces --> c_carleson_theorem
  c_lp_spaces --> c_fourier_analysis
  c_lp_spaces --> c_functional_analysis
  c_lp_spaces --> c_hilbert_space
  c_measure_theory --> c_banach_tarski_paradox
  c_measure_theory --> c_ergodic_hypothesis
  c_measure_theory --> c_ergodic_theorem
  c_measure_theory --> c_fractals
  c_measure_theory --> c_functional_analysis
  c_measure_theory --> c_probability_theory
  c_riemann_integral --> c_lebesgue_integral
  c_riemann_integral --> c_measure_theory
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_lebesgue_integral,c_lp_spaces,c_measure_theory here
  class c_banach_spaces,c_banach_tarski_paradox,c_carleson_theorem,c_ergodic_hypothesis,c_ergodic_theorem,c_fourier_analysis,c_fractals,c_functional_analysis,c_fundamental_theorem_of_calculus,c_hilbert_space,c_probability_theory,c_riemann_integral ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [A Radical Approach to Lebesgue's Theory of Integration](https://openlibrary.org/works/OL14861746W) — Bressoud | 2008 | undergrad | textbook | [Lebesgue integral](lebesgue-integral.md) |
| 2 | [Real Analysis: Measure Theory, Integration, and Hilbert Spaces (Princeton Lectures in Analysis III)](https://zbmath.org/?q=an%3A1081.28001) — Stein and Shakarchi | 2005 | grad | textbook | [Lebesgue integral](lebesgue-integral.md), [Measure theory](measure-theory.md), [Lp spaces and the Riesz-Fischer theorem](lp-spaces.md) |
| 3 | ⚠️ [An Introduction to Measure Theory](https://zbmath.org/?q=an%3A1231.28001) — Tao | 2011 | grad | textbook | [Measure theory](measure-theory.md) |
| 4 | ✅ [Intégrale, longueur, aire (thèse)](https://doi.org/10.1007/BF02420592) — Lebesgue | 1902 | research | paper | [Lebesgue integral](lebesgue-integral.md), [Measure theory](measure-theory.md) |
| 5 | 🔒 [Sur les systèmes orthogonaux de fonctions](https://zbmath.org/?q=an%3A38.0420.04) — Riesz | 1907 | research | paper | [Lp spaces and the Riesz-Fischer theorem](lp-spaces.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Lebesgue integral](lebesgue-integral.md) | technique | 1902 | ★★★★☆ | settled | 3 | 5 |
| [Measure theory](measure-theory.md) | framework | 1902 | ★★★★☆ | settled | 3 | 6 |
| [Lp spaces and the Riesz-Fischer theorem](lp-spaces.md) | structure | 1907 | ★★★★☆ | settled | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
