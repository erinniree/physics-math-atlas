# Number, structure and proof

[Atlas index](../README.md) › Number, structure and proof

> **The question:** What are numbers and structures, and how can we be certain of anything about them?

This is the part of mathematics that asks what numbers are, which patterns they hide, and what a proof really is. It runs from whole numbers and primes, through equations and the abstract structures (groups, rings, fields, vector spaces) that capture symmetry, to the foundations: logic, sets, infinity, and the surprising discovery that some true statements can never be proved. It is the bedrock that the rest of mathematics, and much of physics, stands on.

15 topics · 125 concepts · 236 MUST works · 368 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_axioms_and_proof["Axioms and proof<br/>7 concepts"]
  t_set_theory_and_infinity["Set theory and infinity<br/>10 concepts"]
  t_logic_and_incompleteness["Logic and incompleteness<br/>12 concepts"]
  t_computability_and_type_theory["Computability and type theory<br/>10 concepts"]
  t_category_theory_foundations["Category theory<br/>4 concepts"]
  t_elementary_number_theory["Elementary number theory<br/>10 concepts"]
  t_analytic_number_theory["Analytic number theory<br/>11 concepts"]
  t_algebraic_number_theory["Algebraic number theory<br/>7 concepts"]
  t_arithmetic_geometry_and_langlands["Arithmetic geometry and the Langlands progr…<br/>12 concepts"]
  t_equations_and_early_algebra["Solving equations the birth of algebra<br/>5 concepts"]
  t_groups_and_symmetry["Groups and symmetry<br/>6 concepts"]
  t_rings_fields_modules["Rings, fields and modules<br/>7 concepts"]
  t_linear_algebra["Linear algebra<br/>8 concepts"]
  t_representation_and_lie_theory["Lie theory and representations<br/>11 concepts"]
  t_homological_and_categorical_algebra["Homological algebra and K-theory<br/>5 concepts"]
  t_logic_and_incompleteness -->|10| t_computability_and_type_theory
  t_elementary_number_theory -->|9| t_analytic_number_theory
  t_axioms_and_proof -->|8| t_logic_and_incompleteness
  t_algebraic_number_theory -->|7| t_arithmetic_geometry_and_langlands
  t_elementary_number_theory -->|7| t_arithmetic_geometry_and_langlands
  t_elementary_number_theory -->|6| t_algebraic_number_theory
  t_groups_and_symmetry -->|5| t_representation_and_lie_theory
  t_axioms_and_proof -->|4| t_set_theory_and_infinity
  t_representation_and_lie_theory -->|4| t_groups_and_symmetry
  t_rings_fields_modules -->|4| t_homological_and_categorical_algebra
  t_rings_fields_modules -->|4| t_representation_and_lie_theory
  t_set_theory_and_infinity -->|4| t_logic_and_incompleteness
  t_analytic_number_theory -->|3| t_arithmetic_geometry_and_langlands
  t_computability_and_type_theory -->|3| t_axioms_and_proof
  t_linear_algebra -->|3| t_representation_and_lie_theory
  t_logic_and_incompleteness -->|3| t_set_theory_and_infinity
  t_representation_and_lie_theory -->|3| t_arithmetic_geometry_and_langlands
  t_analytic_number_theory -->|2| t_algebraic_number_theory
  t_axioms_and_proof -->|2| t_elementary_number_theory
  t_category_theory_foundations -->|2| t_computability_and_type_theory
  t_category_theory_foundations -->|2| t_homological_and_categorical_algebra
  t_computability_and_type_theory -->|2| t_elementary_number_theory
  t_elementary_number_theory -->|2| t_groups_and_symmetry
  t_elementary_number_theory -->|2| t_rings_fields_modules
  t_equations_and_early_algebra -->|2| t_groups_and_symmetry
  t_equations_and_early_algebra -->|2| t_rings_fields_modules
  t_groups_and_symmetry -->|2| t_arithmetic_geometry_and_langlands
  t_linear_algebra -->|2| t_rings_fields_modules
  t_rings_fields_modules -->|2| t_linear_algebra
  t_set_theory_and_infinity -->|2| t_category_theory_foundations
  t_set_theory_and_infinity -->|2| t_computability_and_type_theory
  t_algebraic_number_theory -->|1| t_groups_and_symmetry
  t_algebraic_number_theory -->|1| t_rings_fields_modules
  t_arithmetic_geometry_and_langlands -->|1| t_elementary_number_theory
  t_axioms_and_proof -->|1| t_computability_and_type_theory
  t_category_theory_foundations -->|1| t_arithmetic_geometry_and_langlands
  t_category_theory_foundations -->|1| t_logic_and_incompleteness
  t_elementary_number_theory -->|1| t_computability_and_type_theory
  t_elementary_number_theory -->|1| t_equations_and_early_algebra
  t_elementary_number_theory -->|1| t_logic_and_incompleteness
  t_equations_and_early_algebra -->|1| t_algebraic_number_theory
  t_equations_and_early_algebra -->|1| t_arithmetic_geometry_and_langlands
  t_equations_and_early_algebra -->|1| t_representation_and_lie_theory
  t_groups_and_symmetry -->|1| t_category_theory_foundations
  t_groups_and_symmetry -->|1| t_equations_and_early_algebra
  t_groups_and_symmetry -->|1| t_homological_and_categorical_algebra
  t_groups_and_symmetry -->|1| t_rings_fields_modules
  t_homological_and_categorical_algebra -->|1| t_category_theory_foundations
  t_homological_and_categorical_algebra -->|1| t_logic_and_incompleteness
  t_logic_and_incompleteness -->|1| t_category_theory_foundations
  t_rings_fields_modules -->|1| t_algebraic_number_theory
  t_rings_fields_modules -->|1| t_axioms_and_proof
  t_rings_fields_modules -->|1| t_equations_and_early_algebra
  t_set_theory_and_infinity -->|1| t_homological_and_categorical_algebra
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  x_MT4_chance_information_computation(["Chance, information and computation"])
  style x_MT4_chance_information_computation fill:#f6f6f6,stroke:#9467bd,stroke-dasharray:4 3
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT0_origins(["Origins ancient to early-modern"])
  style x_MT0_origins fill:#f6f6f6,stroke:#8c6d31,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  t_linear_algebra -.->|19| x_MT3_change_continuity
  t_linear_algebra -.->|16| x_MT4_chance_information_computation
  t_representation_and_lie_theory -.->|15| x_MT7_quantum_world
  x_MT0_origins -.->|10| t_elementary_number_theory
  t_axioms_and_proof -.->|10| x_MT9_big_picture
  t_linear_algebra -.->|8| x_MT7_quantum_world
  t_category_theory_foundations -.->|7| x_MT2_space_shape
  t_linear_algebra -.->|7| x_MT2_space_shape
  t_computability_and_type_theory -.->|7| x_MT4_chance_information_computation
  x_MT2_space_shape -.->|6| t_arithmetic_geometry_and_langlands
  t_rings_fields_modules -.->|6| x_MT2_space_shape
  x_MT0_origins -.->|5| t_equations_and_early_algebra
  x_MT2_space_shape -.->|5| t_category_theory_foundations
  x_MT3_change_continuity -.->|5| t_analytic_number_theory
  x_MT4_chance_information_computation -.->|5| t_elementary_number_theory
  t_groups_and_symmetry -.->|5| x_MT2_space_shape
  t_elementary_number_theory -.->|5| x_MT4_chance_information_computation
  x_MT0_origins -.->|4| t_axioms_and_proof
  t_homological_and_categorical_algebra -.->|4| x_MT2_space_shape
  t_axioms_and_proof -.->|4| x_MT4_chance_information_computation
  t_elementary_number_theory -.->|4| x_MT7_quantum_world
  t_elementary_number_theory -.->|4| x_MT9_big_picture
  t_groups_and_symmetry -.->|4| x_MT9_big_picture
  x_MT2_space_shape -.->|3| t_representation_and_lie_theory
  x_MT3_change_continuity -.->|3| t_set_theory_and_infinity
  x_MT9_big_picture -.->|3| t_logic_and_incompleteness
  t_representation_and_lie_theory -.->|3| x_MT2_space_shape
  t_logic_and_incompleteness -.->|3| x_MT4_chance_information_computation
  t_rings_fields_modules -.->|3| x_MT4_chance_information_computation
  t_computability_and_type_theory -.->|3| x_MT7_quantum_world
  style t_axioms_and_proof fill:#dbe9f3,stroke:#1f77b4
  style t_set_theory_and_infinity fill:#dbe9f3,stroke:#1f77b4
  style t_logic_and_incompleteness fill:#dbe9f3,stroke:#1f77b4
  style t_computability_and_type_theory fill:#dbe9f3,stroke:#1f77b4
  style t_category_theory_foundations fill:#dbe9f3,stroke:#1f77b4
  style t_elementary_number_theory fill:#dbe9f3,stroke:#1f77b4
  style t_analytic_number_theory fill:#dbe9f3,stroke:#1f77b4
  style t_algebraic_number_theory fill:#dbe9f3,stroke:#1f77b4
  style t_arithmetic_geometry_and_langlands fill:#dbe9f3,stroke:#1f77b4
  style t_equations_and_early_algebra fill:#dbe9f3,stroke:#1f77b4
  style t_groups_and_symmetry fill:#dbe9f3,stroke:#1f77b4
  style t_rings_fields_modules fill:#dbe9f3,stroke:#1f77b4
  style t_linear_algebra fill:#dbe9f3,stroke:#1f77b4
  style t_representation_and_lie_theory fill:#dbe9f3,stroke:#1f77b4
  style t_homological_and_categorical_algebra fill:#dbe9f3,stroke:#1f77b4
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Axioms and proof](axioms-and-proof/README.md) | What a mathematical proof is and why mathematicians start from a few accepted rules (axioms). From Euclid's method to modern computer-checked proofs, this is how mathematics earns its certainty. | 7 | 14 |
| [Set theory and infinity](set-theory-and-infinity/README.md) | Cantor discovered that some infinities are bigger than others. Set theory turned that into the common foundation of mathematics, and showed that some questions, like the continuum hypothesis, cannot be settled by the usual rules. | 10 | 21 |
| [Logic and incompleteness](logic-and-incompleteness/README.md) | Formal logic makes reasoning itself a mathematical object. Its most famous result, Godel's incompleteness theorems, shows that any rich enough system of rules contains true statements it cannot prove. | 12 | 25 |
| [Computability and type theory](computability-and-type-theory/README.md) | Turing and Church defined exactly what 'computable' means and found problems no computer can ever solve. Type theory grew from the same roots and now powers proof assistants that check mathematics by machine. | 10 | 18 |
| [Category theory](category-theory-foundations/README.md) | A language that studies mathematical objects through the maps between them rather than their insides. It reveals that many different areas share the same patterns, and offers an alternative foundation for mathematics. | 4 | 9 |
| [Elementary number theory](elementary-number-theory/README.md) | Whole numbers, primes, divisibility and remainders: the oldest puzzles in mathematics, from Euclid's proof that primes never run out to Fermat's and Gauss's laws of congruences, now the basis of internet cryptography. | 10 | 15 |
| [Analytic number theory](analytic-number-theory/README.md) | Using calculus and complex functions to count primes. Its centrepiece is the Riemann zeta function and the Riemann hypothesis, the most famous unsolved problem in mathematics, about how evenly primes are spread. | 11 | 24 |
| [Algebraic number theory](algebraic-number-theory/README.md) | Extending ordinary numbers with new ones, like square roots, and studying how unique factorisation can fail. It produced ideals, class field theory and p-adic numbers, tools that eventually cracked Fermat's Last Theorem. | 7 | 14 |
| [Arithmetic geometry and the Langlands programme](arithmetic-geometry-and-langlands/README.md) | Studying whole-number solutions of equations by treating them as geometric shapes. Elliptic curves, modular forms and the Langlands programme, a vast web of conjectured links between number theory, geometry and symmetry, live here. | 12 | 27 |
| [Solving equations: the birth of algebra](equations-and-early-algebra/README.md) | From al-Khwarizmi's rules for unknowns to the Renaissance formulas for cubic and quartic equations, and the discovery that no such formula exists for the quintic. This search created algebra as we know it. | 5 | 12 |
| [Groups and symmetry](groups-and-symmetry/README.md) | A group is the mathematics of symmetry: the set of moves that leave something unchanged. Group theory explains why equations can or cannot be solved, classifies crystals and particles, and led to the giant classification of finite simple groups. | 6 | 14 |
| [Rings, fields and modules](rings-fields-modules/README.md) | Abstract number systems where you can add and multiply. Emmy Noether and others showed that working with these structures directly, rather than with specific numbers, makes hard problems in algebra and geometry clear. | 7 | 14 |
| [Linear algebra](linear-algebra/README.md) | Vectors, matrices and linear maps: the mathematics of things that add and scale. It is the most widely used part of mathematics, behind quantum mechanics, computer graphics, statistics and machine learning. | 8 | 11 |
| [Lie theory and representations](representation-and-lie-theory/README.md) | Lie groups describe continuous symmetries such as rotations; representation theory turns abstract symmetries into concrete matrices. Together they classify elementary particles and organise much of modern mathematics. | 11 | 22 |
| [Homological algebra and K-theory](homological-and-categorical-algebra/README.md) | Algebraic machinery for measuring 'holes' and obstructions, first in shapes and then in any algebraic structure. It is a toolkit used across topology, geometry and number theory. | 5 | 8 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Space and shape](../MT2-space-shape/README.md) | 23 | 42 |
| [Chance, information and computation](../MT4-chance-information-computation/README.md) | 10 | 41 |
| [Change and continuity](../MT3-change-continuity/README.md) | 17 | 31 |
| [The quantum world](../MT7-quantum-world/README.md) | 2 | 37 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 26 | 4 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 6 | 24 |
| [Spacetime and the cosmos](../MT8-spacetime-cosmos/README.md) | 3 | 12 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 2 | 5 |
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 0 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
