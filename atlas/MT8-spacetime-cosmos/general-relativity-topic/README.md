# General relativity

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › General relativity

Einstein's 1915 theory of gravity as curved spacetime, its equations, its classic tests (Mercury's orbit, bending of starlight) and its everyday use in GPS.

8 concepts · 17 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_general_relativity["General relativity and the Einstein field…"]
  c_gr_initial_value_problem["Initial-value problem and 3+1 ADM formula…"]
  c_einstein_hilbert_action["Einstein-Hilbert action"]
  c_equivalence_principle["Equivalence principle"]
  c_closed_timelike_curves_wormholes["Wormholes and closed timelike curves time…"]
  c_frame_dragging["Frame dragging Lense-Thirring effect"]
  c_positive_mass_theorem["Positive mass energy theorem"]
  c_machs_principle["Mach’s principle"]
  c_atomic_clock(["Atomic clocks caesium and optical"])
  c_big_bang_cosmology(["Big Bang cosmology"])
  c_black_hole_stability(["Stability of black holes and of M…"])
  c_classical_tests_of_gr(["Classical tests of general relati…"])
  c_newtonian_mechanics(["Newton’s laws of motion"])
  c_partial_differential_equations(["Partial differential equations PDE"])
  c_ppn_precision_tests(["Parametrized post-Newtonian PPN f…"])
  c_quantum_gravity(["Quantum gravity"])
  c_riemannian_geometry(["Riemannian geometry"])
  c_schwarzschild_solution(["Schwarzschild solution"])
  c_special_relativity(["Special relativity"])
  c_string_theory(["String theory"])
  c_einstein_hilbert_action --> c_gr_initial_value_problem
  c_equivalence_principle --> c_general_relativity
  c_general_relativity --> c_closed_timelike_curves_wormholes
  c_general_relativity --> c_einstein_hilbert_action
  c_general_relativity --> c_frame_dragging
  c_general_relativity --> c_gr_initial_value_problem
  c_general_relativity --> c_positive_mass_theorem
  c_gr_initial_value_problem --> c_positive_mass_theorem
  c_machs_principle --> c_frame_dragging
  c_machs_principle --> c_general_relativity
  c_atomic_clock --> c_general_relativity
  c_closed_timelike_curves_wormholes --> c_quantum_gravity
  c_einstein_hilbert_action --> c_quantum_gravity
  c_einstein_hilbert_action --> c_string_theory
  c_equivalence_principle --> c_classical_tests_of_gr
  c_frame_dragging --> c_ppn_precision_tests
  c_general_relativity --> c_big_bang_cosmology
  c_general_relativity --> c_classical_tests_of_gr
  c_general_relativity --> c_ppn_precision_tests
  c_general_relativity --> c_quantum_gravity
  c_general_relativity --> c_schwarzschild_solution
  c_general_relativity --> c_string_theory
  c_gr_initial_value_problem --> c_black_hole_stability
  c_gr_initial_value_problem --> c_quantum_gravity
  c_newtonian_mechanics --> c_equivalence_principle
  c_newtonian_mechanics --> c_machs_principle
  c_partial_differential_equations --> c_general_relativity
  c_partial_differential_equations --> c_gr_initial_value_problem
  c_positive_mass_theorem --> c_black_hole_stability
  c_riemannian_geometry --> c_general_relativity
  c_riemannian_geometry --> c_positive_mass_theorem
  c_schwarzschild_solution --> c_closed_timelike_curves_wormholes
  c_special_relativity --> c_equivalence_principle
  c_special_relativity --> c_general_relativity
  classDef here fill:#f4f4dc,stroke:#bcbd22
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_closed_timelike_curves_wormholes,c_einstein_hilbert_action,c_equivalence_principle,c_frame_dragging,c_general_relativity,c_gr_initial_value_problem,c_machs_principle,c_positive_mass_theorem here
  class c_atomic_clock,c_big_bang_cosmology,c_black_hole_stability,c_classical_tests_of_gr,c_newtonian_mechanics,c_partial_differential_equations,c_ppn_precision_tests,c_quantum_gravity,c_riemannian_geometry,c_schwarzschild_solution,c_special_relativity,c_string_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Black Holes and Time Warps: Einstein's Outrageous Legacy](https://archive.org/details/blackholestimewa0000thor_l6u6) — Thorne | 1994 | popular | popular-book | [General relativity and the Einstein field equations](general-relativity.md), [Wormholes and closed timelike curves (time travel in GR)](closed-timelike-curves-wormholes.md) |
