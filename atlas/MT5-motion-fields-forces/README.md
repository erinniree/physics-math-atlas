# Motion, fields and forces (classical physics)

[Atlas index](../README.md) › Motion, fields and forces (classical physics)

> **The question:** Why do things move the way they do, and how do forces act across space?

Classical physics explains the everyday world: falling apples, planets, pendulums, flowing water, magnets, electric currents and light. It starts with Galileo and Newton's laws of motion and gravity, is recast in the elegant energy-based language of Lagrange and Hamilton, and reaches a high point in Maxwell's equations, which show that light is a wave of electric and magnetic fields. These theories still run engineering today, and their mathematical form became the template for quantum and relativistic physics.

8 topics · 84 concepts · 127 MUST works · 208 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_birth_of_mechanics["The birth of mechanics<br/>9 concepts"]
  t_analytical_mechanics["Analytical mechanics<br/>10 concepts"]
  t_celestial_mechanics["Celestial mechanics<br/>6 concepts"]
  t_continuum_and_fluid_mechanics["Fluids and continuous materials<br/>12 concepts"]
  t_electricity_and_magnetism_discovery["Discovering electricity and magnetism<br/>7 concepts"]
  t_field_theory_and_maxwell["Fields and Maxwell’s equations<br/>12 concepts"]
  t_optics_and_light["Optics and light<br/>19 concepts"]
  t_waves_and_radiation["Waves and radiation<br/>9 concepts"]
  t_electricity_and_magnetism_discovery -->|10| t_field_theory_and_maxwell
  t_waves_and_radiation -->|10| t_optics_and_light
  t_field_theory_and_maxwell -->|8| t_waves_and_radiation
  t_analytical_mechanics -->|6| t_celestial_mechanics
  t_birth_of_mechanics -->|6| t_analytical_mechanics
  t_birth_of_mechanics -->|6| t_continuum_and_fluid_mechanics
  t_optics_and_light -->|5| t_waves_and_radiation
  t_birth_of_mechanics -->|4| t_celestial_mechanics
  t_field_theory_and_maxwell -->|4| t_optics_and_light
  t_birth_of_mechanics -->|2| t_waves_and_radiation
  t_continuum_and_fluid_mechanics -->|2| t_field_theory_and_maxwell
  t_analytical_mechanics -->|1| t_birth_of_mechanics
  t_analytical_mechanics -->|1| t_continuum_and_fluid_mechanics
  t_birth_of_mechanics -->|1| t_electricity_and_magnetism_discovery
  t_birth_of_mechanics -->|1| t_field_theory_and_maxwell
  t_birth_of_mechanics -->|1| t_optics_and_light
  t_continuum_and_fluid_mechanics -->|1| t_analytical_mechanics
  t_continuum_and_fluid_mechanics -->|1| t_birth_of_mechanics
  t_continuum_and_fluid_mechanics -->|1| t_optics_and_light
  t_electricity_and_magnetism_discovery -->|1| t_birth_of_mechanics
  t_electricity_and_magnetism_discovery -->|1| t_waves_and_radiation
  t_optics_and_light -->|1| t_analytical_mechanics
  t_optics_and_light -->|1| t_field_theory_and_maxwell
  t_waves_and_radiation -->|1| t_field_theory_and_maxwell
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT0_origins(["Origins ancient to early-modern"])
  style x_MT0_origins fill:#f6f6f6,stroke:#8c6d31,stroke-dasharray:4 3
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT0_origins -.->|16| t_birth_of_mechanics
  t_analytical_mechanics -.->|14| x_MT7_quantum_world
  t_field_theory_and_maxwell -.->|14| x_MT7_quantum_world
  t_optics_and_light -.->|12| x_MT7_quantum_world
  t_waves_and_radiation -.->|12| x_MT7_quantum_world
  t_birth_of_mechanics -.->|12| x_MT8_spacetime_cosmos
  t_field_theory_and_maxwell -.->|10| x_MT8_spacetime_cosmos
  x_MT7_quantum_world -.->|8| t_optics_and_light
  t_birth_of_mechanics -.->|8| x_MT0_origins
  x_MT3_change_continuity -.->|7| t_continuum_and_fluid_mechanics
  t_celestial_mechanics -.->|7| x_MT3_change_continuity
  t_analytical_mechanics -.->|6| x_MT8_spacetime_cosmos
  t_birth_of_mechanics -.->|5| x_MT6_energy_heat_many_bodies
  t_birth_of_mechanics -.->|5| x_MT7_quantum_world
  x_MT3_change_continuity -.->|4| t_analytical_mechanics
  x_MT3_change_continuity -.->|4| t_field_theory_and_maxwell
  x_MT8_spacetime_cosmos -.->|4| t_birth_of_mechanics
  t_birth_of_mechanics -.->|4| x_MT3_change_continuity
  t_continuum_and_fluid_mechanics -.->|4| x_MT3_change_continuity
  t_analytical_mechanics -.->|4| x_MT6_energy_heat_many_bodies
  t_waves_and_radiation -.->|4| x_MT8_spacetime_cosmos
  x_MT3_change_continuity -.->|3| t_birth_of_mechanics
  x_MT3_change_continuity -.->|3| t_celestial_mechanics
  x_MT3_change_continuity -.->|3| t_waves_and_radiation
  x_MT6_energy_heat_many_bodies -.->|3| t_optics_and_light
  x_MT7_quantum_world -.->|3| t_field_theory_and_maxwell
  t_analytical_mechanics -.->|3| x_MT3_change_continuity
  t_waves_and_radiation -.->|3| x_MT6_energy_heat_many_bodies
  t_birth_of_mechanics -.->|3| x_MT9_big_picture
  x_MT0_origins -.->|2| t_optics_and_light
  style t_birth_of_mechanics fill:#ffebd8,stroke:#ff7f0e
  style t_analytical_mechanics fill:#ffebd8,stroke:#ff7f0e
  style t_celestial_mechanics fill:#ffebd8,stroke:#ff7f0e
  style t_continuum_and_fluid_mechanics fill:#ffebd8,stroke:#ff7f0e
  style t_electricity_and_magnetism_discovery fill:#ffebd8,stroke:#ff7f0e
  style t_field_theory_and_maxwell fill:#ffebd8,stroke:#ff7f0e
  style t_optics_and_light fill:#ffebd8,stroke:#ff7f0e
  style t_waves_and_radiation fill:#ffebd8,stroke:#ff7f0e
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [The birth of mechanics](birth-of-mechanics/README.md) | From Aristotle's ideas about motion to Galileo's experiments, Kepler's planetary laws and Newton's laws of motion and universal gravitation: the first successful mathematical theory of nature. | 9 | 16 |
| [Analytical mechanics](analytical-mechanics/README.md) | Lagrange and Hamilton rewrote Newton's mechanics in terms of energy and a 'principle of least action'. Noether then showed that every symmetry gives a conservation law. This form of mechanics became the gateway to quantum physics. | 10 | 13 |
| [Celestial mechanics](celestial-mechanics/README.md) | Predicting the motions of planets, moons and comets with Newton's laws, including the triumph of predicting Neptune from the wobbles of Uranus and the deep problem of the stability of the solar system. | 6 | 11 |
| [Fluids and continuous materials](continuum-and-fluid-mechanics/README.md) | How water, air and elastic solids move and deform: Bernoulli and Euler's fluid equations, the Navier-Stokes equations, boundary layers and turbulence, still one of the great unsolved problems of classical physics. | 12 | 16 |
| [Discovering electricity and magnetism](electricity-and-magnetism-discovery/README.md) | The experiments that revealed electric charge, current and magnetism, and the link between them: Gilbert, Coulomb, Volta, Oersted, Ampere and Faraday's discovery of electromagnetic induction. | 7 | 11 |
| [Fields and Maxwell's equations](field-theory-and-maxwell/README.md) | Faraday's idea of a field filling space, made precise by Maxwell's equations, which unify electricity, magnetism and light. The field concept became central to all of modern physics. | 12 | 22 |
| [Optics and light](optics-and-light/README.md) | How light reflects, bends and interferes: from Ibn al-Haytham and Newton to Young's double slit and Fresnel's waves, and on to modern photonics, holography and optical fibres. | 19 | 34 |
| [Waves and radiation](waves-and-radiation/README.md) | Electromagnetic waves, radiation from moving charges, Hertz's radio waves and the failed search for the ether that set the stage for relativity. | 9 | 15 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [The quantum world](../MT7-quantum-world/README.md) | 11 | 60 |
| [Change and continuity](../MT3-change-continuity/README.md) | 24 | 21 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 6 | 37 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 20 | 8 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 7 | 17 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 6 | 6 |
| [Space and shape](../MT2-space-shape/README.md) | 6 | 5 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 5 | 2 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 2 | 1 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
