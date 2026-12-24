# Origins: ancient to early-modern

[Atlas index](../README.md) › Origins: ancient to early-modern

> **The question:** Where did mathematics and physics begin?

Long before universities and journals, people in Babylon, Egypt, Greece, China, India, the Islamic world and medieval Europe counted, measured land, tracked the sky and argued about why things move. This part of the atlas follows those first ideas: place-value numbers and zero, the first proofs, the geometry of Euclid, Archimedes' clever handling of the infinite, algebra, astronomy and the first theories of motion, up to the scientific revolution around 1700. Almost every later idea in the atlas has a root here.

2 topics · 69 concepts · 105 MUST works · 122 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_premodern_mathematics["Mathematics before 1700<br/>46 concepts"]
  t_premodern_natural_philosophy["Natural philosophy and astronomy before 1700<br/>23 concepts"]
  t_premodern_mathematics -->|5| t_premodern_natural_philosophy
  t_premodern_natural_philosophy -->|2| t_premodern_mathematics
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT4_chance_information_computation(["Chance, information and computation"])
  style x_MT4_chance_information_computation fill:#f6f6f6,stroke:#9467bd,stroke-dasharray:4 3
  t_premodern_mathematics -.->|25| x_MT3_change_continuity
  t_premodern_mathematics -.->|24| x_MT1_number_structure_proof
  t_premodern_natural_philosophy -.->|19| x_MT5_motion_fields_forces
  x_MT5_motion_fields_forces -.->|8| t_premodern_natural_philosophy
  t_premodern_mathematics -.->|8| x_MT2_space_shape
  x_MT2_space_shape -.->|6| t_premodern_mathematics
  t_premodern_natural_philosophy -.->|6| x_MT3_change_continuity
  t_premodern_natural_philosophy -.->|5| x_MT8_spacetime_cosmos
  x_MT1_number_structure_proof -.->|4| t_premodern_mathematics
  x_MT3_change_continuity -.->|4| t_premodern_mathematics
  t_premodern_mathematics -.->|4| x_MT4_chance_information_computation
  x_MT2_space_shape -.->|3| t_premodern_natural_philosophy
  t_premodern_natural_philosophy -.->|2| x_MT1_number_structure_proof
  x_MT8_spacetime_cosmos -.->|1| t_premodern_natural_philosophy
  t_premodern_natural_philosophy -.->|1| x_MT2_space_shape
  t_premodern_mathematics -.->|1| x_MT5_motion_fields_forces
  style t_premodern_mathematics fill:#ede8de,stroke:#8c6d31
  style t_premodern_natural_philosophy fill:#ede8de,stroke:#8c6d31
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Mathematics before 1700](premodern-mathematics/README.md) | Counting systems, place value and zero, the first proofs, Greek geometry, Chinese and Indian algorithms, algebra from the Islamic world, and the Renaissance inventions (symbolic algebra, logarithms, analytic geometry) that set the stage for calculus. | 46 | 79 |
| [Natural philosophy and astronomy before 1700](premodern-natural-philosophy/README.md) | How ancient and medieval thinkers explained the heavens and motion: Aristotle's physics, Ptolemy's astronomy, optics in the Islamic world, medieval theories of impetus, and the scientific revolution of Copernicus, Kepler and Galileo. | 23 | 31 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Change and continuity](../MT3-change-continuity/README.md) | 4 | 31 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 4 | 26 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 8 | 20 |
| [Space and shape](../MT2-space-shape/README.md) | 9 | 9 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 1 | 5 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 0 | 4 |
| [The quantum world](../MT7-quantum-world/README.md) | 0 | 2 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 0 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
