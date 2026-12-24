# Energy, heat and many bodies

[Atlas index](../README.md) › Energy, heat and many bodies

> **The question:** How does order and disorder emerge when huge numbers of particles act together?

A glass of water holds more molecules than there are stars in the visible universe, yet it obeys simple laws. This meta-theme explains how: thermodynamics (energy, heat and the ever-growing entropy), statistical mechanics (how averages over countless particles give those laws), phase transitions such as boiling and magnetism, and condensed matter physics, which explains metals, semiconductors, superconductors and new quantum materials. Its big lesson is emergence: whole new behaviour appears when many simple parts interact.

8 topics · 105 concepts · 188 MUST works · 264 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_thermodynamics["Thermodynamics<br/>11 concepts"]
  t_kinetic_theory_and_statistical_mechanics["Statistical mechanics<br/>16 concepts"]
  t_phase_transitions_and_critical_phenomena["Phase transitions and the renormalisation g…<br/>16 concepts"]
  t_nonequilibrium_and_complex_systems["Non-equilibrium and complex systems<br/>14 concepts"]
  t_crystals_and_electrons["Crystals and electrons in solids<br/>13 concepts"]
  t_magnetism_and_superconductivity["Magnetism, superconductivity and superfluids<br/>13 concepts"]
  t_quantum_matter_and_topology["Quantum matter and topological phases<br/>16 concepts"]
  t_soft_matter_and_materials["Soft matter and materials<br/>6 concepts"]
  t_crystals_and_electrons -->|18| t_quantum_matter_and_topology
  t_magnetism_and_superconductivity -->|11| t_quantum_matter_and_topology
  t_crystals_and_electrons -->|9| t_magnetism_and_superconductivity
  t_thermodynamics -->|9| t_kinetic_theory_and_statistical_mechanics
  t_phase_transitions_and_critical_phenomena -->|8| t_nonequilibrium_and_complex_systems
  t_kinetic_theory_and_statistical_mechanics -->|7| t_phase_transitions_and_critical_phenomena
  t_phase_transitions_and_critical_phenomena -->|6| t_quantum_matter_and_topology
  t_kinetic_theory_and_statistical_mechanics -->|5| t_magnetism_and_superconductivity
  t_kinetic_theory_and_statistical_mechanics -->|5| t_nonequilibrium_and_complex_systems
  t_phase_transitions_and_critical_phenomena -->|5| t_soft_matter_and_materials
  t_thermodynamics -->|4| t_nonequilibrium_and_complex_systems
  t_kinetic_theory_and_statistical_mechanics -->|3| t_crystals_and_electrons
  t_kinetic_theory_and_statistical_mechanics -->|3| t_soft_matter_and_materials
  t_magnetism_and_superconductivity -->|3| t_phase_transitions_and_critical_phenomena
  t_quantum_matter_and_topology -->|3| t_magnetism_and_superconductivity
  t_crystals_and_electrons -->|2| t_soft_matter_and_materials
  t_kinetic_theory_and_statistical_mechanics -->|2| t_quantum_matter_and_topology
  t_phase_transitions_and_critical_phenomena -->|2| t_magnetism_and_superconductivity
  t_thermodynamics -->|2| t_phase_transitions_and_critical_phenomena
  t_magnetism_and_superconductivity -->|1| t_crystals_and_electrons
  t_nonequilibrium_and_complex_systems -->|1| t_magnetism_and_superconductivity
  t_nonequilibrium_and_complex_systems -->|1| t_quantum_matter_and_topology
  t_phase_transitions_and_critical_phenomena -->|1| t_kinetic_theory_and_statistical_mechanics
  t_quantum_matter_and_topology -->|1| t_crystals_and_electrons
  t_quantum_matter_and_topology -->|1| t_phase_transitions_and_critical_phenomena
  t_soft_matter_and_materials -->|1| t_phase_transitions_and_critical_phenomena
  t_thermodynamics -->|1| t_soft_matter_and_materials
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT4_chance_information_computation(["Chance, information and computation"])
  style x_MT4_chance_information_computation fill:#f6f6f6,stroke:#9467bd,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT4_chance_information_computation -.->|18| t_kinetic_theory_and_statistical_mechanics
  x_MT7_quantum_world -.->|16| t_crystals_and_electrons
  x_MT7_quantum_world -.->|12| t_quantum_matter_and_topology
  t_kinetic_theory_and_statistical_mechanics -.->|11| x_MT7_quantum_world
  t_magnetism_and_superconductivity -.->|11| x_MT7_quantum_world
  x_MT7_quantum_world -.->|10| t_magnetism_and_superconductivity
  t_thermodynamics -.->|10| x_MT8_spacetime_cosmos
  x_MT4_chance_information_computation -.->|8| t_nonequilibrium_and_complex_systems
  t_kinetic_theory_and_statistical_mechanics -.->|8| x_MT4_chance_information_computation
  x_MT4_chance_information_computation -.->|7| t_phase_transitions_and_critical_phenomena
  x_MT5_motion_fields_forces -.->|5| t_kinetic_theory_and_statistical_mechanics
  x_MT7_quantum_world -.->|5| t_phase_transitions_and_critical_phenomena
  t_thermodynamics -.->|5| x_MT7_quantum_world
  t_kinetic_theory_and_statistical_mechanics -.->|5| x_MT8_spacetime_cosmos
  x_MT3_change_continuity -.->|4| t_kinetic_theory_and_statistical_mechanics
  x_MT5_motion_fields_forces -.->|4| t_thermodynamics
  t_phase_transitions_and_critical_phenomena -.->|4| x_MT7_quantum_world
  t_quantum_matter_and_topology -.->|4| x_MT7_quantum_world
  x_MT3_change_continuity -.->|3| t_phase_transitions_and_critical_phenomena
  x_MT4_chance_information_computation -.->|3| t_thermodynamics
  x_MT5_motion_fields_forces -.->|3| t_crystals_and_electrons
  x_MT7_quantum_world -.->|3| t_kinetic_theory_and_statistical_mechanics
  t_kinetic_theory_and_statistical_mechanics -.->|3| x_MT3_change_continuity
  t_nonequilibrium_and_complex_systems -.->|3| x_MT4_chance_information_computation
  t_thermodynamics -.->|3| x_MT4_chance_information_computation
  t_nonequilibrium_and_complex_systems -.->|3| x_MT7_quantum_world
  t_phase_transitions_and_critical_phenomena -.->|3| x_MT8_spacetime_cosmos
  t_phase_transitions_and_critical_phenomena -.->|3| x_MT9_big_picture
  x_MT3_change_continuity -.->|2| t_crystals_and_electrons
  x_MT3_change_continuity -.->|2| t_nonequilibrium_and_complex_systems
  style t_thermodynamics fill:#fbe9f5,stroke:#e377c2
  style t_kinetic_theory_and_statistical_mechanics fill:#fbe9f5,stroke:#e377c2
  style t_phase_transitions_and_critical_phenomena fill:#fbe9f5,stroke:#e377c2
  style t_nonequilibrium_and_complex_systems fill:#fbe9f5,stroke:#e377c2
  style t_crystals_and_electrons fill:#fbe9f5,stroke:#e377c2
  style t_magnetism_and_superconductivity fill:#fbe9f5,stroke:#e377c2
  style t_quantum_matter_and_topology fill:#fbe9f5,stroke:#e377c2
  style t_soft_matter_and_materials fill:#fbe9f5,stroke:#e377c2
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Thermodynamics](thermodynamics/README.md) | The laws of energy and heat: energy is conserved, entropy never decreases, and no engine can be perfect. Born from the steam engine, they apply to everything from stars to living cells. | 11 | 13 |
| [Statistical mechanics](kinetic-theory-and-statistical-mechanics/README.md) | Explaining heat and entropy as the behaviour of vast numbers of atoms. Maxwell, Boltzmann and Gibbs turned thermodynamics into probability, and Einstein's work on Brownian motion proved atoms are real. | 16 | 28 |
| [Phase transitions and the renormalisation group](phase-transitions-and-critical-phenomena/README.md) | Why water boils and magnets lose their magnetism at a sharp temperature, and why very different systems behave identically near such points. Wilson's renormalisation group explained this universality. | 16 | 27 |
| [Non-equilibrium and complex systems](nonequilibrium-and-complex-systems/README.md) | Systems driven away from balance, such as living things, glasses, networks and avalanches. Includes the thermodynamics of information, fluctuation theorems, spin glasses and network science. | 14 | 28 |
| [Crystals and electrons in solids](crystals-and-electrons/README.md) | X-rays revealed that solids are ordered crystals; quantum mechanics then explained why some conduct electricity and others do not (band theory). This led to semiconductors, the transistor and all of electronics. | 13 | 31 |
| [Magnetism, superconductivity and superfluids](magnetism-and-superconductivity/README.md) | Collective quantum states of matter: magnets, superconductors that carry current with zero resistance, and superfluids that flow without friction. Explaining them took decades and inspired ideas used in particle physics. | 13 | 24 |
| [Quantum matter and topological phases](quantum-matter-and-topology/README.md) | New states of matter classified by topology rather than symmetry: the quantum Hall effects, topological insulators, graphene and exotic particles called anyons, a hot frontier of modern physics. | 16 | 37 |
| [Soft matter and materials](soft-matter-and-materials/README.md) | Liquid crystals, polymers, gels and the computational methods (such as density functional theory) used to predict real materials from first principles. | 6 | 15 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [The quantum world](../MT7-quantum-world/README.md) | 48 | 40 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 38 | 16 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 17 | 7 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 3 | 19 |
| [Change and continuity](../MT3-change-continuity/README.md) | 14 | 5 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 5 | 6 |
| [Space and shape](../MT2-space-shape/README.md) | 10 | 1 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 2 | 0 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 2 | 0 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
