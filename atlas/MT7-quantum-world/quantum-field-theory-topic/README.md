# Quantum field theory

[Atlas index](../../README.md) › [The quantum world](../README.md) › Quantum field theory

The framework that unites quantum mechanics and special relativity: particles are ripples in fields. It began with quantum electrodynamics and the hard-won technique of renormalisation.

10 concepts · 28 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_quantum_field_theory["Quantum field theory"]
  c_quantum_electrodynamics["Quantum electrodynamics"]
  c_dirac_equation["Dirac equation"]
  c_anomalies["Quantum anomalies"]
  c_renormalization["Renormalisation"]
  c_spin_statistics_cpt["Spin-statistics and CPT theorems"]
  c_effective_field_theory["Effective field theory"]
  c_feynman_diagrams["Feynman diagrams and the path integral"]
  c_antimatter["Antimatter and the positron"]
  c_scattering_amplitudes["Modern scattering amplitudes"]
  c_atiyah_singer_index_theorem(["Atiyah-Singer index theorem"])
  c_cp_violation_ckm(["CP violation and the CKM matrix"])
  c_electroweak_unification(["Electroweak unification"])
  c_gauge_theory(["Gauge theory"])
  c_hierarchy_problem(["Hierarchy problem and naturalness"])
  c_instantons(["Instantons"])
  c_maxwell_equations(["Maxwell’s equations"])
  c_path_integral(["Feynman path integral"])
  c_quantum_gravity(["Quantum gravity"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_special_relativity(["Special relativity"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_antimatter --> c_quantum_electrodynamics
  c_antimatter --> c_quantum_field_theory
  c_dirac_equation --> c_antimatter
  c_dirac_equation --> c_quantum_electrodynamics
  c_dirac_equation --> c_quantum_field_theory
  c_dirac_equation --> c_spin_statistics_cpt
  c_feynman_diagrams --> c_quantum_electrodynamics
  c_feynman_diagrams --> c_scattering_amplitudes
  c_quantum_electrodynamics --> c_renormalization
  c_quantum_field_theory --> c_anomalies
  c_quantum_field_theory --> c_effective_field_theory
  c_quantum_field_theory --> c_feynman_diagrams
  c_quantum_field_theory --> c_quantum_electrodynamics
  c_quantum_field_theory --> c_renormalization
  c_quantum_field_theory --> c_spin_statistics_cpt
  c_renormalization --> c_effective_field_theory
  c_anomalies --> c_atiyah_singer_index_theorem
  c_anomalies --> c_standard_model
  c_antimatter --> c_cp_violation_ckm
  c_atiyah_singer_index_theorem --> c_anomalies
  c_atiyah_singer_index_theorem --> c_quantum_field_theory
  c_dirac_equation --> c_standard_model
  c_effective_field_theory --> c_hierarchy_problem
  c_effective_field_theory --> c_quantum_gravity
  c_gauge_theory --> c_anomalies
  c_instantons --> c_anomalies
  c_maxwell_equations --> c_quantum_electrodynamics
  c_maxwell_equations --> c_quantum_field_theory
  c_path_integral --> c_quantum_electrodynamics
  c_path_integral --> c_quantum_field_theory
  c_quantum_electrodynamics --> c_electroweak_unification
  c_quantum_electrodynamics --> c_gauge_theory
  c_quantum_field_theory --> c_electroweak_unification
  c_quantum_field_theory --> c_gauge_theory
  c_quantum_field_theory --> c_instantons
  c_quantum_field_theory --> c_quantum_gravity
  c_quantum_field_theory --> c_standard_model
  c_quantum_mechanics --> c_dirac_equation
  c_quantum_mechanics --> c_feynman_diagrams
  c_quantum_mechanics --> c_quantum_field_theory
  c_renormalization --> c_hierarchy_problem
  c_scattering_amplitudes --> c_quantum_gravity
  c_special_relativity --> c_dirac_equation
  c_special_relativity --> c_quantum_field_theory
  c_special_relativity --> c_spin_statistics_cpt
  c_spin_statistics_cpt --> c_cp_violation_ckm
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_anomalies,c_antimatter,c_dirac_equation,c_effective_field_theory,c_feynman_diagrams,c_quantum_electrodynamics,c_quantum_field_theory,c_renormalization,c_scattering_amplitudes,c_spin_statistics_cpt here
  class c_atiyah_singer_index_theorem,c_cp_violation_ckm,c_electroweak_unification,c_gauge_theory,c_hierarchy_problem,c_instantons,c_maxwell_equations,c_path_integral,c_quantum_gravity,c_quantum_mechanics,c_special_relativity,c_standard_model ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [QED: The Strange Theory of Light and Matter](https://books.google.com/books/about/QED.html?id=Uv-uxB0sRKEC) — Feynman | 1985 | popular | popular-book | [Quantum field theory](quantum-field-theory.md), [Feynman diagrams and the path integral](feynman-diagrams.md), [Quantum electrodynamics](quantum-electrodynamics.md) |
| 2 | ⚠️ [The Infinity Puzzle: Quantum Field Theory and the Hunt for an Orderly Universe](https://archive.org/details/infinitypuzzlequ0000clos) — Close | 2011 | popular | popular-book | [Antimatter and the positron](antimatter.md) |
| 3 | ✅ [Introduction to Elementary Particles (2nd revised edition)](https://www.wiley-vch.de/en/areas-interest/natural-sciences/introduction-to-elementary-particles-978-3-527-40601-2) — Griffiths | 2008 | undergrad | textbook | [Dirac equation](dirac-equation.md) |
| 4 | ✅ [Quantum Field Theory for the Gifted Amateur](https://tomlancaster.webspace.durham.ac.uk/?p=13) — Lancaster and Blundell | 2014 | undergrad | textbook | [Quantum field theory](quantum-field-theory.md) |
| 5 | ✅ [Effective Field Theory](https://doi.org/10.1146/annurev.ns.43.120193.001233) — Georgi | 1993 | grad | survey | [Effective field theory](effective-field-theory.md) |
| 6 | [An Introduction to Quantum Field Theory](https://openlibrary.org/isbn/9780201503975) — Peskin and Schroeder | 1995 | grad | textbook | [Quantum field theory](quantum-field-theory.md), [Renormalisation](renormalization.md), [Quantum electrodynamics](quantum-electrodynamics.md) |
| 7 | [The Quantum Theory of Fields, Volume 1: Foundations](https://openlibrary.org/isbn/9780521550017) — Weinberg | 1995 | grad | textbook | [Spin-statistics and CPT theorems](spin-statistics-cpt.md) |
| 8 | ✅ [Quantum Field Theory (University of Cambridge Part III lecture notes)](https://www.damtp.cam.ac.uk/user/tong/qft.html) — Tong | 2006 | grad | lecture-notes | [Quantum field theory](quantum-field-theory.md) |
| 9 | ⚠️ [Quantum Field Theory and the Standard Model](https://www.cambridge.org/us/9781107034730) — Schwartz | 2014 | grad | textbook | [Effective field theory](effective-field-theory.md) |
| 10 | ✅ [Scattering Amplitudes in Gauge Theory and Gravity](https://doi.org/10.1017/cbo9781107706620) — Elvang and Huang | 2015 | grad | textbook | [Modern scattering amplitudes](scattering-amplitudes.md) |
| 11 | ✅ [The quantum theory of the emission and absorption of radiation](https://doi.org/10.1098/rspa.1927.0039) — Dirac | 1927 | research | paper | [Quantum field theory](quantum-field-theory.md) |
| 12 | ✅ [The quantum theory of the electron](https://doi.org/10.1098/rspa.1928.0023) — Dirac | 1928 | research | paper | [Dirac equation](dirac-equation.md) |
| 13 | ✅ [Quantised singularities in the electromagnetic field,](https://doi.org/10.1098/rspa.1931.0130) — Dirac | 1931 | research | paper | [Antimatter and the positron](antimatter.md) |
| 14 | ✅ [The Positive Electron](https://doi.org/10.1103/PhysRev.43.491) — Anderson | 1933 | research | experiment | [Antimatter and the positron](antimatter.md) |
| 15 | ✅ [The Connection Between Spin and Statistics](https://doi.org/10.1103/PhysRev.58.716) — Pauli | 1940 | research | paper | [Spin-statistics and CPT theorems](spin-statistics-cpt.md) |
| 16 | ✅ [On a Relativistically Invariant Formulation of the Quantum Theory of Wave Fields](https://doi.org/10.1143/PTP.1.27) — Tomonaga | 1946 | research | paper | [Quantum electrodynamics](quantum-electrodynamics.md) |
| 17 | ✅ [The Electromagnetic Shift of Energy Levels](https://doi.org/10.1103/PhysRev.72.339) — Bethe | 1947 | research | paper | [Renormalisation](renormalization.md) |
| 18 | ✅ [On Quantum-Electrodynamics and the Magnetic Moment of the Electron](https://doi.org/10.1103/PhysRev.73.416) — Schwinger | 1948 | research | paper | [Quantum electrodynamics](quantum-electrodynamics.md) |
| 19 | ✅ [Space-Time Approach to Non-Relativistic Quantum Mechanics](https://doi.org/10.1103/RevModPhys.20.367) — Feynman | 1948 | research | paper | [Feynman diagrams and the path integral](feynman-diagrams.md) |
| 20 | ✅ [Space-Time Approach to Quantum Electrodynamics](https://doi.org/10.1103/PhysRev.76.769) — Feynman | 1949 | research | paper | [Feynman diagrams and the path integral](feynman-diagrams.md), [Quantum electrodynamics](quantum-electrodynamics.md) |
| 21 | ✅ [The Radiation Theories of Tomonaga, Schwinger, and Feynman](https://doi.org/10.1103/PhysRev.75.486) — Dyson | 1949 | research | paper | [Feynman diagrams and the path integral](feynman-diagrams.md), [Quantum electrodynamics](quantum-electrodynamics.md) |
| 22 | ✅ [The S Matrix in Quantum Electrodynamics](https://doi.org/10.1103/PhysRev.75.1736) — Dyson | 1949 | research | paper | [Renormalisation](renormalization.md) |
| 23 | ✅ [A PCAC puzzle: π0→γγ in the σ-model](https://doi.org/10.1007/BF02823296) — Bell and Jackiw | 1969 | research | paper | [Quantum anomalies](anomalies.md) |
| 24 | ✅ [Axial-Vector Vertex in Spinor Electrodynamics](https://doi.org/10.1103/PhysRev.177.2426) — Adler | 1969 | research | paper | [Quantum anomalies](anomalies.md) |
| 25 | ✅ [The renormalization group and the ε expansion](https://doi.org/10.1016/0370-1573%2874%2990023-4) — Wilson and Kogut | 1974 | research | survey | [Renormalisation](renormalization.md) |
| 26 | ✅ [Phenomenological Lagrangians](https://doi.org/10.1016/0378-4371%2879%2990223-1) — Weinberg | 1979 | research | paper | [Effective field theory](effective-field-theory.md) |
| 27 | ✅ [Amplitude for n -Gluon Scattering](https://doi.org/10.1103/PhysRevLett.56.2459) — Parke and Taylor | 1986 | research | paper | [Modern scattering amplitudes](scattering-amplitudes.md) |
| 28 | ✅ [Direct Proof of the Tree-Level Scattering Amplitude Recursion Relation in Yang-Mills Theory](https://doi.org/10.1103/PhysRevLett.94.181602) — Britto et al. | 2005 | research | paper | [Modern scattering amplitudes](scattering-amplitudes.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Quantum field theory](quantum-field-theory.md) | framework | 1927 | ★★★★☆ | settled | 5 | 31 |
| [Dirac equation](dirac-equation.md) | law | 1928 | ★★★★☆ | settled | 2 | 7 |
| [Antimatter and the positron](antimatter.md) | discovery | 1931 | ★★☆☆☆ | settled | 3 | 6 |
| [Spin-statistics and CPT theorems](spin-statistics-cpt.md) | theorem | 1940 | ★★★★☆ | settled | 2 | 4 |
| [Renormalisation](renormalization.md) | technique | 1947 | ★★★★☆ | settled | 4 | 14 |
| [Feynman diagrams and the path integral](feynman-diagrams.md) | technique | 1949 | ★★★☆☆ | settled | 4 | 9 |
| [Quantum electrodynamics](quantum-electrodynamics.md) | theory | 1949 | ★★★★☆ | settled | 6 | 14 |
| [Quantum anomalies](anomalies.md) | discovery | 1969 | ★★★★★ | settled | 3 | 7 |
| [Effective field theory](effective-field-theory.md) | framework | 1979 | ★★★★☆ | settled | 3 | 7 |
| [Modern scattering amplitudes](scattering-amplitudes.md) | technique | 1986 | ★★★★★ | active-research | 3 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
