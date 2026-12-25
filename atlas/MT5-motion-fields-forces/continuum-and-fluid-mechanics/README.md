# Fluids and continuous materials

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › Fluids and continuous materials

How water, air and elastic solids move and deform: Bernoulli and Euler's fluid equations, the Navier-Stokes equations, boundary layers and turbulence, still one of the great unsolved problems of classical physics.

12 concepts · 16 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_fluid_dynamics["Fluid dynamics"]
  c_turbulence_kolmogorov_1941["Turbulence and Kolmogorov’s 1941 theory"]
  c_navier_stokes_equations["Navier-Stokes equations"]
  c_continuum_mechanics_cauchy_stress["Continuum mechanics and the Cauchy stress…"]
  c_euler_fluid_equations["Euler equations of fluid motion"]
  c_boundary_layer_theory["Boundary-layer theory"]
  c_solitons["Solitons and nonlinear waves"]
  c_bernoulli_principle["Bernoulli’s principle"]
  c_elasticity_theory["Theory of elasticity"]
  c_hydrostatics_archimedes["Hydrostatics and Archimedes’ principle"]
  c_reynolds_number["Reynolds number and the transition to tur…"]
  c_vortex_dynamics["Vortex dynamics and circulation theorems"]
  c_active_matter(["Active matter and flocking"])
  c_archimedes_principle(["Archimedes’ principle buoyancy"])
  c_boltzmann_equation(["Boltzmann transport equation"])
  c_chaos(["Deterministic chaos and the butte…"])
  c_climate_modelling(["Physical climate modelling"])
  c_conservation_laws(["Conservation of momentum, energy…"])
  c_dimensional_analysis(["Dimensional analysis and scaling"])
  c_integrable_systems_action_angle(["Integrable systems and action-ang…"])
  c_navier_stokes_existence_problem(["Navier-Stokes existence and smoot…"])
  c_newtonian_mechanics(["Newton’s laws of motion"])
  c_partial_differential_equations(["Partial differential equations PDE"])
  c_vibrations_and_waves(["Vibrations, normal modes and the…"])
  c_bernoulli_principle --> c_euler_fluid_equations
  c_bernoulli_principle --> c_fluid_dynamics
  c_boundary_layer_theory --> c_turbulence_kolmogorov_1941
  c_continuum_mechanics_cauchy_stress --> c_elasticity_theory
  c_continuum_mechanics_cauchy_stress --> c_navier_stokes_equations
  c_euler_fluid_equations --> c_boundary_layer_theory
  c_euler_fluid_equations --> c_navier_stokes_equations
  c_euler_fluid_equations --> c_vortex_dynamics
  c_fluid_dynamics --> c_boundary_layer_theory
  c_fluid_dynamics --> c_navier_stokes_equations
  c_fluid_dynamics --> c_solitons
  c_fluid_dynamics --> c_turbulence_kolmogorov_1941
  c_hydrostatics_archimedes --> c_bernoulli_principle
  c_hydrostatics_archimedes --> c_fluid_dynamics
  c_navier_stokes_equations --> c_boundary_layer_theory
  c_navier_stokes_equations --> c_reynolds_number
  c_navier_stokes_equations --> c_turbulence_kolmogorov_1941
  c_reynolds_number --> c_boundary_layer_theory
  c_reynolds_number --> c_turbulence_kolmogorov_1941
  c_vortex_dynamics --> c_turbulence_kolmogorov_1941
  c_archimedes_principle --> c_fluid_dynamics
  c_boltzmann_equation --> c_fluid_dynamics
  c_conservation_laws --> c_bernoulli_principle
  c_dimensional_analysis --> c_fluid_dynamics
  c_elasticity_theory --> c_vibrations_and_waves
  c_fluid_dynamics --> c_active_matter
  c_fluid_dynamics --> c_climate_modelling
  c_fluid_dynamics --> c_navier_stokes_existence_problem
  c_integrable_systems_action_angle --> c_solitons
  c_navier_stokes_equations --> c_navier_stokes_existence_problem
  c_navier_stokes_existence_problem --> c_fluid_dynamics
  c_newtonian_mechanics --> c_continuum_mechanics_cauchy_stress
  c_newtonian_mechanics --> c_euler_fluid_equations
  c_newtonian_mechanics --> c_fluid_dynamics
  c_partial_differential_equations --> c_euler_fluid_equations
  c_partial_differential_equations --> c_fluid_dynamics
  c_partial_differential_equations --> c_solitons
  c_solitons --> c_integrable_systems_action_angle
  c_turbulence_kolmogorov_1941 --> c_chaos
  c_vibrations_and_waves --> c_solitons
  classDef here fill:#ffebd8,stroke:#ff7f0e
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_bernoulli_principle,c_boundary_layer_theory,c_continuum_mechanics_cauchy_stress,c_elasticity_theory,c_euler_fluid_equations,c_fluid_dynamics,c_hydrostatics_archimedes,c_navier_stokes_equations,c_reynolds_number,c_solitons,c_turbulence_kolmogorov_1941,c_vortex_dynamics here
  class c_active_matter,c_archimedes_principle,c_boltzmann_equation,c_chaos,c_climate_modelling,c_conservation_laws,c_dimensional_analysis,c_integrable_systems_action_angle,c_navier_stokes_existence_problem,c_newtonian_mechanics,c_partial_differential_equations,c_vibrations_and_waves ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Hydrodynamica, sive de viribus et motibus fluidorum commentarii](https://openlibrary.org/works/OL15459636W) — Bernoulli | 1738 | undergrad | historical-text | [Bernoulli's principle](bernoulli-principle.md), [Fluid dynamics](fluid-dynamics.md) |
| 2 | ✅ [An experimental investigation of the circumstances which determine whether the motion of water shall be direct or sinuous, and of the law of resistance in parallel channels](https://www.damtp.cam.ac.uk/user/tong/fluids/Reynolds.pdf) — Reynolds | 1883 | undergrad | paper | [Reynolds number and the transition to turbulence](reynolds-number.md) |
| 3 | [The Works of Archimedes](https://openlibrary.org/works/OL5681640W) — Archimedes and Heath | 1897 | undergrad | historical-text | [Hydrostatics and Archimedes' principle](hydrostatics-archimedes.md) |
| 4 | ✅ [Elementary Fluid Dynamics](https://doi.org/10.1093/oso/9780198596608.001.0001) — Acheson | 1990 | undergrad | textbook | [Hydrostatics and Archimedes' principle](hydrostatics-archimedes.md), [Bernoulli's principle](bernoulli-principle.md), [Fluid dynamics](fluid-dynamics.md) |
| 5 | ✅ [Principes généraux du mouvement des fluides (E226)](https://scholarlycommons.pacific.edu/euler-works/226) — Euler | 1757 | grad | paper | [Euler equations of fluid motion](euler-fluid-equations.md) |
| 6 | ✅ [On the theories of the internal friction of fluids in motion, and of the equilibrium and motion of elastic solids](https://www.cambridge.org/core/books/mathematical-and-physical-papers/on-the-theories-of-the-internal-friction-of-fluids-in-motion-and-of-the-equilibrium-and-motion-of-elastic-solids/03959CB979233BCA95EB128CC5FF6D41) — Stokes | 1845 | grad | paper | [Navier-Stokes equations](navier-stokes-equations.md) |
| 7 | ✅ [Über Integrale der hydrodynamischen Gleichungen, welche den Wirbelbewegungen entsprechen](https://zenodo.org/record/1448878) — Helmholtz | 1858 | grad | paper | [Vortex dynamics and circulation theorems](vortex-dynamics.md) |
| 8 | ⚠️ [A Treatise on the Mathematical Theory of Elasticity](https://openlibrary.org/works/OL240586W) — Love | 1892 | grad | textbook | [Theory of elasticity](elasticity-theory.md) |
| 9 | 🔒 [Über Flüssigkeitsbewegung bei sehr kleiner Reibung (On fluid motion with very small friction)](https://zbmath.org/?q=an:36.0800.02) — Prandtl | 1904 | grad | paper | [Boundary-layer theory](boundary-layer-theory.md) |
| 10 | ⚠️ [Theory of Elasticity (Course of Theoretical Physics, Vol. 7)](https://openlibrary.org/works/OL26482177W) — Landau and Lifshitz | 1959 | grad | textbook | [Theory of elasticity](elasticity-theory.md), [Continuum mechanics and the Cauchy stress tensor](continuum-mechanics-cauchy-stress.md) |
| 11 | [An Introduction to Fluid Dynamics](https://openlibrary.org/works/OL1345783W) — Batchelor | 1967 | grad | textbook | [Fluid dynamics](fluid-dynamics.md), [Euler equations of fluid motion](euler-fluid-equations.md), [Navier-Stokes equations](navier-stokes-equations.md) |
| 12 | An Introduction to Continuum Mechanics — Gurtin | 1981 | grad | textbook | [Continuum mechanics and the Cauchy stress tensor](continuum-mechanics-cauchy-stress.md) |
| 13 | ✅ [Turbulence: The Legacy of A. N. Kolmogorov](https://doi.org/10.1017/cbo9781139170666) — Frisch | 1995 | grad | textbook | [Turbulence and Kolmogorov's 1941 theory](turbulence-kolmogorov-1941.md) |
| 14 | ✅ [On the change of form of long waves advancing in a rectangular canal, and on a new type of long stationary waves](https://doi.org/10.1080/14786449508620739) — Korteweg and de Vries | 1895 | research | paper | [Solitons and nonlinear waves](solitons.md) |
| 15 | ✅ [The local structure of turbulence in incompressible viscous fluid for very large Reynolds numbers](https://courses.physics.ucsd.edu/2019/Spring/physics235/kolmogorov41.pdf) — Kolmogorov | 1941 | research | paper | [Turbulence and Kolmogorov's 1941 theory](turbulence-kolmogorov-1941.md) |
| 16 | ✅ [Interaction of 'Solitons' in a Collisionless Plasma and the Recurrence of Initial States](https://doi.org/10.1103/PhysRevLett.15.240) — Zabusky and Kruskal | 1965 | research | paper | [Solitons and nonlinear waves](solitons.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Hydrostatics and Archimedes' principle](hydrostatics-archimedes.md) | law | 250 BCE | ★☆☆☆☆ | settled | 2 | 1 |
| [Theory of elasticity](elasticity-theory.md) | theory | 1678 | ★★★☆☆ | settled | 2 | 7 |
| [Bernoulli's principle](bernoulli-principle.md) | law | 1738 | ★★☆☆☆ | settled | 2 | 3 |
| [Fluid dynamics](fluid-dynamics.md) | theory | 1738 | ★★★☆☆ | active-research | 3 | 17 |
| [Euler equations of fluid motion](euler-fluid-equations.md) | law | 1757 | ★★★☆☆ | active-research | 2 | 4 |
| [Continuum mechanics and the Cauchy stress tensor](continuum-mechanics-cauchy-stress.md) | framework | 1822 | ★★★☆☆ | settled | 2 | 6 |
| [Navier-Stokes equations](navier-stokes-equations.md) | law | 1822 | ★★★☆☆ | settled | 3 | 5 |
| [Solitons and nonlinear waves](solitons.md) | discovery | 1834 | ★★★★☆ | active-research | 2 | 3 |
| [Vortex dynamics and circulation theorems](vortex-dynamics.md) | theorem | 1858 | ★★★☆☆ | settled | 2 | 4 |
| [Reynolds number and the transition to turbulence](reynolds-number.md) | discovery | 1883 | ★★☆☆☆ | settled | 2 | 3 |
| [Boundary-layer theory](boundary-layer-theory.md) | theory | 1904 | ★★★☆☆ | settled | 2 | 4 |
| [Turbulence and Kolmogorov's 1941 theory](turbulence-kolmogorov-1941.md) | theory | 1941 | ★★★★☆ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
