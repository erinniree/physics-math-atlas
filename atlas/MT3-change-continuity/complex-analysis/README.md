# Complex analysis

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Complex analysis

Calculus with complex numbers (numbers involving the square root of minus one). It is astonishingly rigid and beautiful, and it gives powerful tools for physics, engineering and number theory.

5 concepts · 5 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_complex_analysis["Complex analysis holomorphic functions"]
  c_conformal_maps["Conformal maps and Riemann surfaces"]
  c_analytic_continuation["Analytic continuation"]
  c_riemann_mapping_theorem["Riemann mapping theorem"]
  c_cauchy_integral_theorem["Cauchy’s integral theorem, integral formu…"]
  c_abelian_integrals_and_jacobians(["Abel’s theorem, Jacobians and abe…"])
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_topology(["Algebraic topology"])
  c_bombelli_imaginary_numbers(["Bombelli and the first rules for…"])
  c_calculus(["Calculus differential and integral"])
  c_calculus_of_variations(["Calculus of variations"])
  c_complex_dynamics(["Complex dynamics Julia and Mandel…"])
  c_conformal_field_theory(["Conformal field theory"])
  c_dirichlet_principle(["Dirichlet principle"])
  c_dispersion_and_kramers_kronig(["Dispersion, refractive index and…"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_infinite_series(["Infinite series and power series"])
  c_analytic_continuation --> c_conformal_maps
  c_cauchy_integral_theorem --> c_analytic_continuation
  c_complex_analysis --> c_analytic_continuation
  c_complex_analysis --> c_cauchy_integral_theorem
  c_complex_analysis --> c_conformal_maps
  c_complex_analysis --> c_riemann_mapping_theorem
  c_conformal_maps --> c_riemann_mapping_theorem
  c_bombelli_imaginary_numbers --> c_complex_analysis
  c_calculus --> c_complex_analysis
  c_cauchy_integral_theorem --> c_algebraic_topology
  c_cauchy_integral_theorem --> c_fourier_analysis
  c_complex_analysis --> c_abelian_integrals_and_jacobians
  c_complex_analysis --> c_algebraic_geometry
  c_complex_analysis --> c_complex_dynamics
  c_complex_analysis --> c_conformal_field_theory
  c_complex_analysis --> c_dispersion_and_kramers_kronig
  c_conformal_maps --> c_algebraic_geometry
  c_dirichlet_principle --> c_riemann_mapping_theorem
  c_infinite_series --> c_analytic_continuation
  c_infinite_series --> c_complex_analysis
  c_riemann_mapping_theorem --> c_calculus_of_variations
  c_riemann_mapping_theorem --> c_dirichlet_principle
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_analytic_continuation,c_cauchy_integral_theorem,c_complex_analysis,c_conformal_maps,c_riemann_mapping_theorem here
  class c_abelian_integrals_and_jacobians,c_algebraic_geometry,c_algebraic_topology,c_bombelli_imaginary_numbers,c_calculus,c_calculus_of_variations,c_complex_dynamics,c_conformal_field_theory,c_dirichlet_principle,c_dispersion_and_kramers_kronig,c_fourier_analysis,c_infinite_series ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔒 [Visual Complex Analysis](https://zbmath.org/?q=an%3A0893.30001) — Needham | 1997 | undergrad | textbook | [Complex analysis (holomorphic functions)](complex-analysis.md), [Conformal maps and Riemann surfaces](conformal-maps.md) |
| 2 | 🔒 [Complex Analysis (Princeton Lectures in Analysis II)](https://zbmath.org/?q=an%3A1020.30001) — Stein and Shakarchi | 2003 | undergrad | textbook | [Complex analysis (holomorphic functions)](complex-analysis.md), [Analytic continuation](analytic-continuation.md) |
| 3 | Mémoire sur les intégrales définies, prises entre des limites imaginaires — Cauchy | 1825 | grad | paper | [Cauchy's integral theorem, integral formula and residues](cauchy-integral-theorem.md) |
| 4 | [Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse (Inauguraldissertation)](https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Papers.html) — Riemann | 1851 | grad | historical-text | [Conformal maps and Riemann surfaces](conformal-maps.md), [Riemann mapping theorem](riemann-mapping-theorem.md) |
| 5 | ✅ [Complex Analysis](https://archive.org/details/complexanalysisi0000ahlf_v7n1) — Ahlfors | 1953 | grad | textbook | [Cauchy's integral theorem, integral formula and residues](cauchy-integral-theorem.md), [Complex analysis (holomorphic functions)](complex-analysis.md), [Riemann mapping theorem](riemann-mapping-theorem.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Cauchy's integral theorem, integral formula and residues](cauchy-integral-theorem.md) | theorem | 1825 | ★★★☆☆ | settled | 2 | 2 |
| [Complex analysis (holomorphic functions)](complex-analysis.md) | framework | 1825 | ★★★☆☆ | settled | 3 | 11 |
| [Conformal maps and Riemann surfaces](conformal-maps.md) | structure | 1851 | ★★★★☆ | settled | 2 | 3 |
| [Riemann mapping theorem](riemann-mapping-theorem.md) | theorem | 1851 | ★★★★☆ | settled | 2 | 2 |
| [Analytic continuation](analytic-continuation.md) | technique | 1859 | ★★★★☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
