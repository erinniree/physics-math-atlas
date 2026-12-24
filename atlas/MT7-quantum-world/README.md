# The quantum world

[Atlas index](../README.md) › The quantum world

> **The question:** What is matter made of at the smallest scales, and why is it so strange?

Around 1900 physics found that energy comes in small packets and that particles behave like waves. Quantum mechanics, built in the 1920s, explains atoms, chemistry, lasers and the stability of matter, but asks us to accept probability, uncertainty and entanglement at the heart of nature. Quantum field theory then merged quantum mechanics with special relativity and produced the Standard Model of particle physics, the most precisely tested theory ever. Quantum information turns the strangeness into technology.

12 topics · 140 concepts · 280 MUST works · 396 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_old_quantum_theory["The birth of quantum theory<br/>6 concepts"]
  t_quantum_formalism["Quantum mechanics the formalism<br/>11 concepts"]
  t_interpretations_and_foundations["What quantum mechanics means<br/>12 concepts"]
  t_quantum_information_and_computation["Quantum information and computing<br/>10 concepts"]
  t_quantum_field_theory_topic["Quantum field theory<br/>10 concepts"]
  t_gauge_theories_and_forces["Gauge theories and the forces<br/>15 concepts"]
  t_standard_model_topic["The Standard Model of particle physics<br/>11 concepts"]
  t_beyond_the_standard_model["Beyond the Standard Model<br/>9 concepts"]
  t_atoms_and_spectra["Atoms and their light<br/>15 concepts"]
  t_light_matter_and_lasers["Light, matter and lasers<br/>10 concepts"]
  t_cold_atoms_and_precision["Cold atoms and precision measurement<br/>11 concepts"]
  t_nuclear_and_radiation["Nuclear physics and radioactivity<br/>20 concepts"]
  t_quantum_formalism -->|15| t_interpretations_and_foundations
  t_gauge_theories_and_forces -->|14| t_standard_model_topic
  t_interpretations_and_foundations -->|14| t_quantum_information_and_computation
  t_standard_model_topic -->|13| t_beyond_the_standard_model
  t_quantum_field_theory_topic -->|11| t_gauge_theories_and_forces
  t_old_quantum_theory -->|9| t_quantum_formalism
  t_atoms_and_spectra -->|8| t_cold_atoms_and_precision
  t_atoms_and_spectra -->|8| t_nuclear_and_radiation
  t_light_matter_and_lasers -->|8| t_cold_atoms_and_precision
  t_quantum_field_theory_topic -->|8| t_beyond_the_standard_model
  t_quantum_formalism -->|8| t_quantum_information_and_computation
  t_gauge_theories_and_forces -->|7| t_beyond_the_standard_model
  t_quantum_formalism -->|7| t_quantum_field_theory_topic
  t_atoms_and_spectra -->|5| t_light_matter_and_lasers
  t_quantum_field_theory_topic -->|5| t_standard_model_topic
  t_quantum_formalism -->|5| t_atoms_and_spectra
  t_standard_model_topic -->|5| t_gauge_theories_and_forces
  t_light_matter_and_lasers -->|4| t_quantum_information_and_computation
  t_nuclear_and_radiation -->|4| t_standard_model_topic
  t_old_quantum_theory -->|4| t_atoms_and_spectra
  t_old_quantum_theory -->|4| t_interpretations_and_foundations
  t_cold_atoms_and_precision -->|3| t_quantum_information_and_computation
  t_gauge_theories_and_forces -->|3| t_quantum_field_theory_topic
  t_old_quantum_theory -->|3| t_quantum_information_and_computation
  t_quantum_formalism -->|3| t_gauge_theories_and_forces
  t_quantum_formalism -->|3| t_light_matter_and_lasers
  t_quantum_formalism -->|3| t_nuclear_and_radiation
  t_atoms_and_spectra -->|2| t_old_quantum_theory
  t_atoms_and_spectra -->|2| t_quantum_formalism
  t_atoms_and_spectra -->|2| t_quantum_information_and_computation
  t_light_matter_and_lasers -->|2| t_interpretations_and_foundations
  t_nuclear_and_radiation -->|2| t_gauge_theories_and_forces
  t_old_quantum_theory -->|2| t_light_matter_and_lasers
  t_old_quantum_theory -->|2| t_quantum_field_theory_topic
  t_atoms_and_spectra -->|1| t_interpretations_and_foundations
  t_atoms_and_spectra -->|1| t_quantum_field_theory_topic
  t_atoms_and_spectra -->|1| t_standard_model_topic
  t_cold_atoms_and_precision -->|1| t_quantum_field_theory_topic
  t_cold_atoms_and_precision -->|1| t_standard_model_topic
  t_nuclear_and_radiation -->|1| t_atoms_and_spectra
  t_quantum_field_theory_topic -->|1| t_nuclear_and_radiation
  t_quantum_formalism -->|1| t_standard_model_topic
  t_quantum_information_and_computation -->|1| t_interpretations_and_foundations
  t_standard_model_topic -->|1| t_nuclear_and_radiation
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  x_MT5_motion_fields_forces(["Motion, fields and forces classical phy…"])
  style x_MT5_motion_fields_forces fill:#f6f6f6,stroke:#ff7f0e,stroke-dasharray:4 3
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT4_chance_information_computation(["Chance, information and computation"])
  style x_MT4_chance_information_computation fill:#f6f6f6,stroke:#9467bd,stroke-dasharray:4 3
  t_quantum_formalism -.->|27| x_MT6_energy_heat_many_bodies
  t_quantum_field_theory_topic -.->|16| x_MT8_spacetime_cosmos
  x_MT5_motion_fields_forces -.->|13| t_quantum_formalism
  x_MT6_energy_heat_many_bodies -.->|13| t_gauge_theories_and_forces
  x_MT5_motion_fields_forces -.->|12| t_quantum_field_theory_topic
  x_MT6_energy_heat_many_bodies -.->|11| t_quantum_information_and_computation
  t_beyond_the_standard_model -.->|11| x_MT8_spacetime_cosmos
  t_nuclear_and_radiation -.->|10| x_MT8_spacetime_cosmos
  x_MT1_number_structure_proof -.->|9| t_quantum_information_and_computation
  x_MT5_motion_fields_forces -.->|8| t_atoms_and_spectra
  t_quantum_formalism -.->|8| x_MT8_spacetime_cosmos
  x_MT1_number_structure_proof -.->|7| t_quantum_formalism
  x_MT4_chance_information_computation -.->|7| t_quantum_information_and_computation
  x_MT5_motion_fields_forces -.->|7| t_light_matter_and_lasers
  t_interpretations_and_foundations -.->|7| x_MT8_spacetime_cosmos
  x_MT1_number_structure_proof -.->|6| t_standard_model_topic
  x_MT8_spacetime_cosmos -.->|6| t_quantum_field_theory_topic
  t_light_matter_and_lasers -.->|6| x_MT5_motion_fields_forces
  x_MT1_number_structure_proof -.->|5| t_gauge_theories_and_forces
  x_MT1_number_structure_proof -.->|5| t_quantum_field_theory_topic
  x_MT5_motion_fields_forces -.->|5| t_gauge_theories_and_forces
  x_MT5_motion_fields_forces -.->|5| t_nuclear_and_radiation
  x_MT6_energy_heat_many_bodies -.->|5| t_quantum_formalism
  x_MT8_spacetime_cosmos -.->|5| t_nuclear_and_radiation
  x_MT9_big_picture -.->|5| t_gauge_theories_and_forces
  t_atoms_and_spectra -.->|5| x_MT6_energy_heat_many_bodies
  x_MT5_motion_fields_forces -.->|4| t_old_quantum_theory
  x_MT8_spacetime_cosmos -.->|4| t_quantum_information_and_computation
  t_quantum_formalism -.->|4| x_MT5_motion_fields_forces
  t_cold_atoms_and_precision -.->|4| x_MT6_energy_heat_many_bodies
  style t_old_quantum_theory fill:#daf5f7,stroke:#17becf
  style t_quantum_formalism fill:#daf5f7,stroke:#17becf
  style t_interpretations_and_foundations fill:#daf5f7,stroke:#17becf
  style t_quantum_information_and_computation fill:#daf5f7,stroke:#17becf
  style t_quantum_field_theory_topic fill:#daf5f7,stroke:#17becf
  style t_gauge_theories_and_forces fill:#daf5f7,stroke:#17becf
  style t_standard_model_topic fill:#daf5f7,stroke:#17becf
  style t_beyond_the_standard_model fill:#daf5f7,stroke:#17becf
  style t_atoms_and_spectra fill:#daf5f7,stroke:#17becf
  style t_light_matter_and_lasers fill:#daf5f7,stroke:#17becf
  style t_cold_atoms_and_precision fill:#daf5f7,stroke:#17becf
  style t_nuclear_and_radiation fill:#daf5f7,stroke:#17becf
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [The birth of quantum theory](old-quantum-theory/README.md) | The crisis years 1900 to 1924: Planck's energy packets, Einstein's light quanta, Bohr's atom and de Broglie's matter waves, the clues that classical physics was incomplete. | 6 | 15 |
| [Quantum mechanics: the formalism](quantum-formalism/README.md) | The full theory built in 1925 to 1932 by Heisenberg, Schrodinger, Born, Dirac and von Neumann: wave functions, operators, the uncertainty principle, spin and the Hilbert-space framework still used today. | 11 | 20 |
| [What quantum mechanics means](interpretations-and-foundations/README.md) | The debates over what the theory says about reality: Bohr versus Einstein, entanglement and Bell's theorem, measurement and decoherence, and rival interpretations such as many worlds and pilot waves. | 12 | 29 |
| [Quantum information and computing](quantum-information-and-computation/README.md) | Using quantum effects to process information: quantum cryptography, teleportation, quantum algorithms such as Shor's factoring algorithm, error correction and today's race to build quantum computers. | 10 | 21 |
| [Quantum field theory](quantum-field-theory-topic/README.md) | The framework that unites quantum mechanics and special relativity: particles are ripples in fields. It began with quantum electrodynamics and the hard-won technique of renormalisation. | 10 | 28 |
| [Gauge theories and the forces](gauge-theories-and-forces/README.md) | The idea that forces arise from a hidden local symmetry. Yang-Mills theory, symmetry breaking and the Higgs mechanism explain the weak and strong forces alongside electromagnetism. | 15 | 34 |
| [The Standard Model of particle physics](standard-model-topic/README.md) | The complete theory of known particles and three of the four forces, assembled in the 1960s and 1970s and confirmed by experiments up to the 2012 discovery of the Higgs boson. | 11 | 34 |
| [Beyond the Standard Model](beyond-the-standard-model/README.md) | What the Standard Model cannot explain: neutrino masses, dark matter, the imbalance of matter and antimatter. Candidate answers include grand unification and supersymmetry, so far without confirmation. | 9 | 27 |
| [Atoms and their light](atoms-and-spectra/README.md) | From the idea of atoms to the electron, the nucleus and the patterns of light (spectra) that atoms emit, the fingerprints that led to quantum theory. | 15 | 22 |
| [Light, matter and lasers](light-matter-and-lasers/README.md) | How light and atoms exchange energy, leading to magnetic resonance (MRI), the maser and the laser, optical tweezers and attosecond pulses. | 10 | 23 |
| [Cold atoms and precision measurement](cold-atoms-and-precision/README.md) | Cooling atoms with lasers to a hair above absolute zero, creating Bose-Einstein condensates, and building atomic clocks and frequency combs that measure time to astonishing precision. | 11 | 28 |
| [Nuclear physics and radioactivity](nuclear-and-radiation/README.md) | Radioactivity, the atomic nucleus, the neutron, nuclear models, fission and fusion: the physics behind nuclear power, nuclear weapons and the energy of the stars. | 20 | 35 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 24 | 65 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 40 | 48 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 60 | 11 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 37 | 2 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 11 | 13 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 16 | 3 |
| [Change and continuity](../MT3-change-continuity/README.md) | 16 | 0 |
| [Space and shape](../MT2-space-shape/README.md) | 9 | 5 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 2 | 0 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
