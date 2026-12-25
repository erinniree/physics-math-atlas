# Knots, three- and four-dimensional spaces

[Atlas index](../../README.md) › [Space and shape](../README.md) › Knots, three- and four-dimensional spaces

Knots, surfaces and the possible shapes of three- and four-dimensional spaces. Highlights are the Poincare conjecture, solved by Perelman, Thurston's geometrisation and the strange behaviour of four dimensions.

10 concepts · 22 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_topological_quantum_field_theory["Topological quantum field theory"]
  c_poincare_conjecture["Poincare conjecture"]
  c_geometrization_conjecture["Thurston’s geometrization conjecture now…"]
  c_four_manifold_topology["Four-dimensional topology Donaldson and F…"]
  c_hyperbolic_3_manifolds["Hyperbolic 3-manifolds and Mostow rigidity"]
  c_geometric_group_theory["Geometric group theory"]
  c_knot_theory["Knot theory"]
  c_mapping_class_groups_moduli["Mapping class groups and moduli of surfac…"]
  c_ricci_flow["Ricci flow"]
  c_jones_polynomial["Jones polynomial and quantum invariants"]
  c_atiyah_singer_index_theorem(["Atiyah-Singer index theorem"])
  c_exotic_spheres(["Exotic spheres"])
  c_fundamental_group(["Fundamental group"])
  c_manifolds(["Manifolds"])
  c_millennium_prize_problems(["Millennium Prize Problems"])
  c_morse_theory(["Morse theory"])
  c_non_euclidean_geometry(["Non-Euclidean hyperbolic and elli…"])
  c_partial_differential_equations(["Partial differential equations PDE"])
  c_quantum_field_theory(["Quantum field theory"])
  c_quantum_information(["Quantum information theory"])
  c_seiberg_witten_theory(["Seiberg-Witten theory"])
  c_topology(["Topology"])
  c_four_manifold_topology --> c_topological_quantum_field_theory
  c_geometric_group_theory --> c_hyperbolic_3_manifolds
  c_geometrization_conjecture --> c_geometric_group_theory
  c_geometrization_conjecture --> c_hyperbolic_3_manifolds
  c_hyperbolic_3_manifolds --> c_geometric_group_theory
  c_hyperbolic_3_manifolds --> c_geometrization_conjecture
  c_jones_polynomial --> c_topological_quantum_field_theory
  c_knot_theory --> c_hyperbolic_3_manifolds
  c_knot_theory --> c_jones_polynomial
  c_knot_theory --> c_topological_quantum_field_theory
  c_poincare_conjecture --> c_geometrization_conjecture
  c_poincare_conjecture --> c_ricci_flow
  c_ricci_flow --> c_geometrization_conjecture
  c_ricci_flow --> c_poincare_conjecture
  c_atiyah_singer_index_theorem --> c_four_manifold_topology
  c_atiyah_singer_index_theorem --> c_topological_quantum_field_theory
  c_exotic_spheres --> c_four_manifold_topology
  c_exotic_spheres --> c_poincare_conjecture
  c_fundamental_group --> c_geometric_group_theory
  c_fundamental_group --> c_geometrization_conjecture
  c_fundamental_group --> c_hyperbolic_3_manifolds
  c_fundamental_group --> c_knot_theory
  c_fundamental_group --> c_mapping_class_groups_moduli
  c_fundamental_group --> c_poincare_conjecture
  c_jones_polynomial --> c_quantum_information
  c_manifolds --> c_four_manifold_topology
  c_manifolds --> c_poincare_conjecture
  c_manifolds --> c_topological_quantum_field_theory
  c_millennium_prize_problems --> c_poincare_conjecture
  c_morse_theory --> c_four_manifold_topology
  c_morse_theory --> c_poincare_conjecture
  c_non_euclidean_geometry --> c_geometric_group_theory
  c_non_euclidean_geometry --> c_geometrization_conjecture
  c_non_euclidean_geometry --> c_hyperbolic_3_manifolds
  c_non_euclidean_geometry --> c_mapping_class_groups_moduli
  c_partial_differential_equations --> c_poincare_conjecture
  c_partial_differential_equations --> c_ricci_flow
  c_poincare_conjecture --> c_millennium_prize_problems
  c_quantum_field_theory --> c_jones_polynomial
  c_quantum_field_theory --> c_topological_quantum_field_theory
  c_seiberg_witten_theory --> c_topological_quantum_field_theory
  c_topological_quantum_field_theory --> c_quantum_information
  c_topological_quantum_field_theory --> c_seiberg_witten_theory
  c_topology --> c_knot_theory
  c_topology --> c_poincare_conjecture
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_four_manifold_topology,c_geometric_group_theory,c_geometrization_conjecture,c_hyperbolic_3_manifolds,c_jones_polynomial,c_knot_theory,c_mapping_class_groups_moduli,c_poincare_conjecture,c_ricci_flow,c_topological_quantum_field_theory here
  class c_atiyah_singer_index_theorem,c_exotic_spheres,c_fundamental_group,c_manifolds,c_millennium_prize_problems,c_morse_theory,c_non_euclidean_geometry,c_partial_differential_equations,c_quantum_field_theory,c_quantum_information,c_seiberg_witten_theory,c_topology ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔒 [The Poincare Conjecture: In Search of the Shape of the Universe](https://zbmath.org/5188151) — O'Shea | 2007 | popular | popular-book | [Poincare conjecture](poincare-conjecture.md) |
| 2 | 🔒 [The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots](https://zbmath.org/791397) — Adams | 1994 | intro | popular-book | [Knot theory](knot-theory.md), [Jones polynomial and quantum invariants](jones-polynomial.md) |
| 3 | ✅ [Office Hours with a Geometric Group Theorist](https://doi.org/10.1515/9781400885398) — Clay and Margalit | 2017 | undergrad | textbook | [Geometric group theory](geometric-group-theory.md) |
| 4 | 🔒 [Knots and Links](https://zbmath.org/3530652) — Rolfsen | 1976 | grad | textbook | [Knot theory](knot-theory.md) |
| 5 | 🔒 [Three-Dimensional Geometry and Topology, Volume 1 (ed. Silvio Levy)](https://zbmath.org/1014124) — Thurston | 1997 | grad | textbook | [Hyperbolic 3-manifolds and Mostow rigidity](hyperbolic-3-manifolds.md), [Thurston's geometrization conjecture (now theorem)](geometrization-conjecture.md) |
| 6 | 🔗 [The Poincare Conjecture (official problem description)](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf) — Milnor | 2000 | grad | problem-list | [Poincare conjecture](poincare-conjecture.md) |
| 7 | 🔒 [The Wild World of 4-Manifolds](https://zbmath.org/2155784) — Scorpan | 2005 | grad | textbook | [Four-dimensional topology: Donaldson and Freedman](four-manifold-topology.md) |
| 8 | ⚠️ [A Primer on Mapping Class Groups](https://zbmath.org/5960418) — Farb and Margalit | 2011 | grad | textbook | [Mapping class groups and moduli of surfaces](mapping-class-groups-moduli.md) |
| 9 | ✅ [Topological Invariants of Knots and Links](https://doi.org/10.1090/S0002-9947-1928-1501429-1) — Alexander | 1928 | research | paper | [Knot theory](knot-theory.md) |
| 10 | ✅ [The topology of four-dimensional manifolds](https://doi.org/10.4310/jdg/1214437136) — Freedman | 1982 | research | paper | [Four-dimensional topology: Donaldson and Freedman](four-manifold-topology.md) |
| 11 | ✅ [Three dimensional manifolds, Kleinian groups and hyperbolic geometry](https://doi.org/10.1090/S0273-0979-1982-15003-0) — Thurston | 1982 | research | paper | [Hyperbolic 3-manifolds and Mostow rigidity](hyperbolic-3-manifolds.md), [Thurston's geometrization conjecture (now theorem)](geometrization-conjecture.md) |
| 12 | ✅ [Three-manifolds with positive Ricci curvature](https://doi.org/10.4310/jdg/1214436922) — Hamilton | 1982 | research | paper | [Ricci flow](ricci-flow.md) |
| 13 | ✅ [An application of gauge theory to four-dimensional topology](https://doi.org/10.4310/jdg/1214437665) — Donaldson | 1983 | research | paper | [Four-dimensional topology: Donaldson and Freedman](four-manifold-topology.md) |
| 14 | ✅ [A polynomial invariant for knots via von Neumann algebras](https://doi.org/10.1090/S0273-0979-1985-15304-2) — Jones | 1985 | research | paper | [Jones polynomial and quantum invariants](jones-polynomial.md) |
| 15 | ✅ [Hyperbolic groups](https://zbmath.org/4031953) — Gromov | 1987 | research | paper | [Geometric group theory](geometric-group-theory.md) |
| 16 | ✅ [Topological quantum field theories](https://doi.org/10.1007/BF02698547) — Atiyah | 1988 | research | paper | [Topological quantum field theory](topological-quantum-field-theory.md) |
| 17 | ✅ [Topological quantum field theory](https://doi.org/10.1007/BF01223371) — Witten | 1988 | research | paper | [Topological quantum field theory](topological-quantum-field-theory.md) |
| 18 | ✅ [Quantum field theory and the Jones polynomial](https://doi.org/10.1007/BF01217730) — Witten | 1989 | research | paper | [Jones polynomial and quantum invariants](jones-polynomial.md), [Topological quantum field theory](topological-quantum-field-theory.md) |
| 19 | ✅ [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159) — Perelman | 2002 | research | paper | [Poincare conjecture](poincare-conjecture.md), [Ricci flow](ricci-flow.md) |
| 20 | ✅ [Ricci flow with surgery on three-manifolds](https://arxiv.org/abs/math/0303109) — Perelman | 2003 | research | paper | [Poincare conjecture](poincare-conjecture.md), [Thurston's geometrization conjecture (now theorem)](geometrization-conjecture.md) |
| 21 | ✅ [Ricci Flow and the Poincare Conjecture](https://arxiv.org/abs/math/0607607) — Morgan and Tian | 2007 | research | book | [Poincare conjecture](poincare-conjecture.md) |
| 22 | ✅ [Growth of the number of simple closed geodesics on hyperbolic surfaces](https://doi.org/10.4007/annals.2008.168.97) — Mirzakhani | 2008 | research | paper | [Mapping class groups and moduli of surfaces](mapping-class-groups-moduli.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Poincare conjecture](poincare-conjecture.md) | problem | 1904 | ★★★★★ | settled | 5 | 12 |
| [Knot theory](knot-theory.md) | theory | 1928 | ★★☆☆☆ | active-research | 3 | 6 |
| [Mapping class groups and moduli of surfaces](mapping-class-groups-moduli.md) | structure | 1940 | ★★★★★ | active-research | 2 | 1 |
| [Hyperbolic 3-manifolds and Mostow rigidity](hyperbolic-3-manifolds.md) | theorem | 1968 | ★★★★★ | active-research | 2 | 3 |
| [Four-dimensional topology: Donaldson and Freedman](four-manifold-topology.md) | discovery | 1982 | ★★★★★ | open-problem | 3 | 8 |
| [Ricci flow](ricci-flow.md) | technique | 1982 | ★★★★★ | active-research | 2 | 5 |
| [Thurston's geometrization conjecture (now theorem)](geometrization-conjecture.md) | theorem | 1982 | ★★★★★ | settled | 3 | 6 |
| [Jones polynomial and quantum invariants](jones-polynomial.md) | discovery | 1985 | ★★★★☆ | active-research | 3 | 2 |
| [Geometric group theory](geometric-group-theory.md) | framework | 1987 | ★★★★☆ | active-research | 2 | 3 |
| [Topological quantum field theory](topological-quantum-field-theory.md) | framework | 1988 | ★★★★★ | active-research | 3 | 7 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
