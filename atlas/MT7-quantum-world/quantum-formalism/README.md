# Quantum mechanics: the formalism

[Atlas index](../../README.md) › [The quantum world](../README.md) › Quantum mechanics: the formalism

The full theory built in 1925 to 1932 by Heisenberg, Schrodinger, Born, Dirac and von Neumann: wave functions, operators, the uncertainty principle, spin and the Hilbert-space framework still used today.

11 concepts · 20 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_quantum_mechanics["Quantum mechanics"]
  c_schrodinger_equation["Schrödinger equation"]
  c_quantum_hilbert_space_formalism["Hilbert-space formalism of quantum mechan…"]
  c_aharonov_bohm_effect["Aharonov-Bohm effect"]
  c_quantum_statistics["Bose-Einstein and Fermi-Dirac statistics"]
  c_path_integral["Feynman path integral"]
  c_born_rule["Born rule"]
  c_density_matrix_open_systems["Density matrix and open quantum systems"]
  c_matrix_mechanics["Matrix mechanics"]
  c_quantum_tunneling["Quantum tunnelling"]
  c_uncertainty_principle["Heisenberg uncertainty principle"]
  c_atomic_structure(["The quantum atom atomic structure"])
  c_berry_phase(["Berry phase geometric phase"])
  c_bohr_model(["Bohr model of the atom"])
  c_copenhagen_interpretation(["Copenhagen interpretation and com…"])
  c_hamiltonian_mechanics(["Hamiltonian mechanics"])
  c_linear_algebra(["Linear algebra"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_quantum_field_theory(["Quantum field theory"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_measurement(["Quantum measurement problem"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_superconductivity(["Superconductivity"])
  c_matrix_mechanics --> c_quantum_hilbert_space_formalism
  c_matrix_mechanics --> c_quantum_mechanics
  c_matrix_mechanics --> c_uncertainty_principle
  c_quantum_hilbert_space_formalism --> c_density_matrix_open_systems
  c_quantum_mechanics --> c_aharonov_bohm_effect
  c_schrodinger_equation --> c_aharonov_bohm_effect
  c_schrodinger_equation --> c_born_rule
  c_schrodinger_equation --> c_path_integral
  c_schrodinger_equation --> c_quantum_hilbert_space_formalism
  c_schrodinger_equation --> c_quantum_tunneling
  c_aharonov_bohm_effect --> c_berry_phase
  c_bohr_model --> c_matrix_mechanics
  c_bohr_model --> c_quantum_mechanics
  c_bohr_model --> c_schrodinger_equation
  c_born_rule --> c_copenhagen_interpretation
  c_born_rule --> c_quantum_information
  c_born_rule --> c_quantum_measurement
  c_density_matrix_open_systems --> c_quantum_information
  c_hamiltonian_mechanics --> c_matrix_mechanics
  c_hamiltonian_mechanics --> c_quantum_mechanics
  c_hamiltonian_mechanics --> c_schrodinger_equation
  c_linear_algebra --> c_matrix_mechanics
  c_linear_algebra --> c_quantum_hilbert_space_formalism
  c_linear_algebra --> c_quantum_mechanics
  c_path_integral --> c_quantum_field_theory
  c_path_integral --> c_statistical_mechanics
  c_probability_theory --> c_born_rule
  c_probability_theory --> c_density_matrix_open_systems
  c_probability_theory --> c_quantum_mechanics
  c_quantum_hilbert_space_formalism --> c_quantum_information
  c_quantum_hilbert_space_formalism --> c_quantum_measurement
  c_quantum_mechanics --> c_atomic_structure
  c_quantum_mechanics --> c_berry_phase
  c_quantum_mechanics --> c_copenhagen_interpretation
  c_quantum_mechanics --> c_quantum_field_theory
  c_quantum_mechanics --> c_quantum_information
  c_quantum_mechanics --> c_superconductivity
  c_quantum_statistics --> c_quantum_field_theory
  c_quantum_statistics --> c_superconductivity
  c_quantum_tunneling --> c_superconductivity
  c_schrodinger_equation --> c_atomic_structure
  c_schrodinger_equation --> c_berry_phase
  c_schrodinger_equation --> c_quantum_measurement
  c_statistical_mechanics --> c_quantum_mechanics
  c_statistical_mechanics --> c_quantum_statistics
  c_uncertainty_principle --> c_copenhagen_interpretation
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_aharonov_bohm_effect,c_born_rule,c_density_matrix_open_systems,c_matrix_mechanics,c_path_integral,c_quantum_hilbert_space_formalism,c_quantum_mechanics,c_quantum_statistics,c_quantum_tunneling,c_schrodinger_equation,c_uncertainty_principle here
  class c_atomic_structure,c_berry_phase,c_bohr_model,c_copenhagen_interpretation,c_hamiltonian_mechanics,c_linear_algebra,c_probability_theory,c_quantum_field_theory,c_quantum_information,c_quantum_measurement,c_statistical_mechanics,c_superconductivity ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Quantum Mechanics: The Theoretical Minimum](https://zbmath.org/?q=an:1327.81003) — Susskind and Friedman | 2014 | intro | popular-book | [Quantum mechanics](quantum-mechanics.md) |
| 2 | 🔒 [The Feynman Lectures on Physics, Vol. III: Quantum Mechanics](https://www.feynmanlectures.caltech.edu/III_toc.html) — Feynman et al. | 1965 | undergrad | textbook | [Quantum mechanics](quantum-mechanics.md) |
| 3 | ✅ [Principles of Quantum Mechanics](https://doi.org/10.1007/978-1-4757-0576-8) — Shankar | 1980 | undergrad | textbook | [Hilbert-space formalism of quantum mechanics](quantum-hilbert-space-formalism.md), [Feynman path integral](path-integral.md) |
| 4 | ✅ [Introduction to Quantum Mechanics (3rd ed.)](https://doi.org/10.1017/9781316995433) — Griffiths and Schroeter | 2018 | undergrad | textbook | [Quantum mechanics](quantum-mechanics.md), [Born rule](born-rule.md), [Schrödinger equation](schrodinger-equation.md) |
| 5 | 🔒 [The Principles of Quantum Mechanics](https://zbmath.org/?q=an:56.0745.05) — Dirac | 1930 | grad | textbook | [Quantum mechanics](quantum-mechanics.md), [Hilbert-space formalism of quantum mechanics](quantum-hilbert-space-formalism.md) |
| 6 | ✅ [Quantum Computation and Quantum Information (10th Anniversary Edition)](https://doi.org/10.1017/CBO9780511976667) — Nielsen and Chuang | 2010 | grad | textbook | [Density matrix and open quantum systems](density-matrix-open-systems.md) |
| 7 | ✅ [Modern Quantum Mechanics (3rd ed.)](https://doi.org/10.1017/9781108587280) — Sakurai and Napolitano | 2020 | grad | textbook | [Aharonov-Bohm effect](aharonov-bohm-effect.md) |
| 8 | ✅ [Plancks Gesetz und Lichtquantenhypothese](https://doi.org/10.1007/BF01327326) — Bose | 1924 | research | paper | [Bose-Einstein and Fermi-Dirac statistics](quantum-statistics.md) |
| 9 | ✅ [Zur Quantenmechanik](https://doi.org/10.1007/BF01328531) — Born and Jordan | 1925 | research | paper | [Matrix mechanics](matrix-mechanics.md) |
| 10 | ✅ [Über quantentheoretische Umdeutung kinematischer und mechanischer Beziehungen](https://doi.org/10.1007/BF01328377) — Heisenberg | 1925 | research | paper | [Matrix mechanics](matrix-mechanics.md), [Quantum mechanics](quantum-mechanics.md) |
| 11 | ✅ [On the theory of quantum mechanics](https://doi.org/10.1098/rspa.1926.0133) — Dirac | 1926 | research | paper | [Bose-Einstein and Fermi-Dirac statistics](quantum-statistics.md) |
| 12 | ✅ [Quantisierung als Eigenwertproblem (Erste Mitteilung)](https://doi.org/10.1002/andp.19263840404) — Schrödinger | 1926 | research | paper | [Quantum mechanics](quantum-mechanics.md), [Schrödinger equation](schrodinger-equation.md) |
| 13 | ✅ [Zur Quantenmechanik der Stoßvorgänge](https://doi.org/10.1007/BF01397477) — Born | 1926 | research | paper | [Born rule](born-rule.md) |
| 14 | ✅ [Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik](https://doi.org/10.1007/BF01397280) — Heisenberg | 1927 | research | paper | [Heisenberg uncertainty principle](uncertainty-principle.md) |
| 15 | ✅ [Zur Quantentheorie des Atomkernes](https://doi.org/10.1007/BF01343196) — Gamow | 1928 | research | paper | [Quantum tunnelling](quantum-tunneling.md) |
| 16 | 🔒 [Mathematische Grundlagen der Quantenmechanik](https://zbmath.org/?q=an%3A58.0929.06) — von Neumann | 1932 | research | book | [Density matrix and open quantum systems](density-matrix-open-systems.md), [Hilbert-space formalism of quantum mechanics](quantum-hilbert-space-formalism.md) |
| 17 | ✅ [Space-Time Approach to Non-Relativistic Quantum Mechanics](https://doi.org/10.1103/RevModPhys.20.367) — Feynman | 1948 | research | paper | [Feynman path integral](path-integral.md) |
| 18 | ✅ [Significance of Electromagnetic Potentials in the Quantum Theory](https://doi.org/10.1103/PhysRev.115.485) — Aharonov and Bohm | 1959 | research | paper | [Aharonov-Bohm effect](aharonov-bohm-effect.md) |
| 19 | ✅ [Energy-Level Quantization in the Zero-Voltage State of a Current-Biased Josephson Junction](https://doi.org/10.1103/PhysRevLett.55.1543) — Martinis et al. | 1985 | research | paper | [Quantum tunnelling](quantum-tunneling.md) |
| 20 | ✅ [Evidence for Aharonov-Bohm Effect with Magnetic Field Completely Shielded from Electron Wave](https://doi.org/10.1103/PhysRevLett.56.792) — Tonomura et al. | 1986 | research | experiment | [Aharonov-Bohm effect](aharonov-bohm-effect.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Bose-Einstein and Fermi-Dirac statistics](quantum-statistics.md) | law | 1924 | ★★★☆☆ | settled | 2 | 4 |
| [Matrix mechanics](matrix-mechanics.md) | theory | 1925 | ★★★☆☆ | settled | 2 | 7 |
| [Quantum mechanics](quantum-mechanics.md) | theory | 1925 | ★★★☆☆ | settled | 6 | 56 |
| [Born rule](born-rule.md) | law | 1926 | ★★★☆☆ | settled | 2 | 4 |
| [Schrödinger equation](schrodinger-equation.md) | law | 1926 | ★★★☆☆ | settled | 2 | 12 |
| [Heisenberg uncertainty principle](uncertainty-principle.md) | theorem | 1927 | ★★☆☆☆ | settled | 2 | 13 |
| [Quantum tunnelling](quantum-tunneling.md) | discovery | 1928 | ★★★☆☆ | settled | 3 | 5 |
| [Density matrix and open quantum systems](density-matrix-open-systems.md) | framework | 1932 | ★★★★☆ | settled | 2 | 9 |
| [Hilbert-space formalism of quantum mechanics](quantum-hilbert-space-formalism.md) | framework | 1932 | ★★★★☆ | settled | 3 | 12 |
| [Feynman path integral](path-integral.md) | technique | 1948 | ★★★★☆ | settled | 2 | 3 |
| [Aharonov-Bohm effect](aharonov-bohm-effect.md) | discovery | 1959 | ★★★★☆ | settled | 3 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
