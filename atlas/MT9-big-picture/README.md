# The big picture: unifications, open problems and method

[Atlas index](../README.md) › The big picture: unifications, open problems and method

> **The question:** How do the pieces fit together, what is still unknown, and how do mathematicians and physicists actually work?

This top layer steps back from single ideas. It collects the great unifications (when two things that looked different turned out to be one), the famous lists of open problems that steered whole eras (Hilbert's 23 problems, the Clay Millennium Prizes), and the debates about method and meaning: why mathematics describes nature so well, what makes a good proof or a good theory, and how science changes. Read it to see the whole map at once.

3 topics · 31 concepts · 59 MUST works · 112 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_open_problems["Open problems that defined eras<br/>6 concepts"]
  t_unifications["The great unifications<br/>14 concepts"]
  t_philosophy_and_method["Philosophy, method and how the fields work<br/>11 concepts"]
  t_philosophy_and_method -->|4| t_unifications
  t_unifications -->|3| t_philosophy_and_method
  t_open_problems -->|2| t_unifications
  t_unifications -->|2| t_open_problems
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  t_unifications -.->|14| x_MT8_spacetime_cosmos
  x_MT1_number_structure_proof -.->|10| t_unifications
  t_unifications -.->|10| x_MT7_quantum_world
  x_MT2_space_shape -.->|8| t_unifications
  x_MT1_number_structure_proof -.->|7| t_open_problems
  x_MT1_number_structure_proof -.->|7| t_philosophy_and_method
  x_MT7_quantum_world -.->|7| t_unifications
  x_MT7_quantum_world -.->|6| t_open_problems
  t_unifications -.->|6| x_MT5_motion_fields_forces
  x_MT5_motion_fields_forces -.->|5| t_unifications
  x_MT6_energy_heat_many_bodies -.->|4| t_unifications
  t_unifications -.->|4| x_MT2_space_shape
  t_unifications -.->|4| x_MT6_energy_heat_many_bodies
  t_open_problems -.->|4| x_MT8_spacetime_cosmos
  x_MT2_space_shape -.->|3| t_open_problems
  t_unifications -.->|3| x_MT1_number_structure_proof
  t_philosophy_and_method -.->|3| x_MT8_spacetime_cosmos
  x_MT2_space_shape -.->|2| t_philosophy_and_method
  x_MT6_energy_heat_many_bodies -.->|2| t_open_problems
  x_MT8_spacetime_cosmos -.->|2| t_philosophy_and_method
  t_philosophy_and_method -.->|2| x_MT1_number_structure_proof
  x_MT5_motion_fields_forces -.->|1| t_open_problems
  x_MT8_spacetime_cosmos -.->|1| t_open_problems
  x_MT8_spacetime_cosmos -.->|1| t_unifications
  t_open_problems -.->|1| x_MT1_number_structure_proof
  t_open_problems -.->|1| x_MT2_space_shape
  t_philosophy_and_method -.->|1| x_MT6_energy_heat_many_bodies
  t_open_problems -.->|1| x_MT7_quantum_world
  style t_open_problems fill:#ebebeb,stroke:#7f7f7f
  style t_unifications fill:#ebebeb,stroke:#7f7f7f
  style t_philosophy_and_method fill:#ebebeb,stroke:#7f7f7f
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Open problems that defined eras](open-problems/README.md) | The great problem lists (Hilbert's 23 problems, Smale's problems, the Clay Millennium Prize Problems) and the big unsolved questions of physics, with what has and has not been solved. | 6 | 12 |
| [The great unifications](unifications/README.md) | Moments when two separate areas turned out to be one: Newton's heavens and earth, Maxwell's electricity, magnetism and light, Einstein's space and time, electroweak theory, and the Langlands programme in mathematics. | 14 | 30 |
| [Philosophy, method and how the fields work](philosophy-and-method/README.md) | How mathematicians and physicists actually think and work: why mathematics describes nature, what makes a proof or theory good, how science changes, and famous essays and reference maps of the whole field. | 11 | 18 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 24 | 6 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 4 | 21 |
| [The quantum world](../MT7-quantum-world/README.md) | 13 | 11 |
| [Space and shape](../MT2-space-shape/README.md) | 13 | 5 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 6 | 6 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 6 | 5 |
| [Change and continuity](../MT3-change-continuity/README.md) | 6 | 2 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 5 | 0 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
