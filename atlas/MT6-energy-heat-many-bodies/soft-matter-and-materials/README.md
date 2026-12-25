# Soft matter and materials

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Soft matter and materials

Liquid crystals, polymers, gels and the computational methods (such as density functional theory) used to predict real materials from first principles.

6 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_soft_matter["Soft matter"]
  c_glass_and_jamming["Glass transition and jamming"]
  c_polymer_physics["Polymer physics and scaling"]
  c_liquid_crystals["Liquid crystals"]
  c_computational_materials_discovery["Computational and data-driven materials d…"]
  c_quasicrystals["Quasicrystals"]
  c_crystal_lattices_x_ray_diffraction(["Crystal lattices and X-ray diffra…"])
  c_density_functional_theory(["Density functional theory DFT"])
  c_entropy(["Entropy"])
  c_euclidean_geometry(["Euclidean geometry"])
  c_phase_transitions(["Phase transitions"])
  c_renormalization_group(["Renormalization group"])
  c_spin_glasses(["Spin glasses"])
  c_spontaneous_symmetry_breaking(["Spontaneous symmetry breaking"])
  c_statistical_inference(["Statistical inference"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_stochastic_processes(["Stochastic processes"])
  c_liquid_crystals --> c_soft_matter
  c_polymer_physics --> c_soft_matter
  c_soft_matter --> c_glass_and_jamming
  c_soft_matter --> c_liquid_crystals
  c_soft_matter --> c_polymer_physics
  c_crystal_lattices_x_ray_diffraction --> c_quasicrystals
  c_density_functional_theory --> c_computational_materials_discovery
  c_entropy --> c_soft_matter
  c_euclidean_geometry --> c_quasicrystals
  c_glass_and_jamming --> c_spin_glasses
  c_phase_transitions --> c_glass_and_jamming
  c_phase_transitions --> c_liquid_crystals
  c_phase_transitions --> c_soft_matter
  c_renormalization_group --> c_polymer_physics
  c_spin_glasses --> c_glass_and_jamming
  c_spontaneous_symmetry_breaking --> c_liquid_crystals
  c_statistical_inference --> c_computational_materials_discovery
  c_statistical_mechanics --> c_glass_and_jamming
  c_statistical_mechanics --> c_polymer_physics
  c_statistical_mechanics --> c_soft_matter
  c_stochastic_processes --> c_polymer_physics
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_computational_materials_discovery,c_glass_and_jamming,c_liquid_crystals,c_polymer_physics,c_quasicrystals,c_soft_matter here
  class c_crystal_lattices_x_ray_diffraction,c_density_functional_theory,c_entropy,c_euclidean_geometry,c_phase_transitions,c_renormalization_group,c_spin_glasses,c_spontaneous_symmetry_breaking,c_statistical_inference,c_statistical_mechanics,c_stochastic_processes ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Soft matter](https://doi.org/10.1103/RevModPhys.64.645) — de Gennes | 1992 | undergrad | survey | [Soft matter](soft-matter.md) |
| 2 | [Soft Condensed Matter](https://openlibrary.org/isbn/9780198505891) — Jones | 2002 | undergrad | textbook | [Soft matter](soft-matter.md) |
| 3 | ✅ [The Physics of Liquid Crystals](https://openlibrary.org/isbn/9780198520047) — de Gennes | 1974 | grad | book | [Liquid crystals](liquid-crystals.md) |
| 4 | ✅ [Scaling Concepts in Polymer Physics](https://openlibrary.org/isbn/9780801412035) — de Gennes | 1979 | grad | book | [Polymer physics and scaling](polymer-physics.md) |
| 5 | [Principles of Condensed Matter Physics](https://openlibrary.org/isbn/9780521794503) — Chaikin and Lubensky | 1995 | grad | textbook | [Liquid crystals](liquid-crystals.md) |
| 6 | ⚠️ [Polymer Physics](https://openlibrary.org/isbn/9780198520597) — Rubinstein and Colby | 2003 | grad | textbook | [Polymer physics and scaling](polymer-physics.md) |
| 7 | ⚠️ [Electronic Structure: Basic Theory and Practical Methods](https://openlibrary.org/isbn/9780521782852) — Martin | 2004 | grad | textbook | [Computational and data-driven materials discovery](computational-materials-discovery.md) |
| 8 | ✅ [Beiträge zur Kenntniss des Cholesterins](https://doi.org/10.1007/BF01516710) — Reinitzer | 1888 | research | historical-text | [Liquid crystals](liquid-crystals.md) |
| 9 | ✅ [Reptation of a Polymer Chain in the Presence of Fixed Obstacles](https://doi.org/10.1063/1.1675789) — de Gennes | 1971 | research | paper | [Polymer physics and scaling](polymer-physics.md) |
| 10 | ✅ [Metallic Phase with Long-Range Orientational Order and No Translational Symmetry](https://doi.org/10.1103/PhysRevLett.53.1951) — Shechtman et al. | 1984 | research | paper | [Quasicrystals](quasicrystals.md) |
| 11 | ✅ [Quasicrystals: A New Class of Ordered Structures](https://doi.org/10.1103/PhysRevLett.53.2477) — Levine and Steinhardt | 1984 | research | paper | [Quasicrystals](quasicrystals.md) |
| 12 | ✅ [Jamming is not just cool any more](https://doi.org/10.1038/23819) — Liu and Nagel | 1998 | research | paper | [Glass transition and jamming](glass-and-jamming.md) |
| 13 | ✅ [Supercooled liquids and the glass transition](https://doi.org/10.1038/35065704) — Debenedetti and Stillinger | 2001 | research | survey | [Glass transition and jamming](glass-and-jamming.md) |
| 14 | ✅ [Commentary: The Materials Project: A materials genome approach to accelerating materials innovation](https://doi.org/10.1063/1.4812323) — Jain et al. | 2013 | research | paper | [Computational and data-driven materials discovery](computational-materials-discovery.md) |
| 15 | ✅ [Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) — Merchant et al. | 2023 | research | paper | [Computational and data-driven materials discovery](computational-materials-discovery.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Liquid crystals](liquid-crystals.md) | discovery | 1888 | ★★★☆☆ | settled | 3 | 4 |
| [Polymer physics and scaling](polymer-physics.md) | theory | 1971 | ★★★☆☆ | settled | 3 | 3 |
| [Quasicrystals](quasicrystals.md) | discovery | 1984 | ★★☆☆☆ | settled | 2 | 5 |
| [Soft matter](soft-matter.md) | framework | 1991 | ★★☆☆☆ | active-research | 2 | 5 |
| [Glass transition and jamming](glass-and-jamming.md) | problem | 1998 | ★★★★☆ | open-problem | 2 | 2 |
| [Computational and data-driven materials discovery](computational-materials-discovery.md) | technique | 2013 | ★★★☆☆ | active-research | 3 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
