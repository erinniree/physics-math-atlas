# Dynamical systems and chaos

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Dynamical systems and chaos

The study of how systems evolve over time. Poincare found that even three bodies under gravity can behave unpredictably; Lorenz and others showed that simple deterministic rules can produce chaos, fractals and universal patterns.

15 concepts · 26 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_chaos["Deterministic chaos and the butterfly eff…"]
  c_dynamical_systems["Dynamical systems"]
  c_three_body_problem["The three-body problem"]
  c_phase_space_qualitative_theory["Qualitative theory of differential equati…"]
  c_logistic_map["Logistic map and the period-doubling rout…"]
  c_synchronization["Synchronization of coupled oscillators"]
  c_bifurcation_theory["Bifurcation theory"]
  c_complex_dynamics["Complex dynamics Julia and Mandelbrot sets"]
  c_lyapunov_exponents["Lyapunov exponents"]
  c_lyapunov_stability["Lyapunov stability and Lyapunov functions"]
  c_smale_horseshoe["Smale horseshoe"]
  c_solitons_integrable_systems["Solitons and integrable systems"]
  c_strange_attractors["Strange attractors"]
  c_feigenbaum_universality["Feigenbaum universality"]
  c_fractals["Fractals and fractal dimension"]
  c_data_driven_dynamics(["Data-driven dynamics embedding, D…"])
  c_ergodic_hypothesis(["Ergodic hypothesis and ergodic th…"])
  c_hodgkin_huxley(["Hodgkin-Huxley model of the nerve…"])
  c_kam_theorem(["KAM theorem Kolmogorov-Arnold-Mos…"])
  c_lotka_volterra(["Lotka-Volterra predator-prey model"])
  c_network_models(["Network models small worlds and s…"])
  c_newton_method(["Newton’s method for solving equat…"])
  c_numerical_weather_prediction(["Numerical weather prediction"])
  c_ordinary_differential_equations(["Ordinary differential equations O…"])
  c_smale_problems(["Smale’s problems"])
  c_stability_of_solar_system(["Stability of the solar system"])
  c_topology(["Topology"])
  c_bifurcation_theory --> c_chaos
  c_chaos --> c_logistic_map
  c_chaos --> c_lyapunov_exponents
  c_chaos --> c_strange_attractors
  c_dynamical_systems --> c_bifurcation_theory
  c_dynamical_systems --> c_chaos
  c_dynamical_systems --> c_logistic_map
  c_dynamical_systems --> c_phase_space_qualitative_theory
  c_dynamical_systems --> c_smale_horseshoe
  c_feigenbaum_universality --> c_chaos
  c_fractals --> c_complex_dynamics
  c_fractals --> c_strange_attractors
  c_logistic_map --> c_chaos
  c_logistic_map --> c_feigenbaum_universality
  c_lyapunov_stability --> c_lyapunov_exponents
  c_phase_space_qualitative_theory --> c_bifurcation_theory
  c_phase_space_qualitative_theory --> c_dynamical_systems
  c_phase_space_qualitative_theory --> c_lyapunov_stability
  c_phase_space_qualitative_theory --> c_synchronization
  c_smale_horseshoe --> c_chaos
  c_three_body_problem --> c_chaos
  c_three_body_problem --> c_dynamical_systems
  c_chaos --> c_numerical_weather_prediction
  c_complex_dynamics --> c_newton_method
  c_dynamical_systems --> c_data_driven_dynamics
  c_dynamical_systems --> c_smale_problems
  c_ergodic_hypothesis --> c_chaos
  c_ergodic_hypothesis --> c_dynamical_systems
  c_hodgkin_huxley --> c_synchronization
  c_kam_theorem --> c_chaos
  c_kam_theorem --> c_dynamical_systems
  c_kam_theorem --> c_solitons_integrable_systems
  c_lotka_volterra --> c_logistic_map
  c_lotka_volterra --> c_phase_space_qualitative_theory
  c_network_models --> c_synchronization
  c_newton_method --> c_complex_dynamics
  c_numerical_weather_prediction --> c_chaos
  c_ordinary_differential_equations --> c_chaos
  c_ordinary_differential_equations --> c_dynamical_systems
  c_ordinary_differential_equations --> c_lyapunov_stability
  c_ordinary_differential_equations --> c_phase_space_qualitative_theory
  c_ordinary_differential_equations --> c_three_body_problem
  c_phase_space_qualitative_theory --> c_hodgkin_huxley
  c_smale_problems --> c_chaos
  c_stability_of_solar_system --> c_chaos
  c_strange_attractors --> c_data_driven_dynamics
  c_synchronization --> c_network_models
  c_three_body_problem --> c_kam_theorem
  c_three_body_problem --> c_stability_of_solar_system
  c_three_body_problem --> c_topology
  c_topology --> c_smale_horseshoe
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_bifurcation_theory,c_chaos,c_complex_dynamics,c_dynamical_systems,c_feigenbaum_universality,c_fractals,c_logistic_map,c_lyapunov_exponents,c_lyapunov_stability,c_phase_space_qualitative_theory,c_smale_horseshoe,c_solitons_integrable_systems,c_strange_attractors,c_synchronization,c_three_body_problem here
  class c_data_driven_dynamics,c_ergodic_hypothesis,c_hodgkin_huxley,c_kam_theorem,c_lotka_volterra,c_network_models,c_newton_method,c_numerical_weather_prediction,c_ordinary_differential_equations,c_smale_problems,c_stability_of_solar_system,c_topology ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔗 [Chaos: Making a New Science](https://archive.org/details/ChaosMakingaNewScienceGleick1988) — Gleick | 1987 | popular | popular-book | [Deterministic chaos and the butterfly effect](chaos.md), [Feigenbaum universality](feigenbaum-universality.md) |
| 2 | ✅ [Celestial Encounters: The Origins of Chaos and Stability](https://doi.org/10.1515/9780691221830) — Diacu and Holmes | 1996 | popular | popular-book | [The three-body problem](three-body-problem.md) |
| 3 | ⚠️ [Sync: The Emerging Science of Spontaneous Order](https://openlibrary.org/works/OL3907582W) — Strogatz | 2003 | popular | popular-book | [Synchronization of coupled oscillators](synchronization.md) |
| 4 | ✅ [How Long Is the Coast of Britain? Statistical Self-Similarity and Fractional Dimension](https://doi.org/10.1126/science.156.3775.636) — Mandelbrot | 1967 | intro | paper | [Fractals and fractal dimension](fractals.md) |
| 5 | [The Fractal Geometry of Nature](https://openlibrary.org/works/OL1808391W) — Mandelbrot | 1982 | intro | book | [Fractals and fractal dimension](fractals.md) |
| 6 | ✅ [Period Three Implies Chaos](https://doi.org/10.1080/00029890.1975.11994008) — Li and Yorke | 1975 | undergrad | paper | [Logistic map and the period-doubling route to chaos](logistic-map.md) |
| 7 | ✅ [Simple mathematical models with very complicated dynamics](https://doi.org/10.1038/261459a0) — May | 1976 | undergrad | paper | [Logistic map and the period-doubling route to chaos](logistic-map.md) |
| 8 | ✅ [Solitons: An Introduction](https://doi.org/10.1017/CBO9781139172059) — Drazin and Johnson | 1989 | undergrad | textbook | [Solitons and integrable systems](solitons-integrable-systems.md) |
| 9 | [Nonlinear Dynamics and Chaos](https://openlibrary.org/isbn/9780201543445) — Strogatz | 1994 | undergrad | textbook | [Qualitative theory of differential equations (phase portraits)](phase-space-qualitative-theory.md), [Dynamical systems](dynamical-systems.md), [Lyapunov stability and Lyapunov functions](lyapunov-stability.md) |
| 10 | Poincaré and the Three Body Problem — Barrow-Green | 1997 | undergrad | book | [The three-body problem](three-body-problem.md) |
| 11 | Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields — Guckenheimer and Holmes | 1983 | grad | textbook | [Bifurcation theory](bifurcation-theory.md), [Smale horseshoe](smale-horseshoe.md) |
| 12 | ✅ [Chaos in Dynamical Systems](https://doi.org/10.1017/CBO9780511803260) — Ott | 1993 | grad | textbook | [Lyapunov exponents](lyapunov-exponents.md) |
| 13 | ⚠️ [Dynamics in One Complex Variable](https://openlibrary.org/works/OL8328207W) — Milnor | 2006 | grad | textbook | [Complex dynamics: Julia and Mandelbrot sets](complex-dynamics.md) |
| 14 | Mémoire sur les courbes définies par une équation différentielle — Poincaré | 1881 | research | paper | [Qualitative theory of differential equations (phase portraits)](phase-space-qualitative-theory.md) |
| 15 | 🔒 [Sur le problème des trois corps et les équations de la dynamique](https://zbmath.org/?q=an:22.0907.01) — Poincaré | 1890 | research | paper | [The three-body problem](three-body-problem.md) |
| 16 | [Les méthodes nouvelles de la mécanique céleste](https://openlibrary.org/works/OL708904W) — Poincaré | 1892 | research | historical-text | [Dynamical systems](dynamical-systems.md) |
| 17 | ✅ [The general problem of the stability of motion](https://doi.org/10.1080/00207179208934253) — Lyapunov | 1892 | research | historical-text | [Lyapunov stability and Lyapunov functions](lyapunov-stability.md) |
| 18 | ✅ [Deterministic Nonperiodic Flow](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:DNF%3E2.0.CO;2) — Lorenz | 1963 | research | paper | [Deterministic chaos and the butterfly effect](chaos.md), [Strange attractors](strange-attractors.md) |
| 19 | ✅ [Interaction of 'Solitons' in a Collisionless Plasma and the Recurrence of Initial States](https://doi.org/10.1103/PhysRevLett.15.240) — Zabusky and Kruskal | 1965 | research | paper | [Solitons and integrable systems](solitons-integrable-systems.md) |
| 20 | ✅ [Differentiable dynamical systems](https://doi.org/10.1090/S0002-9904-1967-11798-1) — Smale | 1967 | research | paper | [Dynamical systems](dynamical-systems.md), [Smale horseshoe](smale-horseshoe.md) |
| 21 | ✅ [Method for Solving the Korteweg-deVries Equation](https://doi.org/10.1103/PhysRevLett.19.1095) — Gardner et al. | 1967 | research | paper | [Solitons and integrable systems](solitons-integrable-systems.md) |
| 22 | A multiplicative ergodic theorem. Lyapunov characteristic numbers for dynamical systems — Oseledets | 1968 | research | paper | [Lyapunov exponents](lyapunov-exponents.md) |
| 23 | ✅ [On the nature of turbulence](https://doi.org/10.1007/BF01646553) — Ruelle and Takens | 1971 | research | paper | [Strange attractors](strange-attractors.md) |
| 24 | ✅ [Self-entrainment of a population of coupled non-linear oscillators](https://doi.org/10.1007/BFb0013365) — Kuramoto | 1975 | research | paper | [Synchronization of coupled oscillators](synchronization.md) |
| 25 | ✅ [Quantitative universality for a class of nonlinear transformations](https://doi.org/10.1007/BF01020332) — Feigenbaum | 1978 | research | paper | [Feigenbaum universality](feigenbaum-universality.md) |
| 26 | ✅ [Fractal aspects of the iteration of z → λz(1-z) for complex λ and z](https://doi.org/10.1111/j.1749-6632.1980.tb29690.x) — Mandelbrot | 1980 | research | paper | [Complex dynamics: Julia and Mandelbrot sets](complex-dynamics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Qualitative theory of differential equations (phase portraits)](phase-space-qualitative-theory.md) | technique | 1881 | ★★☆☆☆ | settled | 2 | 4 |
| [The three-body problem](three-body-problem.md) | problem | 1890 | ★★★☆☆ | active-research | 3 | 8 |
| [Dynamical systems](dynamical-systems.md) | framework | 1892 | ★★☆☆☆ | active-research | 3 | 15 |
| [Lyapunov stability and Lyapunov functions](lyapunov-stability.md) | theory | 1892 | ★★★☆☆ | settled | 2 | 1 |
| [Complex dynamics: Julia and Mandelbrot sets](complex-dynamics.md) | structure | 1918 | ★★★☆☆ | active-research | 2 | 5 |
| [Bifurcation theory](bifurcation-theory.md) | theory | 1937 | ★★★☆☆ | settled | 2 | 7 |
| [Deterministic chaos and the butterfly effect](chaos.md) | discovery | 1963 | ★★☆☆☆ | settled | 3 | 23 |
| [Solitons and integrable systems](solitons-integrable-systems.md) | discovery | 1965 | ★★★★☆ | active-research | 3 | 6 |
| [Fractals and fractal dimension](fractals.md) | structure | 1967 | ★★☆☆☆ | settled | 2 | 4 |
| [Smale horseshoe](smale-horseshoe.md) | structure | 1967 | ★★★☆☆ | settled | 2 | 2 |
| [Lyapunov exponents](lyapunov-exponents.md) | technique | 1968 | ★★★★☆ | settled | 2 | 2 |
| [Strange attractors](strange-attractors.md) | structure | 1971 | ★★★☆☆ | active-research | 3 | 10 |
| [Synchronization of coupled oscillators](synchronization.md) | theory | 1975 | ★★★☆☆ | active-research | 2 | 5 |
| [Logistic map and the period-doubling route to chaos](logistic-map.md) | structure | 1976 | ★☆☆☆☆ | settled | 3 | 3 |
| [Feigenbaum universality](feigenbaum-universality.md) | discovery | 1978 | ★★★☆☆ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
