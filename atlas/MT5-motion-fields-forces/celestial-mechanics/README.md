# Celestial mechanics

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › Celestial mechanics

Predicting the motions of planets, moons and comets with Newton's laws, including the triumph of predicting Neptune from the wobbles of Uranus and the deep problem of the stability of the solar system.

6 concepts · 11 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_kam_theorem["KAM theorem Kolmogorov-Arnold-Moser"]
  c_celestial_perturbation_theory["Perturbation theory in celestial mechanics"]
  c_stability_of_solar_system["Stability of the solar system"]
  c_computational_celestial_mechanics["Long-term numerical integration of the pl…"]
  c_orbital_resonances["Orbital resonances and Kirkwood gaps"]
  c_discovery_of_neptune["Discovery of Neptune by calculation"]
  c_chaos(["Deterministic chaos and the butte…"])
  c_dynamical_systems(["Dynamical systems"])
  c_general_relativity(["General relativity and the Einste…"])
  c_hamilton_jacobi_theory(["Hamilton-Jacobi theory"])
  c_hamiltonian_mechanics(["Hamiltonian mechanics"])
  c_integrable_systems_action_angle(["Integrable systems and action-ang…"])
  c_keplers_laws(["Kepler’s laws of planetary motion"])
  c_numerical_analysis(["Numerical analysis"])
  c_solitons_integrable_systems(["Solitons and integrable systems"])
  c_symplectic_geometry(["Symplectic geometry of mechanics"])
  c_three_body_problem(["The three-body problem"])
  c_universal_gravitation(["Newton’s law of universal gravita…"])
  c_celestial_perturbation_theory --> c_discovery_of_neptune
  c_celestial_perturbation_theory --> c_kam_theorem
  c_celestial_perturbation_theory --> c_orbital_resonances
  c_celestial_perturbation_theory --> c_stability_of_solar_system
  c_computational_celestial_mechanics --> c_stability_of_solar_system
  c_kam_theorem --> c_stability_of_solar_system
  c_orbital_resonances --> c_kam_theorem
  c_orbital_resonances --> c_stability_of_solar_system
  c_celestial_perturbation_theory --> c_three_body_problem
  c_computational_celestial_mechanics --> c_chaos
  c_discovery_of_neptune --> c_general_relativity
  c_hamilton_jacobi_theory --> c_celestial_perturbation_theory
  c_hamiltonian_mechanics --> c_computational_celestial_mechanics
  c_hamiltonian_mechanics --> c_kam_theorem
  c_integrable_systems_action_angle --> c_kam_theorem
  c_kam_theorem --> c_chaos
  c_kam_theorem --> c_dynamical_systems
  c_kam_theorem --> c_solitons_integrable_systems
  c_keplers_laws --> c_celestial_perturbation_theory
  c_keplers_laws --> c_orbital_resonances
  c_numerical_analysis --> c_computational_celestial_mechanics
  c_orbital_resonances --> c_chaos
  c_stability_of_solar_system --> c_chaos
  c_symplectic_geometry --> c_computational_celestial_mechanics
  c_symplectic_geometry --> c_kam_theorem
  c_three_body_problem --> c_kam_theorem
  c_three_body_problem --> c_stability_of_solar_system
  c_universal_gravitation --> c_celestial_perturbation_theory
  c_universal_gravitation --> c_discovery_of_neptune
  classDef here fill:#ffebd8,stroke:#ff7f0e
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_celestial_perturbation_theory,c_computational_celestial_mechanics,c_discovery_of_neptune,c_kam_theorem,c_orbital_resonances,c_stability_of_solar_system here
  class c_chaos,c_dynamical_systems,c_general_relativity,c_hamilton_jacobi_theory,c_hamiltonian_mechanics,c_integrable_systems_action_angle,c_keplers_laws,c_numerical_analysis,c_solitons_integrable_systems,c_symplectic_geometry,c_three_body_problem,c_universal_gravitation ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔗 [Recherches sur les mouvements d'Uranus (and subsequent notes on the position of the new planet)](https://academie-sciences.fr/pdf/dossiers/ama/images/CR_LeVerrier_P38.pdf) — Le Verrier | 1846 | undergrad | paper | [Discovery of Neptune by calculation](discovery-of-neptune.md) |
| 2 | ⚠️ [From Le Verrier's first works to the discovery of Neptune](https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2017.10.011.pdf) — Laskar | 2017 | undergrad | paper | [Discovery of Neptune by calculation](discovery-of-neptune.md) |
| 3 | [Mathematical Methods of Classical Mechanics](https://openlibrary.org/works/OL27378785W) — Arnold | 1978 | grad | textbook | [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md) |
| 4 | ✅ [Solar System Dynamics](https://doi.org/10.1017/cbo9781139174817) — Murray and Dermott | 1999 | grad | textbook | [Perturbation theory in celestial mechanics](celestial-perturbation-theory.md), [Orbital resonances and Kirkwood gaps](orbital-resonances.md) |
| 5 | 🔗 [Traité de mécanique céleste (5 vols.)](https://lillonum.univ-lille.fr/s/lillonum/ark:/72505/bi6SV8) — Laplace | 1799 | research | historical-text | [Perturbation theory in celestial mechanics](celestial-perturbation-theory.md) |
| 6 | 🔒 [Sur le problème des trois corps et les équations de la dynamique](https://zbmath.org/?q=an:22.0907.01) — Poincaré | 1890 | research | paper | [Stability of the solar system](stability-of-solar-system.md) |
| 7 | ⚠️ [On the conservation of conditionally periodic motions under small perturbation of the Hamiltonian](https://doi.org/10.1007/bfb0021737) — Kolmogorov | 1954 | research | paper | [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md) |
| 8 | ✅ [Proof of a theorem of A. N. Kolmogorov on the invariance of quasi-periodic motions under small perturbations of the Hamiltonian](https://doi.org/10.1070/RM1963v018n05ABEH004130) — Arnold | 1963 | research | paper | [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md) |
| 9 | ✅ [Small denominators and problems of stability of motion in classical and celestial mechanics](https://doi.org/10.1070/rm1963v018n06abeh001143) — Arnold | 1963 | research | paper | [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md) |
| 10 | ✅ [Numerical Evidence That the Motion of Pluto Is Chaotic](https://doi.org/10.1126/science.241.4864.433) — Sussman and Wisdom | 1988 | research | paper | [Long-term numerical integration of the planets](computational-celestial-mechanics.md) |
| 11 | ✅ [A numerical experiment on the chaotic behaviour of the Solar System](https://ui.adsabs.harvard.edu/abs/1989Natur.338..237L/abstract) — Laskar | 1989 | research | paper | [Stability of the solar system](stability-of-solar-system.md), [Long-term numerical integration of the planets](computational-celestial-mechanics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Stability of the solar system](stability-of-solar-system.md) | problem | 1773 | ★★★★☆ | active-research | 2 | 8 |
| [Perturbation theory in celestial mechanics](celestial-perturbation-theory.md) | technique | 1799 | ★★★★☆ | settled | 2 | 5 |
| [Discovery of Neptune by calculation](discovery-of-neptune.md) | discovery | 1846 | ★★☆☆☆ | settled | 2 | 1 |
| [Orbital resonances and Kirkwood gaps](orbital-resonances.md) | discovery | 1867 | ★★★☆☆ | active-research | 1 | 3 |
| [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md) | theorem | 1954 | ★★★★★ | settled | 4 | 4 |
| [Long-term numerical integration of the planets](computational-celestial-mechanics.md) | technique | 1988 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
