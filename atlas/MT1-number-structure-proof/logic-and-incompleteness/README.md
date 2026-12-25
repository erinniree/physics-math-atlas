# Logic and incompleteness

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Logic and incompleteness

Formal logic makes reasoning itself a mathematical object. Its most famous result, Godel's incompleteness theorems, shows that any rich enough system of rules contains true statements it cannot prove.

12 concepts · 25 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_mathematical_logic["Mathematical logic"]
  c_godel_incompleteness["Gödel’s incompleteness theorems"]
  c_first_order_logic["First-order predicate logic"]
  c_proof_theory["Proof theory"]
  c_hilberts_program["Hilbert’s programme"]
  c_model_theory["Model theory"]
  c_intuitionism_and_constructivism["Intuitionism and constructive mathematics"]
  c_logicism["Logicism"]
  c_godel_completeness_theorem["Gödel’s completeness theorem"]
  c_independence_of_natural_statements["Natural unprovable statements Paris–Harri…"]
  c_tarski_undefinability_of_truth["Tarski’s definition of truth and undefina…"]
  c_propositional_and_boolean_logic["Propositional Boolean logic"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_aristotelian_logic(["Aristotle’s syllogistic logic"])
  c_computability(["Computability theory"])
  c_curry_howard_correspondence(["Curry–Howard correspondence propo…"])
  c_entscheidungsproblem(["Entscheidungsproblem decision pro…"])
  c_hilbert_problems(["Hilbert’s 23 problems"])
  c_nonstandard_analysis(["Nonstandard analysis"])
  c_peano_axioms(["Peano axioms Peano arithmetic"])
  c_philosophy_of_mathematics(["Philosophy of mathematics what ar…"])
  c_proof(["Mathematical proof"])
  c_russells_paradox(["Russell’s paradox and the foundat…"])
  c_type_theory(["Type theory"])
  c_first_order_logic --> c_godel_completeness_theorem
  c_first_order_logic --> c_godel_incompleteness
  c_first_order_logic --> c_logicism
  c_first_order_logic --> c_model_theory
  c_first_order_logic --> c_proof_theory
  c_first_order_logic --> c_tarski_undefinability_of_truth
  c_godel_completeness_theorem --> c_godel_incompleteness
  c_godel_completeness_theorem --> c_model_theory
  c_godel_incompleteness --> c_independence_of_natural_statements
  c_godel_incompleteness --> c_proof_theory
  c_godel_incompleteness --> c_tarski_undefinability_of_truth
  c_hilberts_program --> c_godel_incompleteness
  c_hilberts_program --> c_proof_theory
  c_logicism --> c_hilberts_program
  c_mathematical_logic --> c_first_order_logic
  c_mathematical_logic --> c_godel_incompleteness
  c_mathematical_logic --> c_intuitionism_and_constructivism
  c_mathematical_logic --> c_model_theory
  c_mathematical_logic --> c_proof_theory
  c_proof_theory --> c_independence_of_natural_statements
  c_propositional_and_boolean_logic --> c_first_order_logic
  c_tarski_undefinability_of_truth --> c_model_theory
  c_aristotelian_logic --> c_mathematical_logic
  c_first_order_logic --> c_entscheidungsproblem
  c_godel_incompleteness --> c_computability
  c_hilbert_problems --> c_godel_incompleteness
  c_hilbert_problems --> c_hilberts_program
  c_hilberts_program --> c_entscheidungsproblem
  c_intuitionism_and_constructivism --> c_curry_howard_correspondence
  c_intuitionism_and_constructivism --> c_type_theory
  c_logicism --> c_russells_paradox
  c_logicism --> c_type_theory
  c_mathematical_logic --> c_computability
  c_mathematical_logic --> c_nonstandard_analysis
  c_mathematical_logic --> c_philosophy_of_mathematics
  c_model_theory --> c_algebraic_geometry
  c_model_theory --> c_nonstandard_analysis
  c_peano_axioms --> c_godel_incompleteness
  c_peano_axioms --> c_independence_of_natural_statements
  c_peano_axioms --> c_proof_theory
  c_philosophy_of_mathematics --> c_godel_incompleteness
  c_proof --> c_mathematical_logic
  c_proof --> c_proof_theory
  c_proof_theory --> c_curry_howard_correspondence
  c_proof_theory --> c_type_theory
  c_russells_paradox --> c_hilberts_program
  c_russells_paradox --> c_intuitionism_and_constructivism
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_first_order_logic,c_godel_completeness_theorem,c_godel_incompleteness,c_hilberts_program,c_independence_of_natural_statements,c_intuitionism_and_constructivism,c_logicism,c_mathematical_logic,c_model_theory,c_proof_theory,c_propositional_and_boolean_logic,c_tarski_undefinability_of_truth here
  class c_algebraic_geometry,c_aristotelian_logic,c_computability,c_curry_howard_correspondence,c_entscheidungsproblem,c_hilbert_problems,c_nonstandard_analysis,c_peano_axioms,c_philosophy_of_mathematics,c_proof,c_russells_paradox,c_type_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Gödel’s Proof](https://openlibrary.org/isbn/9780814758168) — Nagel and Newman | 1958 | popular | popular-book | [Gödel’s incompleteness theorems](godel-incompleteness.md) |
| 2 | ✅ [How to Prove It: A Structured Approach (2nd ed.)](https://doi.org/10.1017/CBO9780511808234) — Velleman | 2006 | intro | textbook | [Propositional (Boolean) logic](propositional-and-boolean-logic.md) |
| 3 | ✅ [An Investigation of the Laws of Thought](https://www.gutenberg.org/ebooks/15114) — Boole | 1854 | undergrad | historical-text | [Propositional (Boolean) logic](propositional-and-boolean-logic.md) |
| 4 | ✅ Die Grundlagen der Arithmetik (The Foundations of Arithmetic) — Frege | 1884 | undergrad | historical-text | [Logicism](logicism.md) |
| 5 | ✅ [Über das Unendliche (On the Infinite)](https://doi.org/10.1007/BF01206605) — Hilbert | 1926 | undergrad | paper | [Hilbert’s programme](hilberts-program.md) |
| 6 | ✅ [The Semantic Conception of Truth and the Foundations of Semantics](https://doi.org/10.2307/2102968) — Tarski | 1944 | undergrad | paper | [Tarski’s definition of truth and undefinability theorem](tarski-undefinability-of-truth.md) |
| 7 | ✅ [A Mathematical Introduction to Logic](https://archive.org/details/mathematicalintr00ende) — Enderton | 1972 | undergrad | textbook | [First-order (predicate) logic](first-order-logic.md), [Mathematical logic](mathematical-logic.md), [Gödel’s completeness theorem](godel-completeness-theorem.md) |
| 8 | ✅ [Hilbert’s Program](https://plato.stanford.edu/entries/hilbert-program/) — Philosophy | 2003 | undergrad | encyclopedia | [Hilbert’s programme](hilberts-program.md) |
| 9 | ✅ [Intuitionism in the Philosophy of Mathematics](https://plato.stanford.edu/entries/intuitionism/) — Philosophy | 2008 | undergrad | encyclopedia | [Intuitionism and constructive mathematics](intuitionism-and-constructivism.md) |
| 10 | ✅ [An Introduction to Gödel’s Theorems (2nd ed.)](https://doi.org/10.1017/CBO9781139149105) — Smith | 2013 | undergrad | textbook | [Gödel’s incompleteness theorems](godel-incompleteness.md) |
| 11 | ✅ [Gödel’s Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/) — Philosophy | 2013 | undergrad | encyclopedia | [Gödel’s incompleteness theorems](godel-incompleteness.md) |
| 12 | ✅ [Sets, Logic, Computation: An Open Introduction to Metalogic](https://slc.openlogicproject.org) — Zach and Project | 2017 | undergrad | textbook | [Mathematical logic](mathematical-logic.md) |
| 13 | ✅ [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) — Philosophy | 2018 | undergrad | encyclopedia | [Proof theory](proof-theory.md) |
| 14 | ✅ [Model Theory: An Introduction](https://doi.org/10.1007/b98860) — Marker | 2002 | grad | textbook | [Model theory](model-theory.md) |
| 15 | 🔗 [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf) — Frege | 1879 | research | historical-text | [First-order (predicate) logic](first-order-logic.md), [Mathematical logic](mathematical-logic.md) |
| 16 | ⚠️ Over de grondslagen der wiskunde (On the Foundations of Mathematics), doctoral thesis — Brouwer | 1907 | research | historical-text | [Intuitionism and constructive mathematics](intuitionism-and-constructivism.md) |
| 17 | 🔗 [Principia Mathematica (3 vols., 1910–1913)](https://www.gutenberg.org/ebooks/78050) — Whitehead and Russell | 1910 | research | historical-text | [Logicism](logicism.md) |
| 18 | ✅ [Über Möglichkeiten im Relativkalkül](https://doi.org/10.1007/BF01458217) — Löwenheim | 1915 | research | paper | [Model theory](model-theory.md) |
| 19 | ✅ [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) — Gödel | 1930 | research | paper | [Gödel’s completeness theorem](godel-completeness-theorem.md) |
| 20 | ✅ [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) — Gödel | 1931 | research | paper | [Gödel’s incompleteness theorems](godel-incompleteness.md) |
| 21 | ⚠️ Pojęcie prawdy w językach nauk dedukcyjnych (The Concept of Truth in Formalized Languages; German 1935/36) — Tarski | 1933 | research | paper | [Model theory](model-theory.md), [Tarski’s definition of truth and undefinability theorem](tarski-undefinability-of-truth.md) |
| 22 | ✅ [Untersuchungen über das logische Schließen I](https://doi.org/10.1007/BF01201353) — Gentzen | 1935 | research | paper | [Proof theory](proof-theory.md) |
| 23 | Foundations of Constructive Analysis — Bishop | 1967 | research | book | [Intuitionism and constructive mathematics](intuitionism-and-constructivism.md) |
| 24 | ✅ [A Mathematical Incompleteness in Peano Arithmetic](https://doi.org/10.1016/S0049-237X%2808%2971130-3) — Paris and Harrington | 1977 | research | paper | [Natural unprovable statements (Paris–Harrington, Goodstein)](independence-of-natural-statements.md) |
| 25 | ✅ [Accessible Independence Results for Peano Arithmetic](https://doi.org/10.1112/blms/14.4.285) — Kirby and Paris | 1982 | research | paper | [Natural unprovable statements (Paris–Harrington, Goodstein)](independence-of-natural-statements.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Propositional (Boolean) logic](propositional-and-boolean-logic.md) | structure | 1847 | ★☆☆☆☆ | settled | 2 | 1 |
| [First-order (predicate) logic](first-order-logic.md) | framework | 1879 | ★★☆☆☆ | settled | 2 | 6 |
| [Mathematical logic](mathematical-logic.md) | theory | 1879 | ★★☆☆☆ | settled | 3 | 13 |
| [Logicism](logicism.md) | framework | 1884 | ★★☆☆☆ | settled | 2 | 4 |
| [Intuitionism and constructive mathematics](intuitionism-and-constructivism.md) | framework | 1907 | ★★★☆☆ | settled | 3 | 8 |
| [Model theory](model-theory.md) | theory | 1915 | ★★★★☆ | active-research | 3 | 6 |
| [Hilbert’s programme](hilberts-program.md) | framework | 1921 | ★★★☆☆ | settled | 2 | 6 |
| [Gödel’s completeness theorem](godel-completeness-theorem.md) | theorem | 1930 | ★★★☆☆ | settled | 2 | 2 |
| [Gödel’s incompleteness theorems](godel-incompleteness.md) | theorem | 1931 | ★★★☆☆ | settled | 4 | 17 |
| [Tarski’s definition of truth and undefinability theorem](tarski-undefinability-of-truth.md) | theorem | 1933 | ★★★☆☆ | settled | 2 | 3 |
| [Proof theory](proof-theory.md) | theory | 1935 | ★★★★☆ | active-research | 2 | 5 |
| [Natural unprovable statements (Paris–Harrington, Goodstein)](independence-of-natural-statements.md) | theorem | 1977 | ★★★★☆ | active-research | 2 | 1 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
