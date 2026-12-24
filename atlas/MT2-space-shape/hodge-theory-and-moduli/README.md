# Hodge theory, moduli and classification

[Atlas index](../../README.md) › [Space and shape](../README.md) › Hodge theory, moduli and classification

Ways to classify all shapes of a given kind: spaces of shapes (moduli spaces), Hodge theory linking topology and algebra, resolution of singularities and the minimal model programme. Home of the Hodge conjecture, a Millennium Problem.

7 concepts · 11 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_hodge_theory["Hodge theory"]
  c_moduli_of_curves["Moduli spaces of curves"]
  c_geometric_invariant_theory["Geometric invariant theory GIT"]
  c_kahler_manifolds["Kähler manifolds and the Kodaira embeddin…"]
  c_hodge_conjecture["Hodge conjecture"]
  c_variation_of_hodge_structure["Variations of Hodge structure, periods an…"]
  c_hodge_theory_of_matroids["Hodge theory beyond geometry log-concavit…"]
  c_abelian_integrals_and_jacobians(["Abel’s theorem, Jacobians and abe…"])
  c_algebraic_curves(["Algebraic curves"])
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_topology(["Algebraic topology"])
  c_algebraic_varieties(["Algebraic varieties and projectiv…"])
  c_calabi_yau_manifolds(["Calabi-Yau manifolds"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_differential_geometry(["Differential geometry of curves a…"])
  c_gaga(["GAGA algebraic = analytic for pro…"])
  c_gauge_theory(["Gauge theory"])
  c_mirror_symmetry(["Mirror symmetry"])
  c_motives(["Motives and the standard conjectu…"])
  c_geometric_invariant_theory --> c_moduli_of_curves
  c_hodge_theory --> c_hodge_conjecture
  c_hodge_theory --> c_hodge_theory_of_matroids
  c_hodge_theory --> c_variation_of_hodge_structure
  c_kahler_manifolds --> c_hodge_theory
  c_moduli_of_curves --> c_geometric_invariant_theory
  c_variation_of_hodge_structure --> c_moduli_of_curves
  c_abelian_integrals_and_jacobians --> c_moduli_of_curves
  c_algebraic_curves --> c_moduli_of_curves
  c_algebraic_geometry --> c_hodge_theory
  c_algebraic_topology --> c_hodge_theory
  c_algebraic_varieties --> c_geometric_invariant_theory
  c_complex_analysis --> c_kahler_manifolds
  c_differential_geometry --> c_hodge_theory
  c_differential_geometry --> c_kahler_manifolds
  c_gaga --> c_hodge_conjecture
  c_gaga --> c_hodge_theory
  c_geometric_invariant_theory --> c_gauge_theory
  c_hodge_conjecture --> c_motives
  c_hodge_theory --> c_mirror_symmetry
  c_hodge_theory --> c_motives
  c_kahler_manifolds --> c_calabi_yau_manifolds
  c_motives --> c_hodge_conjecture
  c_variation_of_hodge_structure --> c_mirror_symmetry
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_geometric_invariant_theory,c_hodge_conjecture,c_hodge_theory,c_hodge_theory_of_matroids,c_kahler_manifolds,c_moduli_of_curves,c_variation_of_hodge_structure here
  class c_abelian_integrals_and_jacobians,c_algebraic_curves,c_algebraic_geometry,c_algebraic_topology,c_algebraic_varieties,c_calabi_yau_manifolds,c_complex_analysis,c_differential_geometry,c_gaga,c_gauge_theory,c_mirror_symmetry,c_motives ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Principles of Algebraic Geometry](https://search.worldcat.org/oclc/3843444) — Griffiths and Harris | 1978 | grad | textbook | [Hodge theory](hodge-theory.md), [Kähler manifolds and the Kodaira embedding theorem](kahler-manifolds.md) |
| 2 | Complex Geometry: An Introduction — Huybrechts | 2005 | grad | textbook | [Kähler manifolds and the Kodaira embedding theorem](kahler-manifolds.md) |
| 3 | 🔒 [The Theory and Applications of Harmonic Integrals](https://www.ams.org/bull/1944-50-01/S0002-9904-1944-08054-3) — Hodge | 1941 | research | book | [Hodge theory](hodge-theory.md) |
| 4 | ⚠️ [Geometric Invariant Theory](https://link.springer.com/book/9783540569633) — Mumford | 1965 | research | book | [Geometric invariant theory (GIT)](geometric-invariant-theory.md) |
| 5 | Periods of integrals on algebraic manifolds I, II — Griffiths | 1968 | research | paper | [Variations of Hodge structure, periods and mixed Hodge theory](variation-of-hodge-structure.md) |
| 6 | ✅ [The irreducibility of the space of curves of given genus](https://numdam.org/articles/10.1007/BF02684599/) — Deligne and Mumford | 1969 | research | paper | [Moduli spaces of curves](moduli-of-curves.md) |
| 7 | ✅ [Théorie de Hodge II](https://numdam.org/item/PMIHES_1971__40__5_0/) — Deligne | 1971 | research | paper | [Variations of Hodge structure, periods and mixed Hodge theory](variation-of-hodge-structure.md) |
| 8 | ✅ [Moduli of Curves (GTM 187)](https://link.springer.com/book/10.1007/b98867) — Harris and Morrison | 1998 | research | textbook | [Moduli spaces of curves](moduli-of-curves.md) |
| 9 | ✅ [Hodge Theory and Complex Algebraic Geometry I and II](https://www.cambridge.org/core/books/hodge-theory-and-complex-algebraic-geometry-i/A6E52939BA107FFCB5A901D5B5D88025) — Voisin | 2002 | research | textbook | [Hodge theory](hodge-theory.md), [Hodge conjecture](hodge-conjecture.md) |
| 10 | 🔗 [The Hodge Conjecture (Millennium Prize Problem description)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) — Deligne | 2006 | research | problem-list | [Hodge conjecture](hodge-conjecture.md) |
| 11 | ✅ [Hodge theory for combinatorial geometries](https://annals.math.princeton.edu/2018/188-2/p01) — Adiprasito et al. | 2018 | research | paper | [Hodge theory beyond geometry (log-concavity and matroids)](hodge-theory-of-matroids.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Moduli spaces of curves](moduli-of-curves.md) | structure | 1857 | ★★★★★ | active-research | 2 | 9 |
| [Hodge theory](hodge-theory.md) | theory | 1941 | ★★★★★ | active-research | 3 | 7 |
| [Hodge conjecture](hodge-conjecture.md) | problem | 1950 | ★★★★★ | open-problem | 2 | 5 |
| [Kähler manifolds and the Kodaira embedding theorem](kahler-manifolds.md) | structure | 1954 | ★★★★☆ | settled | 2 | 3 |
| [Geometric invariant theory (GIT)](geometric-invariant-theory.md) | technique | 1965 | ★★★★★ | settled | 1 | 3 |
| [Variations of Hodge structure, periods and mixed Hodge theory](variation-of-hodge-structure.md) | theory | 1968 | ★★★★★ | active-research | 2 | 3 |
| [Hodge theory beyond geometry (log-concavity and matroids)](hodge-theory-of-matroids.md) | discovery | 2018 | ★★★★★ | active-research | 1 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
