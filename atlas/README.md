# The Physics and Mathematics Atlas: index

916 concepts in 89 topics and 10 meta-themes · 3667 works (papers, books, courses, videos), 1555 of them marked MUST.

**How to read the atlas.** It has three levels. A **meta-theme** is one of the big questions (for example *What is space?*). Each meta-theme holds **topics** (for example *Non-Euclidean geometry*), and each topic holds **concepts**: single ideas, theorems or discoveries, each with a plain explanation, why it matters, what it builds on, what it leads to, and what to read or watch (MUST first, then SHOULD).

- [Reading list: every MUST item, easiest first](READING-LIST.md)
- [Interactive graph (open in a browser; works offline)](../docs/index.html)
- Data for your own tools: [graph.json](../data/graph.json), [graph.graphml](../data/graph.graphml), [concepts.csv](../data/concepts.csv), [resources.csv](../data/resources.csv)

## Map of the meta-themes

Each line joins two meta-themes; its number counts the prerequisite or leads-to links between their concepts. Thick bundles show where the big questions depend on each other.

```mermaid
flowchart LR
  m_MT0_origins["Origins ancient to early-modern<br/>69 concepts"]
  m_MT1_number_structure_proof["Number, structure and proof<br/>125 concepts"]
  m_MT2_space_shape["Space and shape<br/>76 concepts"]
  m_MT3_change_continuity["Change and continuity<br/>90 concepts"]
  m_MT4_chance_information_computation["Chance, information and computation<br/>80 concepts"]
  m_MT5_motion_fields_forces["Motion, fields and forces classical physics<br/>84 concepts"]
  m_MT6_energy_heat_many_bodies["Energy, heat and many bodies<br/>105 concepts"]
  m_MT7_quantum_world["The quantum world<br/>139 concepts"]
  m_MT8_spacetime_cosmos["Spacetime and the cosmos<br/>117 concepts"]
  m_MT9_big_picture["The big picture unifications, open problems and…<br/>31 concepts"]
  m_MT7_quantum_world ---|91| m_MT8_spacetime_cosmos
  m_MT7_quantum_world ---|88| m_MT6_energy_heat_many_bodies
  m_MT5_motion_fields_forces ---|71| m_MT7_quantum_world
  m_MT1_number_structure_proof ---|65| m_MT2_space_shape
  m_MT4_chance_information_computation ---|54| m_MT6_energy_heat_many_bodies
  m_MT1_number_structure_proof ---|51| m_MT4_chance_information_computation
  m_MT1_number_structure_proof ---|48| m_MT3_change_continuity
  m_MT3_change_continuity ---|45| m_MT5_motion_fields_forces
  m_MT5_motion_fields_forces ---|43| m_MT8_spacetime_cosmos
  m_MT1_number_structure_proof ---|39| m_MT7_quantum_world
  m_MT0_origins ---|35| m_MT3_change_continuity
  m_MT0_origins ---|30| m_MT1_number_structure_proof
  m_MT1_number_structure_proof ---|30| m_MT9_big_picture
  m_MT3_change_continuity ---|29| m_MT2_space_shape
  m_MT3_change_continuity ---|29| m_MT4_chance_information_computation
  m_MT0_origins ---|28| m_MT5_motion_fields_forces
  m_MT2_space_shape ---|27| m_MT8_spacetime_cosmos
  m_MT9_big_picture ---|25| m_MT8_spacetime_cosmos
  m_MT7_quantum_world ---|24| m_MT9_big_picture
  m_MT5_motion_fields_forces ---|24| m_MT6_energy_heat_many_bodies
  m_MT6_energy_heat_many_bodies ---|22| m_MT8_spacetime_cosmos
  m_MT3_change_continuity ---|19| m_MT6_energy_heat_many_bodies
  m_MT4_chance_information_computation ---|19| m_MT7_quantum_world
  m_MT2_space_shape ---|18| m_MT9_big_picture
  m_MT0_origins ---|18| m_MT2_space_shape
  m_MT3_change_continuity ---|16| m_MT7_quantum_world
  m_MT1_number_structure_proof ---|15| m_MT8_spacetime_cosmos
  m_MT3_change_continuity ---|14| m_MT8_spacetime_cosmos
  m_MT2_space_shape ---|14| m_MT7_quantum_world
  m_MT5_motion_fields_forces ---|12| m_MT9_big_picture
  m_MT2_space_shape ---|11| m_MT6_energy_heat_many_bodies
  m_MT6_energy_heat_many_bodies ---|11| m_MT9_big_picture
  m_MT2_space_shape ---|11| m_MT5_motion_fields_forces
  m_MT3_change_continuity ---|8| m_MT9_big_picture
  m_MT1_number_structure_proof ---|7| m_MT5_motion_fields_forces
  m_MT0_origins ---|6| m_MT8_spacetime_cosmos
  m_MT4_chance_information_computation ---|5| m_MT9_big_picture
  m_MT2_space_shape ---|4| m_MT4_chance_information_computation
  m_MT0_origins ---|4| m_MT4_chance_information_computation
  m_MT4_chance_information_computation ---|3| m_MT5_motion_fields_forces
  m_MT0_origins ---|2| m_MT7_quantum_world
  m_MT1_number_structure_proof ---|2| m_MT6_energy_heat_many_bodies
  m_MT0_origins ---|2| m_MT6_energy_heat_many_bodies
  style m_MT0_origins fill:#ede8de,stroke:#8c6d31,stroke-width:2px
  style m_MT1_number_structure_proof fill:#dbe9f3,stroke:#1f77b4,stroke-width:2px
  style m_MT2_space_shape fill:#ddf0dd,stroke:#2ca02c,stroke-width:2px
  style m_MT3_change_continuity fill:#f8dcdd,stroke:#d62728,stroke-width:2px
  style m_MT4_chance_information_computation fill:#eee7f4,stroke:#9467bd,stroke-width:2px
  style m_MT5_motion_fields_forces fill:#ffebd8,stroke:#ff7f0e,stroke-width:2px
  style m_MT6_energy_heat_many_bodies fill:#fbe9f5,stroke:#e377c2,stroke-width:2px
  style m_MT7_quantum_world fill:#daf5f7,stroke:#17becf,stroke-width:2px
  style m_MT8_spacetime_cosmos fill:#f4f4dc,stroke:#bcbd22,stroke-width:2px
  style m_MT9_big_picture fill:#ebebeb,stroke:#7f7f7f,stroke-width:2px
```

