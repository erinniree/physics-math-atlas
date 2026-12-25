# Computability and type theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Computability and type theory

Turing and Church defined exactly what 'computable' means and found problems no computer can ever solve. Type theory grew from the same roots and now powers proof assistants that check mathematics by machine.

10 concepts · 18 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_computability["Computability theory"]
  c_type_theory["Type theory"]
  c_halting_problem["Halting problem and undecidability"]
  c_curry_howard_correspondence["Curry–Howard correspondence propositions…"]
  c_homotopy_type_theory["Homotopy type theory and univalent founda…"]
  c_turing_machine["Turing machine and universal machine"]
  c_church_turing_thesis["Church–Turing thesis"]
  c_entscheidungsproblem["Entscheidungsproblem decision problem"]
  c_lambda_calculus["Lambda calculus"]
  c_busy_beaver["Busy Beaver function"]
  c_algebraic_topology(["Algebraic topology"])
  c_algorithm_analysis(["Algorithms and their analysis"])
  c_cardinality_and_countability(["Cardinality, countability and the…"])
  c_category_theory(["Category theory"])
  c_computational_complexity(["Computational complexity theory"])
  c_euclidean_algorithm(["Euclidean algorithm"])
  c_formal_verification_proof_assistants(["Formalised mathematics and proof…"])
  c_godel_incompleteness(["Gödel’s incompleteness theorems"])
  c_hilberts_tenth_problem(["Hilbert’s tenth problem"])
  c_intuitionism_and_constructivism(["Intuitionism and constructive mat…"])
  c_proof_theory(["Proof theory"])
  c_quantum_information(["Quantum information theory"])
  c_computability --> c_lambda_calculus
  c_computability --> c_turing_machine
  c_curry_howard_correspondence --> c_type_theory
  c_entscheidungsproblem --> c_computability
  c_entscheidungsproblem --> c_halting_problem
  c_halting_problem --> c_busy_beaver
  c_lambda_calculus --> c_church_turing_thesis
  c_lambda_calculus --> c_curry_howard_correspondence
  c_lambda_calculus --> c_type_theory
  c_turing_machine --> c_busy_beaver
  c_turing_machine --> c_church_turing_thesis
  c_turing_machine --> c_halting_problem
  c_type_theory --> c_curry_howard_correspondence
  c_type_theory --> c_homotopy_type_theory
  c_algebraic_topology --> c_homotopy_type_theory
  c_cardinality_and_countability --> c_halting_problem
  c_category_theory --> c_homotopy_type_theory
  c_church_turing_thesis --> c_computational_complexity
  c_church_turing_thesis --> c_quantum_information
  c_computability --> c_algorithm_analysis
  c_computability --> c_computational_complexity
  c_computability --> c_hilberts_tenth_problem
  c_computability --> c_quantum_information
  c_curry_howard_correspondence --> c_formal_verification_proof_assistants
  c_euclidean_algorithm --> c_computability
  c_godel_incompleteness --> c_computability
  c_godel_incompleteness --> c_halting_problem
  c_halting_problem --> c_computational_complexity
  c_halting_problem --> c_hilberts_tenth_problem
  c_hilberts_tenth_problem --> c_computability
  c_homotopy_type_theory --> c_formal_verification_proof_assistants
  c_intuitionism_and_constructivism --> c_curry_howard_correspondence
  c_intuitionism_and_constructivism --> c_type_theory
  c_proof_theory --> c_curry_howard_correspondence
  c_proof_theory --> c_type_theory
  c_turing_machine --> c_computational_complexity
  c_type_theory --> c_formal_verification_proof_assistants
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_busy_beaver,c_church_turing_thesis,c_computability,c_curry_howard_correspondence,c_entscheidungsproblem,c_halting_problem,c_homotopy_type_theory,c_lambda_calculus,c_turing_machine,c_type_theory here
  class c_algebraic_topology,c_algorithm_analysis,c_cardinality_and_countability,c_category_theory,c_computational_complexity,c_euclidean_algorithm,c_formal_verification_proof_assistants,c_godel_incompleteness,c_hilberts_tenth_problem,c_intuitionism_and_constructivism,c_proof_theory,c_quantum_information ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Math’s Fundamental Flaw](https://www.youtube.com/watch?v=HeQX2HjkcNo) — Veritasium (Muller | 2021 | popular | video | [Halting problem and undecidability](halting-problem.md) |
| 2 | The Annotated Turing — Petzold | 2008 | intro | popular-book | [Turing machine and universal machine](turing-machine.md) |
| 3 | ✅ [Introduction to the Theory of Computation](https://archive.org/details/introductiontoth00sips) — Sipser | 1996 | undergrad | textbook | [Computability theory](computability.md), [Halting problem and undecidability](halting-problem.md), [Turing machine and universal machine](turing-machine.md) |
| 4 | ✅ [The Church-Turing Thesis](https://plato.stanford.edu/entries/church-turing/) — Philosophy | 1997 | undergrad | encyclopedia | [Church–Turing thesis](church-turing-thesis.md) |
| 5 | ✅ [Type Theory](https://plato.stanford.edu/entries/type-theory/) — Philosophy | 2006 | undergrad | encyclopedia | [Type theory](type-theory.md) |
| 6 | ✅ [Propositions as Types](https://www.pure.ed.ac.uk/ws/files/20001186/propositions_as_types.pdf) — Wadler | 2015 | undergrad | paper | [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md) |
| 7 | ✅ [Sets, Logic, Computation: An Open Introduction to Metalogic](https://slc.openlogicproject.org) — Zach and Project | 2017 | undergrad | textbook | [Computability theory](computability.md) |
| 8 | ✅ [Homotopy Type Theory: Univalent Foundations of Mathematics](https://homotopytypetheory.org/book/) — Program | 2013 | grad | textbook | [Homotopy type theory and univalent foundations](homotopy-type-theory.md) |
| 9 | ✅ [Mathematical Logic as Based on the Theory of Types](https://archive.org/download/jstor-2369948/2369948.pdf) — Russell | 1908 | research | paper | [Type theory](type-theory.md) |
| 10 | ✅ Grundzüge der theoretischen Logik (Principles of Mathematical Logic) — Hilbert and Ackermann | 1928 | research | book | [Entscheidungsproblem (decision problem)](entscheidungsproblem.md) |
| 11 | ✅ [An Unsolvable Problem of Elementary Number Theory](https://doi.org/10.2307/2371045) — Church | 1936 | research | paper | [Entscheidungsproblem (decision problem)](entscheidungsproblem.md), [Lambda calculus](lambda-calculus.md) |
| 12 | ✅ [On Computable Numbers, with an Application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) — Turing | 1936 | research | paper | [Entscheidungsproblem (decision problem)](entscheidungsproblem.md), [Church–Turing thesis](church-turing-thesis.md), [Computability theory](computability.md) |
| 13 | ✅ [On Non-Computable Functions](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x) — Radó | 1962 | research | paper | [Busy Beaver function](busy-beaver.md) |
| 14 | ✅ [An Intuitionistic Theory of Types: Predicative Part](https://doi.org/10.1016/S0049-237X%2808%2971945-1) — Martin-Löf | 1975 | research | paper | [Type theory](type-theory.md) |
| 15 | [The Formulae-as-Types Notion of Construction](https://openlibrary.org/isbn/9780123490506) — Howard | 1980 | research | paper | [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md) |
| 16 | The Lambda Calculus: Its Syntax and Semantics — Barendregt | 1984 | research | textbook | [Lambda calculus](lambda-calculus.md) |
| 17 | ✅ [An Experimental Library of Formalized Mathematics Based on the Univalent Foundations](https://doi.org/10.1017/S0960129514000577) — Voevodsky | 2015 | research | paper | [Homotopy type theory and univalent foundations](homotopy-type-theory.md) |
| 18 | ✅ [Determination of the Fifth Busy Beaver Value](https://arxiv.org/abs/2509.12337) — Collaboration and Zimmermann | 2025 | research | paper | [Busy Beaver function](busy-beaver.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Type theory](type-theory.md) | framework | 1908 | ★★★★☆ | active-research | 3 | 9 |
| [Entscheidungsproblem (decision problem)](entscheidungsproblem.md) | problem | 1928 | ★★★☆☆ | settled | 3 | 1 |
| [Church–Turing thesis](church-turing-thesis.md) | framework | 1936 | ★★☆☆☆ | settled | 2 | 5 |
| [Computability theory](computability.md) | theory | 1936 | ★★★☆☆ | active-research | 3 | 20 |
| [Halting problem and undecidability](halting-problem.md) | theorem | 1936 | ★★☆☆☆ | settled | 3 | 3 |
| [Lambda calculus](lambda-calculus.md) | framework | 1936 | ★★★☆☆ | settled | 2 | 8 |
| [Turing machine and universal machine](turing-machine.md) | structure | 1936 | ★★☆☆☆ | settled | 3 | 3 |
| [Busy Beaver function](busy-beaver.md) | problem | 1962 | ★★★☆☆ | active-research | 2 | 5 |
| [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md) | theorem | 1969 | ★★★★☆ | settled | 2 | 6 |
| [Homotopy type theory and univalent foundations](homotopy-type-theory.md) | framework | 2006 | ★★★★★ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