| 2 | 🔗 [Die Mechanik in ihrer Entwickelung historisch-kritisch dargestellt (The Science of Mechanics)](https://archive.org/details/sciencemechanic00machgoog) — Mach | 1883 | undergrad | historical-text | [Mach's principle](machs-principle.md) |
| 3 | ✅ [Gravity: An Introduction to Einstein's General Relativity](https://openlibrary.org/isbn/9780805386622) — Hartle | 2003 | undergrad | textbook | [Equivalence principle](equivalence-principle.md), [General relativity and the Einstein field equations](general-relativity.md) |
| 4 | ✅ [Gravity Probe B: Final Results of a Space Experiment to Test General Relativity](https://doi.org/10.1103/PhysRevLett.106.221101) — Everitt and DeBra | 2011 | undergrad | experiment | [Frame dragging (Lense-Thirring effect)](frame-dragging.md) |
| 5 | Über das Relativitätsprinzip und die aus demselben gezogenen Folgerungen — Einstein | 1907 | grad | paper | [Equivalence principle](equivalence-principle.md) |
| 6 | 🔗 [Die Feldgleichungen der Gravitation (The Field Equations of Gravitation)](https://articles.adsabs.harvard.edu/pdf/1915SPAW.......844E) — Einstein | 1915 | grad | paper | [General relativity and the Einstein field equations](general-relativity.md) |
| 7 | ✅ [Die Grundlage der allgemeinen Relativitätstheorie (The Foundation of the General Theory of Relativity)](https://doi.org/10.1002/andp.19163540702) — Einstein | 1916 | grad | paper | [General relativity and the Einstein field equations](general-relativity.md) |
| 8 | [Gravitation](https://openlibrary.org/isbn/9780691177793) — Misner et al. | 1973 | grad | textbook | [Mach's principle](machs-principle.md), [General relativity and the Einstein field equations](general-relativity.md) |
| 9 | [General Relativity](https://openlibrary.org/isbn/9780226870335) — Wald | 1984 | grad | textbook | [Initial-value problem and 3+1 (ADM) formulation of GR](gr-initial-value-problem.md), [Positive mass (energy) theorem](positive-mass-theorem.md) |
| 10 | ✅ [Wormholes in spacetime and their use for interstellar travel: A tool for teaching general relativity](https://doi.org/10.1119/1.15620) — Morris and Thorne | 1988 | grad | paper | [Wormholes and closed timelike curves (time travel in GR)](closed-timelike-curves-wormholes.md) |
| 11 | [Spacetime and Geometry: An Introduction to General Relativity](https://openlibrary.org/isbn/9780805387322) — Carroll | 2004 | grad | textbook | [Einstein-Hilbert action](einstein-hilbert-action.md), [General relativity and the Einstein field equations](general-relativity.md) |
| 12 | ✅ [The Confrontation between General Relativity and Experiment](https://doi.org/10.12942/lrr-2014-4) — Will | 2014 | grad | survey | [Equivalence principle](equivalence-principle.md) |
| 13 | Die Grundlagen der Physik (Erste Mitteilung) — Hilbert | 1915 | research | paper | [Einstein-Hilbert action](einstein-hilbert-action.md) |
| 14 | ✅ Über den Einfluß der Eigenrotation der Zentralkörper auf die Bewegung der Planeten und Monde — Lense and Thirring | 1918 | research | paper | [Frame dragging (Lense-Thirring effect)](frame-dragging.md) |
| 15 | ✅ [Théorème d'existence pour certains systèmes d'équations aux dérivées partielles non linéaires](https://doi.org/10.1007/BF02392131) — Fourès-Bruhat | 1952 | research | paper | [Initial-value problem and 3+1 (ADM) formulation of GR](gr-initial-value-problem.md) |
| 16 | ✅ [On the proof of the positive mass conjecture in general relativity](https://doi.org/10.1007/BF01940959) — Schoen and Yau | 1979 | research | paper | [Positive mass (energy) theorem](positive-mass-theorem.md) |
| 17 | ✅ [The Dynamics of General Relativity (republication of the 1962 ADM article)](https://doi.org/10.1007/s10714-008-0661-1) — Arnowitt et al. | 2008 | research | paper | [Initial-value problem and 3+1 (ADM) formulation of GR](gr-initial-value-problem.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Mach's principle](machs-principle.md) | problem | 1883 | ★★★☆☆ | active-research | 2 | 4 |
| [Equivalence principle](equivalence-principle.md) | law | 1907 | ★★☆☆☆ | settled | 3 | 14 |
| [Einstein-Hilbert action](einstein-hilbert-action.md) | technique | 1915 | ★★★★☆ | settled | 2 | 5 |
| [General relativity and the Einstein field equations](general-relativity.md) | theory | 1915 | ★★★★☆ | settled | 6 | 50 |
| [Frame dragging (Lense-Thirring effect)](frame-dragging.md) | discovery | 1918 | ★★★☆☆ | settled | 2 | 2 |
| [Wormholes and closed timelike curves (time travel in GR)](closed-timelike-curves-wormholes.md) | problem | 1935 | ★★★★☆ | open-problem | 2 | 4 |
| [Initial-value problem and 3+1 (ADM) formulation of GR](gr-initial-value-problem.md) | theorem | 1952 | ★★★★★ | settled | 3 | 6 |
| [Positive mass (energy) theorem](positive-mass-theorem.md) | theorem | 1979 | ★★★★★ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
