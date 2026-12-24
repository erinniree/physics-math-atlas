# Topology and algebraic topology

[Atlas index](../../README.md) › [Space and shape](../README.md) › Topology and algebraic topology

Topology studies properties that survive stretching and bending, like the number of holes. Algebraic topology counts and classifies those holes with algebra, giving invariants used everywhere from physics to data analysis.

8 concepts · 12 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_topology["Topology"]
  c_algebraic_topology["Algebraic topology"]
  c_fundamental_group["Fundamental group"]
  c_homology_cohomology["Homology and cohomology"]
  c_k_theory_bott_periodicity["Topological K-theory and Bott periodicity"]
  c_homotopy_groups["Homotopy groups and homotopy groups of sp…"]
  c_euler_characteristic["Euler characteristic and Euler’s polyhedr…"]
  c_brouwer_fixed_point_theorem["Brouwer fixed-point theorem"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_k_theory(["K-theory"])
  c_atiyah_singer_index_theorem(["Atiyah-Singer index theorem"])
  c_bourbaki_structuralism(["Bourbaki and mathematics as the s…"])
  c_category_theory(["Category theory"])
  c_category_theory_as_unifying_language(["Category theory as the common lan…"])
  c_characteristic_classes(["Characteristic classes"])
  c_fiber_bundles(["Fibre bundles and vector bundles"])
  c_group_theory(["Group theory"])
  c_knot_theory(["Knot theory"])
  c_poincare_conjecture(["Poincare conjecture"])
  c_topological_phases(["Topological phases of matter"])
  c_algebraic_topology --> c_fundamental_group
  c_algebraic_topology --> c_homology_cohomology
  c_algebraic_topology --> c_homotopy_groups
  c_euler_characteristic --> c_homology_cohomology
  c_euler_characteristic --> c_topology
  c_fundamental_group --> c_homotopy_groups
  c_homology_cohomology --> c_brouwer_fixed_point_theorem
  c_homology_cohomology --> c_homotopy_groups
  c_homotopy_groups --> c_k_theory_bott_periodicity
  c_topology --> c_algebraic_topology
  c_topology --> c_brouwer_fixed_point_theorem
  c_topology --> c_euler_characteristic
  c_topology --> c_fundamental_group
  c_algebraic_topology --> c_algebraic_geometry
  c_algebraic_topology --> c_algebraic_k_theory
  c_algebraic_topology --> c_atiyah_singer_index_theorem
  c_algebraic_topology --> c_category_theory
  c_category_theory --> c_algebraic_topology
  c_category_theory_as_unifying_language --> c_algebraic_topology
  c_characteristic_classes --> c_k_theory_bott_periodicity
  c_fiber_bundles --> c_k_theory_bott_periodicity
  c_fundamental_group --> c_knot_theory
  c_fundamental_group --> c_poincare_conjecture
  c_group_theory --> c_algebraic_topology
  c_group_theory --> c_fundamental_group
  c_homology_cohomology --> c_algebraic_geometry
  c_homology_cohomology --> c_category_theory
  c_homology_cohomology --> c_characteristic_classes
  c_homotopy_groups --> c_fiber_bundles
  c_k_theory_bott_periodicity --> c_atiyah_singer_index_theorem
  c_k_theory_bott_periodicity --> c_topological_phases
  c_topology --> c_bourbaki_structuralism
  c_topology --> c_category_theory
  c_topology --> c_category_theory_as_unifying_language
  c_topology --> c_fiber_bundles
  c_topology --> c_knot_theory
  c_topology --> c_poincare_conjecture
  c_topology --> c_topological_phases
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_algebraic_topology,c_brouwer_fixed_point_theorem,c_euler_characteristic,c_fundamental_group,c_homology_cohomology,c_homotopy_groups,c_k_theory_bott_periodicity,c_topology here
  class c_algebraic_geometry,c_algebraic_k_theory,c_atiyah_singer_index_theorem,c_bourbaki_structuralism,c_category_theory,c_category_theory_as_unifying_language,c_characteristic_classes,c_fiber_bundles,c_group_theory,c_knot_theory,c_poincare_conjecture,c_topological_phases ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Euler's Gem: The Polyhedron Formula and the Birth of Topology](https://doi.org/10.1515/9781400838561) — Richeson | 2008 | popular | popular-book | [Euler characteristic and Euler's polyhedron formula](euler-characteristic.md) |
