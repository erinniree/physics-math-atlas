# Differential geometry and manifolds

[Atlas index](../../README.md) › [Space and shape](../README.md) › Differential geometry and manifolds

Using calculus on curved shapes. Manifolds are spaces that look flat up close but can be curved overall; curvature, connections and fibre bundles are the language of general relativity and gauge theory.

9 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_differential_geometry["Differential geometry of curves and surfa…"]
  c_manifolds["Manifolds"]
  c_atiyah_singer_index_theorem["Atiyah-Singer index theorem"]
  c_fiber_bundles["Fibre bundles and vector bundles"]
  c_characteristic_classes["Characteristic classes"]
  c_gauss_bonnet_theorem["Gauss-Bonnet theorem"]
  c_exotic_spheres["Exotic spheres"]
  c_morse_theory["Morse theory"]
  c_theorema_egregium["Gauss’s Theorema Egregium"]
  c_anomalies(["Quantum anomalies"])
  c_berry_phase(["Berry phase geometric phase"])
  c_calculus(["Calculus differential and integral"])
  c_connections_parallel_transport(["Connections and parallel transport"])
  c_four_manifold_topology(["Four-dimensional topology Donalds…"])
  c_gauge_fields_as_connections(["Gauge fields as connections on fi…"])
  c_gauge_theory(["Gauge theory"])
  c_homotopy_groups(["Homotopy groups and homotopy grou…"])
  c_k_theory_bott_periodicity(["Topological K-theory and Bott per…"])
  c_poincare_conjecture(["Poincare conjecture"])
  c_riemannian_geometry(["Riemannian geometry"])
  c_topological_phases(["Topological phases of matter"])
  c_characteristic_classes --> c_atiyah_singer_index_theorem
  c_characteristic_classes --> c_exotic_spheres
  c_differential_geometry --> c_atiyah_singer_index_theorem
  c_differential_geometry --> c_gauss_bonnet_theorem
  c_differential_geometry --> c_manifolds
  c_differential_geometry --> c_theorema_egregium
  c_fiber_bundles --> c_characteristic_classes
  c_gauss_bonnet_theorem --> c_atiyah_singer_index_theorem
  c_gauss_bonnet_theorem --> c_characteristic_classes
  c_manifolds --> c_differential_geometry
  c_manifolds --> c_exotic_spheres
  c_manifolds --> c_fiber_bundles
  c_manifolds --> c_morse_theory
  c_theorema_egregium --> c_gauss_bonnet_theorem
  c_anomalies --> c_atiyah_singer_index_theorem
  c_atiyah_singer_index_theorem --> c_anomalies
  c_atiyah_singer_index_theorem --> c_four_manifold_topology
  c_atiyah_singer_index_theorem --> c_topological_phases
  c_berry_phase --> c_fiber_bundles
  c_calculus --> c_differential_geometry
  c_calculus --> c_manifolds
  c_characteristic_classes --> c_four_manifold_topology
  c_characteristic_classes --> c_k_theory_bott_periodicity
  c_characteristic_classes --> c_topological_phases
  c_connections_parallel_transport --> c_characteristic_classes
  c_connections_parallel_transport --> c_fiber_bundles
  c_differential_geometry --> c_berry_phase
  c_differential_geometry --> c_gauge_fields_as_connections
  c_differential_geometry --> c_poincare_conjecture
  c_differential_geometry --> c_riemannian_geometry
  c_exotic_spheres --> c_four_manifold_topology
  c_exotic_spheres --> c_poincare_conjecture
  c_fiber_bundles --> c_connections_parallel_transport
  c_fiber_bundles --> c_gauge_fields_as_connections
  c_fiber_bundles --> c_gauge_theory
  c_fiber_bundles --> c_k_theory_bott_periodicity
  c_gauge_theory --> c_fiber_bundles
  c_gauss_bonnet_theorem --> c_topological_phases
  c_homotopy_groups --> c_exotic_spheres
  c_homotopy_groups --> c_fiber_bundles
  c_k_theory_bott_periodicity --> c_atiyah_singer_index_theorem
  c_manifolds --> c_connections_parallel_transport
  c_manifolds --> c_four_manifold_topology
  c_manifolds --> c_poincare_conjecture
  c_manifolds --> c_riemannian_geometry
  c_morse_theory --> c_four_manifold_topology
  c_morse_theory --> c_k_theory_bott_periodicity
  c_morse_theory --> c_poincare_conjecture
  c_riemannian_geometry --> c_gauss_bonnet_theorem
  c_theorema_egregium --> c_riemannian_geometry
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_atiyah_singer_index_theorem,c_characteristic_classes,c_differential_geometry,c_exotic_spheres,c_fiber_bundles,c_gauss_bonnet_theorem,c_manifolds,c_morse_theory,c_theorema_egregium here
  class c_anomalies,c_berry_phase,c_calculus,c_connections_parallel_transport,c_four_manifold_topology,c_gauge_fields_as_connections,c_gauge_theory,c_homotopy_groups,c_k_theory_bott_periodicity,c_poincare_conjecture,c_riemannian_geometry,c_topological_phases ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Disquisitiones generales circa superficies curvas (General Investigations of Curved Surfaces)](https://www.gutenberg.org/ebooks/36856) — Gauss | 1827 | undergrad | historical-text | [Gauss's Theorema Egregium](theorema-egregium.md) |
| 2 | ⚠️ [Uber die Hypothesen, welche der Geometrie zu Grunde liegen (On the Hypotheses which lie at the Bases of Geometry)](https://emis.univie.ac.at/classics/Riemann/WKCGeom.pdf) — Riemann | 1854 | undergrad | historical-text | [Manifolds](manifolds.md) |
| 3 | ✅ [Topology from the Differentiable Viewpoint](https://zbmath.org/1950480) — Milnor | 1965 | undergrad | textbook | [Manifolds](manifolds.md) |
| 4 | 🔒 [Differential Geometry of Curves and Surfaces](https://www.biblio.com/9780486806990) — do Carmo | 1976 | undergrad | textbook | [Differential geometry of curves and surfaces](differential-geometry.md), [Gauss-Bonnet theorem](gauss-bonnet-theorem.md) |
| 5 | ✅ [Visual Differential Geometry and Forms: A Mathematical Drama in Five Acts](https://doi.org/10.1515/9780691219899) — Needham | 2021 | undergrad | textbook | [Differential geometry of curves and surfaces](differential-geometry.md), [Gauss's Theorema Egregium](theorema-egregium.md) |
| 6 | 🔒 [The Topology of Fibre Bundles](https://zbmath.org/3086604) — Steenrod | 1951 | grad | book | [Fibre bundles and vector bundles](fiber-bundles.md) |
| 7 | ✅ [Morse Theory](https://doi.org/10.1515/9781400881802) — Milnor | 1963 | grad | textbook | [Morse theory](morse-theory.md) |
| 8 | ✅ [Characteristic Classes](https://doi.org/10.1515/9781400881826) — Milnor and Stasheff | 1974 | grad | textbook | [Characteristic classes](characteristic-classes.md), [Fibre bundles and vector bundles](fiber-bundles.md) |
| 9 | 🔒 [Geometry, Topology and Physics (2nd edition)](https://zbmath.org/2018408) — Nakahara | 2003 | grad | textbook | [Atiyah-Singer index theorem](atiyah-singer-index-theorem.md) |
| 10 | ✅ [Introduction to Smooth Manifolds (2nd edition)](https://link.springer.com/book/10.1007/978-1-4419-9982-5) — Lee | 2012 | grad | textbook | [Manifolds](manifolds.md) |
| 11 | ✅ [A Simple Intrinsic Proof of the Gauss-Bonnet Formula for Closed Riemannian Manifolds](https://doi.org/10.2307/1969302) — Chern | 1944 | research | paper | [Gauss-Bonnet theorem](gauss-bonnet-theorem.md), [Characteristic classes](characteristic-classes.md) |
| 12 | ✅ [On Manifolds Homeomorphic to the 7-Sphere](https://doi.org/10.2307/1969983) — Milnor | 1956 | research | paper | [Exotic spheres](exotic-spheres.md) |
| 13 | ✅ [Groups of Homotopy Spheres: I](https://doi.org/10.2307/1970128) — Kervaire and Milnor | 1963 | research | paper | [Exotic spheres](exotic-spheres.md) |
| 14 | ✅ [The index of elliptic operators on compact manifolds](https://doi.org/10.1090/S0002-9904-1963-10957-X) — Atiyah and Singer | 1963 | research | paper | [Atiyah-Singer index theorem](atiyah-singer-index-theorem.md) |
| 15 | ✅ [The Index of Elliptic Operators: I](https://doi.org/10.2307/1970715) — Atiyah and Singer | 1968 | research | paper | [Atiyah-Singer index theorem](atiyah-singer-index-theorem.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Differential geometry of curves and surfaces](differential-geometry.md) | theory | 1827 | ★★★☆☆ | settled | 2 | 24 |
| [Gauss's Theorema Egregium](theorema-egregium.md) | theorem | 1827 | ★★★☆☆ | settled | 2 | 1 |
| [Gauss-Bonnet theorem](gauss-bonnet-theorem.md) | theorem | 1848 | ★★★☆☆ | settled | 2 | 4 |
| [Manifolds](manifolds.md) | structure | 1854 | ★★★★☆ | settled | 3 | 22 |
| [Morse theory](morse-theory.md) | technique | 1934 | ★★★★☆ | settled | 1 | 3 |
| [Characteristic classes](characteristic-classes.md) | technique | 1946 | ★★★★☆ | settled | 2 | 10 |
| [Fibre bundles and vector bundles](fiber-bundles.md) | structure | 1951 | ★★★★☆ | settled | 2 | 12 |
| [Exotic spheres](exotic-spheres.md) | discovery | 1956 | ★★★★★ | active-research | 2 | 2 |
| [Atiyah-Singer index theorem](atiyah-singer-index-theorem.md) | theorem | 1963 | ★★★★★ | settled | 3 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
