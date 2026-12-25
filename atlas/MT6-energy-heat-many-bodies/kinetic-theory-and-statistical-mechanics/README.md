# Statistical mechanics

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Statistical mechanics

Explaining heat and entropy as the behaviour of vast numbers of atoms. Maxwell, Boltzmann and Gibbs turned thermodynamics into probability, and Einstein's work on Brownian motion proved atoms are real.

16 concepts · 28 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_statistical_mechanics["Statistical mechanics"]
  c_monte_carlo_method["Monte Carlo simulation Metropolis algorit…"]
  c_boltzmann_entropy["Boltzmann entropy S = k log W"]
  c_gibbs_ensembles["Gibbs ensembles and the partition function"]
  c_bose_einstein_condensation["Bose-Einstein condensation"]
  c_fermi_dirac_statistics["Fermi-Dirac statistics"]
  c_kinetic_theory_of_gases["Kinetic theory of gases"]
  c_arrow_of_time["The arrow of time and the reversibility p…"]
  c_boltzmann_equation["Boltzmann transport equation"]
  c_bose_einstein_statistics["Bose-Einstein statistics"]
  c_eigenstate_thermalization["Eigenstate thermalization hypothesis"]
  c_ergodic_hypothesis["Ergodic hypothesis and ergodic theory"]
  c_maxwell_boltzmann_distribution["Maxwell-Boltzmann distribution"]
  c_blackbody_radiation["Blackbody radiation and Planck’s law"]
  c_boltzmann_h_theorem["Boltzmann H-theorem"]
  c_atomic_hypothesis_confirmed["Experimental proof that atoms exist Perrin"]
  c_brownian_motion(["Brownian motion Wiener process"])
  c_chemical_potential(["Chemical potential"])
  c_hamiltonian_mechanics(["Hamiltonian mechanics"])
  c_information_theory(["Information theory"])
  c_ising_model(["Ising model"])
  c_markov_chain_monte_carlo(["Markov chain Monte Carlo MCMC"])
  c_maximum_entropy_principle(["Maximum entropy principle"])
  c_phase_transitions(["Phase transitions"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_superconductivity(["Superconductivity"])
  c_atomic_hypothesis_confirmed --> c_statistical_mechanics
  c_blackbody_radiation --> c_bose_einstein_statistics
  c_boltzmann_entropy --> c_arrow_of_time
  c_boltzmann_entropy --> c_blackbody_radiation
  c_boltzmann_entropy --> c_statistical_mechanics
  c_boltzmann_equation --> c_boltzmann_h_theorem
  c_boltzmann_h_theorem --> c_arrow_of_time
  c_boltzmann_h_theorem --> c_boltzmann_entropy
  c_bose_einstein_statistics --> c_bose_einstein_condensation
  c_ergodic_hypothesis --> c_eigenstate_thermalization
  c_gibbs_ensembles --> c_bose_einstein_statistics
  c_gibbs_ensembles --> c_fermi_dirac_statistics
  c_gibbs_ensembles --> c_monte_carlo_method
  c_kinetic_theory_of_gases --> c_boltzmann_equation
  c_kinetic_theory_of_gases --> c_maxwell_boltzmann_distribution
  c_kinetic_theory_of_gases --> c_statistical_mechanics
  c_maxwell_boltzmann_distribution --> c_boltzmann_equation
  c_maxwell_boltzmann_distribution --> c_boltzmann_h_theorem
  c_maxwell_boltzmann_distribution --> c_gibbs_ensembles
  c_maxwell_boltzmann_distribution --> c_monte_carlo_method
  c_monte_carlo_method --> c_statistical_mechanics
  c_statistical_mechanics --> c_eigenstate_thermalization
  c_blackbody_radiation --> c_quantum_mechanics
  c_boltzmann_entropy --> c_information_theory
  c_bose_einstein_condensation --> c_phase_transitions
  c_bose_einstein_condensation --> c_quantum_information
  c_bose_einstein_condensation --> c_superconductivity
  c_bose_einstein_statistics --> c_superconductivity
  c_brownian_motion --> c_atomic_hypothesis_confirmed
  c_brownian_motion --> c_statistical_mechanics
  c_chemical_potential --> c_bose_einstein_condensation
  c_chemical_potential --> c_fermi_dirac_statistics
  c_eigenstate_thermalization --> c_quantum_information
  c_fermi_dirac_statistics --> c_superconductivity
  c_gibbs_ensembles --> c_ising_model
  c_gibbs_ensembles --> c_maximum_entropy_principle
  c_hamiltonian_mechanics --> c_ergodic_hypothesis
  c_hamiltonian_mechanics --> c_statistical_mechanics
  c_ising_model --> c_monte_carlo_method
  c_kinetic_theory_of_gases --> c_brownian_motion
  c_markov_chain_monte_carlo --> c_statistical_mechanics
  c_maximum_entropy_principle --> c_statistical_mechanics
  c_monte_carlo_method --> c_markov_chain_monte_carlo
  c_probability_theory --> c_boltzmann_entropy
  c_probability_theory --> c_kinetic_theory_of_gases
  c_probability_theory --> c_monte_carlo_method
  c_probability_theory --> c_statistical_mechanics
  c_quantum_mechanics --> c_eigenstate_thermalization
  c_quantum_mechanics --> c_fermi_dirac_statistics
  c_statistical_mechanics --> c_information_theory
  c_statistical_mechanics --> c_phase_transitions
  c_statistical_mechanics --> c_quantum_mechanics
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_arrow_of_time,c_atomic_hypothesis_confirmed,c_blackbody_radiation,c_boltzmann_entropy,c_boltzmann_equation,c_boltzmann_h_theorem,c_bose_einstein_condensation,c_bose_einstein_statistics,c_eigenstate_thermalization,c_ergodic_hypothesis,c_fermi_dirac_statistics,c_gibbs_ensembles,c_kinetic_theory_of_gases,c_maxwell_boltzmann_distribution,c_monte_carlo_method,c_statistical_mechanics here
  class c_brownian_motion,c_chemical_potential,c_hamiltonian_mechanics,c_information_theory,c_ising_model,c_markov_chain_monte_carlo,c_maximum_entropy_principle,c_phase_transitions,c_probability_theory,c_quantum_information,c_quantum_mechanics,c_superconductivity ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [From Eternity to Here: The Quest for the Ultimate Theory of Time](https://openlibrary.org/works/OL5752308W) — Carroll | 2010 | popular | popular-book | [The arrow of time and the reversibility paradox](arrow-of-time.md) |
| 2 | [Thermal Physics](https://openlibrary.org/works/OL2922153W) — Kittel and Kroemer | 1980 | undergrad | textbook | [Blackbody radiation and Planck's law](blackbody-radiation.md), [Bose-Einstein statistics](bose-einstein-statistics.md), [Fermi-Dirac statistics](fermi-dirac-statistics.md) |
| 3 | ✅ [Boltzmann's Entropy and Time's Arrow](https://doi.org/10.1063/1.881363) — Lebowitz | 1993 | undergrad | survey | [The arrow of time and the reversibility paradox](arrow-of-time.md) |
| 4 | [An Introduction to Thermal Physics](https://openlibrary.org/isbn/9780201380279) — Schroeder | 2000 | undergrad | textbook | [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md), [Boltzmann entropy S = k log W](boltzmann-entropy.md) |
| 5 | ✅ [Lectures on Statistical Physics](https://www.damtp.cam.ac.uk/user/tong/statphys.html) — Tong | 2012 | undergrad | lecture-notes | [Gibbs ensembles and the partition function](gibbs-ensembles.md), [Statistical mechanics](statistical-mechanics.md), [Bose-Einstein condensation](bose-einstein-condensation.md) |
| 6 | [Statistical Mechanics](https://openlibrary.org/works/OL1624664W) — Pathria | 1972 | grad | textbook | [Gibbs ensembles and the partition function](gibbs-ensembles.md), [Statistical mechanics](statistical-mechanics.md) |
| 7 | Monte Carlo Methods in Statistical Physics — Newman and Barkema | 1999 | grad | textbook | [Monte Carlo simulation (Metropolis algorithm)](monte-carlo-method.md) |
| 8 | Monte Carlo Statistical Methods (2nd edition) — Robert and Casella | 2004 | grad | textbook | [Monte Carlo simulation (Metropolis algorithm)](monte-carlo-method.md) |
| 9 | ✅ [Statistical Physics of Particles](https://openlibrary.org/works/OL8332705W) — Kardar | 2007 | grad | textbook | [Boltzmann H-theorem](boltzmann-h-theorem.md), [Ergodic hypothesis and ergodic theory](ergodic-hypothesis.md) |
| 10 | ✅ [Lectures on Kinetic Theory](https://www.damtp.cam.ac.uk/user/tong/kinetic.html) — Tong | 2012 | grad | lecture-notes | [Kinetic theory of gases](kinetic-theory-of-gases.md), [Boltzmann transport equation](boltzmann-equation.md) |
| 11 | ✅ [Translation of Ludwig Boltzmann's 1877 paper "On the Relationship between the Second Fundamental Theorem of the Mechanical Theory of Heat and Probability Calculations Regarding the Conditions for Thermal Equilibrium"](https://doi.org/10.3390/e17041971) — Sharp and Matschinsky | 2015 | grad | historical-text | [Boltzmann entropy S = k log W](boltzmann-entropy.md) |
| 12 | ✅ [Illustrations of the dynamical theory of gases. Part I. On the motions and collisions of perfectly elastic spheres](https://doi.org/10.1080/14786446008642818) — Maxwell | 1860 | research | paper | [Kinetic theory of gases](kinetic-theory-of-gases.md), [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md) |
| 13 | ⚠️ Weitere Studien uber das Warmegleichgewicht unter Gasmolekulen — Boltzmann | 1872 | research | paper | [Boltzmann H-theorem](boltzmann-h-theorem.md), [Boltzmann transport equation](boltzmann-equation.md) |
| 14 | Uber die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Warmetheorie und der Wahrscheinlichkeitsrechnung respektive den Satzen uber das Warmegleichgewicht — Boltzmann | 1877 | research | paper | [Boltzmann entropy S = k log W](boltzmann-entropy.md) |
| 15 | ✅ [Ueber das Gesetz der Energieverteilung im Normalspectrum](https://doi.org/10.1002/andp.19013090310) — Planck | 1901 | research | paper | [Blackbody radiation and Planck's law](blackbody-radiation.md) |
| 16 | ✅ [Elementary Principles in Statistical Mechanics](https://archive.org/details/elementaryprinci00gibbuoft) — Gibbs | 1902 | research | historical-text | [Gibbs ensembles and the partition function](gibbs-ensembles.md), [Statistical mechanics](statistical-mechanics.md) |
| 17 | ✅ [Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen](https://doi.org/10.1002/andp.19053220806) — Einstein | 1905 | research | paper | [Experimental proof that atoms exist (Perrin)](atomic-hypothesis-confirmed.md) |
| 18 | ✅ [Mouvement brownien et grandeurs moleculaires](https://doi.org/10.1051/radium:01909006012035300) — Perrin | 1909 | research | paper | [Experimental proof that atoms exist (Perrin)](atomic-hypothesis-confirmed.md) |
| 19 | ✅ [Plancks Gesetz und Lichtquantenhypothese](https://doi.org/10.1007/BF01327326) — Bose | 1924 | research | paper | [Bose-Einstein statistics](bose-einstein-statistics.md) |
| 20 | ⚠️ Quantentheorie des einatomigen idealen Gases. Zweite Abhandlung — Einstein | 1925 | research | paper | [Bose-Einstein condensation](bose-einstein-condensation.md) |
| 21 | ✅ [Zur Quantelung des idealen einatomigen Gases](https://doi.org/10.1007/BF01400221) — Fermi | 1926 | research | paper | [Fermi-Dirac statistics](fermi-dirac-statistics.md) |
| 22 | ✅ [Proof of the ergodic theorem](https://doi.org/10.1073/pnas.17.12.656) — Birkhoff | 1931 | research | paper | [Ergodic hypothesis and ergodic theory](ergodic-hypothesis.md) |
| 23 | ✅ [The Monte Carlo Method](https://doi.org/10.1080/01621459.1949.10483310) — Metropolis and Ulam | 1949 | research | paper | [Monte Carlo simulation (Metropolis algorithm)](monte-carlo-method.md) |
| 24 | ✅ [Equation of State Calculations by Fast Computing Machines](https://doi.org/10.1063/1.1699114) — Metropolis et al. | 1953 | research | paper | [Monte Carlo simulation (Metropolis algorithm)](monte-carlo-method.md) |
| 25 | ✅ [Quantum statistical mechanics in a closed system](https://doi.org/10.1103/PhysRevA.43.2046) — Deutsch | 1991 | research | paper | [Eigenstate thermalization hypothesis](eigenstate-thermalization.md) |
| 26 | ✅ [Chaos and quantum thermalization](https://doi.org/10.1103/PhysRevE.50.888) — Srednicki | 1994 | research | paper | [Eigenstate thermalization hypothesis](eigenstate-thermalization.md) |
| 27 | ✅ [Observation of Bose-Einstein Condensation in a Dilute Atomic Vapor](https://doi.org/10.1126/science.269.5221.198) — Anderson et al. | 1995 | research | paper | [Bose-Einstein condensation](bose-einstein-condensation.md) |
| 28 | ✅ [Thermalization and its mechanism for generic isolated quantum systems](https://doi.org/10.1038/nature06838) — Rigol et al. | 2008 | research | paper | [Eigenstate thermalization hypothesis](eigenstate-thermalization.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Kinetic theory of gases](kinetic-theory-of-gases.md) | theory | 1860 | ★★☆☆☆ | settled | 2 | 5 |
| [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md) | law | 1860 | ★★☆☆☆ | settled | 2 | 3 |
| [Boltzmann H-theorem](boltzmann-h-theorem.md) | theorem | 1872 | ★★★★☆ | settled | 2 | 7 |
| [Boltzmann transport equation](boltzmann-equation.md) | law | 1872 | ★★★★☆ | active-research | 2 | 6 |
| [The arrow of time and the reversibility paradox](arrow-of-time.md) | problem | 1876 | ★★☆☆☆ | open-problem | 2 | 7 |
| [Boltzmann entropy S = k log W](boltzmann-entropy.md) | law | 1877 | ★★☆☆☆ | settled | 3 | 6 |
| [Blackbody radiation and Planck's law](blackbody-radiation.md) | discovery | 1901 | ★★★☆☆ | settled | 2 | 3 |
| [Gibbs ensembles and the partition function](gibbs-ensembles.md) | technique | 1902 | ★★★☆☆ | settled | 3 | 2 |
| [Statistical mechanics](statistical-mechanics.md) | framework | 1902 | ★★★☆☆ | settled | 3 | 21 |
| [Experimental proof that atoms exist (Perrin)](atomic-hypothesis-confirmed.md) | experiment | 1909 | ★☆☆☆☆ | settled | 2 | 2 |
| [Bose-Einstein condensation](bose-einstein-condensation.md) | discovery | 1924 | ★★★☆☆ | settled | 3 | 3 |
| [Bose-Einstein statistics](bose-einstein-statistics.md) | law | 1924 | ★★★☆☆ | settled | 2 | 4 |
| [Fermi-Dirac statistics](fermi-dirac-statistics.md) | law | 1926 | ★★★☆☆ | settled | 2 | 3 |
| [Ergodic hypothesis and ergodic theory](ergodic-hypothesis.md) | theorem | 1931 | ★★★★☆ | active-research | 2 | 4 |
| [Monte Carlo simulation (Metropolis algorithm)](monte-carlo-method.md) | technique | 1953 | ★★★☆☆ | settled | 4 | 8 |
| [Eigenstate thermalization hypothesis](eigenstate-thermalization.md) | theory | 1991 | ★★★★★ | active-research | 3 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
