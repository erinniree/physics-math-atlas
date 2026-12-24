# Space and shape

[Atlas index](../README.md) › Space and shape

> **The question:** What is space, what shapes can exist, and what stays the same when you bend them?

Geometry began with measuring land and drawing figures, and grew into the study of every possible kind of space. Here you meet Euclid's geometry and the shock of non-Euclidean geometry, curved surfaces and higher-dimensional manifolds, topology (the study of what does not change when you stretch a shape), and algebraic geometry, where shapes are described by polynomial equations. These ideas became the language of Einstein's gravity and of modern particle physics.

9 topics · 76 concepts · 131 MUST works · 159 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_classical_geometry["Classical geometry<br/>5 concepts"]
  t_non_euclidean_and_riemannian["Non-Euclidean and Riemannian geometry<br/>4 concepts"]
  t_differential_geometry_and_manifolds["Differential geometry and manifolds<br/>9 concepts"]
  t_algebraic_topology["Topology and algebraic topology<br/>8 concepts"]
  t_low_dimensional_topology["Knots, three- and four-dimensional spaces<br/>10 concepts"]
  t_classical_algebraic_geometry["Classical algebraic geometry<br/>15 concepts"]
  t_schemes_and_sheaves["Schemes, sheaves and Grothendieck’s revolut…<br/>11 concepts"]
  t_hodge_theory_and_moduli["Hodge theory, moduli and classification<br/>7 concepts"]
  t_enumerative_and_mirror_geometry["Enumerative geometry and mirror symmetry<br/>7 concepts"]
  t_differential_geometry_and_manifolds -->|11| t_low_dimensional_topology
  t_classical_algebraic_geometry -->|10| t_schemes_and_sheaves
  t_algebraic_topology -->|9| t_low_dimensional_topology
  t_algebraic_topology -->|8| t_differential_geometry_and_manifolds
  t_classical_algebraic_geometry -->|7| t_enumerative_and_mirror_geometry
  t_classical_algebraic_geometry -->|7| t_hodge_theory_and_moduli
  t_non_euclidean_and_riemannian -->|6| t_low_dimensional_topology
  t_differential_geometry_and_manifolds -->|5| t_non_euclidean_and_riemannian
  t_schemes_and_sheaves -->|5| t_hodge_theory_and_moduli
  t_hodge_theory_and_moduli -->|4| t_enumerative_and_mirror_geometry
  t_algebraic_topology -->|3| t_classical_algebraic_geometry
  t_classical_geometry -->|3| t_classical_algebraic_geometry
  t_classical_geometry -->|3| t_non_euclidean_and_riemannian
  t_differential_geometry_and_manifolds -->|3| t_algebraic_topology
  t_differential_geometry_and_manifolds -->|3| t_hodge_theory_and_moduli
  t_non_euclidean_and_riemannian -->|3| t_differential_geometry_and_manifolds
  t_schemes_and_sheaves -->|3| t_enumerative_and_mirror_geometry
  t_algebraic_topology -->|2| t_schemes_and_sheaves
  t_hodge_theory_and_moduli -->|2| t_schemes_and_sheaves
  t_schemes_and_sheaves -->|2| t_algebraic_topology
  t_algebraic_topology -->|1| t_hodge_theory_and_moduli
  t_classical_geometry -->|1| t_algebraic_topology
  t_classical_geometry -->|1| t_differential_geometry_and_manifolds
  t_enumerative_and_mirror_geometry -->|1| t_classical_algebraic_geometry
  t_low_dimensional_topology -->|1| t_classical_algebraic_geometry
  t_non_euclidean_and_riemannian -->|1| t_enumerative_and_mirror_geometry
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT8_spacetime_cosmos(["Spacetime and the cosmos"])
  style x_MT8_spacetime_cosmos fill:#f6f6f6,stroke:#bcbd22,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT0_origins(["Origins ancient to early-modern"])
  style x_MT0_origins fill:#f6f6f6,stroke:#8c6d31,stroke-dasharray:4 3
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT1_number_structure_proof -.->|16| t_classical_algebraic_geometry
  x_MT1_number_structure_proof -.->|9| t_schemes_and_sheaves
  x_MT3_change_continuity -.->|9| t_differential_geometry_and_manifolds
  t_classical_geometry -.->|9| x_MT0_origins
  t_algebraic_topology -.->|7| x_MT1_number_structure_proof
  x_MT0_origins -.->|6| t_classical_geometry
  x_MT1_number_structure_proof -.->|5| t_algebraic_topology
  t_classical_algebraic_geometry -.->|5| x_MT1_number_structure_proof
  t_differential_geometry_and_manifolds -.->|5| x_MT8_spacetime_cosmos
  t_non_euclidean_and_riemannian -.->|5| x_MT8_spacetime_cosmos
  x_MT3_change_continuity -.->|4| t_algebraic_topology
  x_MT3_change_continuity -.->|4| t_classical_algebraic_geometry
  t_classical_geometry -.->|4| x_MT1_number_structure_proof
  t_classical_geometry -.->|4| x_MT9_big_picture
  x_MT1_number_structure_proof -.->|3| t_differential_geometry_and_manifolds
  x_MT3_change_continuity -.->|3| t_low_dimensional_topology
  x_MT7_quantum_world -.->|3| t_low_dimensional_topology
  t_algebraic_topology -.->|3| x_MT3_change_continuity
  t_differential_geometry_and_manifolds -.->|3| x_MT7_quantum_world
  t_classical_geometry -.->|3| x_MT8_spacetime_cosmos
  t_enumerative_and_mirror_geometry -.->|3| x_MT8_spacetime_cosmos
  t_low_dimensional_topology -.->|3| x_MT8_spacetime_cosmos
  t_algebraic_topology -.->|3| x_MT9_big_picture
  t_non_euclidean_and_riemannian -.->|3| x_MT9_big_picture
  x_MT0_origins -.->|2| t_non_euclidean_and_riemannian
  x_MT1_number_structure_proof -.->|2| t_classical_geometry
  x_MT1_number_structure_proof -.->|2| t_enumerative_and_mirror_geometry
  x_MT1_number_structure_proof -.->|2| t_hodge_theory_and_moduli
  x_MT1_number_structure_proof -.->|2| t_non_euclidean_and_riemannian
  x_MT7_quantum_world -.->|2| t_differential_geometry_and_manifolds
  style t_classical_geometry fill:#ddf0dd,stroke:#2ca02c
  style t_non_euclidean_and_riemannian fill:#ddf0dd,stroke:#2ca02c
  style t_differential_geometry_and_manifolds fill:#ddf0dd,stroke:#2ca02c
  style t_algebraic_topology fill:#ddf0dd,stroke:#2ca02c
  style t_low_dimensional_topology fill:#ddf0dd,stroke:#2ca02c
  style t_classical_algebraic_geometry fill:#ddf0dd,stroke:#2ca02c
  style t_schemes_and_sheaves fill:#ddf0dd,stroke:#2ca02c
  style t_hodge_theory_and_moduli fill:#ddf0dd,stroke:#2ca02c
  style t_enumerative_and_mirror_geometry fill:#ddf0dd,stroke:#2ca02c
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Classical geometry](classical-geometry/README.md) | Points, lines, circles, triangles and conic sections, from Euclid through Descartes's coordinates and projective geometry. The starting point for every later idea about space. | 5 | 14 |
| [Non-Euclidean and Riemannian geometry](non-euclidean-and-riemannian/README.md) | What happens when Euclid's parallel postulate fails: geometries on saddles and spheres, and Riemann's general idea of curved space measured from the inside, which Einstein later used for gravity. | 4 | 8 |
| [Differential geometry and manifolds](differential-geometry-and-manifolds/README.md) | Using calculus on curved shapes. Manifolds are spaces that look flat up close but can be curved overall; curvature, connections and fibre bundles are the language of general relativity and gauge theory. | 9 | 15 |
| [Topology and algebraic topology](algebraic-topology/README.md) | Topology studies properties that survive stretching and bending, like the number of holes. Algebraic topology counts and classifies those holes with algebra, giving invariants used everywhere from physics to data analysis. | 8 | 12 |
| [Knots, three- and four-dimensional spaces](low-dimensional-topology/README.md) | Knots, surfaces and the possible shapes of three- and four-dimensional spaces. Highlights are the Poincare conjecture, solved by Perelman, Thurston's geometrisation and the strange behaviour of four dimensions. | 10 | 22 |
| [Classical algebraic geometry](classical-algebraic-geometry/README.md) | Curves and surfaces cut out by polynomial equations, and the counts of how they meet. Riemann surfaces and the Riemann-Roch theorem connected this geometry with calculus and complex numbers. | 15 | 24 |
| [Schemes, sheaves and Grothendieck's revolution](schemes-and-sheaves/README.md) | In the 1950s and 1960s Grothendieck and Serre rebuilt algebraic geometry on new foundations (sheaves and schemes) so that it works over any number system. That rebuild solved the Weil conjectures and fused geometry with number theory. | 11 | 21 |
| [Hodge theory, moduli and classification](hodge-theory-and-moduli/README.md) | Ways to classify all shapes of a given kind: spaces of shapes (moduli spaces), Hodge theory linking topology and algebra, resolution of singularities and the minimal model programme. Home of the Hodge conjecture, a Millennium Problem. | 7 | 11 |
| [Enumerative geometry and mirror symmetry](enumerative-and-mirror-geometry/README.md) | Counting geometric objects, such as curves on a surface. String theorists found a surprising 'mirror' duality that answered old counting questions, starting an exchange between physics and geometry that continues today. | 7 | 9 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 42 | 23 |
| [Change and continuity](../MT3-change-continuity/README.md) | 23 | 6 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 6 | 21 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 5 | 13 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 9 | 9 |
| [The quantum world](../MT7-quantum-world/README.md) | 5 | 9 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 1 | 10 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 5 | 6 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
