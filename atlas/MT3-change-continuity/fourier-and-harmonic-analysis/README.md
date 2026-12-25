# Fourier and harmonic analysis

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Fourier and harmonic analysis

Fourier's idea that any signal can be built from simple waves. It runs sound and image compression, explains heat flow and quantum states, and grew into a deep field of pure mathematics.

5 concepts · 10 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_fourier_analysis["Fourier analysis series and transform"]
  c_compressed_sensing["Compressed sensing"]
  c_singular_integrals["Singular integrals and Calderón-Zygmund t…"]
  c_carleson_theorem["Carleson’s theorem almost-everywhere conv…"]
  c_wavelets["Wavelets"]
  c_additive_combinatorics(["Additive combinatorics"])
  c_bloch_theorem(["Bloch’s theorem"])
  c_calculus(["Calculus differential and integral"])
  c_cauchy_integral_theorem(["Cauchy’s integral theorem, integr…"])
  c_central_limit_theorem(["Central limit theorem"])
  c_concept_of_function(["The concept of a function"])
  c_distributions(["Distributions generalized functio…"])
  c_fast_fourier_transform(["Fast Fourier Transform FFT"])
  c_hilbert_space(["Hilbert space"])
  c_lebesgue_integral(["Lebesgue integral"])
  c_lp_spaces(["Lp spaces and the Riesz-Fischer t…"])
  c_peter_weyl_theorem(["Peter-Weyl theorem"])
  c_carleson_theorem --> c_singular_integrals
  c_fourier_analysis --> c_carleson_theorem
  c_fourier_analysis --> c_compressed_sensing
  c_fourier_analysis --> c_singular_integrals
  c_fourier_analysis --> c_wavelets
  c_wavelets --> c_compressed_sensing
  c_calculus --> c_fourier_analysis
  c_cauchy_integral_theorem --> c_fourier_analysis
  c_concept_of_function --> c_fourier_analysis
  c_fast_fourier_transform --> c_compressed_sensing
  c_fourier_analysis --> c_additive_combinatorics
  c_fourier_analysis --> c_bloch_theorem
  c_fourier_analysis --> c_central_limit_theorem
  c_fourier_analysis --> c_distributions
  c_fourier_analysis --> c_fast_fourier_transform
  c_fourier_analysis --> c_hilbert_space
  c_fourier_analysis --> c_peter_weyl_theorem
  c_hilbert_space --> c_wavelets
  c_lebesgue_integral --> c_carleson_theorem
  c_lebesgue_integral --> c_fourier_analysis
  c_lp_spaces --> c_carleson_theorem
  c_lp_spaces --> c_fourier_analysis
  c_lp_spaces --> c_singular_integrals
  c_peter_weyl_theorem --> c_fourier_analysis
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_carleson_theorem,c_compressed_sensing,c_fourier_analysis,c_singular_integrals,c_wavelets here
  class c_additive_combinatorics,c_bloch_theorem,c_calculus,c_cauchy_integral_theorem,c_central_limit_theorem,c_concept_of_function,c_distributions,c_fast_fourier_transform,c_hilbert_space,c_lebesgue_integral,c_lp_spaces,c_peter_weyl_theorem ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [But what is a Fourier series? From heat flow to drawing with circles (Differential Equations, chapter 4)](https://3blue1brown.com/lessons/fourier-series) — Sanderson | 2019 | popular | video | [Fourier analysis (series and transform)](fourier-analysis.md) |
| 2 | ✅ [Théorie analytique de la chaleur](https://archive.org/details/thorieanalytiqu00fourgoog) — Fourier | 1822 | undergrad | historical-text | [Fourier analysis (series and transform)](fourier-analysis.md) |
| 3 | 🔒 [Fourier Analysis: An Introduction (Princeton Lectures in Analysis I)](https://zbmath.org/?q=an%3A1026.42001) — Stein and Shakarchi | 2003 | undergrad | textbook | [Fourier analysis (series and transform)](fourier-analysis.md) |
| 4 | [Ten Lectures on Wavelets](https://openlibrary.org/works/OL4285930W) — Daubechies | 1992 | grad | textbook | [Wavelets](wavelets.md) |
| 5 | ✅ [On the existence of certain singular integrals](https://doi.org/10.1007/BF02392130) — Calderón and Zygmund | 1952 | research | paper | [Singular integrals and Calderón-Zygmund theory](singular-integrals.md) |
| 6 | ✅ [On convergence and growth of partial sums of Fourier series](https://doi.org/10.1007/BF02392815) — Carleson | 1966 | research | paper | [Carleson's theorem (almost-everywhere convergence of Fourier series)](carleson-theorem.md) |
| 7 | [Singular Integrals and Differentiability Properties of Functions](https://openlibrary.org/works/OL2273043W) — Stein | 1970 | research | textbook | [Singular integrals and Calderón-Zygmund theory](singular-integrals.md) |
| 8 | ✅ [Orthonormal bases of compactly supported wavelets](https://doi.org/10.1002/cpa.3160410705) — Daubechies | 1988 | research | paper | [Wavelets](wavelets.md) |
| 9 | ✅ [Compressed sensing](https://doi.org/10.1109/TIT.2006.871582) — Donoho | 2006 | research | paper | [Compressed sensing](compressed-sensing.md) |
| 10 | ✅ [Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information](https://arxiv.org/abs/math/0409186) — Candès et al. | 2006 | research | paper | [Compressed sensing](compressed-sensing.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Fourier analysis (series and transform)](fourier-analysis.md) | framework | 1822 | ★★★☆☆ | settled | 3 | 20 |
| [Singular integrals and Calderón-Zygmund theory](singular-integrals.md) | theory | 1952 | ★★★★★ | settled | 2 | 5 |
| [Carleson's theorem (almost-everywhere convergence of Fourier series)](carleson-theorem.md) | theorem | 1966 | ★★★★★ | settled | 1 | 6 |
| [Wavelets](wavelets.md) | technique | 1988 | ★★★★☆ | settled | 2 | 3 |
| [Compressed sensing](compressed-sensing.md) | technique | 2006 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
