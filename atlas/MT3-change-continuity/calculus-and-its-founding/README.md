# The invention of calculus

[Atlas index](../../README.md) › [Change and continuity](../README.md) › The invention of calculus

How Newton and Leibniz, building on Archimedes and others, created derivatives and integrals, and how Euler and the Bernoullis turned calculus into a universal tool for science.

6 concepts · 13 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_calculus["Calculus differential and integral"]
  c_method_of_exhaustion["Method of exhaustion"]
  c_infinite_series["Infinite series and power series"]
  c_concept_of_function["The concept of a function"]
  c_vector_calculus_integral_theorems["Vector calculus and the integral theorems…"]
  c_fundamental_theorem_of_calculus["Fundamental theorem of calculus"]
  c_analytic_continuation(["Analytic continuation"])
  c_archimedes_method_mechanical(["Archimedes’ mechanical method"])
  c_archimedes_sphere_cylinder(["Archimedes on the sphere and cyli…"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_differential_geometry(["Differential geometry of curves a…"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_limits_and_rigor(["Limits and the epsilon-delta rigo…"])
  c_maxwell_equations(["Maxwell’s equations"])
  c_method_of_indivisibles(["Method of indivisibles Cavalieri’…"])
  c_nonstandard_analysis(["Nonstandard analysis"])
  c_riemann_integral(["Riemann integral"])
  c_zeno_paradoxes(["Zeno’s paradoxes of motion"])
  c_calculus --> c_concept_of_function
  c_calculus --> c_fundamental_theorem_of_calculus
  c_calculus --> c_infinite_series
  c_calculus --> c_vector_calculus_integral_theorems
  c_fundamental_theorem_of_calculus --> c_vector_calculus_integral_theorems
  c_infinite_series --> c_concept_of_function
  c_method_of_exhaustion --> c_calculus
  c_archimedes_method_mechanical --> c_calculus
  c_archimedes_sphere_cylinder --> c_calculus
  c_calculus --> c_complex_analysis
  c_calculus --> c_differential_geometry
  c_calculus --> c_fourier_analysis
  c_calculus --> c_limits_and_rigor
  c_calculus --> c_maxwell_equations
  c_calculus --> c_nonstandard_analysis
  c_concept_of_function --> c_fourier_analysis
  c_concept_of_function --> c_limits_and_rigor
  c_fundamental_theorem_of_calculus --> c_riemann_integral
  c_infinite_series --> c_analytic_continuation
  c_infinite_series --> c_complex_analysis
  c_infinite_series --> c_fourier_analysis
  c_infinite_series --> c_limits_and_rigor
  c_method_of_exhaustion --> c_archimedes_method_mechanical
  c_method_of_exhaustion --> c_archimedes_sphere_cylinder
  c_method_of_exhaustion --> c_limits_and_rigor
  c_method_of_exhaustion --> c_method_of_indivisibles
  c_method_of_exhaustion --> c_riemann_integral
  c_method_of_indivisibles --> c_calculus
  c_nonstandard_analysis --> c_calculus
  c_vector_calculus_integral_theorems --> c_differential_geometry
  c_vector_calculus_integral_theorems --> c_maxwell_equations
  c_zeno_paradoxes --> c_calculus
  c_zeno_paradoxes --> c_method_of_exhaustion
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_calculus,c_concept_of_function,c_fundamental_theorem_of_calculus,c_infinite_series,c_method_of_exhaustion,c_vector_calculus_integral_theorems here
  class c_analytic_continuation,c_archimedes_method_mechanical,c_archimedes_sphere_cylinder,c_complex_analysis,c_differential_geometry,c_fourier_analysis,c_limits_and_rigor,c_maxwell_equations,c_method_of_indivisibles,c_nonstandard_analysis,c_riemann_integral,c_zeno_paradoxes ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Essence of Calculus (video series)](https://3blue1brown.com/topics/calculus) — Sanderson | 2017 | popular | video | [Calculus (differential and integral)](calculus.md), [Fundamental theorem of calculus](fundamental-theorem-of-calculus.md) |
| 2 | [Mathematical Thought from Ancient to Modern Times](https://openlibrary.org/works/OL1947921W) — Kline | 1972 | intro | book | [The concept of a function](concept-of-function.md) |
| 3 | ⚠️ [The Calculus Gallery: Masterpieces from Newton to Lebesgue](https://openlibrary.org/works/OL2040047W) — Dunham | 2005 | intro | popular-book | [Infinite series and power series](infinite-series.md) |
| 4 | ✅ [The Thirteen Books of Euclid's Elements (tr. T. L. Heath)](https://archive.org/details/bub_gb_UhgPAAAAIAAJ) — Euclid and Heath | 300 BCE | undergrad | historical-text | [Method of exhaustion](method-of-exhaustion.md) |
| 5 | ✅ [Nova methodus pro maximis et minimis, itemque tangentibus, quae nec fractas nec irrationales quantitates moratur, et singulare pro illis calculi genus](https://en.wikipedia.org/wiki/Nova_Methodus_pro_Maximis_et_Minimis) — Leibniz | 1684 | undergrad | paper | [Calculus (differential and integral)](calculus.md) |
| 6 | The Method of Fluxions and Infinite Series (Methodus fluxionum et serierum infinitarum) — Newton | 1736 | undergrad | historical-text | [Calculus (differential and integral)](calculus.md) |
| 7 | [Introductio in analysin infinitorum](https://openlibrary.org/works/OL8059251W) — Euler | 1748 | undergrad | historical-text | [Infinite series and power series](infinite-series.md), [The concept of a function](concept-of-function.md) |
| 8 | [The Works of Archimedes](https://openlibrary.org/works/OL5681640W) — Archimedes and Heath | 1897 | undergrad | historical-text | [Method of exhaustion](method-of-exhaustion.md) |
| 9 | The Method of Archimedes, Recently Discovered by Heiberg (supplement to The Works of Archimedes) — Archimedes and Heath | 1912 | undergrad | historical-text | [Method of exhaustion](method-of-exhaustion.md) |
| 10 | ⚠️ [The History of the Calculus and Its Conceptual Development](https://openlibrary.org/works/OL33724247W) — Boyer | 1949 | undergrad | book | [Method of exhaustion](method-of-exhaustion.md) |
| 11 | 🔒 [Calculus](https://zbmath.org/?q=an%3A0159.34302) — Spivak | 1967 | undergrad | textbook | [Calculus (differential and integral)](calculus.md), [Fundamental theorem of calculus](fundamental-theorem-of-calculus.md) |
| 12 | [Vector Calculus, Linear Algebra, and Differential Forms: A Unified Approach](https://openlibrary.org/works/OL1704500W) — Hubbard and Hubbard | 1999 | undergrad | textbook | [Vector calculus and the integral theorems (Green, Gauss, Stokes)](vector-calculus-integral-theorems.md) |
| 13 | An Essay on the Application of Mathematical Analysis to the Theories of Electricity and Magnetism — Green | 1828 | grad | historical-text | [Vector calculus and the integral theorems (Green, Gauss, Stokes)](vector-calculus-integral-theorems.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Method of exhaustion](method-of-exhaustion.md) | technique | 250 BCE | ★★☆☆☆ | settled | 4 | 9 |
| [Infinite series and power series](infinite-series.md) | technique | 1669 | ★★☆☆☆ | settled | 2 | 7 |
| [Calculus (differential and integral)](calculus.md) | framework | 1684 | ★★☆☆☆ | settled | 4 | 42 |
| [Fundamental theorem of calculus](fundamental-theorem-of-calculus.md) | theorem | 1686 | ★★☆☆☆ | settled | 2 | 3 |
| [The concept of a function](concept-of-function.md) | framework | 1748 | ★★☆☆☆ | settled | 2 | 3 |
| [Vector calculus and the integral theorems (Green, Gauss, Stokes)](vector-calculus-integral-theorems.md) | theorem | 1828 | ★★★☆☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
