# Change and continuity

[Atlas index](../README.md) › Change and continuity

> **The question:** How do we describe things that change smoothly, and what do equations of change predict?

Calculus gave humanity a way to talk precisely about motion and change: speeds, slopes, areas and accumulations. This meta-theme follows that idea from Archimedes and Newton to the rigorous analysis of the nineteenth century, complex numbers as a tool for calculus, Fourier's idea of building any signal out of waves, the differential equations that describe heat, waves and fluids, and the modern theory of chaos, which shows that simple rules can produce unpredictable behaviour. It also covers the numerical methods that let computers solve these equations.

10 topics · 90 concepts · 149 MUST works · 260 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_calculus_and_its_founding["The invention of calculus<br/>6 concepts"]
  t_real_analysis_and_rigor["Real analysis and rigour<br/>6 concepts"]
  t_complex_analysis["Complex analysis<br/>5 concepts"]
  t_measure_and_integration["Measure and integration<br/>3 concepts"]
  t_fourier_and_harmonic_analysis["Fourier and harmonic analysis<br/>5 concepts"]
  t_functional_analysis_and_pde["Functional analysis and partial differentia…<br/>17 concepts"]
  t_dynamical_systems_and_chaos["Dynamical systems and chaos<br/>15 concepts"]
  t_ergodic_theory["Ergodic theory<br/>5 concepts"]
  t_numerical_and_scientific_computing["Numerical analysis and scientific computing<br/>15 concepts"]
  t_mathematical_modelling["Mathematical modelling<br/>13 concepts"]
  t_calculus_and_its_founding -->|9| t_real_analysis_and_rigor
  t_dynamical_systems_and_chaos -->|7| t_mathematical_modelling
  t_functional_analysis_and_pde -->|7| t_mathematical_modelling
  t_fourier_and_harmonic_analysis -->|6| t_functional_analysis_and_pde
  t_functional_analysis_and_pde -->|6| t_dynamical_systems_and_chaos
  t_measure_and_integration -->|6| t_functional_analysis_and_pde
  t_numerical_and_scientific_computing -->|6| t_mathematical_modelling
  t_real_analysis_and_rigor -->|6| t_measure_and_integration
  t_functional_analysis_and_pde -->|5| t_numerical_and_scientific_computing
  t_mathematical_modelling -->|5| t_dynamical_systems_and_chaos
  t_measure_and_integration -->|5| t_fourier_and_harmonic_analysis
  t_calculus_and_its_founding -->|4| t_functional_analysis_and_pde
  t_real_analysis_and_rigor -->|4| t_functional_analysis_and_pde
  t_calculus_and_its_founding -->|3| t_complex_analysis
  t_calculus_and_its_founding -->|3| t_fourier_and_harmonic_analysis
  t_calculus_and_its_founding -->|3| t_mathematical_modelling
  t_calculus_and_its_founding -->|3| t_numerical_and_scientific_computing
  t_dynamical_systems_and_chaos -->|3| t_ergodic_theory
  t_fourier_and_harmonic_analysis -->|3| t_numerical_and_scientific_computing
  t_complex_analysis -->|2| t_functional_analysis_and_pde
  t_dynamical_systems_and_chaos -->|2| t_numerical_and_scientific_computing
  t_functional_analysis_and_pde -->|2| t_complex_analysis
  t_functional_analysis_and_pde -->|2| t_fourier_and_harmonic_analysis
  t_numerical_and_scientific_computing -->|2| t_dynamical_systems_and_chaos
  t_calculus_and_its_founding -->|1| t_dynamical_systems_and_chaos
  t_calculus_and_its_founding -->|1| t_measure_and_integration
  t_complex_analysis -->|1| t_dynamical_systems_and_chaos
  t_complex_analysis -->|1| t_fourier_and_harmonic_analysis
  t_fourier_and_harmonic_analysis -->|1| t_dynamical_systems_and_chaos
  t_functional_analysis_and_pde -->|1| t_calculus_and_its_founding
  t_measure_and_integration -->|1| t_dynamical_systems_and_chaos
  t_measure_and_integration -->|1| t_ergodic_theory
  t_numerical_and_scientific_computing -->|1| t_fourier_and_harmonic_analysis
  t_real_analysis_and_rigor -->|1| t_calculus_and_its_founding
  t_real_analysis_and_rigor -->|1| t_complex_analysis
  t_real_analysis_and_rigor -->|1| t_numerical_and_scientific_computing
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT0_origins(["Origins ancient to early-modern"])
  style x_MT0_origins fill:#f6f6f6,stroke:#8c6d31,stroke-dasharray:4 3
  x_MT4_chance_information_computation(["Chance, information and computation"])
  style x_MT4_chance_information_computation fill:#f6f6f6,stroke:#9467bd,stroke-dasharray:4 3
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  x_MT0_origins -.->|15| t_calculus_and_its_founding
  x_MT5_motion_fields_forces -.->|12| t_dynamical_systems_and_chaos
  t_functional_analysis_and_pde -.->|12| x_MT5_motion_fields_forces
  x_MT1_number_structure_proof -.->|10| t_numerical_and_scientific_computing
  t_complex_analysis -.->|10| x_MT2_space_shape
  x_MT0_origins -.->|9| t_real_analysis_and_rigor
  t_functional_analysis_and_pde -.->|7| x_MT2_space_shape
  t_calculus_and_its_founding -.->|7| x_MT4_chance_information_computation
  x_MT1_number_structure_proof -.->|6| t_functional_analysis_and_pde
  t_calculus_and_its_founding -.->|6| x_MT5_motion_fields_forces
  x_MT5_motion_fields_forces -.->|5| t_functional_analysis_and_pde
  t_complex_analysis -.->|5| x_MT1_number_structure_proof
  t_real_analysis_and_rigor -.->|5| x_MT1_number_structure_proof
  t_functional_analysis_and_pde -.->|5| x_MT6_energy_heat_many_bodies
  x_MT1_number_structure_proof -.->|4| t_real_analysis_and_rigor
  x_MT6_energy_heat_many_bodies -.->|4| t_dynamical_systems_and_chaos
  t_calculus_and_its_founding -.->|4| x_MT0_origins
  x_MT0_origins -.->|3| t_fourier_and_harmonic_analysis
  x_MT4_chance_information_computation -.->|3| t_mathematical_modelling
  t_calculus_and_its_founding -.->|3| x_MT2_space_shape
  t_fourier_and_harmonic_analysis -.->|3| x_MT4_chance_information_computation
  t_dynamical_systems_and_chaos -.->|3| x_MT5_motion_fields_forces
  x_MT1_number_structure_proof -.->|2| t_dynamical_systems_and_chaos
  x_MT1_number_structure_proof -.->|2| t_ergodic_theory
  x_MT1_number_structure_proof -.->|2| t_fourier_and_harmonic_analysis
  x_MT1_number_structure_proof -.->|2| t_mathematical_modelling
  x_MT1_number_structure_proof -.->|2| t_measure_and_integration
  x_MT2_space_shape -.->|2| t_calculus_and_its_founding
  x_MT2_space_shape -.->|2| t_dynamical_systems_and_chaos
  x_MT4_chance_information_computation -.->|2| t_dynamical_systems_and_chaos
  style t_calculus_and_its_founding fill:#f8dcdd,stroke:#d62728
  style t_real_analysis_and_rigor fill:#f8dcdd,stroke:#d62728
  style t_complex_analysis fill:#f8dcdd,stroke:#d62728
  style t_measure_and_integration fill:#f8dcdd,stroke:#d62728
  style t_fourier_and_harmonic_analysis fill:#f8dcdd,stroke:#d62728
  style t_functional_analysis_and_pde fill:#f8dcdd,stroke:#d62728
  style t_dynamical_systems_and_chaos fill:#f8dcdd,stroke:#d62728
  style t_ergodic_theory fill:#f8dcdd,stroke:#d62728
  style t_numerical_and_scientific_computing fill:#f8dcdd,stroke:#d62728
  style t_mathematical_modelling fill:#f8dcdd,stroke:#d62728
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [The invention of calculus](calculus-and-its-founding/README.md) | How Newton and Leibniz, building on Archimedes and others, created derivatives and integrals, and how Euler and the Bernoullis turned calculus into a universal tool for science. | 6 | 13 |
| [Real analysis and rigour](real-analysis-and-rigor/README.md) | In the nineteenth century Cauchy, Weierstrass and Dedekind gave calculus solid foundations with precise definitions of limits, continuity and the real numbers, ending centuries of hand-waving about the infinitely small. | 6 | 9 |
| [Complex analysis](complex-analysis/README.md) | Calculus with complex numbers (numbers involving the square root of minus one). It is astonishingly rigid and beautiful, and it gives powerful tools for physics, engineering and number theory. | 5 | 5 |
| [Measure and integration](measure-and-integration/README.md) | Lebesgue's modern theory of length, area and integration, which handles wild functions and infinite processes. It is the foundation of modern probability and of quantum mechanics' function spaces. | 3 | 5 |
| [Fourier and harmonic analysis](fourier-and-harmonic-analysis/README.md) | Fourier's idea that any signal can be built from simple waves. It runs sound and image compression, explains heat flow and quantum states, and grew into a deep field of pure mathematics. | 5 | 10 |
| [Functional analysis and partial differential equations](functional-analysis-and-pde/README.md) | Partial differential equations describe heat, waves, fluids and quantum particles. Functional analysis treats functions as points in infinite-dimensional spaces, giving the tools to prove such equations have solutions. | 17 | 26 |
| [Dynamical systems and chaos](dynamical-systems-and-chaos/README.md) | The study of how systems evolve over time. Poincare found that even three bodies under gravity can behave unpredictably; Lorenz and others showed that simple deterministic rules can produce chaos, fractals and universal patterns. | 15 | 26 |
| [Ergodic theory](ergodic-theory/README.md) | When does following one system for a long time tell you the same as averaging over all its states? Ergodic theory answers this, linking dynamics to statistical physics and, surprisingly, to number theory. | 5 | 10 |
| [Numerical analysis and scientific computing](numerical-and-scientific-computing/README.md) | How to solve equations approximately but reliably on a computer: Newton's method, matrix algorithms, the fast Fourier transform, finite elements and Monte Carlo simulation, and how to keep rounding errors under control. | 15 | 29 |
| [Mathematical modelling](mathematical-modelling/README.md) | Turning real problems in biology, engineering, control and learning into equations: predator and prey cycles, epidemics, pattern formation, feedback control and the mathematics behind neural networks. | 13 | 22 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 31 | 17 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 21 | 24 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 31 | 4 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 13 | 16 |
| [Space and shape](../MT2-space-shape/README.md) | 6 | 23 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 5 | 14 |
| [The quantum world](../MT7-quantum-world/README.md) | 0 | 16 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 4 | 10 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
