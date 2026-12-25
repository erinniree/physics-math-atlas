# Quantum matter and topological phases

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Quantum matter and topological phases

New states of matter classified by topology rather than symmetry: the quantum Hall effects, topological insulators, graphene and exotic particles called anyons, a hot frontier of modern physics.

16 concepts · 37 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_topological_phases["Topological phases of matter"]
  c_berry_phase["Berry phase geometric phase"]
  c_quantum_hall_effect["Integer quantum Hall effect"]
  c_topological_order_anyons["Topological order and anyons"]
  c_topological_insulators["Topological insulators"]
  c_kosterlitz_thouless_transition["Berezinskii-Kosterlitz-Thouless transition"]
  c_majorana_kitaev_chain["Majorana zero modes and the Kitaev chain"]
  c_quantum_criticality["Quantum phase transitions and quantum cri…"]
  c_quantum_spin_liquids["Quantum spin liquids"]
  c_twisted_bilayer_moire["Twisted bilayer graphene and moiré materi…"]
  c_fractional_quantum_hall_effect["Fractional quantum Hall effect"]
  c_graphene_2d_materials["Graphene and two-dimensional materials"]
  c_emergence_more_is_different["Emergence ’More is different’"]
  c_weyl_semimetals["Weyl and Dirac semimetals"]
  c_many_body_localization_time_crystals["Many-body localization and time crystals"]
  c_twisted_bilayer_graphene["Magic-angle twisted bilayer graphene"]
  c_aharonov_bohm_effect(["Aharonov-Bohm effect"])
  c_anderson_localization(["Anderson localization"])
  c_antiferromagnetism(["Antiferromagnetism and superexcha…"])
  c_band_theory(["Band theory of solids"])
  c_bloch_theorem(["Bloch’s theorem"])
  c_high_temperature_superconductivity(["High-temperature unconventional s…"])
  c_mott_insulator(["Mott insulators and the Hubbard m…"])
  c_quantum_entanglement(["Quantum entanglement"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_renormalization_group(["Renormalization group"])
  c_topology(["Topology"])
  c_berry_phase --> c_quantum_hall_effect
  c_berry_phase --> c_topological_insulators
  c_berry_phase --> c_topological_phases
  c_berry_phase --> c_weyl_semimetals
  c_emergence_more_is_different --> c_fractional_quantum_hall_effect
  c_emergence_more_is_different --> c_topological_order_anyons
  c_fractional_quantum_hall_effect --> c_majorana_kitaev_chain
  c_fractional_quantum_hall_effect --> c_topological_order_anyons
  c_graphene_2d_materials --> c_topological_insulators
  c_graphene_2d_materials --> c_twisted_bilayer_moire
  c_kosterlitz_thouless_transition --> c_topological_phases
  c_majorana_kitaev_chain --> c_topological_order_anyons
  c_quantum_hall_effect --> c_berry_phase
  c_quantum_hall_effect --> c_fractional_quantum_hall_effect
  c_quantum_hall_effect --> c_topological_insulators
  c_quantum_hall_effect --> c_topological_phases
  c_quantum_spin_liquids --> c_topological_order_anyons
  c_topological_insulators --> c_majorana_kitaev_chain
  c_topological_insulators --> c_weyl_semimetals
  c_topological_order_anyons --> c_majorana_kitaev_chain
  c_topological_order_anyons --> c_quantum_spin_liquids
  c_topological_phases --> c_majorana_kitaev_chain
  c_topological_phases --> c_topological_insulators
  c_topological_phases --> c_topological_order_anyons
  c_topological_phases --> c_weyl_semimetals
  c_twisted_bilayer_moire --> c_fractional_quantum_hall_effect
  c_weyl_semimetals --> c_topological_phases
  c_aharonov_bohm_effect --> c_berry_phase
  c_aharonov_bohm_effect --> c_topological_phases
  c_anderson_localization --> c_many_body_localization_time_crystals
  c_anderson_localization --> c_quantum_hall_effect
  c_antiferromagnetism --> c_quantum_spin_liquids
  c_antiferromagnetism --> c_topological_phases
  c_band_theory --> c_graphene_2d_materials
  c_band_theory --> c_quantum_hall_effect
  c_band_theory --> c_topological_insulators
  c_band_theory --> c_topological_phases
  c_band_theory --> c_twisted_bilayer_graphene
  c_band_theory --> c_twisted_bilayer_moire
  c_band_theory --> c_weyl_semimetals
  c_bloch_theorem --> c_berry_phase
  c_bloch_theorem --> c_topological_insulators
  c_high_temperature_superconductivity --> c_quantum_criticality
  c_high_temperature_superconductivity --> c_quantum_spin_liquids
  c_high_temperature_superconductivity --> c_twisted_bilayer_moire
  c_kosterlitz_thouless_transition --> c_renormalization_group
  c_majorana_kitaev_chain --> c_quantum_information
  c_many_body_localization_time_crystals --> c_quantum_information
  c_mott_insulator --> c_quantum_spin_liquids
  c_mott_insulator --> c_twisted_bilayer_moire
  c_quantum_criticality --> c_high_temperature_superconductivity
  c_quantum_entanglement --> c_many_body_localization_time_crystals
  c_quantum_entanglement --> c_quantum_spin_liquids
  c_quantum_entanglement --> c_topological_order_anyons
  c_quantum_mechanics --> c_berry_phase
  c_quantum_mechanics --> c_fractional_quantum_hall_effect
  c_quantum_mechanics --> c_quantum_hall_effect
  c_quantum_spin_liquids --> c_high_temperature_superconductivity
  c_renormalization_group --> c_kosterlitz_thouless_transition
  c_renormalization_group --> c_quantum_criticality
  c_topological_order_anyons --> c_quantum_information
  c_topology --> c_kosterlitz_thouless_transition
  c_topology --> c_topological_order_anyons
  c_topology --> c_topological_phases
  c_twisted_bilayer_moire --> c_high_temperature_superconductivity
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_berry_phase,c_emergence_more_is_different,c_fractional_quantum_hall_effect,c_graphene_2d_materials,c_kosterlitz_thouless_transition,c_majorana_kitaev_chain,c_many_body_localization_time_crystals,c_quantum_criticality,c_quantum_hall_effect,c_quantum_spin_liquids,c_topological_insulators,c_topological_order_anyons,c_topological_phases,c_twisted_bilayer_graphene,c_twisted_bilayer_moire,c_weyl_semimetals here
  class c_aharonov_bohm_effect,c_anderson_localization,c_antiferromagnetism,c_band_theory,c_bloch_theorem,c_high_temperature_superconductivity,c_mott_insulator,c_quantum_entanglement,c_quantum_information,c_quantum_mechanics,c_renormalization_group,c_topology ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [More Is Different](https://doi.org/10.1126/science.177.4047.393) — Anderson | 1972 | popular | paper | [Emergence: 'More is different'](emergence-more-is-different.md) |
| 2 | [A Different Universe: Reinventing Physics from the Bottom Down](https://openlibrary.org/isbn/9780465038282) — Laughlin | 2005 | popular | popular-book | [Emergence: 'More is different'](emergence-more-is-different.md) |
| 3 | ✅ [The Nobel Prize in Physics 2016 (Thouless, Haldane, Kosterlitz): popular and scientific background](https://www.nobelprize.org/prizes/physics/2016/summary/) — Physics | 2016 | popular | encyclopedia | [Berezinskii-Kosterlitz-Thouless transition](kosterlitz-thouless-transition.md), [Topological phases of matter](topological-phases.md) |
| 4 | ✅ [Quantum criticality](https://doi.org/10.1038/nature03279) — Coleman and Schofield | 2005 | undergrad | survey | [Quantum phase transitions and quantum criticality](quantum-criticality.md) |
| 5 | ✅ [Nobel Lecture: Random walk to graphene](https://doi.org/10.1103/RevModPhys.83.851) — Geim | 2011 | undergrad | survey | [Graphene and two-dimensional materials](graphene-2d-materials.md) |
| 6 | [Principles of Condensed Matter Physics](https://openlibrary.org/isbn/9780521794503) — Chaikin and Lubensky | 1995 | grad | textbook | [Berezinskii-Kosterlitz-Thouless transition](kosterlitz-thouless-transition.md) |
| 7 | ✅ [Electric Field Effect in Atomically Thin Carbon Films](https://doi.org/10.1126/science.1102896) — Novoselov et al. | 2004 | grad | paper | [Graphene and two-dimensional materials](graphene-2d-materials.md) |
| 8 | [Statistical Physics of Fields](https://openlibrary.org/works/OL8332704W) — Kardar | 2007 | grad | textbook | [Berezinskii-Kosterlitz-Thouless transition](kosterlitz-thouless-transition.md) |
| 9 | ✅ [Non-Abelian anyons and topological quantum computation](https://doi.org/10.1103/RevModPhys.80.1083) — Nayak et al. | 2008 | grad | survey | [Topological order and anyons](topological-order-anyons.md), [Majorana zero modes and the Kitaev chain](majorana-kitaev-chain.md) |
| 10 | ✅ [The electronic properties of graphene](https://doi.org/10.1103/RevModPhys.81.109) — Castro Neto et al. | 2009 | grad | survey | [Graphene and two-dimensional materials](graphene-2d-materials.md) |
| 11 | ✅ [Colloquium: Topological insulators](https://doi.org/10.1103/RevModPhys.82.3045) — Hasan and Kane | 2010 | grad | survey | [Topological phases of matter](topological-phases.md), [Topological insulators](topological-insulators.md) |
| 12 | ✅ [Spin liquids in frustrated magnets](https://doi.org/10.1038/nature08917) — Balents | 2010 | grad | survey | [Quantum spin liquids](quantum-spin-liquids.md) |
| 13 | ⚠️ [Topological Insulators and Topological Superconductors](https://openlibrary.org/isbn/9780691151755) — Bernevig and Hughes | 2013 | grad | textbook | [Topological phases of matter](topological-phases.md), [Berry phase (geometric phase)](berry-phase.md), [Majorana zero modes and the Kitaev chain](majorana-kitaev-chain.md) |
| 14 | ✅ [A Short Course on Topological Insulators: Band-structure topology and edge states in one and two dimensions](https://arxiv.org/abs/1509.02295) — Asbóth et al. | 2016 | grad | lecture-notes | [Topological insulators](topological-insulators.md) |
| 15 | ✅ [Lectures on the Quantum Hall Effect](https://www.damtp.cam.ac.uk/user/tong/qhe.html) — Tong | 2016 | grad | lecture-notes | [Integer quantum Hall effect](quantum-hall-effect.md), [Fractional quantum Hall effect](fractional-quantum-hall-effect.md) |
| 16 | ✅ [Colloquium: Many-body localization, thermalization, and entanglement](https://doi.org/10.1103/RevModPhys.91.021001) — Abanin et al. | 2019 | grad | survey | [Many-body localization and time crystals](many-body-localization-time-crystals.md) |
| 17 | ⚠️ [Modern Condensed Matter Physics](https://openlibrary.org/isbn/9781107137394) — Girvin and Yang | 2019 | grad | textbook | [Integer quantum Hall effect](quantum-hall-effect.md) |
| 18 | ✅ [Modern Quantum Mechanics (3rd ed.)](https://doi.org/10.1017/9781108587280) — Sakurai and Napolitano | 2020 | grad | textbook | [Berry phase (geometric phase)](berry-phase.md) |
| 19 | ✅ [Ordering, metastability and phase transitions in two-dimensional systems](https://doi.org/10.1088/0022-3719/6/7/010) — Kosterlitz and Thouless | 1973 | research | paper | [Berezinskii-Kosterlitz-Thouless transition](kosterlitz-thouless-transition.md) |
| 20 | ✅ [Resonating valence bonds: A new kind of insulator?](https://doi.org/10.1016/0025-5408%2873%2990167-0) — Anderson | 1973 | research | paper | [Quantum spin liquids](quantum-spin-liquids.md) |
| 21 | ✅ [New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall Resistance](https://doi.org/10.1103/PhysRevLett.45.494) — Klitzing et al. | 1980 | research | paper | [Integer quantum Hall effect](quantum-hall-effect.md) |
| 22 | ✅ [Quantized Hall Conductance in a Two-Dimensional Periodic Potential](https://doi.org/10.1103/PhysRevLett.49.405) — Thouless et al. | 1982 | research | paper | [Integer quantum Hall effect](quantum-hall-effect.md), [Topological phases of matter](topological-phases.md) |
| 23 | ✅ [Two-Dimensional Magnetotransport in the Extreme Quantum Limit](https://doi.org/10.1103/PhysRevLett.48.1559) — Tsui et al. | 1982 | research | paper | [Fractional quantum Hall effect](fractional-quantum-hall-effect.md) |
| 24 | ✅ [Anomalous Quantum Hall Effect: An Incompressible Quantum Fluid with Fractionally Charged Excitations](https://doi.org/10.1103/PhysRevLett.50.1395) — Laughlin | 1983 | research | paper | [Fractional quantum Hall effect](fractional-quantum-hall-effect.md) |
| 25 | ✅ [Quantal phase factors accompanying adiabatic changes](https://doi.org/10.1098/rspa.1984.0023) — Berry | 1984 | research | paper | [Berry phase (geometric phase)](berry-phase.md) |
| 26 | ✅ [Topological orders in rigid states](https://doi.org/10.1142/S0217979290000139) — Wen | 1990 | research | paper | [Topological order and anyons](topological-order-anyons.md) |
| 27 | ⚠️ [Quantum Phase Transitions](https://openlibrary.org/isbn/9781139079464) — Sachdev | 1999 | research | textbook | [Quantum phase transitions and quantum criticality](quantum-criticality.md) |
| 28 | ✅ [Unpaired Majorana fermions in quantum wires](https://doi.org/10.1070/1063-7869/44/10S/S29) — Kitaev | 2001 | research | paper | [Majorana zero modes and the Kitaev chain](majorana-kitaev-chain.md) |
| 29 | ✅ [Fault-tolerant quantum computation by anyons](https://doi.org/10.1016/S0003-4916%2802%2900018-0) — Kitaev | 2003 | research | paper | [Topological order and anyons](topological-order-anyons.md) |
| 30 | ✅ [Quantum Spin Hall Effect in Graphene](https://doi.org/10.1103/PhysRevLett.95.226801) — Kane and Mele | 2005 | research | paper | [Topological insulators](topological-insulators.md) |
| 31 | ✅ [Metal-insulator transition in a weakly interacting many-electron system with localized single-particle states](https://doi.org/10.1016/j.aop.2005.11.014) — Basko et al. | 2006 | research | paper | [Many-body localization and time crystals](many-body-localization-time-crystals.md) |
| 32 | ✅ [Quantum Spin Hall Effect and Topological Phase Transition in HgTe Quantum Wells](https://doi.org/10.1126/science.1133734) — Bernevig et al. | 2006 | research | paper | [Topological insulators](topological-insulators.md) |
| 33 | ✅ [Quantum Spin Hall Insulator State in HgTe Quantum Wells](https://doi.org/10.1126/science.1148047) — König et al. | 2007 | research | paper | [Topological insulators](topological-insulators.md) |
| 34 | ✅ [Moiré bands in twisted double-layer graphene](https://doi.org/10.1073/pnas.1108174108) — Bistritzer and MacDonald | 2011 | research | paper | [Magic-angle twisted bilayer graphene](twisted-bilayer-graphene.md), [Twisted bilayer graphene and moiré materials](twisted-bilayer-moire.md) |
| 35 | ✅ [Topological semimetal and Fermi-arc surface states in the electronic structure of pyrochlore iridates](https://doi.org/10.1103/PhysRevB.83.205101) — Wan et al. | 2011 | research | paper | [Weyl and Dirac semimetals](weyl-semimetals.md) |
| 36 | ✅ [Discovery of a Weyl fermion semimetal and topological Fermi arcs](https://doi.org/10.1126/science.aaa9297) — Xu et al. | 2015 | research | paper | [Weyl and Dirac semimetals](weyl-semimetals.md) |
| 37 | ✅ [Unconventional superconductivity in magic-angle graphene superlattices](https://doi.org/10.1038/nature26160) — Cao et al. | 2018 | research | paper | [Magic-angle twisted bilayer graphene](twisted-bilayer-graphene.md), [Twisted bilayer graphene and moiré materials](twisted-bilayer-moire.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Emergence: 'More is different'](emergence-more-is-different.md) | framework | 1972 | ★☆☆☆☆ | settled | 2 | 2 |
| [Berezinskii-Kosterlitz-Thouless transition](kosterlitz-thouless-transition.md) | theory | 1973 | ★★★★☆ | settled | 4 | 5 |
| [Quantum spin liquids](quantum-spin-liquids.md) | theory | 1973 | ★★★★★ | open-problem | 2 | 6 |
| [Integer quantum Hall effect](quantum-hall-effect.md) | discovery | 1980 | ★★★★☆ | settled | 4 | 5 |
| [Fractional quantum Hall effect](fractional-quantum-hall-effect.md) | discovery | 1982 | ★★★★☆ | active-research | 3 | 5 |
| [Topological phases of matter](topological-phases.md) | framework | 1982 | ★★★★☆ | active-research | 4 | 17 |
| [Berry phase (geometric phase)](berry-phase.md) | theorem | 1984 | ★★★★☆ | settled | 3 | 10 |
| [Topological order and anyons](topological-order-anyons.md) | theory | 1990 | ★★★★★ | active-research | 3 | 13 |
| [Quantum phase transitions and quantum criticality](quantum-criticality.md) | theory | 1999 | ★★★★★ | active-research | 2 | 3 |
| [Majorana zero modes and the Kitaev chain](majorana-kitaev-chain.md) | theory | 2001 | ★★★★★ | active-research | 3 | 8 |
| [Graphene and two-dimensional materials](graphene-2d-materials.md) | discovery | 2004 | ★★★☆☆ | active-research | 3 | 6 |
| [Topological insulators](topological-insulators.md) | discovery | 2005 | ★★★★☆ | active-research | 5 | 15 |
| [Many-body localization and time crystals](many-body-localization-time-crystals.md) | theory | 2006 | ★★★★★ | active-research | 2 | 4 |
| [Magic-angle twisted bilayer graphene](twisted-bilayer-graphene.md) | discovery | 2011 | ★★★★☆ | active-research | 2 | 3 |
| [Weyl and Dirac semimetals](weyl-semimetals.md) | discovery | 2011 | ★★★★☆ | active-research | 2 | 5 |
| [Twisted bilayer graphene and moiré materials](twisted-bilayer-moire.md) | discovery | 2018 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
