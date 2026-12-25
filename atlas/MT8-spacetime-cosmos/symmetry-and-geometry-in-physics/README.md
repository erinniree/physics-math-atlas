# Symmetry and geometry in physics

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › Symmetry and geometry in physics

Fibre bundles, instantons, topological quantum field theory and knot invariants: places where geometry and physics turned out to be the same subject.

8 concepts · 16 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_gauge_fields_as_connections["Gauge fields as connections on fibre bund…"]
  c_group_theory_in_quantum_mechanics["Group theory and representations in quant…"]
  c_magnetic_monopole["Magnetic monopoles and charge quantization"]
  c_seiberg_witten_theory["Seiberg-Witten theory"]
  c_instantons["Instantons"]
  c_chern_simons_knot_invariants["Chern-Simons theory and knot invariants"]
  c_electric_magnetic_duality["Electric-magnetic duality S-duality"]
  c_kaluza_klein["Kaluza-Klein theory and extra dimensions"]
  c_anomalies(["Quantum anomalies"])
  c_atiyah_singer_index_theorem(["Atiyah-Singer index theorem"])
  c_calabi_yau_compactification(["Calabi-Yau compactification"])
  c_differential_geometry(["Differential geometry of curves a…"])
  c_fiber_bundles(["Fibre bundles and vector bundles"])
  c_m_theory_and_dualities(["String dualities and M-theory sec…"])
  c_maxwell_equations(["Maxwell’s equations"])
  c_noether_theorem(["Noether’s theorem"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_topological_quantum_field_theory(["Topological quantum field theory"])
  c_unreasonable_effectiveness(["The unreasonable effectiveness of…"])
  c_electric_magnetic_duality --> c_seiberg_witten_theory
  c_gauge_fields_as_connections --> c_chern_simons_knot_invariants
  c_gauge_fields_as_connections --> c_electric_magnetic_duality
  c_gauge_fields_as_connections --> c_instantons
  c_gauge_fields_as_connections --> c_magnetic_monopole
  c_gauge_fields_as_connections --> c_seiberg_witten_theory
  c_group_theory_in_quantum_mechanics --> c_gauge_fields_as_connections
  c_instantons --> c_seiberg_witten_theory
  c_magnetic_monopole --> c_electric_magnetic_duality
  c_magnetic_monopole --> c_gauge_fields_as_connections
  c_magnetic_monopole --> c_seiberg_witten_theory
  c_atiyah_singer_index_theorem --> c_instantons
  c_differential_geometry --> c_gauge_fields_as_connections
  c_electric_magnetic_duality --> c_m_theory_and_dualities
  c_fiber_bundles --> c_gauge_fields_as_connections
  c_gauge_fields_as_connections --> c_standard_model
  c_group_theory_in_quantum_mechanics --> c_standard_model
  c_instantons --> c_anomalies
  c_instantons --> c_topological_quantum_field_theory
  c_kaluza_klein --> c_calabi_yau_compactification
  c_magnetic_monopole --> c_fiber_bundles
  c_maxwell_equations --> c_kaluza_klein
  c_maxwell_equations --> c_magnetic_monopole
  c_noether_theorem --> c_gauge_fields_as_connections
  c_noether_theorem --> c_group_theory_in_quantum_mechanics
  c_quantum_mechanics --> c_group_theory_in_quantum_mechanics
  c_quantum_mechanics --> c_magnetic_monopole
  c_seiberg_witten_theory --> c_m_theory_and_dualities
  c_seiberg_witten_theory --> c_topological_quantum_field_theory
  c_topological_quantum_field_theory --> c_chern_simons_knot_invariants
  c_topological_quantum_field_theory --> c_seiberg_witten_theory
  c_unreasonable_effectiveness --> c_gauge_fields_as_connections
  c_unreasonable_effectiveness --> c_group_theory_in_quantum_mechanics
  classDef here fill:#f4f4dc,stroke:#bcbd22
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_chern_simons_knot_invariants,c_electric_magnetic_duality,c_gauge_fields_as_connections,c_group_theory_in_quantum_mechanics,c_instantons,c_kaluza_klein,c_magnetic_monopole,c_seiberg_witten_theory here
  class c_anomalies,c_atiyah_singer_index_theorem,c_calabi_yau_compactification,c_differential_geometry,c_fiber_bundles,c_m_theory_and_dualities,c_maxwell_equations,c_noether_theorem,c_quantum_mechanics,c_standard_model,c_topological_quantum_field_theory,c_unreasonable_effectiveness ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Group Theory in a Nutshell for Physicists](https://openlibrary.org/works/OL17929814W) — Zee | 2016 | undergrad | textbook | [Group theory and representations in quantum mechanics](group-theory-in-quantum-mechanics.md) |
| 2 | 🔗 [The Theory of Groups and Quantum Mechanics (Gruppentheorie und Quantenmechanik, 1928)](https://archive.org/details/theoryofgroupsqu0000herm_z6t8) — Weyl | 1928 | grad | historical-text | [Group theory and representations in quantum mechanics](group-theory-in-quantum-mechanics.md) |
| 3 | ✅ [Aspects of Symmetry: Selected Erice Lectures](https://doi.org/10.1017/cbo9780511565045) — Coleman | 1985 | grad | book | [Magnetic monopoles and charge quantization](magnetic-monopole.md), [Instantons](instantons.md) |
| 4 | [Classical Electrodynamics (3rd ed.)](https://openlibrary.org/works/OL2743722W) — Jackson | 1999 | grad | textbook | [Magnetic monopoles and charge quantization](magnetic-monopole.md) |
| 5 | 🔒 [Geometry, Topology and Physics (2nd edition)](https://zbmath.org/2018408) — Nakahara | 2003 | grad | textbook | [Gauge fields as connections on fibre bundles](gauge-fields-as-connections.md) |
| 6 | ✅ [On the Unification Problem in Physics (Zum Unitätsproblem der Physik, English translation)](https://arxiv.org/abs/1803.08616) — Kaluza | 1921 | research | historical-text | [Kaluza-Klein theory and extra dimensions](kaluza-klein.md) |
| 7 | ✅ [Quantentheorie und funfdimensionale Relativitatstheorie](https://doi.org/10.1007/BF01397481) — Klein | 1926 | research | paper | [Kaluza-Klein theory and extra dimensions](kaluza-klein.md) |
| 8 | ✅ [Quantised singularities in the electromagnetic field,](https://doi.org/10.1098/rspa.1931.0130) — Dirac | 1931 | research | paper | [Magnetic monopoles and charge quantization](magnetic-monopole.md) |
| 9 | ✅ [Conservation of Isotopic Spin and Isotopic Gauge Invariance](https://doi.org/10.1103/PhysRev.96.191) — Yang and Mills | 1954 | research | paper | [Gauge fields as connections on fibre bundles](gauge-fields-as-connections.md) |
| 10 | ✅ [Concept of nonintegrable phase factors and global formulation of gauge fields](https://doi.org/10.1103/PhysRevD.12.3845) — Wu and Yang | 1975 | research | paper | [Gauge fields as connections on fibre bundles](gauge-fields-as-connections.md) |
| 11 | ✅ [Pseudoparticle solutions of the Yang-Mills equations](https://doi.org/10.1016/0370-2693%2875%2990163-X) — Belavin et al. | 1975 | research | paper | [Instantons](instantons.md) |
| 12 | ✅ [Magnetic monopoles as gauge particles?](https://doi.org/10.1016/0370-2693%2877%2990076-4) — Montonen and Olive | 1977 | research | paper | [Electric-magnetic duality (S-duality)](electric-magnetic-duality.md) |
| 13 | ✅ [A polynomial invariant for knots via von Neumann algebras](https://doi.org/10.1090/S0273-0979-1985-15304-2) — Jones | 1985 | research | paper | [Chern-Simons theory and knot invariants](chern-simons-knot-invariants.md) |
| 14 | ✅ [Quantum field theory and the Jones polynomial](https://doi.org/10.1007/BF01217730) — Witten | 1989 | research | paper | [Chern-Simons theory and knot invariants](chern-simons-knot-invariants.md) |
| 15 | ✅ [Electric-magnetic duality, monopole condensation, and confinement in N=2 supersymmetric Yang-Mills theory](https://doi.org/10.1016/0550-3213%2894%2990124-4) — Seiberg and Witten | 1994 | research | paper | [Electric-magnetic duality (S-duality)](electric-magnetic-duality.md), [Seiberg-Witten theory](seiberg-witten-theory.md) |
| 16 | ✅ [Monopoles and four-manifolds](https://arxiv.org/abs/hep-th/9411102) — Witten | 1994 | research | paper | [Seiberg-Witten theory](seiberg-witten-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Kaluza-Klein theory and extra dimensions](kaluza-klein.md) | theory | 1921 | ★★★☆☆ | settled | 2 | 1 |
| [Group theory and representations in quantum mechanics](group-theory-in-quantum-mechanics.md) | framework | 1928 | ★★★☆☆ | settled | 2 | 3 |
| [Magnetic monopoles and charge quantization](magnetic-monopole.md) | theory | 1931 | ★★★★☆ | active-research | 3 | 5 |
| [Gauge fields as connections on fibre bundles](gauge-fields-as-connections.md) | framework | 1975 | ★★★★☆ | settled | 3 | 3 |
| [Instantons](instantons.md) | discovery | 1975 | ★★★★★ | settled | 2 | 4 |
| [Electric-magnetic duality (S-duality)](electric-magnetic-duality.md) | theory | 1977 | ★★★★★ | active-research | 2 | 4 |
| [Chern-Simons theory and knot invariants](chern-simons-knot-invariants.md) | theory | 1989 | ★★★★★ | active-research | 2 | 3 |
| [Seiberg-Witten theory](seiberg-witten-theory.md) | theory | 1994 | ★★★★★ | settled | 2 | 4 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
