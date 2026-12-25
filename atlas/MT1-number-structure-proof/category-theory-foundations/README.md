# Category theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Category theory

A language that studies mathematical objects through the maps between them rather than their insides. It reveals that many different areas share the same patterns, and offers an alternative foundation for mathematics.

4 concepts · 9 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_category_theory["Category theory"]
  c_topos_theory["Topos theory"]
  c_etcs_structural_set_theory["Elementary Theory of the Category of Sets…"]
  c_adjoint_functors["Adjoint functors and universal properties"]
  c_abelian_categories(["Abelian categories"])
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_topology(["Algebraic topology"])
  c_category_theory_as_unifying_language(["Category theory as the common lan…"])
  c_derived_algebraic_geometry(["Derived and higher algebraic geom…"])
  c_geometric_langlands(["Geometric Langlands correspondence"])
  c_grothendieck_topos(["Grothendieck topos"])
  c_group_theory(["Group theory"])
  c_homological_algebra(["Homological algebra"])
  c_homological_mirror_symmetry(["Homological mirror symmetry"])
  c_homology_cohomology(["Homology and cohomology"])
  c_homotopy_type_theory(["Homotopy type theory and univalen…"])
  c_adjoint_functors --> c_topos_theory
  c_category_theory --> c_adjoint_functors
  c_category_theory --> c_etcs_structural_set_theory
  c_category_theory --> c_topos_theory
  c_etcs_structural_set_theory --> c_topos_theory
  c_algebraic_topology --> c_category_theory
  c_category_theory --> c_abelian_categories
  c_category_theory --> c_algebraic_geometry
  c_category_theory --> c_algebraic_topology
  c_category_theory --> c_derived_algebraic_geometry
  c_category_theory --> c_geometric_langlands
  c_category_theory --> c_grothendieck_topos
  c_category_theory --> c_homological_algebra
  c_category_theory --> c_homological_mirror_symmetry
  c_category_theory --> c_homotopy_type_theory
  c_category_theory_as_unifying_language --> c_category_theory
  c_group_theory --> c_category_theory
  c_homology_cohomology --> c_category_theory
  c_topos_theory --> c_algebraic_geometry
  c_topos_theory --> c_homotopy_type_theory
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_adjoint_functors,c_category_theory,c_etcs_structural_set_theory,c_topos_theory here
  class c_abelian_categories,c_algebraic_geometry,c_algebraic_topology,c_category_theory_as_unifying_language,c_derived_algebraic_geometry,c_geometric_langlands,c_grothendieck_topos,c_group_theory,c_homological_algebra,c_homological_mirror_symmetry,c_homology_cohomology,c_homotopy_type_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Basic Category Theory](https://arxiv.org/abs/1612.09375) — Leinster | 2014 | undergrad | textbook | [Category theory](category-theory.md), [Adjoint functors and universal properties](adjoint-functors.md) |
| 2 | ✅ [Rethinking Set Theory](https://doi.org/10.4169/amer.math.monthly.121.05.403) — Leinster | 2014 | undergrad | paper | [Elementary Theory of the Category of Sets (ETCS) and structural foundations](etcs-structural-set-theory.md) |
| 3 | ✅ [General Theory of Natural Equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) — Eilenberg and Mac Lane | 1945 | grad | paper | [Category theory](category-theory.md) |
| 4 | ✅ [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) — Mac Lane | 1971 | grad | textbook | [Category theory](category-theory.md) |
| 5 | ✅ [Sheaves in Geometry and Logic: A First Introduction to Topos Theory](https://doi.org/10.1007/978-1-4612-0927-0) — Mac Lane and Moerdijk | 1992 | grad | textbook | [Topos theory](topos-theory.md) |
| 6 | ⚠️ [Category Theory in Context](https://math.jhu.edu/~eriehl/context) — Riehl | 2016 | grad | textbook | [Category theory](category-theory.md), [Adjoint functors and universal properties](adjoint-functors.md) |
| 7 | ✅ [Adjoint Functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) — Kan | 1958 | research | paper | [Adjoint functors and universal properties](adjoint-functors.md) |
| 8 | ✅ [An Elementary Theory of the Category of Sets](https://doi.org/10.1073/pnas.52.6.1506) — Lawvere | 1964 | research | paper | [Elementary Theory of the Category of Sets (ETCS) and structural foundations](etcs-structural-set-theory.md) |
| 9 | Quantifiers and Sheaves — Lawvere | 1970 | research | paper | [Topos theory](topos-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Category theory](category-theory.md) | theory | 1945 | ★★★★☆ | active-research | 4 | 16 |
| [Adjoint functors and universal properties](adjoint-functors.md) | structure | 1958 | ★★★★☆ | settled | 3 | 2 |
| [Elementary Theory of the Category of Sets (ETCS) and structural foundations](etcs-structural-set-theory.md) | framework | 1964 | ★★★★☆ | settled | 2 | 5 |
| [Topos theory](topos-theory.md) | theory | 1970 | ★★★★★ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
