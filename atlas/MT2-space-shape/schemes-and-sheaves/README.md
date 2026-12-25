# Schemes, sheaves and Grothendieck's revolution

[Atlas index](../../README.md) › [Space and shape](../README.md) › Schemes, sheaves and Grothendieck's revolution

In the 1950s and 1960s Grothendieck and Serre rebuilt algebraic geometry on new foundations (sheaves and schemes) so that it works over any number system. That rebuild solved the Weil conjectures and fused geometry with number theory.

11 concepts · 21 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_weil_conjectures["Weil conjectures"]
  c_schemes["Schemes"]
  c_derived_algebraic_geometry["Derived and higher algebraic geometry"]
  c_motives["Motives and the standard conjectures"]
  c_sheaf_cohomology["Sheaf cohomology and coherent sheaves"]
  c_etale_cohomology["Étale cohomology"]
  c_grothendieck_riemann_roch["Hirzebruch-Riemann-Roch and Grothendieck-…"]
  c_grothendieck_topos["Grothendieck topos"]
  c_sheaves["Sheaves"]
  c_stacks["Algebraic stacks"]
  c_gaga["GAGA algebraic = analytic for projective…"]
  c_abelian_integrals_and_jacobians(["Abel’s theorem, Jacobians and abe…"])
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_topology(["Algebraic topology"])
  c_algebraic_varieties(["Algebraic varieties and projectiv…"])
  c_category_theory(["Category theory"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_gromov_witten_invariants(["Gromov-Witten invariants and quan…"])
  c_group_theory(["Group theory"])
  c_hodge_conjecture(["Hodge conjecture"])
  c_hodge_theory(["Hodge theory"])
  c_riemann_roch_theorem(["Riemann-Roch theorem"])
  c_zariski_weil_foundations(["Zariski-Weil foundations abstract…"])
  c_etale_cohomology --> c_motives
  c_etale_cohomology --> c_weil_conjectures
  c_grothendieck_riemann_roch --> c_motives
  c_grothendieck_topos --> c_derived_algebraic_geometry
  c_grothendieck_topos --> c_etale_cohomology
  c_motives --> c_derived_algebraic_geometry
  c_schemes --> c_derived_algebraic_geometry
  c_schemes --> c_etale_cohomology
  c_schemes --> c_stacks
  c_schemes --> c_weil_conjectures
  c_sheaf_cohomology --> c_etale_cohomology
  c_sheaf_cohomology --> c_gaga
  c_sheaf_cohomology --> c_grothendieck_riemann_roch
  c_sheaf_cohomology --> c_schemes
  c_sheaves --> c_grothendieck_topos
  c_sheaves --> c_schemes
  c_sheaves --> c_sheaf_cohomology
  c_stacks --> c_derived_algebraic_geometry
  c_weil_conjectures --> c_motives
  c_abelian_integrals_and_jacobians --> c_weil_conjectures
  c_algebraic_geometry --> c_schemes
  c_algebraic_geometry --> c_weil_conjectures
  c_algebraic_topology --> c_derived_algebraic_geometry
  c_algebraic_varieties --> c_schemes
  c_category_theory --> c_derived_algebraic_geometry
  c_category_theory --> c_grothendieck_topos
  c_category_theory --> c_schemes
  c_complex_analysis --> c_gaga
  c_derived_algebraic_geometry --> c_gromov_witten_invariants
  c_gaga --> c_hodge_conjecture
  c_gaga --> c_hodge_theory
  c_grothendieck_riemann_roch --> c_algebraic_topology
  c_group_theory --> c_stacks
  c_hodge_conjecture --> c_motives
  c_hodge_theory --> c_motives
  c_motives --> c_hodge_conjecture
  c_riemann_roch_theorem --> c_grothendieck_riemann_roch
  c_riemann_roch_theorem --> c_sheaf_cohomology
  c_stacks --> c_gromov_witten_invariants
  c_weil_conjectures --> c_algebraic_topology
  c_weil_conjectures --> c_hodge_theory
  c_zariski_weil_foundations --> c_schemes
  c_zariski_weil_foundations --> c_weil_conjectures
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_derived_algebraic_geometry,c_etale_cohomology,c_gaga,c_grothendieck_riemann_roch,c_grothendieck_topos,c_motives,c_schemes,c_sheaf_cohomology,c_sheaves,c_stacks,c_weil_conjectures here
  class c_abelian_integrals_and_jacobians,c_algebraic_geometry,c_algebraic_topology,c_algebraic_varieties,c_category_theory,c_complex_analysis,c_gromov_witten_invariants,c_group_theory,c_hodge_conjecture,c_hodge_theory,c_riemann_roch_theorem,c_zariski_weil_foundations ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [A Classical Introduction to Modern Number Theory](https://doi.org/10.1007/978-1-4757-2103-4) — Ireland and Rosen | 1990 | undergrad | textbook | [Weil conjectures](weil-conjectures.md) |
| 2 | ⚠️ [Algebraic Geometry (Graduate Texts in Mathematics 52)](https://link.springer.com/978-0-387-90244-9) — Hartshorne | 1977 | grad | textbook | [Sheaf cohomology and coherent sheaves](sheaf-cohomology.md), [Schemes](schemes.md) |
| 3 | ✅ [Sheaves in Geometry and Logic: A First Introduction to Topos Theory](https://doi.org/10.1007/978-1-4612-0927-0) — Mac Lane and Moerdijk | 1992 | grad | textbook | [Grothendieck topos](grothendieck-topos.md) |
| 4 | ✅ [The Riemann Hypothesis over Finite Fields: From Weil to the Present Day](https://arxiv.org/abs/1509.00797) — Milne | 2015 | grad | survey | [Weil conjectures](weil-conjectures.md), [Motives and the standard conjectures](motives.md) |
| 5 | ⚠️ [The Rising Sea: Foundations of Algebraic Geometry](https://press.princeton.edu/books/hardcover/9780691268668/the-rising-sea) — Vakil | 2025 | grad | textbook | [Sheaves](sheaves.md), [Schemes](schemes.md) |
| 6 | L'anneau d'homologie d'une représentation — Leray | 1946 | research | paper | [Sheaves](sheaves.md) |
| 7 | ✅ [Numbers of solutions of equations in finite fields](https://projecteuclid.org/download/pdf_1/euclid.bams/1183513798) — Weil | 1949 | research | paper | [Weil conjectures](weil-conjectures.md) |
| 8 | ✅ [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) — Serre | 1955 | research | paper | [Sheaf cohomology and coherent sheaves](sheaf-cohomology.md) |
| 9 | ✅ [Géométrie algébrique et géométrie analytique](https://www.numdam.org/articles/10.5802/aif.59/) — Serre | 1956 | research | paper | [GAGA (algebraic = analytic for projective varieties)](gaga.md) |
| 10 | ⚠️ [Neue topologische Methoden in der algebraischen Geometrie (Topological Methods in Algebraic Geometry)](https://zbmath.org/3117161) — Hirzebruch | 1956 | research | book | [Hirzebruch-Riemann-Roch and Grothendieck-Riemann-Roch](grothendieck-riemann-roch.md) |
| 11 | ✅ [Sur quelques points d'algèbre homologique](https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_article) — Grothendieck | 1957 | research | paper | [Sheaf cohomology and coherent sheaves](sheaf-cohomology.md) |
| 12 | ✅ [Le théorème de Riemann-Roch](https://doi.org/10.24033/bsmf.1500) — Borel and Serre | 1958 | research | paper | [Hirzebruch-Riemann-Roch and Grothendieck-Riemann-Roch](grothendieck-riemann-roch.md) |
| 13 | ✅ [Éléments de géométrie algébrique I: Le langage des schémas (EGA I)](https://www.numdam.org/item/PMIHES_1960__4__5_0) — Grothendieck and Dieudonné | 1960 | research | historical-text | [Schemes](schemes.md) |
| 14 | ✅ [Algebraic cycles and the Weil conjectures](https://ncatlab.org/nlab/show/standard+conjectures) — Kleiman | 1968 | research | paper | [Motives and the standard conjectures](motives.md) |
| 15 | ✅ [The irreducibility of the space of curves of given genus](https://numdam.org/articles/10.1007/BF02684599/) — Deligne and Mumford | 1969 | research | paper | [Algebraic stacks](stacks.md) |
| 16 | ✅ [Théorie des topos et cohomologie étale des schémas (SGA 4), Lecture Notes in Mathematics 269, 270, 305](https://link.springer.com/doi/10.1007/BFb0081551) — Artin et al. | 1972 | research | book | [Grothendieck topos](grothendieck-topos.md), [Étale cohomology](etale-cohomology.md) |
| 17 | ✅ [La conjecture de Weil: I](https://www.numdam.org/item/PMIHES_1974__43__273_0/) — Deligne | 1974 | research | paper | [Weil conjectures](weil-conjectures.md) |
| 18 | 🔒 [Étale Cohomology (Princeton Mathematical Series 33)](https://press.princeton.edu/node/8827) — Milne | 1980 | research | textbook | [Étale cohomology](etale-cohomology.md) |
| 19 | ✅ [The Stacks Project](https://stacks.math.columbia.edu) — de Jong and al. | 2005 | research | lecture-notes | [Algebraic stacks](stacks.md) |
| 20 | ✅ [Homotopical Algebraic Geometry II: Geometric Stacks and Applications (Memoirs of the AMS 902)](https://arxiv.org/abs/math/0404373) — Toën and Vezzosi | 2008 | research | book | [Derived and higher algebraic geometry](derived-algebraic-geometry.md) |
| 21 | ✅ [Higher Topos Theory (Annals of Mathematics Studies 170)](https://math.mit.edu/~lurie/papers/higher.pdf) — Lurie | 2009 | research | book | [Derived and higher algebraic geometry](derived-algebraic-geometry.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Sheaves](sheaves.md) | structure | 1946 | ★★★★☆ | settled | 2 | 6 |
| [Weil conjectures](weil-conjectures.md) | theorem | 1949 | ★★★★★ | settled | 4 | 5 |
| [Sheaf cohomology and coherent sheaves](sheaf-cohomology.md) | technique | 1955 | ★★★★☆ | settled | 3 | 4 |
| [GAGA (algebraic = analytic for projective varieties)](gaga.md) | theorem | 1956 | ★★★★☆ | settled | 1 | 5 |
| [Hirzebruch-Riemann-Roch and Grothendieck-Riemann-Roch](grothendieck-riemann-roch.md) | theorem | 1956 | ★★★★★ | settled | 2 | 3 |
| [Schemes](schemes.md) | framework | 1960 | ★★★★☆ | settled | 3 | 10 |
| [Grothendieck topos](grothendieck-topos.md) | structure | 1964 | ★★★★★ | settled | 2 | 3 |
| [Motives and the standard conjectures](motives.md) | framework | 1964 | ★★★★★ | open-problem | 2 | 4 |
| [Étale cohomology](etale-cohomology.md) | technique | 1964 | ★★★★★ | settled | 2 | 7 |
| [Algebraic stacks](stacks.md) | structure | 1969 | ★★★★★ | active-research | 2 | 5 |
| [Derived and higher algebraic geometry](derived-algebraic-geometry.md) | framework | 2004 | ★★★★★ | active-research | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
