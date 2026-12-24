# Groups and symmetry

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Groups and symmetry

A group is the mathematics of symmetry: the set of moves that leave something unchanged. Group theory explains why equations can or cannot be solved, classifies crystals and particles, and led to the giant classification of finite simple groups.

6 concepts · 14 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_group_theory["Group theory"]
  c_finite_simple_groups_classification["Classification of finite simple groups"]
  c_monster_group_and_moonshine["The Monster group and monstrous moonshine"]
  c_burnside_problem["Burnside problem"]
  c_jordan_holder_theorem["Jordan-Hölder theorem composition series"]
  c_sylow_theorems["Sylow theorems"]
  c_algebraic_topology(["Algebraic topology"])
  c_bourbaki_structuralism(["Bourbaki and mathematics as the s…"])
  c_category_theory(["Category theory"])
  c_category_theory_as_unifying_language(["Category theory as the common lan…"])
  c_character_theory(["Character theory of finite groups"])
  c_cubic_equation_solution(["Solution of cubic and quartic equ…"])
  c_eightfold_way_quark_model(["Eightfold way and the quark model"])
  c_electromagnetism_as_gauge_theory(["Electromagnetism as a gauge theory"])
  c_elliptic_curves(["Elliptic curves and the Mordell-W…"])
  c_galois_theory(["Galois theory"])
  c_lie_groups_lie_algebras(["Lie groups and Lie algebras"])
  c_vertex_operator_algebras(["Vertex operator algebras"])
  c_finite_simple_groups_classification --> c_monster_group_and_moonshine
  c_group_theory --> c_burnside_problem
  c_group_theory --> c_finite_simple_groups_classification
  c_group_theory --> c_jordan_holder_theorem
  c_group_theory --> c_sylow_theorems
  c_jordan_holder_theorem --> c_finite_simple_groups_classification
  c_sylow_theorems --> c_finite_simple_groups_classification
  c_burnside_problem --> c_lie_groups_lie_algebras
  c_character_theory --> c_finite_simple_groups_classification
  c_character_theory --> c_monster_group_and_moonshine
  c_cubic_equation_solution --> c_group_theory
  c_galois_theory --> c_group_theory
  c_group_theory --> c_algebraic_topology
  c_group_theory --> c_bourbaki_structuralism
  c_group_theory --> c_category_theory
  c_group_theory --> c_category_theory_as_unifying_language
  c_group_theory --> c_character_theory
  c_group_theory --> c_eightfold_way_quark_model
  c_group_theory --> c_electromagnetism_as_gauge_theory
  c_group_theory --> c_elliptic_curves
  c_group_theory --> c_galois_theory
  c_group_theory --> c_lie_groups_lie_algebras
  c_monster_group_and_moonshine --> c_vertex_operator_algebras
  c_vertex_operator_algebras --> c_monster_group_and_moonshine
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_burnside_problem,c_finite_simple_groups_classification,c_group_theory,c_jordan_holder_theorem,c_monster_group_and_moonshine,c_sylow_theorems here
  class c_algebraic_topology,c_bourbaki_structuralism,c_category_theory,c_category_theory_as_unifying_language,c_character_theory,c_cubic_equation_solution,c_eightfold_way_quark_model,c_electromagnetism_as_gauge_theory,c_elliptic_curves,c_galois_theory,c_lie_groups_lie_algebras,c_vertex_operator_algebras ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Symmetry and the Monster: One of the Greatest Quests of Mathematics](https://openlibrary.org/works/OL4646546W) — Ronan | 2006 | popular | popular-book | [Classification of finite simple groups](finite-simple-groups-classification.md), [The Monster group and monstrous moonshine](monster-group-and-moonshine.md) |
| 2 | ✅ [Group theory, abstraction, and the 196,883-dimensional monster](https://www.youtube.com/watch?v=mH0oCDa74tE) — Sanderson | 2020 | popular | video | [Group theory](group-theory.md) |
| 3 | [Visual Group Theory](https://openlibrary.org/works/OL16132145W) — Carter | 2009 | intro | textbook | [Group theory](group-theory.md) |
| 4 | [Abstract Algebra](https://openlibrary.org/works/OL1968605W) — Dummit and Foote | 1991 | undergrad | textbook | [Jordan-Hölder theorem (composition series)](jordan-holder-theorem.md), [Sylow theorems](sylow-theorems.md) |
| 5 | [Algebra](https://openlibrary.org/works/OL19825343W) — Artin | 1991 | undergrad | textbook | [Group theory](group-theory.md) |
| 6 | ✅ [A brief history of the classification of the finite simple groups](https://doi.org/10.1090/S0273-0979-01-00909-0) — Solomon | 2001 | undergrad | survey | [Classification of finite simple groups](finite-simple-groups-classification.md) |
| 7 | ✅ [On the theory of groups, as depending on the symbolic equation θ^n = 1](https://doi.org/10.1080/14786445408647421) — Cayley | 1854 | research | paper | [Group theory](group-theory.md) |
| 8 | ✅ [Traité des substitutions et des équations algébriques](https://archive.org/details/traitdessubsti00jorduoft) — Jordan | 1870 | research | historical-text | [Group theory](group-theory.md), [Jordan-Hölder theorem (composition series)](jordan-holder-theorem.md) |
| 9 | ✅ [Théorèmes sur les groupes de substitutions](https://doi.org/10.1007/BF01442913) — Sylow | 1872 | research | paper | [Sylow theorems](sylow-theorems.md) |
| 10 | ✅ [Theory of Groups of Finite Order](https://archive.org/details/cu31924086163726) — Burnside | 1897 | research | textbook | [Burnside problem](burnside-problem.md) |
| 11 | ✅ [Solvability of groups of odd order](https://doi.org/10.2140/pjm.1963.13.775) — Feit and Thompson | 1963 | research | paper | [Classification of finite simple groups](finite-simple-groups-classification.md) |
| 12 | ✅ [Monstrous Moonshine](https://doi.org/10.1112/blms/11.3.308) — Conway and Norton | 1979 | research | paper | [The Monster group and monstrous moonshine](monster-group-and-moonshine.md) |
| 13 | ✅ [Solution of the restricted Burnside problem for groups of odd exponent](https://doi.org/10.1070/IM1991v036n01ABEH001946) — Zelmanov | 1991 | research | paper | [Burnside problem](burnside-problem.md) |
| 14 | ✅ [Monstrous moonshine and monstrous Lie superalgebras](https://doi.org/10.1007/BF01232032) — Borcherds | 1992 | research | paper | [The Monster group and monstrous moonshine](monster-group-and-moonshine.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Group theory](group-theory.md) | structure | 1854 | ★★☆☆☆ | settled | 5 | 32 |
| [Jordan-Hölder theorem (composition series)](jordan-holder-theorem.md) | theorem | 1870 | ★★★☆☆ | settled | 2 | 2 |
| [Sylow theorems](sylow-theorems.md) | theorem | 1872 | ★★★☆☆ | settled | 2 | 4 |
| [Burnside problem](burnside-problem.md) | problem | 1902 | ★★★★☆ | settled | 2 | 1 |
| [Classification of finite simple groups](finite-simple-groups-classification.md) | theorem | 1963 | ★★★★★ | settled | 3 | 8 |
| [The Monster group and monstrous moonshine](monster-group-and-moonshine.md) | discovery | 1979 | ★★★★★ | active-research | 3 | 9 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
