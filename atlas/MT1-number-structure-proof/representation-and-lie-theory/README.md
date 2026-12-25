# Lie theory and representations

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Lie theory and representations

Lie groups describe continuous symmetries such as rotations; representation theory turns abstract symmetries into concrete matrices. Together they classify elementary particles and organise much of modern mathematics.

11 concepts · 22 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_representation_theory["Representation theory"]
  c_lie_groups_lie_algebras["Lie groups and Lie algebras"]
  c_character_theory["Character theory of finite groups"]
  c_wigner_classification["Wigner’s classification of particles"]
  c_killing_cartan_classification["Killing-Cartan classification of simple L…"]
  c_peter_weyl_theorem["Peter-Weyl theorem"]
  c_vertex_operator_algebras["Vertex operator algebras"]
  c_eightfold_way["The eightfold way SU 3 flavour symmetry"]
  c_kac_moody_algebras["Kac-Moody algebras"]
  c_quantum_groups["Quantum groups and Hopf algebras"]
  c_weyl_character_formula["Weyl character formula"]
  c_artin_wedderburn_theorem(["Artin-Wedderburn theorem semisimp…"])
  c_finite_simple_groups_classification(["Classification of finite simple g…"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_gauge_theory(["Gauge theory"])
  c_geometric_invariant_theory(["Geometric invariant theory GIT"])
  c_group_theory(["Group theory"])
  c_group_theory_in_quantum_mechanics(["Group theory and representations…"])
  c_linear_algebra(["Linear algebra"])
  c_monster_group_and_moonshine(["The Monster group and monstrous m…"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_string_theory(["String theory"])
  c_character_theory --> c_representation_theory
  c_kac_moody_algebras --> c_vertex_operator_algebras
  c_killing_cartan_classification --> c_kac_moody_algebras
  c_killing_cartan_classification --> c_representation_theory
  c_killing_cartan_classification --> c_weyl_character_formula
  c_lie_groups_lie_algebras --> c_eightfold_way
  c_lie_groups_lie_algebras --> c_killing_cartan_classification
  c_lie_groups_lie_algebras --> c_peter_weyl_theorem
  c_lie_groups_lie_algebras --> c_quantum_groups
  c_lie_groups_lie_algebras --> c_representation_theory
  c_lie_groups_lie_algebras --> c_wigner_classification
  c_representation_theory --> c_character_theory
  c_representation_theory --> c_eightfold_way
  c_representation_theory --> c_peter_weyl_theorem
  c_representation_theory --> c_quantum_groups
  c_representation_theory --> c_vertex_operator_algebras
  c_representation_theory --> c_weyl_character_formula
  c_representation_theory --> c_wigner_classification
  c_weyl_character_formula --> c_kac_moody_algebras
  c_weyl_character_formula --> c_peter_weyl_theorem
  c_artin_wedderburn_theorem --> c_character_theory
  c_artin_wedderburn_theorem --> c_representation_theory
  c_character_theory --> c_finite_simple_groups_classification
  c_character_theory --> c_monster_group_and_moonshine
  c_eightfold_way --> c_gauge_theory
  c_eightfold_way --> c_standard_model
  c_fourier_analysis --> c_peter_weyl_theorem
  c_group_theory --> c_character_theory
  c_group_theory --> c_lie_groups_lie_algebras
  c_group_theory --> c_representation_theory
  c_group_theory_in_quantum_mechanics --> c_lie_groups_lie_algebras
  c_group_theory_in_quantum_mechanics --> c_representation_theory
  c_kac_moody_algebras --> c_string_theory
  c_killing_cartan_classification --> c_finite_simple_groups_classification
  c_killing_cartan_classification --> c_string_theory
  c_lie_groups_lie_algebras --> c_gauge_theory
  c_lie_groups_lie_algebras --> c_geometric_invariant_theory
  c_lie_groups_lie_algebras --> c_standard_model
  c_linear_algebra --> c_character_theory
  c_linear_algebra --> c_lie_groups_lie_algebras
  c_linear_algebra --> c_representation_theory
  c_monster_group_and_moonshine --> c_vertex_operator_algebras
  c_peter_weyl_theorem --> c_fourier_analysis
  c_peter_weyl_theorem --> c_quantum_mechanics
  c_quantum_mechanics --> c_wigner_classification
  c_representation_theory --> c_geometric_invariant_theory
  c_representation_theory --> c_quantum_mechanics
  c_representation_theory --> c_standard_model
  c_vertex_operator_algebras --> c_monster_group_and_moonshine
  c_vertex_operator_algebras --> c_string_theory
  c_wigner_classification --> c_standard_model
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_character_theory,c_eightfold_way,c_kac_moody_algebras,c_killing_cartan_classification,c_lie_groups_lie_algebras,c_peter_weyl_theorem,c_quantum_groups,c_representation_theory,c_vertex_operator_algebras,c_weyl_character_formula,c_wigner_classification here
  class c_artin_wedderburn_theorem,c_finite_simple_groups_classification,c_fourier_analysis,c_gauge_theory,c_geometric_invariant_theory,c_group_theory,c_group_theory_in_quantum_mechanics,c_linear_algebra,c_monster_group_and_moonshine,c_quantum_mechanics,c_standard_model,c_string_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ⚠️ [Representations and Characters of Groups](https://openlibrary.org/works/OL29345970W) — James and Liebeck | 1993 | undergrad | textbook | [Character theory of finite groups](character-theory.md) |
| 2 | [Lie Groups, Lie Algebras, and Representations: An Elementary Introduction](https://openlibrary.org/works/OL20671601W) — Hall | 2003 | undergrad | textbook | [Lie groups and Lie algebras](lie-groups-lie-algebras.md), [Peter-Weyl theorem](peter-weyl-theorem.md) |
| 3 | ⚠️ [Naive Lie Theory](https://openlibrary.org/works/OL890725W) — Stillwell | 2008 | undergrad | textbook | [Lie groups and Lie algebras](lie-groups-lie-algebras.md) |
| 4 | ⚠️ [Group Theory and Its Application to the Quantum Mechanics of Atomic Spectra](https://openlibrary.org/works/OL12598714W) — Wigner | 1959 | grad | textbook | [Wigner's classification of particles](wigner-classification.md) |
| 5 | [Introduction to Lie Algebras and Representation Theory](https://openlibrary.org/works/OL1729641W) — Humphreys | 1972 | grad | textbook | [Killing-Cartan classification of simple Lie algebras](killing-cartan-classification.md) |
| 6 | [Linear Representations of Finite Groups](https://openlibrary.org/works/OL37609132W) — Serre | 1977 | grad | textbook | [Character theory of finite groups](character-theory.md), [Representation theory](representation-theory.md) |
| 7 | [Lie Algebras in Particle Physics](https://openlibrary.org/works/OL514849W) — Georgi | 1982 | grad | textbook | [The eightfold way (SU(3) flavour symmetry)](eightfold-way.md) |
| 8 | ✅ [Representation Theory: A First Course](https://doi.org/10.1007/978-1-4612-0979-9) — Fulton and Harris | 1991 | grad | textbook | [Representation theory](representation-theory.md), [Weyl character formula](weyl-character-formula.md) |
| 9 | [The Quantum Theory of Fields, Volume 1: Foundations](https://openlibrary.org/isbn/9780521550017) — Weinberg | 1995 | grad | textbook | [Wigner's classification of particles](wigner-classification.md) |
| 10 | ✅ [Die Zusammensetzung der stetigen endlichen Transformationsgruppen (Part I)](https://doi.org/10.1007/BF01211904) — Killing | 1888 | research | paper | [Killing-Cartan classification of simple Lie algebras](killing-cartan-classification.md) |
| 11 | 🔗 [Theorie der Transformationsgruppen (3 vols., 1888-1893)](https://archive.org/details/theoriedertrans00liegoog) — Lie and Engel | 1888 | research | historical-text | [Lie groups and Lie algebras](lie-groups-lie-algebras.md) |
| 12 | ✅ [Sur la structure des groupes de transformations finis et continus (thesis)](https://archive.org/details/IA41539921_0003) — Cartan | 1894 | research | historical-text | [Killing-Cartan classification of simple Lie algebras](killing-cartan-classification.md) |
| 13 | Über Gruppencharaktere — Frobenius | 1896 | research | paper | [Character theory of finite groups](character-theory.md) |
| 14 | ✅ [Theorie der Darstellung kontinuierlicher halbeinfacher Gruppen durch lineare Transformationen I](https://doi.org/10.1007/BF01506234) — Weyl | 1925 | research | paper | [Representation theory](representation-theory.md), [Weyl character formula](weyl-character-formula.md) |
| 15 | ✅ [Die Vollständigkeit der primitiven Darstellungen einer geschlossenen kontinuierlichen Gruppe](https://doi.org/10.1007/BF01447892) — Peter and Weyl | 1927 | research | paper | [Peter-Weyl theorem](peter-weyl-theorem.md) |
| 16 | ✅ [On Unitary Representations of the Inhomogeneous Lorentz Group](https://doi.org/10.2307/1968551) — Wigner | 1939 | research | paper | [Wigner's classification of particles](wigner-classification.md) |
| 17 | ✅ [Symmetries of Baryons and Mesons](https://doi.org/10.1103/PhysRev.125.1067) — Gell-Mann | 1962 | research | paper | [The eightfold way (SU(3) flavour symmetry)](eightfold-way.md) |
| 18 | ✅ [A new class of Lie algebras](https://doi.org/10.1016/0021-8693%2868%2990096-3) — Moody | 1968 | research | paper | [Kac-Moody algebras](kac-moody-algebras.md) |
| 19 | ✅ [Simple irreducible graded Lie algebras of finite growth](https://doi.org/10.1070/IM1968v002n06ABEH000729) — Kac | 1968 | research | paper | [Kac-Moody algebras](kac-moody-algebras.md) |
| 20 | ✅ [A q-difference analogue of U(g) and the Yang-Baxter equation](https://doi.org/10.1007/BF00704588) — Jimbo | 1985 | research | paper | [Quantum groups and Hopf algebras](quantum-groups.md) |
| 21 | ⚠️ [Vertex Operator Algebras and the Monster](https://openlibrary.org/works/OL3922298W) — Frenkel et al. | 1988 | research | textbook | [Vertex operator algebras](vertex-operator-algebras.md) |
| 22 | ✅ [Monstrous moonshine and monstrous Lie superalgebras](https://doi.org/10.1007/BF01232032) — Borcherds | 1992 | research | paper | [Vertex operator algebras](vertex-operator-algebras.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Killing-Cartan classification of simple Lie algebras](killing-cartan-classification.md) | theorem | 1888 | ★★★★☆ | settled | 3 | 6 |
| [Lie groups and Lie algebras](lie-groups-lie-algebras.md) | structure | 1888 | ★★★★☆ | settled | 3 | 15 |
| [Character theory of finite groups](character-theory.md) | technique | 1896 | ★★★★☆ | settled | 3 | 5 |
| [Representation theory](representation-theory.md) | theory | 1896 | ★★★★☆ | active-research | 3 | 20 |
| [Weyl character formula](weyl-character-formula.md) | theorem | 1925 | ★★★★☆ | settled | 2 | 4 |
| [Peter-Weyl theorem](peter-weyl-theorem.md) | theorem | 1927 | ★★★★☆ | settled | 2 | 1 |
| [Wigner's classification of particles](wigner-classification.md) | theorem | 1939 | ★★★★★ | settled | 3 | 4 |
| [The eightfold way (SU(3) flavour symmetry)](eightfold-way.md) | discovery | 1961 | ★★★★☆ | settled | 2 | 2 |
| [Kac-Moody algebras](kac-moody-algebras.md) | structure | 1968 | ★★★★★ | active-research | 2 | 6 |
| [Vertex operator algebras](vertex-operator-algebras.md) | structure | 1984 | ★★★★★ | active-research | 2 | 5 |
| [Quantum groups and Hopf algebras](quantum-groups.md) | structure | 1985 | ★★★★★ | active-research | 1 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
