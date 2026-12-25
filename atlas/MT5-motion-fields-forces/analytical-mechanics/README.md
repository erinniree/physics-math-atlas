# Analytical mechanics

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › Analytical mechanics

Lagrange and Hamilton rewrote Newton's mechanics in terms of energy and a 'principle of least action'. Noether then showed that every symmetry gives a conservation law. This form of mechanics became the gateway to quantum physics.

10 concepts · 13 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_hamiltonian_mechanics["Hamiltonian mechanics"]
  c_noether_theorem["Noether’s theorem"]
  c_lagrangian_mechanics["Lagrangian mechanics"]
  c_symplectic_geometry["Symplectic geometry of mechanics"]
  c_integrable_systems_action_angle["Integrable systems and action-angle varia…"]
  c_principle_of_least_action["Principle of least stationary action"]
  c_hamilton_jacobi_theory["Hamilton-Jacobi theory"]
  c_poisson_brackets_canonical_transformations["Poisson brackets and canonical transforma…"]
  c_liouville_theorem["Liouville’s theorem conservation of phase…"]
  c_dalembert_principle["Virtual work and d’Alembert’s principle"]
  c_calculus_of_variations(["Calculus of variations"])
  c_computational_celestial_mechanics(["Long-term numerical integration o…"])
  c_conservation_laws(["Conservation of momentum, energy…"])
  c_einstein_hilbert_action(["Einstein-Hilbert action"])
  c_gauge_theory(["Gauge theory"])
  c_kam_theorem(["KAM theorem Kolmogorov-Arnold-Mos…"])
  c_lie_groups_lie_algebras(["Lie groups and Lie algebras"])
  c_newtonian_mechanics(["Newton’s laws of motion"])
  c_quantum_field_theory(["Quantum field theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_schrodinger_equation(["Schrödinger equation"])
  c_solitons(["Solitons and nonlinear waves"])
  c_dalembert_principle --> c_lagrangian_mechanics
  c_hamilton_jacobi_theory --> c_integrable_systems_action_angle
  c_hamiltonian_mechanics --> c_hamilton_jacobi_theory
  c_hamiltonian_mechanics --> c_integrable_systems_action_angle
  c_hamiltonian_mechanics --> c_liouville_theorem
  c_hamiltonian_mechanics --> c_poisson_brackets_canonical_transformations
  c_hamiltonian_mechanics --> c_symplectic_geometry
  c_lagrangian_mechanics --> c_hamiltonian_mechanics
  c_lagrangian_mechanics --> c_noether_theorem
  c_liouville_theorem --> c_symplectic_geometry
  c_poisson_brackets_canonical_transformations --> c_noether_theorem
  c_poisson_brackets_canonical_transformations --> c_symplectic_geometry
  c_principle_of_least_action --> c_hamiltonian_mechanics
  c_principle_of_least_action --> c_lagrangian_mechanics
  c_principle_of_least_action --> c_noether_theorem
  c_calculus_of_variations --> c_lagrangian_mechanics
  c_calculus_of_variations --> c_noether_theorem
  c_calculus_of_variations --> c_principle_of_least_action
  c_conservation_laws --> c_lagrangian_mechanics
  c_conservation_laws --> c_noether_theorem
  c_einstein_hilbert_action --> c_noether_theorem
  c_hamilton_jacobi_theory --> c_schrodinger_equation
  c_hamiltonian_mechanics --> c_computational_celestial_mechanics
  c_hamiltonian_mechanics --> c_kam_theorem
  c_hamiltonian_mechanics --> c_quantum_field_theory
  c_hamiltonian_mechanics --> c_quantum_mechanics
  c_hamiltonian_mechanics --> c_schrodinger_equation
  c_integrable_systems_action_angle --> c_kam_theorem
  c_integrable_systems_action_angle --> c_solitons
  c_lagrangian_mechanics --> c_einstein_hilbert_action
  c_lagrangian_mechanics --> c_gauge_theory
  c_lagrangian_mechanics --> c_quantum_field_theory
  c_lie_groups_lie_algebras --> c_noether_theorem
  c_newtonian_mechanics --> c_dalembert_principle
  c_newtonian_mechanics --> c_lagrangian_mechanics
  c_newtonian_mechanics --> c_principle_of_least_action
  c_noether_theorem --> c_conservation_laws
  c_noether_theorem --> c_gauge_theory
  c_noether_theorem --> c_quantum_field_theory
  c_poisson_brackets_canonical_transformations --> c_lie_groups_lie_algebras
  c_poisson_brackets_canonical_transformations --> c_quantum_mechanics
  c_principle_of_least_action --> c_quantum_field_theory
  c_solitons --> c_integrable_systems_action_angle
  c_symplectic_geometry --> c_computational_celestial_mechanics
  c_symplectic_geometry --> c_kam_theorem
  c_symplectic_geometry --> c_quantum_mechanics
  classDef here fill:#ffebd8,stroke:#ff7f0e
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_dalembert_principle,c_hamilton_jacobi_theory,c_hamiltonian_mechanics,c_integrable_systems_action_angle,c_lagrangian_mechanics,c_liouville_theorem,c_noether_theorem,c_poisson_brackets_canonical_transformations,c_principle_of_least_action,c_symplectic_geometry here
  class c_calculus_of_variations,c_computational_celestial_mechanics,c_conservation_laws,c_einstein_hilbert_action,c_gauge_theory,c_kam_theorem,c_lie_groups_lie_algebras,c_newtonian_mechanics,c_quantum_field_theory,c_quantum_mechanics,c_schrodinger_equation,c_solitons ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔒 [The Feynman Lectures on Physics, Vol. I: Mainly Mechanics, Radiation, and Heat](https://www.feynmanlectures.caltech.edu/I_toc.html) — Feynman et al. | 1963 | intro | textbook | [Principle of least (stationary) action](principle-of-least-action.md) |
| 2 | ✅ [Emmy Noether's Wonderful Theorem](https://doi.org/10.56021/9781421422671) — Neuenschwander | 2011 | intro | popular-book | [Noether's theorem](noether-theorem.md) |
| 3 | 🔗 [The Theoretical Minimum: What You Need to Know to Start Doing Physics](https://theoreticalminimum.com/) — Susskind and Hrabovsky | 2013 | intro | textbook | [Principle of least (stationary) action](principle-of-least-action.md) |
| 4 | ✅ [Classical Mechanics](https://openlibrary.org/works/OL8010160W) — Taylor | 2005 | undergrad | textbook | [Lagrangian mechanics](lagrangian-mechanics.md) |
| 5 | ✅ [Lectures on Classical Dynamics](https://www.damtp.cam.ac.uk/user/tong/dynamics.htm) — Tong | 2005 | undergrad | lecture-notes | [Lagrangian mechanics](lagrangian-mechanics.md), [Poisson brackets and canonical transformations](poisson-brackets-canonical-transformations.md), [Hamiltonian mechanics](hamiltonian-mechanics.md) |
| 6 | [Mécanique analytique](https://openlibrary.org/works/OL8361687W) — Lagrange | 1788 | grad | historical-text | [Lagrangian mechanics](lagrangian-mechanics.md) |
| 7 | [On a General Method in Dynamics](https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Dynamics/) — Hamilton | 1834 | grad | paper | [Hamiltonian mechanics](hamiltonian-mechanics.md) |
| 8 | ✅ [Invariante Variationsprobleme (English: Invariant Variation Problems, transl. M. A. Tavel)](https://arxiv.org/abs/physics/0503066) — Noether | 1918 | grad | historical-text | [Noether's theorem](noether-theorem.md) |
| 9 | ✅ [The Variational Principles of Mechanics](https://openlibrary.org/works/OL2020255W) — Lanczos | 1949 | grad | textbook | [Virtual work and d'Alembert's principle](dalembert-principle.md) |
| 10 | [Classical Mechanics](https://openlibrary.org/works/OL6211080W) — Goldstein et al. | 1950 | grad | textbook | [Virtual work and d'Alembert's principle](dalembert-principle.md), [Poisson brackets and canonical transformations](poisson-brackets-canonical-transformations.md), [Hamiltonian mechanics](hamiltonian-mechanics.md) |
| 11 | 🔗 [Mechanics (Course of Theoretical Physics, Vol. 1)](https://archive.org/details/mechanicsland) — Landau and Lifshitz | 1960 | grad | textbook | [Principle of least (stationary) action](principle-of-least-action.md) |
| 12 | [Mathematical Methods of Classical Mechanics](https://openlibrary.org/works/OL27378785W) — Arnold | 1978 | grad | textbook | [Symplectic geometry of mechanics](symplectic-geometry.md), [Integrable systems and action-angle variables](integrable-systems-action-angle.md) |
| 13 | Vorlesungen über Dynamik (Lectures on Dynamics, 1842-43) — Jacobi | 1866 | research | historical-text | [Hamilton-Jacobi theory](hamilton-jacobi-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Virtual work and d'Alembert's principle](dalembert-principle.md) | law | 1743 | ★★★☆☆ | settled | 2 | 3 |
| [Principle of least (stationary) action](principle-of-least-action.md) | law | 1744 | ★★★☆☆ | settled | 3 | 7 |
| [Lagrangian mechanics](lagrangian-mechanics.md) | framework | 1788 | ★★★☆☆ | settled | 3 | 9 |
| [Symplectic geometry of mechanics](symplectic-geometry.md) | structure | 1808 | ★★★★★ | active-research | 1 | 10 |
| [Poisson brackets and canonical transformations](poisson-brackets-canonical-transformations.md) | technique | 1809 | ★★★★☆ | settled | 2 | 4 |
| [Hamiltonian mechanics](hamiltonian-mechanics.md) | framework | 1834 | ★★★☆☆ | settled | 3 | 10 |
| [Hamilton-Jacobi theory](hamilton-jacobi-theory.md) | theory | 1837 | ★★★★☆ | settled | 2 | 5 |
| [Liouville's theorem (conservation of phase-space volume)](liouville-theorem.md) | theorem | 1838 | ★★★★☆ | settled | 2 | 3 |
| [Integrable systems and action-angle variables](integrable-systems-action-angle.md) | theorem | 1855 | ★★★★☆ | active-research | 2 | 3 |
| [Noether's theorem](noether-theorem.md) | theorem | 1918 | ★★★☆☆ | settled | 2 | 10 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
