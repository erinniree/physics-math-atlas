# Functional analysis and partial differential equations

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Functional analysis and partial differential equations

Partial differential equations describe heat, waves, fluids and quantum particles. Functional analysis treats functions as points in infinite-dimensional spaces, giving the tools to prove such equations have solutions.

17 concepts · 26 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_partial_differential_equations["Partial differential equations PDE"]
  c_functional_analysis["Functional analysis"]
  c_ordinary_differential_equations["Ordinary differential equations ODE"]
  c_calculus_of_variations["Calculus of variations"]
  c_hilbert_space["Hilbert space"]
  c_elliptic_regularity["Elliptic regularity and the De Giorgi-Nas…"]
  c_sobolev_spaces["Sobolev spaces and weak solutions"]
  c_navier_stokes_existence_problem["Navier-Stokes existence and smoothness pr…"]
  c_spectral_theory["Spectral theory"]
  c_dirichlet_principle["Dirichlet principle"]
  c_distributions["Distributions generalized functions"]
  c_banach_spaces["Banach spaces and the big theorems of fun…"]
  c_heat_equation["Heat diffusion equation"]
  c_integral_equations["Integral equations Fredholm and Hilbert t…"]
  c_laplace_equation_potential_theory["Laplace’s equation and potential theory"]
  c_microlocal_analysis["Linear PDE theory and microlocal analysis"]
  c_wave_equation["Wave equation"]
  c_atiyah_singer_index_theorem(["Atiyah-Singer index theorem"])
  c_calculus(["Calculus differential and integral"])
  c_differential_geometry(["Differential geometry of curves a…"])
  c_finite_element_method(["Finite element method"])
  c_fluid_dynamics(["Fluid dynamics"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_limits_and_rigor(["Limits and the epsilon-delta rigo…"])
  c_linear_algebra(["Linear algebra"])
  c_lp_spaces(["Lp spaces and the Riesz-Fischer t…"])
  c_mathematical_methods_classics(["Mathematical methods of physics t…"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_riemann_mapping_theorem(["Riemann mapping theorem"])
  c_banach_spaces --> c_sobolev_spaces
  c_banach_spaces --> c_spectral_theory
  c_calculus_of_variations --> c_dirichlet_principle
  c_calculus_of_variations --> c_elliptic_regularity
  c_dirichlet_principle --> c_elliptic_regularity
  c_dirichlet_principle --> c_sobolev_spaces
  c_distributions --> c_microlocal_analysis
  c_distributions --> c_partial_differential_equations
  c_distributions --> c_sobolev_spaces
  c_elliptic_regularity --> c_navier_stokes_existence_problem
  c_functional_analysis --> c_banach_spaces
  c_functional_analysis --> c_distributions
  c_functional_analysis --> c_hilbert_space
  c_functional_analysis --> c_navier_stokes_existence_problem
  c_functional_analysis --> c_sobolev_spaces
  c_functional_analysis --> c_spectral_theory
  c_heat_equation --> c_elliptic_regularity
  c_hilbert_space --> c_spectral_theory
  c_integral_equations --> c_functional_analysis
  c_integral_equations --> c_hilbert_space
  c_integral_equations --> c_spectral_theory
  c_laplace_equation_potential_theory --> c_dirichlet_principle
  c_laplace_equation_potential_theory --> c_elliptic_regularity
  c_ordinary_differential_equations --> c_calculus_of_variations
  c_ordinary_differential_equations --> c_partial_differential_equations
  c_partial_differential_equations --> c_elliptic_regularity
  c_partial_differential_equations --> c_heat_equation
  c_partial_differential_equations --> c_laplace_equation_potential_theory
  c_partial_differential_equations --> c_microlocal_analysis
  c_partial_differential_equations --> c_navier_stokes_existence_problem
  c_partial_differential_equations --> c_sobolev_spaces
  c_partial_differential_equations --> c_wave_equation
  c_sobolev_spaces --> c_elliptic_regularity
  c_sobolev_spaces --> c_navier_stokes_existence_problem
  c_calculus --> c_calculus_of_variations
  c_calculus --> c_ordinary_differential_equations
  c_calculus --> c_partial_differential_equations
  c_calculus_of_variations --> c_finite_element_method
  c_dirichlet_principle --> c_riemann_mapping_theorem
  c_elliptic_regularity --> c_differential_geometry
  c_fluid_dynamics --> c_navier_stokes_existence_problem
  c_fourier_analysis --> c_distributions
  c_fourier_analysis --> c_heat_equation
  c_fourier_analysis --> c_hilbert_space
  c_fourier_analysis --> c_microlocal_analysis
  c_functional_analysis --> c_atiyah_singer_index_theorem
  c_functional_analysis --> c_quantum_mechanics
  c_hilbert_space --> c_quantum_mechanics
  c_limits_and_rigor --> c_banach_spaces
  c_limits_and_rigor --> c_functional_analysis
  c_linear_algebra --> c_functional_analysis
  c_linear_algebra --> c_hilbert_space
  c_linear_algebra --> c_integral_equations
  c_lp_spaces --> c_banach_spaces
  c_lp_spaces --> c_functional_analysis
  c_lp_spaces --> c_hilbert_space
  c_lp_spaces --> c_sobolev_spaces
  c_mathematical_methods_classics --> c_functional_analysis
  c_mathematical_methods_classics --> c_hilbert_space
  c_mathematical_methods_classics --> c_partial_differential_equations
  c_microlocal_analysis --> c_differential_geometry
  c_microlocal_analysis --> c_quantum_mechanics
  c_navier_stokes_existence_problem --> c_fluid_dynamics
  c_partial_differential_equations --> c_atiyah_singer_index_theorem
  c_partial_differential_equations --> c_finite_element_method
  c_partial_differential_equations --> c_fluid_dynamics
  c_riemann_mapping_theorem --> c_calculus_of_variations
  c_riemann_mapping_theorem --> c_dirichlet_principle
  c_spectral_theory --> c_quantum_mechanics
  c_wave_equation --> c_fourier_analysis
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_banach_spaces,c_calculus_of_variations,c_dirichlet_principle,c_distributions,c_elliptic_regularity,c_functional_analysis,c_heat_equation,c_hilbert_space,c_integral_equations,c_laplace_equation_potential_theory,c_microlocal_analysis,c_navier_stokes_existence_problem,c_ordinary_differential_equations,c_partial_differential_equations,c_sobolev_spaces,c_spectral_theory,c_wave_equation here
  class c_atiyah_singer_index_theorem,c_calculus,c_differential_geometry,c_finite_element_method,c_fluid_dynamics,c_fourier_analysis,c_limits_and_rigor,c_linear_algebra,c_lp_spaces,c_mathematical_methods_classics,c_quantum_mechanics,c_riemann_mapping_theorem ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Infinite Powers: How Calculus Reveals the Secrets of the Universe](https://openlibrary.org/isbn/9781328879981) — Strogatz | 2019 | popular | popular-book | [Ordinary differential equations (ODE)](ordinary-differential-equations.md) |
| 2 | ✅ [Théorie analytique de la chaleur](https://archive.org/details/thorieanalytiqu00fourgoog) — Fourier | 1822 | undergrad | historical-text | [Heat (diffusion) equation](heat-equation.md) |
| 3 | 🔒 [Calculus of Variations](https://zbmath.org/?q=an%3A0127.05402) — Gelfand and Fomin | 1963 | undergrad | textbook | [Calculus of variations](calculus-of-variations.md) |
| 4 | 🔒 [Ordinary Differential Equations](https://zbmath.org/?q=an%3A0296.34001) — Arnold | 1973 | undergrad | textbook | [Ordinary differential equations (ODE)](ordinary-differential-equations.md) |
| 5 | [Introductory Functional Analysis with Applications](https://openlibrary.org/works/OL1400343W) — Kreyszig | 1978 | undergrad | textbook | [Hilbert space](hilbert-space.md), [Functional analysis](functional-analysis.md) |
| 6 | 🔒 [Partial Differential Equations: An Introduction](https://zbmath.org/?q=an%3A0817.35001) — Strauss | 1992 | undergrad | textbook | [Partial differential equations (PDE)](partial-differential-equations.md), [Wave equation](wave-equation.md), [Heat (diffusion) equation](heat-equation.md) |
| 7 | ✅ [Methodus inveniendi lineas curvas maximi minimive proprietate gaudentes](https://scholarlycommons.pacific.edu/euler-works/65/) — Euler | 1744 | grad | historical-text | [Calculus of variations](calculus-of-variations.md) |
| 8 | 🔗 [Recherches sur la courbe que forme une corde tendue mise en vibration](https://webusers.imj-prg.fr/~david.aubin/cours/Textes/Dalembert-HAB-1747-cordes-vibrantes.pdf) — d'Alembert | 1747 | grad | paper | [Wave equation](wave-equation.md) |
| 9 | An Essay on the Application of Mathematical Analysis to the Theories of Electricity and Magnetism — Green | 1828 | grad | historical-text | [Laplace's equation and potential theory](laplace-equation-potential-theory.md) |
| 10 | 🔒 [Methoden der mathematischen Physik (English: Methods of Mathematical Physics, 2 vols.)](https://zbmath.org/?q=an%3A0156.23201) — Courant and Hilbert | 1924 | grad | textbook | [Partial differential equations (PDE)](partial-differential-equations.md), [Dirichlet principle](dirichlet-principle.md), [Integral equations (Fredholm and Hilbert theory)](integral-equations.md) |
| 11 | ⚠️ [Methods of Modern Mathematical Physics (4 vols.), Vol. 1: Functional Analysis](https://zbmath.org/?q=an%3A0242.46001) — Reed and Simon | 1972 | grad | textbook | [Spectral theory](spectral-theory.md) |
| 12 | 🔒 [Partial Differential Equations](https://zbmath.org/?q=an%3A0902.35002) — Evans | 1998 | grad | textbook | [Partial differential equations (PDE)](partial-differential-equations.md), [Laplace's equation and potential theory](laplace-equation-potential-theory.md), [Dirichlet principle](dirichlet-principle.md) |
| 13 | 🔗 [Existence and Smoothness of the Navier-Stokes Equation (official Millennium Prize Problem description)](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf) — Fefferman | 2000 | grad | problem-list | [Navier-Stokes existence and smoothness problem](navier-stokes-existence-problem.md) |
| 14 | ⚠️ [Functional Analysis, Sobolev Spaces and Partial Differential Equations](https://zbmath.org/?q=an%3A1220.46002) — Brezis | 2011 | grad | textbook | [Banach spaces and the big theorems of functional analysis](banach-spaces.md), [Functional analysis](functional-analysis.md), [Sobolev spaces and weak solutions](sobolev-spaces.md) |
| 15 | ⚠️ [Functional Analysis: Introduction to Further Topics in Analysis (Princeton Lectures in Analysis IV)](https://zbmath.org/?q=an%3A1235.46001) — Stein and Shakarchi | 2011 | grad | textbook | [Distributions (generalized functions)](distributions.md) |
| 16 | ✅ [Sur une classe d'équations fonctionnelles](https://doi.org/10.1007/BF02421317) — Fredholm | 1903 | research | paper | [Integral equations (Fredholm and Hilbert theory)](integral-equations.md) |
| 17 | Grundzüge einer allgemeinen Theorie der linearen Integralgleichungen — Hilbert | 1912 | research | book | [Hilbert space](hilbert-space.md) |
| 18 | 🔒 [Mathematische Grundlagen der Quantenmechanik](https://zbmath.org/?q=an%3A58.0929.06) — von Neumann | 1932 | research | book | [Hilbert space](hilbert-space.md), [Spectral theory](spectral-theory.md) |
| 19 | 🔒 [Théorie des opérations linéaires](https://zbmath.org/?q=an%3A58.0420.01) — Banach | 1932 | research | book | [Banach spaces and the big theorems of functional analysis](banach-spaces.md), [Functional analysis](functional-analysis.md) |
| 20 | ✅ [Sur le mouvement d'un liquide visqueux emplissant l'espace](https://doi.org/10.1007/BF02547354) — Leray | 1934 | research | paper | [Navier-Stokes existence and smoothness problem](navier-stokes-existence-problem.md) |
| 21 | Théorie des distributions (2 vols., 1950-1951) — Schwartz | 1950 | research | book | [Distributions (generalized functions)](distributions.md) |
| 22 | 🔒 [Sulla differenziabilità e l'analiticità delle estremali degli integrali multipli regolari](https://zbmath.org/?q=an%3A0084.31901) — De Giorgi | 1957 | research | paper | [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md) |
| 23 | ✅ [Continuity of solutions of parabolic and elliptic equations](https://doi.org/10.2307/2372841) — Nash | 1958 | research | paper | [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md) |
| 24 | 🔒 [Elliptic Partial Differential Equations of Second Order](https://zbmath.org/?q=an%3A0361.35003) — Gilbarg and Trudinger | 1977 | research | textbook | [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md) |
| 25 | [The Analysis of Linear Partial Differential Operators (4 vols.)](https://openlibrary.org/works/OL3505069W) — Hörmander | 1983 | research | textbook | [Linear PDE theory and microlocal analysis](microlocal-analysis.md) |
| 26 | ✅ [Existence and smoothness of the Navier-Stokes equation](https://www.claymath.org/millennium/navier-stokes-equation/) — Fefferman | 2006 | research | problem-list | [Navier-Stokes existence and smoothness problem](navier-stokes-existence-problem.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Ordinary differential equations (ODE)](ordinary-differential-equations.md) | framework | 1687 | ★★☆☆☆ | settled | 2 | 7 |
| [Calculus of variations](calculus-of-variations.md) | framework | 1744 | ★★★☆☆ | settled | 2 | 7 |
| [Partial differential equations (PDE)](partial-differential-equations.md) | framework | 1747 | ★★★☆☆ | active-research | 3 | 24 |
| [Wave equation](wave-equation.md) | law | 1747 | ★★★☆☆ | settled | 2 | 2 |
| [Heat (diffusion) equation](heat-equation.md) | law | 1822 | ★★★☆☆ | settled | 2 | 4 |
| [Laplace's equation and potential theory](laplace-equation-potential-theory.md) | theory | 1828 | ★★★☆☆ | settled | 2 | 3 |
| [Dirichlet principle](dirichlet-principle.md) | technique | 1857 | ★★★★☆ | settled | 2 | 3 |
| [Integral equations (Fredholm and Hilbert theory)](integral-equations.md) | theory | 1903 | ★★★★☆ | settled | 2 | 3 |
| [Hilbert space](hilbert-space.md) | structure | 1912 | ★★★★☆ | settled | 3 | 9 |
| [Spectral theory](spectral-theory.md) | theory | 1929 | ★★★★☆ | settled | 2 | 6 |
| [Banach spaces and the big theorems of functional analysis](banach-spaces.md) | structure | 1932 | ★★★★☆ | settled | 2 | 3 |
| [Functional analysis](functional-analysis.md) | framework | 1932 | ★★★★☆ | settled | 3 | 10 |
| [Navier-Stokes existence and smoothness problem](navier-stokes-existence-problem.md) | problem | 1934 | ★★★★★ | open-problem | 3 | 9 |
| [Sobolev spaces and weak solutions](sobolev-spaces.md) | structure | 1938 | ★★★★☆ | settled | 2 | 8 |
| [Distributions (generalized functions)](distributions.md) | framework | 1950 | ★★★★☆ | settled | 2 | 8 |
| [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md) | theorem | 1957 | ★★★★★ | settled | 3 | 3 |
| [Linear PDE theory and microlocal analysis](microlocal-analysis.md) | theory | 1957 | ★★★★★ | settled | 1 | 4 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
