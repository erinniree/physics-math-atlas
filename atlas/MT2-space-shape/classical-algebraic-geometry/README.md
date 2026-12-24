# Classical algebraic geometry

[Atlas index](../../README.md) › [Space and shape](../README.md) › Classical algebraic geometry

Curves and surfaces cut out by polynomial equations, and the counts of how they meet. Riemann surfaces and the Riemann-Roch theorem connected this geometry with calculus and complex numbers.

15 concepts · 24 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_algebraic_geometry["Algebraic geometry"]
  c_algebraic_varieties["Algebraic varieties and projective space"]
  c_algebraic_curves["Algebraic curves"]
  c_riemann_surfaces["Riemann surfaces"]
  c_intersection_theory["Intersection theory"]
  c_algebraic_surfaces["Algebraic surfaces"]
  c_hilbert_nullstellensatz["Hilbert’s Nullstellensatz and basis theor…"]
  c_italian_school_birational_geometry["The Italian school and birational classif…"]
  c_zariski_weil_foundations["Zariski-Weil foundations abstract varieti…"]
  c_abelian_integrals_and_jacobians["Abel’s theorem, Jacobians and abelian var…"]
  c_minimal_model_program["Minimal model programme Mori programme"]
  c_resolution_of_singularities["Resolution of singularities"]
  c_riemann_roch_theorem["Riemann-Roch theorem"]
  c_bezout_theorem["Bézout’s theorem"]
  c_cubic_surface_27_lines["The 27 lines on a cubic surface"]
  c_analytic_geometry(["Analytic coordinate geometry"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_enumerative_geometry(["Enumerative geometry"])
  c_grobner_bases(["Gröbner bases"])
  c_grothendieck_riemann_roch(["Hirzebruch-Riemann-Roch and Groth…"])
  c_hodge_theory(["Hodge theory"])
  c_linear_algebra(["Linear algebra"])
  c_mirror_symmetry(["Mirror symmetry"])
  c_moduli_of_curves(["Moduli spaces of curves"])
  c_rings_and_fields(["Rings and fields"])
  c_schemes(["Schemes"])
  c_weil_conjectures(["Weil conjectures"])
  c_algebraic_curves --> c_algebraic_surfaces
  c_algebraic_curves --> c_italian_school_birational_geometry
  c_algebraic_curves --> c_riemann_roch_theorem
  c_algebraic_curves --> c_riemann_surfaces
  c_algebraic_geometry --> c_algebraic_curves
  c_algebraic_surfaces --> c_minimal_model_program
  c_algebraic_varieties --> c_algebraic_curves
  c_algebraic_varieties --> c_bezout_theorem
  c_algebraic_varieties --> c_cubic_surface_27_lines
  c_algebraic_varieties --> c_hilbert_nullstellensatz
  c_algebraic_varieties --> c_intersection_theory
  c_algebraic_varieties --> c_italian_school_birational_geometry
  c_algebraic_varieties --> c_resolution_of_singularities
  c_bezout_theorem --> c_intersection_theory
  c_hilbert_nullstellensatz --> c_zariski_weil_foundations
  c_italian_school_birational_geometry --> c_algebraic_surfaces
  c_italian_school_birational_geometry --> c_minimal_model_program
  c_italian_school_birational_geometry --> c_zariski_weil_foundations
  c_resolution_of_singularities --> c_minimal_model_program
  c_riemann_surfaces --> c_abelian_integrals_and_jacobians
  c_riemann_surfaces --> c_algebraic_surfaces
  c_riemann_surfaces --> c_riemann_roch_theorem
  c_zariski_weil_foundations --> c_resolution_of_singularities
  c_abelian_integrals_and_jacobians --> c_moduli_of_curves
  c_abelian_integrals_and_jacobians --> c_weil_conjectures
  c_algebraic_curves --> c_moduli_of_curves
  c_algebraic_geometry --> c_hodge_theory
  c_algebraic_geometry --> c_mirror_symmetry
  c_algebraic_geometry --> c_schemes
  c_algebraic_geometry --> c_weil_conjectures
  c_algebraic_varieties --> c_schemes
  c_analytic_geometry --> c_algebraic_geometry
  c_analytic_geometry --> c_algebraic_varieties
  c_bezout_theorem --> c_enumerative_geometry
  c_complex_analysis --> c_abelian_integrals_and_jacobians
  c_complex_analysis --> c_algebraic_geometry
  c_complex_analysis --> c_riemann_surfaces
  c_cubic_surface_27_lines --> c_enumerative_geometry
  c_grobner_bases --> c_algebraic_geometry
  c_hilbert_nullstellensatz --> c_grobner_bases
  c_hilbert_nullstellensatz --> c_schemes
  c_intersection_theory --> c_enumerative_geometry
  c_intersection_theory --> c_grothendieck_riemann_roch
  c_linear_algebra --> c_algebraic_geometry
  c_linear_algebra --> c_algebraic_varieties
  c_minimal_model_program --> c_moduli_of_curves
  c_mirror_symmetry --> c_algebraic_geometry
  c_resolution_of_singularities --> c_hodge_theory
  c_riemann_roch_theorem --> c_grothendieck_riemann_roch
  c_riemann_surfaces --> c_moduli_of_curves
  c_rings_and_fields --> c_algebraic_geometry
  c_rings_and_fields --> c_hilbert_nullstellensatz
  c_zariski_weil_foundations --> c_schemes
  c_zariski_weil_foundations --> c_weil_conjectures
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_abelian_integrals_and_jacobians,c_algebraic_curves,c_algebraic_geometry,c_algebraic_surfaces,c_algebraic_varieties,c_bezout_theorem,c_cubic_surface_27_lines,c_hilbert_nullstellensatz,c_intersection_theory,c_italian_school_birational_geometry,c_minimal_model_program,c_resolution_of_singularities,c_riemann_roch_theorem,c_riemann_surfaces,c_zariski_weil_foundations here
  class c_analytic_geometry,c_complex_analysis,c_enumerative_geometry,c_grobner_bases,c_grothendieck_riemann_roch,c_hodge_theory,c_linear_algebra,c_mirror_symmetry,c_moduli_of_curves,c_rings_and_fields,c_schemes,c_weil_conjectures ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Algebraic Curves: An Introduction to Algebraic Geometry](https://dept.math.lsa.umich.edu/~wfulton/CurveBook.pdf) — Fulton | 1969 | undergrad | textbook | [Algebraic curves](algebraic-curves.md), [Bézout's theorem](bezout-theorem.md), [Riemann-Roch theorem](riemann-roch-theorem.md) |
| 2 | ⚠️ [Undergraduate Algebraic Geometry (LMS Student Texts 12)](https://old.maa.org/node/106884) — Reid | 1988 | undergrad | textbook | [Algebraic geometry](algebraic-geometry.md), [Algebraic varieties and projective space](algebraic-varieties.md), [The 27 lines on a cubic surface](cubic-surface-27-lines.md) |
| 3 | 🔗 [Complex Algebraic Curves (LMS Student Texts 23)](https://www.cambridge.org/core/books/complex-algebraic-curves/1DA895ACD18127789DC05F212A8330E7) — Kirwan | 1992 | undergrad | textbook | [Algebraic curves](algebraic-curves.md), [Riemann surfaces](riemann-surfaces.md) |
| 4 | [Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra (4th edition)](https://link.springer.com/10.1007/978-3-319-16721-3) — Cox et al. | 2015 | undergrad | textbook | [Algebraic geometry](algebraic-geometry.md), [Hilbert's Nullstellensatz and basis theorem](hilbert-nullstellensatz.md) |
| 5 | ⚠️ [Algebraic Geometry (Graduate Texts in Mathematics 52)](https://link.springer.com/978-0-387-90244-9) — Hartshorne | 1977 | grad | textbook | [Algebraic geometry](algebraic-geometry.md), [Riemann-Roch theorem](riemann-roch-theorem.md), [Algebraic surfaces](algebraic-surfaces.md) |
| 6 | [Complex Algebraic Surfaces (2nd edition, LMS Student Texts 34)](https://doi.org/10.1017/CBO9780511623936) — Beauville | 1996 | grad | textbook | [Algebraic surfaces](algebraic-surfaces.md), [The Italian school and birational classification of surfaces](italian-school-birational-geometry.md) |
| 7 | Lectures on Resolution of Singularities (Annals of Mathematics Studies 166) — Kollár | 2007 | grad | textbook | [Resolution of singularities](resolution-of-singularities.md) |
| 8 | [Basic Algebraic Geometry 1: Varieties in Projective Space (3rd edition)](https://link.springer.com/book/10.1007/978-3-642-37956-7) — Shafarevich | 2013 | grad | textbook | [Algebraic varieties and projective space](algebraic-varieties.md) |
| 9 | [3264 and All That: A Second Course in Algebraic Geometry](https://www.cambridge.org/core/books/3264-and-all-that/DC062983CC5F8B7CDD37CFEBCCA5FEA4) — Eisenbud and Harris | 2016 | grad | textbook | [Intersection theory](intersection-theory.md) |
| 10 | 🔒 [Théorie générale des équations algébriques](https://press.princeton.edu/isbn/9780691114323) — Bézout | 1779 | research | historical-text | [Bézout's theorem](bezout-theorem.md) |
| 11 | Mémoire sur une propriété générale d'une classe très étendue de fonctions transcendantes — Abel | 1841 | research | historical-text | [Abel's theorem, Jacobians and abelian varieties](abelian-integrals-and-jacobians.md) |
| 12 | On the triple tangent planes of surfaces of the third order — Cayley | 1849 | research | historical-text | [The 27 lines on a cubic surface](cubic-surface-27-lines.md) |
| 13 | 🔒 [Theorie der Abel'schen Functionen](https://eudml.org/doc/147699) — Riemann | 1857 | research | historical-text | [Riemann surfaces](riemann-surfaces.md) |
| 14 | Ueber die Anzahl der willkürlichen Constanten in algebraischen Functionen — Roch | 1865 | research | historical-text | [Riemann-Roch theorem](riemann-roch-theorem.md) |
| 15 | 🔒 [Über die vollen Invariantensysteme](https://eudml.org/doc/157652) — Hilbert | 1893 | research | historical-text | [Hilbert's Nullstellensatz and basis theorem](hilbert-nullstellensatz.md) |
| 16 | The compactness of the Riemann manifold of an abstract field of algebraic functions — Zariski | 1944 | research | paper | [Zariski-Weil foundations (abstract varieties, Zariski topology)](zariski-weil-foundations.md) |
| 17 | ✅ [Foundations of Algebraic Geometry](https://en.wikipedia.org/wiki/Foundations_of_Algebraic_Geometry) — Weil | 1946 | research | book | [Zariski-Weil foundations (abstract varieties, Zariski topology)](zariski-weil-foundations.md) |
| 18 | Le superficie algebriche — Enriques | 1949 | research | historical-text | [The Italian school and birational classification of surfaces](italian-school-birational-geometry.md) |
| 19 | ✅ [Resolution of singularities of an algebraic variety over a field of characteristic zero I, II](https://doi.org/10.2307/1970486) — Hironaka | 1964 | research | paper | [Resolution of singularities](resolution-of-singularities.md) |
| 20 | Abelian Varieties — Mumford | 1970 | research | textbook | [Abel's theorem, Jacobians and abelian varieties](abelian-integrals-and-jacobians.md) |
| 21 | ✅ [Threefolds Whose Canonical Bundles Are Not Numerically Effective](https://doi.org/10.2307/2007050) — Mori | 1982 | research | paper | [Minimal model programme (Mori programme)](minimal-model-program.md) |
| 22 | ✅ [Intersection Theory](https://link.springer.com/book/10.1007/978-1-4612-1700-8) — Fulton | 1984 | research | textbook | [Intersection theory](intersection-theory.md) |
| 23 | [Birational Geometry of Algebraic Varieties (Cambridge Tracts in Mathematics 134)](https://search.worldcat.org/oclc/39147883) — Kollár and Mori | 1998 | research | textbook | [Minimal model programme (Mori programme)](minimal-model-program.md) |
| 24 | [Existence of minimal models for varieties of log general type](https://arxiv.org/abs/math/0610203) — Birkar et al. | 2010 | research | paper | [Minimal model programme (Mori programme)](minimal-model-program.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Algebraic geometry](algebraic-geometry.md) | framework | 1637 | ★★★☆☆ | active-research | 3 | 22 |
| [Algebraic curves](algebraic-curves.md) | structure | 1704 | ★★☆☆☆ | settled | 2 | 9 |
| [Bézout's theorem](bezout-theorem.md) | theorem | 1779 | ★★☆☆☆ | settled | 2 | 2 |
| [Algebraic varieties and projective space](algebraic-varieties.md) | structure | 1822 | ★★☆☆☆ | settled | 2 | 7 |
| [Abel's theorem, Jacobians and abelian varieties](abelian-integrals-and-jacobians.md) | theorem | 1826 | ★★★★☆ | settled | 2 | 2 |
| [The 27 lines on a cubic surface](cubic-surface-27-lines.md) | theorem | 1849 | ★★★☆☆ | settled | 2 | 2 |
| [Riemann surfaces](riemann-surfaces.md) | structure | 1857 | ★★★☆☆ | settled | 2 | 4 |
| [Riemann-Roch theorem](riemann-roch-theorem.md) | theorem | 1865 | ★★★☆☆ | settled | 3 | 2 |
| [Hilbert's Nullstellensatz and basis theorem](hilbert-nullstellensatz.md) | theorem | 1893 | ★★★☆☆ | settled | 2 | 5 |
| [Algebraic surfaces](algebraic-surfaces.md) | structure | 1896 | ★★★★☆ | settled | 2 | 2 |
| [The Italian school and birational classification of surfaces](italian-school-birational-geometry.md) | theory | 1896 | ★★★★☆ | settled | 2 | 3 |
| [Zariski-Weil foundations (abstract varieties, Zariski topology)](zariski-weil-foundations.md) | framework | 1944 | ★★★★☆ | settled | 2 | 2 |
| [Intersection theory](intersection-theory.md) | theory | 1946 | ★★★★☆ | settled | 2 | 2 |
| [Resolution of singularities](resolution-of-singularities.md) | theorem | 1964 | ★★★★☆ | active-research | 2 | 2 |
| [Minimal model programme (Mori programme)](minimal-model-program.md) | framework | 1982 | ★★★★★ | active-research | 3 | 4 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
