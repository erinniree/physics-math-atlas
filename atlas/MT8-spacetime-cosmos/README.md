# Spacetime and the cosmos

[Atlas index](../README.md) › Spacetime and the cosmos

> **The question:** What are space, time and gravity, and how did the universe begin and evolve?

Einstein showed that space and time form one fabric, spacetime, and that gravity is the bending of that fabric by mass and energy. This meta-theme covers special and general relativity, black holes and gravitational waves, the physics of stars and galaxies, and cosmology: the expanding universe, the Big Bang, the cosmic microwave background, dark matter and dark energy. It ends at the frontier, where physicists try to join gravity and quantum theory through string theory and other approaches.

12 topics · 117 concepts · 217 MUST works · 341 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_special_relativity_topic["Special relativity<br/>7 concepts"]
  t_general_relativity_topic["General relativity<br/>8 concepts"]
  t_black_holes_topic["Black holes<br/>9 concepts"]
  t_gravitational_waves_and_tests["Gravitational waves and tests of gravity<br/>12 concepts"]
  t_mathematical_methods_of_physics["Mathematics in physics<br/>4 concepts"]
  t_symmetry_and_geometry_in_physics["Symmetry and geometry in physics<br/>8 concepts"]
  t_string_theory_topic["String theory and holography<br/>16 concepts"]
  t_quantum_gravity_approaches["Approaches to quantum gravity<br/>9 concepts"]
  t_astronomy_to_astrophysics["From astronomy to astrophysics<br/>7 concepts"]
  t_stars_and_compact_objects["Stars, white dwarfs and neutron stars<br/>9 concepts"]
  t_galaxies_and_dark_matter["Galaxies and dark matter<br/>10 concepts"]
  t_cosmology_topic["Cosmology<br/>18 concepts"]
  t_general_relativity_topic -->|10| t_quantum_gravity_approaches
  t_general_relativity_topic -->|8| t_gravitational_waves_and_tests
  t_black_holes_topic -->|7| t_gravitational_waves_and_tests
  t_black_holes_topic -->|7| t_string_theory_topic
  t_string_theory_topic -->|7| t_quantum_gravity_approaches
  t_galaxies_and_dark_matter -->|6| t_cosmology_topic
  t_general_relativity_topic -->|5| t_black_holes_topic
  t_quantum_gravity_approaches -->|5| t_string_theory_topic
  t_symmetry_and_geometry_in_physics -->|5| t_string_theory_topic
  t_astronomy_to_astrophysics -->|4| t_cosmology_topic
  t_black_holes_topic -->|4| t_quantum_gravity_approaches
  t_cosmology_topic -->|4| t_galaxies_and_dark_matter
  t_general_relativity_topic -->|4| t_cosmology_topic
  t_astronomy_to_astrophysics -->|3| t_stars_and_compact_objects
  t_cosmology_topic -->|3| t_string_theory_topic
  t_mathematical_methods_of_physics -->|3| t_string_theory_topic
  t_mathematical_methods_of_physics -->|3| t_symmetry_and_geometry_in_physics
  t_quantum_gravity_approaches -->|3| t_cosmology_topic
  t_special_relativity_topic -->|3| t_general_relativity_topic
  t_special_relativity_topic -->|3| t_stars_and_compact_objects
  t_stars_and_compact_objects -->|3| t_black_holes_topic
  t_stars_and_compact_objects -->|3| t_gravitational_waves_and_tests
  t_astronomy_to_astrophysics -->|2| t_galaxies_and_dark_matter
  t_black_holes_topic -->|2| t_galaxies_and_dark_matter
  t_cosmology_topic -->|2| t_quantum_gravity_approaches
  t_general_relativity_topic -->|2| t_string_theory_topic
  t_gravitational_waves_and_tests -->|2| t_cosmology_topic
  t_stars_and_compact_objects -->|2| t_cosmology_topic
  t_black_holes_topic -->|1| t_cosmology_topic
  t_black_holes_topic -->|1| t_general_relativity_topic
  t_galaxies_and_dark_matter -->|1| t_stars_and_compact_objects
  t_general_relativity_topic -->|1| t_galaxies_and_dark_matter
  t_general_relativity_topic -->|1| t_stars_and_compact_objects
  t_general_relativity_topic -->|1| t_symmetry_and_geometry_in_physics
  t_gravitational_waves_and_tests -->|1| t_black_holes_topic
  t_gravitational_waves_and_tests -->|1| t_quantum_gravity_approaches
  t_special_relativity_topic -->|1| t_gravitational_waves_and_tests
  t_special_relativity_topic -->|1| t_quantum_gravity_approaches
  t_special_relativity_topic -->|1| t_string_theory_topic
  t_stars_and_compact_objects -->|1| t_astronomy_to_astrophysics
  t_string_theory_topic -->|1| t_black_holes_topic
  t_string_theory_topic -->|1| t_cosmology_topic
  t_symmetry_and_geometry_in_physics -->|1| t_quantum_gravity_approaches
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT7_quantum_world -.->|20| t_string_theory_topic
  x_MT5_motion_fields_forces -.->|12| t_special_relativity_topic
  x_MT7_quantum_world -.->|11| t_stars_and_compact_objects
  x_MT7_quantum_world -.->|10| t_cosmology_topic
  t_special_relativity_topic -.->|10| x_MT7_quantum_world
  x_MT5_motion_fields_forces -.->|9| t_general_relativity_topic
  x_MT1_number_structure_proof -.->|7| t_string_theory_topic
  x_MT7_quantum_world -.->|7| t_quantum_gravity_approaches
  x_MT2_space_shape -.->|6| t_string_theory_topic
  x_MT2_space_shape -.->|5| t_general_relativity_topic
  x_MT2_space_shape -.->|5| t_symmetry_and_geometry_in_physics
  x_MT5_motion_fields_forces -.->|5| t_galaxies_and_dark_matter
  x_MT6_energy_heat_many_bodies -.->|5| t_quantum_gravity_approaches
  x_MT7_quantum_world -.->|5| t_symmetry_and_geometry_in_physics
  x_MT5_motion_fields_forces -.->|4| t_symmetry_and_geometry_in_physics
  x_MT6_energy_heat_many_bodies -.->|4| t_string_theory_topic
  x_MT7_quantum_world -.->|4| t_gravitational_waves_and_tests
  x_MT9_big_picture -.->|4| t_quantum_gravity_approaches
  x_MT9_big_picture -.->|4| t_special_relativity_topic
  t_symmetry_and_geometry_in_physics -.->|4| x_MT7_quantum_world
  x_MT6_energy_heat_many_bodies -.->|3| t_black_holes_topic
  x_MT6_energy_heat_many_bodies -.->|3| t_stars_and_compact_objects
  x_MT7_quantum_world -.->|3| t_black_holes_topic
  x_MT9_big_picture -.->|3| t_cosmology_topic
  x_MT9_big_picture -.->|3| t_mathematical_methods_of_physics
  x_MT9_big_picture -.->|3| t_string_theory_topic
  t_symmetry_and_geometry_in_physics -.->|3| x_MT2_space_shape
  t_astronomy_to_astrophysics -.->|3| x_MT5_motion_fields_forces
  t_stars_and_compact_objects -.->|3| x_MT7_quantum_world
  x_MT1_number_structure_proof -.->|2| t_symmetry_and_geometry_in_physics
  style t_special_relativity_topic fill:#f4f4dc,stroke:#bcbd22
  style t_general_relativity_topic fill:#f4f4dc,stroke:#bcbd22
  style t_black_holes_topic fill:#f4f4dc,stroke:#bcbd22
  style t_gravitational_waves_and_tests fill:#f4f4dc,stroke:#bcbd22
  style t_mathematical_methods_of_physics fill:#f4f4dc,stroke:#bcbd22
  style t_symmetry_and_geometry_in_physics fill:#f4f4dc,stroke:#bcbd22
  style t_string_theory_topic fill:#f4f4dc,stroke:#bcbd22
  style t_quantum_gravity_approaches fill:#f4f4dc,stroke:#bcbd22
  style t_astronomy_to_astrophysics fill:#f4f4dc,stroke:#bcbd22
  style t_stars_and_compact_objects fill:#f4f4dc,stroke:#bcbd22
  style t_galaxies_and_dark_matter fill:#f4f4dc,stroke:#bcbd22
  style t_cosmology_topic fill:#f4f4dc,stroke:#bcbd22
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Special relativity](special-relativity-topic/README.md) | Einstein's 1905 theory: the speed of light is the same for everyone, so time and space depend on motion, and mass is a form of energy (E = mc squared). Minkowski recast it as four-dimensional spacetime. | 7 | 13 |
| [General relativity](general-relativity-topic/README.md) | Einstein's 1915 theory of gravity as curved spacetime, its equations, its classic tests (Mercury's orbit, bending of starlight) and its everyday use in GPS. | 8 | 17 |
| [Black holes](black-holes-topic/README.md) | Regions where gravity is so strong that nothing escapes. From Schwarzschild's solution to the singularity theorems, Hawking radiation, the information paradox and the first images by the Event Horizon Telescope. | 9 | 22 |
| [Gravitational waves and tests of gravity](gravitational-waves-and-tests/README.md) | Ripples in spacetime predicted in 1916 and detected by LIGO in 2015, plus the precision experiments that keep testing Einstein's theory. | 12 | 25 |
| [Mathematics in physics](mathematical-methods-of-physics/README.md) | The mathematical tools physics runs on and the physics that inspired new mathematics, together with the question of why mathematics is so unreasonably effective at describing nature. | 4 | 9 |
| [Symmetry and geometry in physics](symmetry-and-geometry-in-physics/README.md) | Fibre bundles, instantons, topological quantum field theory and knot invariants: places where geometry and physics turned out to be the same subject. | 8 | 16 |
| [String theory and holography](string-theory-topic/README.md) | The proposal that particles are tiny vibrating strings, with extra dimensions and dualities, and the holographic principle (AdS/CFT), which says some theories of gravity are equivalent to theories without gravity on a boundary. | 16 | 31 |
| [Approaches to quantum gravity](quantum-gravity-approaches/README.md) | Attempts to combine general relativity and quantum theory, including loop quantum gravity and other routes, and the critiques and open questions that keep the field lively. | 9 | 18 |
| [From astronomy to astrophysics](astronomy-to-astrophysics/README.md) | How astronomy moved from mapping the sky to understanding it physically: telescopes, spectra of stars, distances to stars and galaxies, and the classification of stars. | 7 | 13 |
| [Stars, white dwarfs and neutron stars](stars-and-compact-objects/README.md) | How stars shine, how they make the chemical elements, and what they leave behind when they die: white dwarfs, neutron stars and pulsars. | 9 | 15 |
| [Galaxies and dark matter](galaxies-and-dark-matter/README.md) | Galaxies spin too fast for their visible matter: the evidence for invisible dark matter, and what galaxies tell us about the structure of the universe. | 10 | 21 |
| [Cosmology](cosmology-topic/README.md) | The history of the universe as a whole: expansion, the Big Bang, the cosmic microwave background, inflation, dark energy and the open tensions in the standard cosmological model. | 18 | 30 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [The quantum world](../MT7-quantum-world/README.md) | 67 | 24 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 37 | 6 |
| [Space and shape](../MT2-space-shape/README.md) | 21 | 6 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 21 | 4 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 19 | 3 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 12 | 3 |
| [Change and continuity](../MT3-change-continuity/README.md) | 10 | 4 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 5 | 1 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
