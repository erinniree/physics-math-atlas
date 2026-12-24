# Enumerative geometry and mirror symmetry

[Atlas index](../../README.md) › [Space and shape](../README.md) › Enumerative geometry and mirror symmetry

Counting geometric objects, such as curves on a surface. String theorists found a surprising 'mirror' duality that answered old counting questions, starting an exchange between physics and geometry that continues today.

7 concepts · 9 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_mirror_symmetry["Mirror symmetry"]
  c_gromov_witten_invariants["Gromov-Witten invariants and quantum coho…"]
  c_calabi_yau_manifolds["Calabi-Yau manifolds"]
  c_enumerative_geometry["Enumerative geometry"]
  c_schubert_calculus["Schubert calculus and Grassmannians"]
  c_homological_mirror_symmetry["Homological mirror symmetry"]
  c_syz_conjecture["SYZ conjecture mirror symmetry as T-duali…"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_surfaces(["Algebraic surfaces"])
  c_bezout_theorem(["Bézout’s theorem"])
  c_calabi_yau_compactification(["Calabi-Yau compactification"])
  c_category_theory(["Category theory"])
  c_cubic_surface_27_lines(["The 27 lines on a cubic surface"])
  c_derived_algebraic_geometry(["Derived and higher algebraic geom…"])
  c_hodge_theory(["Hodge theory"])
  c_intersection_theory(["Intersection theory"])
  c_kahler_manifolds(["Kähler manifolds and the Kodaira…"])
  c_linear_algebra(["Linear algebra"])
  c_string_theory(["String theory"])
  c_calabi_yau_manifolds --> c_mirror_symmetry
  c_calabi_yau_manifolds --> c_syz_conjecture
  c_enumerative_geometry --> c_gromov_witten_invariants
  c_enumerative_geometry --> c_mirror_symmetry
  c_enumerative_geometry --> c_schubert_calculus
  c_gromov_witten_invariants --> c_mirror_symmetry
  c_homological_mirror_symmetry --> c_syz_conjecture
  c_mirror_symmetry --> c_homological_mirror_symmetry
  c_mirror_symmetry --> c_syz_conjecture
  c_schubert_calculus --> c_gromov_witten_invariants
  c_algebraic_geometry --> c_mirror_symmetry
  c_algebraic_surfaces --> c_calabi_yau_manifolds
  c_bezout_theorem --> c_enumerative_geometry
  c_calabi_yau_compactification --> c_mirror_symmetry
  c_calabi_yau_manifolds --> c_string_theory
  c_category_theory --> c_homological_mirror_symmetry
  c_cubic_surface_27_lines --> c_enumerative_geometry
  c_derived_algebraic_geometry --> c_gromov_witten_invariants
  c_derived_algebraic_geometry --> c_homological_mirror_symmetry
  c_hodge_theory --> c_mirror_symmetry
  c_intersection_theory --> c_enumerative_geometry
  c_intersection_theory --> c_gromov_witten_invariants
  c_intersection_theory --> c_schubert_calculus
  c_kahler_manifolds --> c_calabi_yau_manifolds
  c_linear_algebra --> c_schubert_calculus
  c_mirror_symmetry --> c_algebraic_geometry
  c_mirror_symmetry --> c_category_theory
  c_mirror_symmetry --> c_string_theory
  c_syz_conjecture --> c_string_theory
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_calabi_yau_manifolds,c_enumerative_geometry,c_gromov_witten_invariants,c_homological_mirror_symmetry,c_mirror_symmetry,c_schubert_calculus,c_syz_conjecture here
  class c_algebraic_geometry,c_algebraic_surfaces,c_bezout_theorem,c_calabi_yau_compactification,c_category_theory,c_cubic_surface_27_lines,c_derived_algebraic_geometry,c_hodge_theory,c_intersection_theory,c_kahler_manifolds,c_linear_algebra,c_string_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The Shape of Inner Space: String Theory and the Geometry of the Universe's Hidden Dimensions](https://www.publishersweekly.com/9780465020232) — Yau and Nadis | 2010 | popular | popular-book | [Calabi-Yau manifolds](calabi-yau-manifolds.md) |
| 2 | ✅ [3264 and All That: A Second Course in Algebraic Geometry](https://www.cambridge.org/core/books/3264-and-all-that/DC062983CC5F8B7CDD37CFEBCCA5FEA4) — Eisenbud and Harris | 2016 | grad | textbook | [Enumerative geometry](enumerative-geometry.md), [Schubert calculus and Grassmannians](schubert-calculus.md) |
| 3 | ✅ [Kalkül der abzählenden Geometrie](https://archive.org/download/kalkulderabza00schurich/kalkulderabza00schurich.pdf) — Schubert | 1879 | research | historical-text | [Enumerative geometry](enumerative-geometry.md), [Schubert calculus and Grassmannians](schubert-calculus.md) |
| 4 | ✅ [On the Ricci curvature of a compact Kahler manifold and the complex Monge-Ampere equation, I](https://doi.org/10.1002/cpa.3160310304) — Yau | 1978 | research | paper | [Calabi-Yau manifolds](calabi-yau-manifolds.md) |
| 5 | ✅ [A pair of Calabi-Yau manifolds as an exactly soluble superconformal theory](https://doi.org/10.1016/0550-3213%2891%2990292-6) — Candelas et al. | 1991 | research | paper | [Mirror symmetry](mirror-symmetry.md) |
| 6 | ✅ [Enumeration of rational curves via torus actions](https://arxiv.org/abs/hep-th/9405035) — Kontsevich | 1995 | research | paper | [Gromov-Witten invariants and quantum cohomology](gromov-witten-invariants.md) |
| 7 | ✅ [Homological algebra of mirror symmetry](https://arxiv.org/abs/alg-geom/9411018) — Kontsevich | 1995 | research | paper | [Homological mirror symmetry](homological-mirror-symmetry.md) |
| 8 | ✅ [Mirror Symmetry is T-Duality](https://arxiv.org/abs/hep-th/9606040) — Strominger et al. | 1996 | research | paper | [SYZ conjecture (mirror symmetry as T-duality)](syz-conjecture.md) |
| 9 | ✅ [Mirror Symmetry (Clay Mathematics Monographs 1)](https://www.claymath.org/resource/mirror-symmetry/) — Hori et al. | 2003 | research | textbook | [Gromov-Witten invariants and quantum cohomology](gromov-witten-invariants.md), [Mirror symmetry](mirror-symmetry.md), [Homological mirror symmetry](homological-mirror-symmetry.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Enumerative geometry](enumerative-geometry.md) | theory | 1879 | ★★★★☆ | active-research | 2 | 4 |
| [Schubert calculus and Grassmannians](schubert-calculus.md) | technique | 1879 | ★★★★☆ | settled | 2 | 4 |
| [Calabi-Yau manifolds](calabi-yau-manifolds.md) | structure | 1978 | ★★★★★ | active-research | 2 | 2 |
| [Gromov-Witten invariants and quantum cohomology](gromov-witten-invariants.md) | theory | 1985 | ★★★★★ | active-research | 2 | 6 |
| [Mirror symmetry](mirror-symmetry.md) | discovery | 1991 | ★★★★★ | active-research | 2 | 7 |
| [Homological mirror symmetry](homological-mirror-symmetry.md) | framework | 1994 | ★★★★★ | active-research | 2 | 6 |
| [SYZ conjecture (mirror symmetry as T-duality)](syz-conjecture.md) | problem | 1996 | ★★★★★ | open-problem | 1 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