## Meta-themes

| Meta-theme | The question it answers | Topics | Concepts | MUST works |
|---|---|---|---|---|
| [Origins: ancient to early-modern](MT0-origins/README.md) | Where did mathematics and physics begin? | 2 | 69 | 105 |
| [Number, structure and proof](MT1-number-structure-proof/README.md) | What are numbers and structures, and how can we be certain of anything about them? | 15 | 125 | 236 |
| [Space and shape](MT2-space-shape/README.md) | What is space, what shapes can exist, and what stays the same when you bend them? | 9 | 76 | 131 |
| [Change and continuity](MT3-change-continuity/README.md) | How do we describe things that change smoothly, and what do equations of change predict? | 10 | 90 | 149 |
| [Chance, information and computation](MT4-chance-information-computation/README.md) | How do we reason under uncertainty, count possibilities, and what can be computed? | 10 | 80 | 165 |
| [Motion, fields and forces (classical physics)](MT5-motion-fields-forces/README.md) | Why do things move the way they do, and how do forces act across space? | 8 | 84 | 127 |
| [Energy, heat and many bodies](MT6-energy-heat-many-bodies/README.md) | How does order and disorder emerge when huge numbers of particles act together? | 8 | 105 | 188 |
| [The quantum world](MT7-quantum-world/README.md) | What is matter made of at the smallest scales, and why is it so strange? | 12 | 139 | 278 |
| [Spacetime and the cosmos](MT8-spacetime-cosmos/README.md) | What are space, time and gravity, and how did the universe begin and evolve? | 12 | 117 | 217 |
| [The big picture: unifications, open problems and method](MT9-big-picture/README.md) | How do the pieces fit together, what is still unknown, and how do mathematicians and physicists actually work? | 3 | 31 | 59 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
