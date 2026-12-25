# Homological algebra and K-theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Homological algebra and K-theory

Algebraic machinery for measuring 'holes' and obstructions, first in shapes and then in any algebraic structure. It is a toolkit used across topology, geometry and number theory.

5 concepts · 8 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_homological_algebra["Homological algebra"]
  c_algebraic_k_theory["K-theory"]
  c_universal_algebra["Universal algebra"]
  c_abelian_categories["Abelian categories"]
  c_derived_categories["Derived and triangulated categories"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_topology(["Algebraic topology"])
  c_category_theory(["Category theory"])
  c_group_theory(["Group theory"])
  c_mathematical_logic(["Mathematical logic"])
  c_modules(["Modules"])
  c_noetherian_rings(["Noetherian rings and Hilbert’s ba…"])
  c_rings_and_fields(["Rings and fields"])
  c_set_theory(["Set theory"])
  c_string_theory(["String theory"])
  c_topological_phases(["Topological phases of matter"])
  c_abelian_categories --> c_derived_categories
  c_homological_algebra --> c_abelian_categories
  c_homological_algebra --> c_algebraic_k_theory
  c_homological_algebra --> c_derived_categories
  c_abelian_categories --> c_algebraic_geometry
  c_algebraic_k_theory --> c_algebraic_geometry
  c_algebraic_k_theory --> c_string_theory
  c_algebraic_k_theory --> c_topological_phases
  c_algebraic_topology --> c_algebraic_k_theory
  c_algebraic_topology --> c_homological_algebra
  c_category_theory --> c_abelian_categories
  c_category_theory --> c_homological_algebra
  c_derived_categories --> c_algebraic_geometry
  c_derived_categories --> c_string_theory
  c_group_theory --> c_universal_algebra
  c_homological_algebra --> c_algebraic_geometry
  c_modules --> c_algebraic_k_theory
  c_modules --> c_homological_algebra
  c_noetherian_rings --> c_homological_algebra
  c_rings_and_fields --> c_universal_algebra
  c_set_theory --> c_universal_algebra
  c_universal_algebra --> c_category_theory
  c_universal_algebra --> c_mathematical_logic
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_abelian_categories,c_algebraic_k_theory,c_derived_categories,c_homological_algebra,c_universal_algebra here
  class c_algebraic_geometry,c_algebraic_topology,c_category_theory,c_group_theory,c_mathematical_logic,c_modules,c_noetherian_rings,c_rings_and_fields,c_set_theory,c_string_theory,c_topological_phases ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [K-Theory](https://openlibrary.org/works/OL4475226W) — Atiyah | 1967 | grad | textbook | [K-theory](algebraic-k-theory.md) |
| 2 | ⚠️ [Algebraic K-Theory and Its Applications](https://openlibrary.org/works/OL27347488W) — Rosenberg | 1994 | grad | textbook | [K-theory](algebraic-k-theory.md) |
| 3 | [An Introduction to Homological Algebra](https://openlibrary.org/works/OL3919724W) — Weibel | 1994 | grad | textbook | [Homological algebra](homological-algebra.md), [Abelian categories](abelian-categories.md), [Derived and triangulated categories](derived-categories.md) |
| 4 | ✅ [Methods of Homological Algebra](https://doi.org/10.1007/978-3-662-12492-5) — Gelfand and Manin | 2003 | grad | textbook | [Derived and triangulated categories](derived-categories.md) |
| 5 | ✅ [On the Structure of Abstract Algebras](https://doi.org/10.1017/S0305004100013463) — Birkhoff | 1935 | research | paper | [Universal algebra](universal-algebra.md) |
| 6 | [Homological Algebra](https://openlibrary.org/works/OL20988751W) — Cartan and Eilenberg | 1956 | research | textbook | [Homological algebra](homological-algebra.md) |
| 7 | ✅ [Sur quelques points d'algèbre homologique](https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_article) — Grothendieck | 1957 | research | paper | [Homological algebra](homological-algebra.md), [Abelian categories](abelian-categories.md) |
| 8 | ✅ [Higher algebraic K-theory: I](https://doi.org/10.1007/BFb0067053) — Quillen | 1973 | research | paper | [K-theory](algebraic-k-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Universal algebra](universal-algebra.md) | framework | 1935 | ★★★★☆ | settled | 1 | 2 |
| [Homological algebra](homological-algebra.md) | framework | 1956 | ★★★★☆ | settled | 3 | 4 |
| [Abelian categories](abelian-categories.md) | framework | 1957 | ★★★★★ | settled | 2 | 2 |
| [K-theory](algebraic-k-theory.md) | theory | 1957 | ★★★★★ | active-research | 3 | 3 |
| [Derived and triangulated categories](derived-categories.md) | framework | 1967 | ★★★★★ | active-research | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
