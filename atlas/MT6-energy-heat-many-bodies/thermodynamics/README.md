# Thermodynamics

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Thermodynamics

The laws of energy and heat: energy is conserved, entropy never decreases, and no engine can be perfect. Born from the steam engine, they apply to everything from stars to living cells.

11 concepts · 13 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_entropy["Entropy"]
  c_thermodynamics_laws["The laws of thermodynamics"]
  c_second_law_of_thermodynamics["Second law of thermodynamics"]
  c_thermodynamic_potentials["Free energy and thermodynamic potentials"]
  c_conservation_of_energy["Conservation of energy and the mechanical…"]
  c_carnot_cycle["Carnot cycle and the Carnot limit on effi…"]
  c_chemical_potential["Chemical potential"]
  c_third_law_of_thermodynamics["Third law of thermodynamics Nernst heat t…"]
  c_absolute_temperature["Absolute Kelvin temperature"]
  c_first_law_of_thermodynamics["First law of thermodynamics"]
  c_gibbs_phase_rule["Gibbs phase rule"]
  c_arrow_of_time(["The arrow of time and the reversi…"])
  c_atoms_and_heat_unification(["Heat is motion the unification of…"])
  c_black_hole_thermodynamics(["Black-hole thermodynamics and ent…"])
  c_boltzmann_entropy(["Boltzmann entropy S = k log W"])
  c_bose_einstein_condensation(["Bose-Einstein condensation"])
  c_conservation_laws(["Conservation of momentum, energy…"])
  c_emergent_gravity(["Gravity as emergent thermodynamics"])
  c_fluctuation_theorems(["Fluctuation theorems Jarzynski an…"])
  c_maximum_entropy_principle(["Maximum entropy principle"])
  c_newtonian_mechanics(["Newton’s laws of motion"])
  c_planck_quantum_hypothesis(["Planck’s quantum hypothesis"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_absolute_temperature --> c_third_law_of_thermodynamics
  c_carnot_cycle --> c_absolute_temperature
  c_carnot_cycle --> c_entropy
  c_carnot_cycle --> c_second_law_of_thermodynamics
  c_chemical_potential --> c_gibbs_phase_rule
  c_conservation_of_energy --> c_carnot_cycle
  c_conservation_of_energy --> c_first_law_of_thermodynamics
  c_entropy --> c_thermodynamic_potentials
  c_entropy --> c_third_law_of_thermodynamics
  c_first_law_of_thermodynamics --> c_second_law_of_thermodynamics
  c_first_law_of_thermodynamics --> c_thermodynamic_potentials
  c_second_law_of_thermodynamics --> c_entropy
  c_thermodynamic_potentials --> c_chemical_potential
  c_thermodynamics_laws --> c_entropy
  c_thermodynamics_laws --> c_thermodynamic_potentials
  c_absolute_temperature --> c_statistical_mechanics
  c_atoms_and_heat_unification --> c_entropy
  c_chemical_potential --> c_bose_einstein_condensation
  c_conservation_laws --> c_thermodynamics_laws
  c_conservation_of_energy --> c_conservation_laws
  c_entropy --> c_black_hole_thermodynamics
  c_entropy --> c_boltzmann_entropy
  c_entropy --> c_emergent_gravity
  c_entropy --> c_maximum_entropy_principle
  c_entropy --> c_planck_quantum_hypothesis
  c_maximum_entropy_principle --> c_entropy
  c_newtonian_mechanics --> c_conservation_of_energy
  c_newtonian_mechanics --> c_thermodynamics_laws
  c_second_law_of_thermodynamics --> c_arrow_of_time
  c_second_law_of_thermodynamics --> c_boltzmann_entropy
  c_second_law_of_thermodynamics --> c_fluctuation_theorems
  c_thermodynamic_potentials --> c_fluctuation_theorems
  c_thermodynamics_laws --> c_atoms_and_heat_unification
  c_thermodynamics_laws --> c_black_hole_thermodynamics
  c_thermodynamics_laws --> c_emergent_gravity
  c_thermodynamics_laws --> c_planck_quantum_hypothesis
  c_thermodynamics_laws --> c_statistical_mechanics
  c_third_law_of_thermodynamics --> c_bose_einstein_condensation
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_absolute_temperature,c_carnot_cycle,c_chemical_potential,c_conservation_of_energy,c_entropy,c_first_law_of_thermodynamics,c_gibbs_phase_rule,c_second_law_of_thermodynamics,c_thermodynamic_potentials,c_thermodynamics_laws,c_third_law_of_thermodynamics here
  class c_arrow_of_time,c_atoms_and_heat_unification,c_black_hole_thermodynamics,c_boltzmann_entropy,c_bose_einstein_condensation,c_conservation_laws,c_emergent_gravity,c_fluctuation_theorems,c_maximum_entropy_principle,c_newtonian_mechanics,c_planck_quantum_hypothesis,c_statistical_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [The Laws of Thermodynamics: A Very Short Introduction](https://openlibrary.org/works/OL15588367W) — Atkins | 2010 | popular | popular-book | [The laws of thermodynamics](thermodynamics-laws.md), [Third law of thermodynamics (Nernst heat theorem)](third-law-of-thermodynamics.md) |
| 2 | ✅ [The Most Misunderstood Concept in Physics](https://www.youtube.com/watch?v=DxL2HoqLbyA) — Veritasium (Muller | 2023 | popular | video | [Carnot cycle and the Carnot limit on efficiency](carnot-cycle.md), [Second law of thermodynamics](second-law-of-thermodynamics.md), [Entropy](entropy.md) |
| 3 | ✅ [On the mechanical equivalent of heat](https://doi.org/10.1098/rstl.1850.0004) — Joule | 1850 | undergrad | historical-text | [Conservation of energy and the mechanical equivalent of heat](conservation-of-energy.md) |
| 4 | [Thermodynamics and an Introduction to Thermostatistics](https://openlibrary.org/works/OL5476988W) — Callen | 1985 | undergrad | textbook | [Second law of thermodynamics](second-law-of-thermodynamics.md), [The laws of thermodynamics](thermodynamics-laws.md), [Free energy and thermodynamic potentials](thermodynamic-potentials.md) |
| 5 | [An Introduction to Thermal Physics](https://openlibrary.org/isbn/9780201380279) — Schroeder | 2000 | undergrad | textbook | [Absolute (Kelvin) temperature](absolute-temperature.md), [First law of thermodynamics](first-law-of-thermodynamics.md), [Chemical potential](chemical-potential.md) |
| 6 | ✅ [Statistical Mechanics: Entropy, Order Parameters, and Complexity](https://sethna.lassp.cornell.edu/statistical_mechanics_entropy_order_parameters_and_complexity) — Sethna | 2006 | undergrad | textbook | [Entropy](entropy.md) |
| 7 | ✅ [Reflexions sur la puissance motrice du feu et sur les machines propres a developper cette puissance](https://www.gutenberg.org/ebooks/78610) — Carnot | 1824 | research | historical-text | [Carnot cycle and the Carnot limit on efficiency](carnot-cycle.md) |
| 8 | ✅ [Uber die Erhaltung der Kraft](https://repositum.tuwien.at/handle/20.500.12708/223063) — Helmholtz | 1847 | research | historical-text | [Conservation of energy and the mechanical equivalent of heat](conservation-of-energy.md) |
| 9 | On an Absolute Thermometric Scale founded on Carnot's Theory of the Motive Power of Heat — Thomson | 1848 | research | paper | [Absolute (Kelvin) temperature](absolute-temperature.md) |
| 10 | ✅ [Ueber die bewegende Kraft der Warme und die Gesetze, welche sich daraus fur die Warmelehre selbst ableiten lassen](https://doi.org/10.1002/andp.18501550306) — Clausius | 1850 | research | paper | [First law of thermodynamics](first-law-of-thermodynamics.md), [Second law of thermodynamics](second-law-of-thermodynamics.md), [The laws of thermodynamics](thermodynamics-laws.md) |
| 11 | ✅ [Ueber verschiedene fur die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Warmetheorie](https://doi.org/10.1002/andp.18652010702) — Clausius | 1865 | research | paper | [Entropy](entropy.md) |
| 12 | ✅ [On the Equilibrium of Heterogeneous Substances](https://archive.org/details/Onequilibriumhe00Gibb) — Gibbs | 1876 | research | historical-text | [Chemical potential](chemical-potential.md), [Free energy and thermodynamic potentials](thermodynamic-potentials.md), [Gibbs phase rule](gibbs-phase-rule.md) |
| 13 | Ueber die Berechnung chemischer Gleichgewichte aus thermischen Messungen — Nernst | 1906 | research | paper | [Third law of thermodynamics (Nernst heat theorem)](third-law-of-thermodynamics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Carnot cycle and the Carnot limit on efficiency](carnot-cycle.md) | theorem | 1824 | ★★☆☆☆ | settled | 2 | 5 |
| [Conservation of energy and the mechanical equivalent of heat](conservation-of-energy.md) | law | 1847 | ★☆☆☆☆ | settled | 2 | 3 |
| [Absolute (Kelvin) temperature](absolute-temperature.md) | structure | 1848 | ★★☆☆☆ | settled | 2 | 2 |
| [First law of thermodynamics](first-law-of-thermodynamics.md) | law | 1850 | ★★☆☆☆ | settled | 2 | 2 |
| [Second law of thermodynamics](second-law-of-thermodynamics.md) | law | 1850 | ★★☆☆☆ | settled | 3 | 5 |
| [The laws of thermodynamics](thermodynamics-laws.md) | law | 1850 | ★★☆☆☆ | settled | 3 | 14 |
| [Entropy](entropy.md) | structure | 1865 | ★★☆☆☆ | settled | 3 | 29 |
| [Chemical potential](chemical-potential.md) | structure | 1876 | ★★★☆☆ | settled | 2 | 2 |
| [Free energy and thermodynamic potentials](thermodynamic-potentials.md) | technique | 1876 | ★★★☆☆ | settled | 2 | 2 |
| [Gibbs phase rule](gibbs-phase-rule.md) | theorem | 1876 | ★★★☆☆ | settled | 1 | 1 |
| [Third law of thermodynamics (Nernst heat theorem)](third-law-of-thermodynamics.md) | law | 1906 | ★★★☆☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
