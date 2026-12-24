# Non-Euclidean and Riemannian geometry

[Atlas index](../../README.md) › [Space and shape](../README.md) › Non-Euclidean and Riemannian geometry

What happens when Euclid's parallel postulate fails: geometries on saddles and spheres, and Riemann's general idea of curved space measured from the inside, which Einstein later used for gravity.

4 concepts · 8 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_non_euclidean_geometry["Non-Euclidean hyperbolic and elliptic geo…"]
  c_riemannian_geometry["Riemannian geometry"]
  c_connections_parallel_transport["Connections and parallel transport"]
  c_erlangen_program["Klein’s Erlangen programme"]
  c_axiomatic_method(["The axiomatic method"])
  c_calabi_yau_compactification(["Calabi-Yau compactification"])
  c_calabi_yau_manifolds(["Calabi-Yau manifolds"])
  c_characteristic_classes(["Characteristic classes"])
  c_conventionalism(["Conventionalism Poincare"])
  c_differential_geometry(["Differential geometry of curves a…"])
  c_fiber_bundles(["Fibre bundles and vector bundles"])
  c_gauge_theory(["Gauge theory"])
  c_general_relativity(["General relativity and the Einste…"])
  c_geometrization_conjecture(["Thurston’s geometrization conject…"])
  c_manifolds(["Manifolds"])
  c_projective_geometry(["Projective geometry"])
  c_non_euclidean_geometry --> c_erlangen_program
  c_non_euclidean_geometry --> c_riemannian_geometry
  c_riemannian_geometry --> c_connections_parallel_transport
  c_axiomatic_method --> c_non_euclidean_geometry
  c_connections_parallel_transport --> c_characteristic_classes
  c_connections_parallel_transport --> c_fiber_bundles
  c_connections_parallel_transport --> c_gauge_theory
  c_connections_parallel_transport --> c_general_relativity
  c_differential_geometry --> c_riemannian_geometry
  c_erlangen_program --> c_gauge_theory
  c_erlangen_program --> c_geometrization_conjecture
  c_fiber_bundles --> c_connections_parallel_transport
  c_manifolds --> c_connections_parallel_transport
  c_manifolds --> c_riemannian_geometry
  c_non_euclidean_geometry --> c_conventionalism
  c_non_euclidean_geometry --> c_general_relativity
  c_non_euclidean_geometry --> c_geometrization_conjecture
  c_projective_geometry --> c_erlangen_program
  c_projective_geometry --> c_non_euclidean_geometry
  c_riemannian_geometry --> c_calabi_yau_compactification
  c_riemannian_geometry --> c_calabi_yau_manifolds
  c_riemannian_geometry --> c_general_relativity
  classDef here fill:#ddf0dd,stroke:#2ca02c
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_connections_parallel_transport,c_erlangen_program,c_non_euclidean_geometry,c_riemannian_geometry here
  class c_axiomatic_method,c_calabi_yau_compactification,c_calabi_yau_manifolds,c_characteristic_classes,c_conventionalism,c_differential_geometry,c_fiber_bundles,c_gauge_theory,c_general_relativity,c_geometrization_conjecture,c_manifolds,c_projective_geometry ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔒 [On the principles of geometry (O nachalakh geometrii); English: Geometrical Researches on the Theory of Parallels (1840, trans. Halsted 1891)](https://sidoli.w.waseda.jp/Lobachevski_Geometrical_Researches.pdf) — Lobachevsky | 1829 | undergrad | historical-text | [Non-Euclidean (hyperbolic and elliptic) geometry](non-euclidean-geometry.md) |
| 2 | ✅ [Appendix scientiam spatii absolute veram exhibens (The Science Absolute of Space, trans. Halsted 1896)](https://distantreader.org/stacks/trust/uc2/uc2_ark+=13960=t4sj1c94f.txt) — Bolyai | 1832 | undergrad | historical-text | [Non-Euclidean (hyperbolic and elliptic) geometry](non-euclidean-geometry.md) |
| 3 | ⚠️ [Uber die Hypothesen, welche der Geometrie zu Grunde liegen (On the Hypotheses which lie at the Bases of Geometry)](https://emis.univie.ac.at/classics/Riemann/WKCGeom.pdf) — Riemann | 1854 | undergrad | historical-text | [Riemannian geometry](riemannian-geometry.md) |
| 4 | ✅ [A comparative review of recent researches in geometry (Erlangen Programme, English translation of the 1872 Vergleichende Betrachtungen)](https://doi.org/10.1090/S0002-9904-1893-00147-X) — Klein | 1893 | undergrad | historical-text | [Klein's Erlangen programme](erlangen-program.md) |
| 5 | 🔒 [Euclidean and Non-Euclidean Geometries: Development and History](https://zbmath.org/3461018) — Greenberg | 1974 | undergrad | textbook | [Non-Euclidean (hyperbolic and elliptic) geometry](non-euclidean-geometry.md) |
| 6 | 🔒 [Riemannian Geometry](https://zbmath.org/52737) — do Carmo | 1992 | grad | textbook | [Riemannian geometry](riemannian-geometry.md), [Connections and parallel transport](connections-parallel-transport.md) |
| 7 | ✅ [Introduction to Riemannian Manifolds (2nd edition)](https://doi.org/10.1007/978-3-319-91755-9) — Lee | 2018 | grad | textbook | [Riemannian geometry](riemannian-geometry.md) |
| 8 | ✅ [Nozione di parallelismo in una varieta qualunque e conseguente specificazione geometrica della curvatura riemanniana](https://doi.org/10.1007/BF03014898) — Levi-Civita | 1917 | research | paper | [Connections and parallel transport](connections-parallel-transport.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Non-Euclidean (hyperbolic and elliptic) geometry](non-euclidean-geometry.md) | theory | 1829 | ★★☆☆☆ | settled | 3 | 16 |
| [Riemannian geometry](riemannian-geometry.md) | theory | 1854 | ★★★★☆ | settled | 3 | 7 |
| [Klein's Erlangen programme](erlangen-program.md) | framework | 1872 | ★★★☆☆ | settled | 1 | 3 |
| [Connections and parallel transport](connections-parallel-transport.md) | structure | 1917 | ★★★★☆ | settled | 2 | 7 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