| 2 | 🔗 [Elementa doctrinae solidorum (E230)](https://scholarlycommons.pacific.edu/euler-works/230) — Euler | 1758 | intro | historical-text | [Euler characteristic and Euler's polyhedron formula](euler-characteristic.md) |
| 3 | 🔒 [The Shape of Space (2nd edition)](https://zbmath.org/1676807) — Weeks | 2002 | intro | popular-book | [Topology](topology.md) |
| 4 | ✅ [Topology from the Differentiable Viewpoint](https://zbmath.org/1950480) — Milnor | 1965 | undergrad | textbook | [Brouwer fixed-point theorem](brouwer-fixed-point-theorem.md) |
| 5 | [Topology (2nd edition)](https://openlibrary.org/isbn/9780131816299) — Munkres | 2000 | undergrad | textbook | [Topology](topology.md), [Fundamental group](fundamental-group.md) |
| 6 | 🔒 [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198/f7.image) — Poincare | 1895 | grad | historical-text | [Algebraic topology](algebraic-topology.md) |
| 7 | [K-Theory](https://openlibrary.org/works/OL4475226W) — Atiyah | 1967 | grad | textbook | [Topological K-theory and Bott periodicity](k-theory-bott-periodicity.md) |
| 8 | 🔒 [Differential Forms in Algebraic Topology](https://zbmath.org/3782042) — Bott and Tu | 1982 | grad | textbook | [Homology and cohomology](homology-cohomology.md) |
| 9 | ✅ [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) — Hatcher | 2002 | grad | textbook | [Algebraic topology](algebraic-topology.md), [Fundamental group](fundamental-group.md), [Homology and cohomology](homology-cohomology.md) |
| 10 | ✅ [Uber Abbildung von Mannigfaltigkeiten](https://doi.org/10.1007/BF01456931) — Brouwer | 1911 | research | paper | [Brouwer fixed-point theorem](brouwer-fixed-point-theorem.md) |
| 11 | ✅ [Homologie singuliere des espaces fibres](https://doi.org/10.2307/1969485) — Serre | 1951 | research | paper | [Homotopy groups and homotopy groups of spheres](homotopy-groups.md) |
| 12 | ✅ [The Stable Homotopy of the Classical Groups](https://doi.org/10.2307/1970106) — Bott | 1959 | research | paper | [Topological K-theory and Bott periodicity](k-theory-bott-periodicity.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Euler characteristic and Euler's polyhedron formula](euler-characteristic.md) | theorem | 1758 | ★☆☆☆☆ | settled | 2 | 3 |
| [Topology](topology.md) | theory | 1847 | ★★☆☆☆ | settled | 2 | 27 |
| [Algebraic topology](algebraic-topology.md) | theory | 1895 | ★★★★☆ | settled | 2 | 10 |
| [Fundamental group](fundamental-group.md) | structure | 1895 | ★★★☆☆ | settled | 2 | 3 |
| [Homology and cohomology](homology-cohomology.md) | technique | 1895 | ★★★★☆ | settled | 2 | 6 |
| [Brouwer fixed-point theorem](brouwer-fixed-point-theorem.md) | theorem | 1911 | ★★★☆☆ | settled | 2 | 2 |
| [Homotopy groups and homotopy groups of spheres](homotopy-groups.md) | structure | 1935 | ★★★★★ | active-research | 2 | 4 |
| [Topological K-theory and Bott periodicity](k-theory-bott-periodicity.md) | theorem | 1959 | ★★★★★ | settled | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
