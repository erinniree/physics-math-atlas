# Magnetism, superconductivity and superfluids

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Magnetism, superconductivity and superfluids

Collective quantum states of matter: magnets, superconductors that carry current with zero resistance, and superfluids that flow without friction. Explaining them took decades and inspired ideas used in particle physics.

13 concepts · 24 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_superconductivity["Superconductivity"]
  c_bcs_theory["BCS theory of superconductivity"]
  c_high_temperature_superconductivity["High-temperature unconventional supercond…"]
  c_ferromagnetism_exchange["Ferromagnetism and the exchange interacti…"]
  c_ginzburg_landau_theory["Ginzburg-Landau theory and vortices"]
  c_superfluidity["Superfluidity"]
  c_antiferromagnetism["Antiferromagnetism and superexchange"]
  c_josephson_effect["Josephson effect"]
  c_meissner_effect_london_theory["Meissner effect and London theory"]
  c_kondo_effect["Kondo effect"]
  c_spintronics_gmr["Giant magnetoresistance and spintronics"]
  c_macroscopic_quantum_circuits["Macroscopic quantum tunnelling and superc…"]
  c_macroscopic_quantum_tunnelling["Macroscopic quantum tunnelling in circuits"]
  c_band_theory(["Band theory of solids"])
  c_higgs_mechanism(["Higgs mechanism"])
  c_kosterlitz_thouless_transition(["Berezinskii-Kosterlitz-Thouless t…"])
  c_lattice_vibrations_phonons(["Lattice vibrations and phonons"])
  c_mott_insulator(["Mott insulators and the Hubbard m…"])
  c_phase_transitions(["Phase transitions"])
  c_quantum_criticality(["Quantum phase transitions and qua…"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_quantum_spin_liquids(["Quantum spin liquids"])
  c_quasiparticles_fermi_liquid(["Quasiparticles and Landau Fermi-l…"])
  c_spontaneous_symmetry_breaking(["Spontaneous symmetry breaking"])
  c_antiferromagnetism --> c_high_temperature_superconductivity
  c_antiferromagnetism --> c_spintronics_gmr
  c_bcs_theory --> c_josephson_effect
  c_bcs_theory --> c_superfluidity
  c_ferromagnetism_exchange --> c_antiferromagnetism
  c_ferromagnetism_exchange --> c_kondo_effect
  c_ferromagnetism_exchange --> c_spintronics_gmr
  c_ginzburg_landau_theory --> c_bcs_theory
  c_josephson_effect --> c_macroscopic_quantum_circuits
  c_meissner_effect_london_theory --> c_bcs_theory
  c_meissner_effect_london_theory --> c_ginzburg_landau_theory
  c_superconductivity --> c_bcs_theory
  c_superconductivity --> c_ginzburg_landau_theory
  c_superconductivity --> c_high_temperature_superconductivity
  c_superconductivity --> c_josephson_effect
  c_superconductivity --> c_macroscopic_quantum_tunnelling
  c_superconductivity --> c_meissner_effect_london_theory
  c_superfluidity --> c_bcs_theory
  c_antiferromagnetism --> c_quantum_spin_liquids
  c_band_theory --> c_spintronics_gmr
  c_band_theory --> c_superconductivity
  c_bcs_theory --> c_higgs_mechanism
  c_bcs_theory --> c_spontaneous_symmetry_breaking
  c_ferromagnetism_exchange --> c_phase_transitions
  c_ferromagnetism_exchange --> c_spontaneous_symmetry_breaking
  c_ginzburg_landau_theory --> c_higgs_mechanism
  c_ginzburg_landau_theory --> c_kosterlitz_thouless_transition
  c_high_temperature_superconductivity --> c_quantum_criticality
  c_high_temperature_superconductivity --> c_quantum_spin_liquids
  c_josephson_effect --> c_quantum_information
  c_kondo_effect --> c_quantum_criticality
  c_lattice_vibrations_phonons --> c_bcs_theory
  c_lattice_vibrations_phonons --> c_superconductivity
  c_lattice_vibrations_phonons --> c_superfluidity
  c_macroscopic_quantum_circuits --> c_quantum_information
  c_macroscopic_quantum_tunnelling --> c_quantum_information
  c_meissner_effect_london_theory --> c_higgs_mechanism
  c_mott_insulator --> c_antiferromagnetism
  c_mott_insulator --> c_high_temperature_superconductivity
  c_phase_transitions --> c_ginzburg_landau_theory
  c_quantum_criticality --> c_high_temperature_superconductivity
  c_quantum_mechanics --> c_ferromagnetism_exchange
  c_quantum_mechanics --> c_josephson_effect
  c_quantum_mechanics --> c_macroscopic_quantum_circuits
  c_quantum_mechanics --> c_macroscopic_quantum_tunnelling
  c_quantum_mechanics --> c_superconductivity
  c_quantum_mechanics --> c_superfluidity
  c_quantum_spin_liquids --> c_high_temperature_superconductivity
  c_quasiparticles_fermi_liquid --> c_bcs_theory
  c_quasiparticles_fermi_liquid --> c_kondo_effect
  c_superconductivity --> c_higgs_mechanism
  c_superconductivity --> c_spontaneous_symmetry_breaking
  c_superfluidity --> c_kosterlitz_thouless_transition
  c_superfluidity --> c_quasiparticles_fermi_liquid
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_antiferromagnetism,c_bcs_theory,c_ferromagnetism_exchange,c_ginzburg_landau_theory,c_high_temperature_superconductivity,c_josephson_effect,c_kondo_effect,c_macroscopic_quantum_circuits,c_macroscopic_quantum_tunnelling,c_meissner_effect_london_theory,c_spintronics_gmr,c_superconductivity,c_superfluidity here
  class c_band_theory,c_higgs_mechanism,c_kosterlitz_thouless_transition,c_lattice_vibrations_phonons,c_mott_insulator,c_phase_transitions,c_quantum_criticality,c_quantum_information,c_quantum_mechanics,c_quantum_spin_liquids,c_quasiparticles_fermi_liquid,c_spontaneous_symmetry_breaking ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The Nobel Prize in Physics 2025 (Clarke, Devoret, Martinis)](https://www.nobelprize.org/prizes/physics/2025/summary/) — Physics | 2025 | popular | encyclopedia | [Macroscopic quantum tunnelling and superconducting circuits](macroscopic-quantum-circuits.md) |
| 2 | [Magnetism in Condensed Matter](https://openlibrary.org/isbn/9780198505921) — Blundell | 2001 | undergrad | textbook | [Ferromagnetism and the exchange interaction](ferromagnetism-exchange.md), [Antiferromagnetism and superexchange](antiferromagnetism.md), [Giant magnetoresistance and spintronics](spintronics-gmr.md) |
| 3 | ✅ [Superconductivity, Superfluids and Condensates](https://openlibrary.org/isbn/9780198507567) — Annett | 2004 | undergrad | textbook | [Superconductivity](superconductivity.md), [Superfluidity](superfluidity.md), [High-temperature (unconventional) superconductivity](high-temperature-superconductivity.md) |
| 4 | [Introduction to Superconductivity](https://openlibrary.org/isbn/9780070648784) — Tinkham | 1975 | grad | textbook | [Superconductivity](superconductivity.md), [Meissner effect and London theory](meissner-effect-london-theory.md), [Ginzburg-Landau theory and vortices](ginzburg-landau-theory.md) |
| 5 | ✅ [Giant Magnetoresistance of (001)Fe/(001)Cr Magnetic Superlattices](https://doi.org/10.1103/PhysRevLett.61.2472) — Baibich et al. | 1988 | grad | paper | [Giant magnetoresistance and spintronics](spintronics-gmr.md) |
| 6 | ✅ [Doping a Mott insulator: Physics of high-temperature superconductivity](https://doi.org/10.1103/RevModPhys.78.17) — Lee et al. | 2006 | grad | survey | [High-temperature (unconventional) superconductivity](high-temperature-superconductivity.md) |
| 7 | [Introduction to Many-Body Physics](https://openlibrary.org/isbn/9781139020916) — Coleman | 2015 | grad | textbook | [Kondo effect](kondo-effect.md) |
| 8 | 🔗 [Further experiments with liquid helium. C. On the change of electric resistance of pure metals at very low temperatures. IV. The resistance of pure mercury at helium temperatures](https://www.nobelprize.org/prizes/physics/1913/summary/) — Kamerlingh Onnes | 1911 | research | paper | [Superconductivity](superconductivity.md) |
| 9 | ✅ [Zur Theorie des Ferromagnetismus](https://doi.org/10.1007/BF01328601) — Heisenberg | 1928 | research | paper | [Ferromagnetism and the exchange interaction](ferromagnetism-exchange.md) |
| 10 | ✅ [Ein neuer Effekt bei Eintritt der Supraleitfähigkeit](https://doi.org/10.1007/BF01504252) — Meissner and Ochsenfeld | 1933 | research | paper | [Meissner effect and London theory](meissner-effect-london-theory.md) |
| 11 | ✅ [The electromagnetic equations of the supraconductor](https://doi.org/10.1098/rspa.1935.0048) — London and London | 1935 | research | paper | [Meissner effect and London theory](meissner-effect-london-theory.md) |
| 12 | ✅ [Viscosity of Liquid Helium below the λ-Point](https://doi.org/10.1038/141074a0) — Kapitza | 1938 | research | paper | [Superfluidity](superfluidity.md) |
| 13 | ✅ [Theory of the Superfluidity of Helium II](https://doi.org/10.1103/PhysRev.60.356) — Landau | 1941 | research | paper | [Superfluidity](superfluidity.md) |
| 14 | ✅ [Propriétés magnétiques des ferrites; ferrimagnétisme et antiferromagnétisme](https://doi.org/10.1051/anphys/194812030137) — Néel | 1948 | research | paper | [Antiferromagnetism and superexchange](antiferromagnetism.md) |
| 15 | On the theory of superconductivity — Ginzburg and Landau | 1950 | research | paper | [Ginzburg-Landau theory and vortices](ginzburg-landau-theory.md) |
| 16 | ✅ [Bound Electron Pairs in a Degenerate Fermi Gas](https://doi.org/10.1103/PhysRev.104.1189) — Cooper | 1956 | research | paper | [BCS theory of superconductivity](bcs-theory.md) |
| 17 | ✅ On the magnetic properties of superconductors of the second group — Abrikosov | 1957 | research | paper | [Ginzburg-Landau theory and vortices](ginzburg-landau-theory.md) |
| 18 | ✅ [Theory of Superconductivity](https://doi.org/10.1103/PhysRev.108.1175) — Bardeen et al. | 1957 | research | paper | [Superconductivity](superconductivity.md), [BCS theory of superconductivity](bcs-theory.md) |
| 19 | ✅ [Possible new effects in superconductive tunnelling](https://doi.org/10.1016/0031-9163%2862%2991369-0) — Josephson | 1962 | research | paper | [Josephson effect](josephson-effect.md) |
| 20 | ✅ [Resistance Minimum in Dilute Magnetic Alloys](https://doi.org/10.1143/PTP.32.37) — Kondo | 1964 | research | paper | [Kondo effect](kondo-effect.md) |
| 21 | ✅ [Energy-Level Quantization in the Zero-Voltage State of a Current-Biased Josephson Junction](https://doi.org/10.1103/PhysRevLett.55.1543) — Martinis et al. | 1985 | research | paper | [Macroscopic quantum tunnelling and superconducting circuits](macroscopic-quantum-circuits.md), [Macroscopic quantum tunnelling in circuits](macroscopic-quantum-tunnelling.md) |
| 22 | ✅ [Measurements of Macroscopic Quantum Tunneling out of the Zero-Voltage State of a Current-Biased Josephson Junction](https://doi.org/10.1103/PhysRevLett.55.1908) — Devoret et al. | 1985 | research | paper | [Macroscopic quantum tunnelling and superconducting circuits](macroscopic-quantum-circuits.md), [Macroscopic quantum tunnelling in circuits](macroscopic-quantum-tunnelling.md) |
| 23 | ✅ [Possible high Tc superconductivity in the Ba-La-Cu-O system](https://doi.org/10.1007/BF01303701) — Bednorz and Müller | 1986 | research | paper | [High-temperature (unconventional) superconductivity](high-temperature-superconductivity.md) |
| 24 | ✅ [Enhanced magnetoresistance in layered magnetic structures with antiferromagnetic interlayer exchange](https://doi.org/10.1103/PhysRevB.39.4828) — Binasch et al. | 1989 | research | paper | [Giant magnetoresistance and spintronics](spintronics-gmr.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Superconductivity](superconductivity.md) | discovery | 1911 | ★★☆☆☆ | active-research | 4 | 17 |
| [Ferromagnetism and the exchange interaction](ferromagnetism-exchange.md) | theory | 1928 | ★★★☆☆ | settled | 2 | 4 |
| [Meissner effect and London theory](meissner-effect-london-theory.md) | discovery | 1933 | ★★★☆☆ | settled | 3 | 1 |
| [Superfluidity](superfluidity.md) | discovery | 1938 | ★★★☆☆ | settled | 3 | 4 |
| [Antiferromagnetism and superexchange](antiferromagnetism.md) | theory | 1948 | ★★★☆☆ | settled | 2 | 3 |
| [Ginzburg-Landau theory and vortices](ginzburg-landau-theory.md) | theory | 1950 | ★★★★☆ | settled | 3 | 2 |
| [BCS theory of superconductivity](bcs-theory.md) | theory | 1957 | ★★★★☆ | settled | 3 | 5 |
| [Josephson effect](josephson-effect.md) | discovery | 1962 | ★★★☆☆ | settled | 2 | 3 |
| [Kondo effect](kondo-effect.md) | discovery | 1964 | ★★★★☆ | settled | 2 | 3 |
| [Macroscopic quantum tunnelling and superconducting circuits](macroscopic-quantum-circuits.md) | experiment | 1985 | ★★★★☆ | active-research | 3 | 1 |
| [Macroscopic quantum tunnelling in circuits](macroscopic-quantum-tunnelling.md) | experiment | 1985 | ★★★★☆ | settled | 2 | 2 |
| [High-temperature (unconventional) superconductivity](high-temperature-superconductivity.md) | discovery | 1986 | ★★★★☆ | open-problem | 3 | 6 |
| [Giant magnetoresistance and spintronics](spintronics-gmr.md) | discovery | 1988 | ★★★☆☆ | settled | 3 | 0 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
