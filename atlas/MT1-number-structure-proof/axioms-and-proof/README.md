# Axioms and proof

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Axioms and proof

What a mathematical proof is and why mathematicians start from a few accepted rules (axioms). From Euclid's method to modern computer-checked proofs, this is how mathematics earns its certainty.

7 concepts · 14 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_proof["Mathematical proof"]
  c_axiomatic_method["The axiomatic method"]
  c_hilbert_problems["Hilbert’s 23 problems"]
  c_arithmetization_of_analysis["Arithmetization of analysis"]
  c_formal_verification_proof_assistants["Formalised mathematics and proof assistan…"]
  c_peano_axioms["Peano axioms Peano arithmetic"]
  c_computer_assisted_proof["Computer-assisted proof"]
  c_algorithm_analysis(["Algorithms and their analysis"])
  c_aristotelian_logic(["Aristotle’s syllogistic logic"])
  c_binomial_coefficients_pascal_triangle(["Binomial coefficients and Pascal’…"])
  c_bourbaki_structuralism(["Bourbaki and mathematics as the s…"])
  c_euclidean_geometry(["Euclidean geometry"])
  c_four_colour_theorem(["The four-colour theorem"])
  c_godel_incompleteness(["Gödel’s incompleteness theorems"])
  c_greek_deductive_mathematics(["Greek deductive mathematics the b…"])
  c_hilbert_sixth_problem(["Hilbert’s sixth problem axiomatis…"])
  c_hilberts_program(["Hilbert’s programme"])
  c_proof_theory(["Proof theory"])
  c_set_theory(["Set theory"])
  c_axiomatic_method --> c_hilbert_problems
  c_axiomatic_method --> c_peano_axioms
  c_axiomatic_method --> c_proof
  c_computer_assisted_proof --> c_formal_verification_proof_assistants
  c_proof --> c_computer_assisted_proof
  c_proof --> c_formal_verification_proof_assistants
  c_proof --> c_hilbert_problems
  c_aristotelian_logic --> c_axiomatic_method
  c_arithmetization_of_analysis --> c_set_theory
  c_axiomatic_method --> c_bourbaki_structuralism
  c_axiomatic_method --> c_euclidean_geometry
  c_axiomatic_method --> c_hilbert_sixth_problem
  c_axiomatic_method --> c_hilberts_program
  c_axiomatic_method --> c_set_theory
  c_euclidean_geometry --> c_axiomatic_method
  c_four_colour_theorem --> c_proof
  c_greek_deductive_mathematics --> c_axiomatic_method
  c_greek_deductive_mathematics --> c_proof
  c_hilbert_problems --> c_godel_incompleteness
  c_hilbert_problems --> c_hilbert_sixth_problem
  c_hilbert_problems --> c_hilberts_program
  c_hilbert_problems --> c_set_theory
  c_peano_axioms --> c_godel_incompleteness
  c_peano_axioms --> c_proof_theory
  c_proof --> c_algorithm_analysis
  c_proof --> c_binomial_coefficients_pascal_triangle
  c_proof --> c_four_colour_theorem
  c_proof --> c_proof_theory
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_arithmetization_of_analysis,c_axiomatic_method,c_computer_assisted_proof,c_formal_verification_proof_assistants,c_hilbert_problems,c_peano_axioms,c_proof here
  class c_algorithm_analysis,c_aristotelian_logic,c_binomial_coefficients_pascal_triangle,c_bourbaki_structuralism,c_euclidean_geometry,c_four_colour_theorem,c_godel_incompleteness,c_greek_deductive_mathematics,c_hilbert_sixth_problem,c_hilberts_program,c_proof_theory,c_set_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | The Honors Class: Hilbert's Problems and Their Solvers — Yandell | 2002 | popular | popular-book | [Hilbert’s 23 problems](hilbert-problems.md) |
| 2 | ✅ [Proofs and Refutations: The Logic of Mathematical Discovery](https://doi.org/10.1017/CBO9781139171472) — Lakatos | 1976 | intro | book | [Mathematical proof](proof.md) |
| 3 | ✅ [How to Prove It: A Structured Approach (2nd ed.)](https://doi.org/10.1017/CBO9780511808234) — Velleman | 2006 | intro | textbook | [Mathematical proof](proof.md) |
| 4 | 🔗 [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/NNG4) — Buzzard and Pedramfar | 2020 | intro | course | [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md) |
| 5 | ✅ [The Thirteen Books of Euclid's Elements (tr. T. L. Heath)](https://archive.org/details/bub_gb_UhgPAAAAIAAJ) — Euclid and Heath | 300 BCE | undergrad | historical-text | [Mathematical proof](proof.md), [The axiomatic method](axiomatic-method.md) |
| 6 | 🔗 [Essays on the Theory of Numbers: I. Continuity and Irrational Numbers (1872); II. The Nature and Meaning of Numbers (1888)](https://gutenberg.org/ebooks/21016) — Dedekind | 1888 | undergrad | historical-text | [Arithmetization of analysis](arithmetization-of-analysis.md), [Peano axioms (Peano arithmetic)](peano-axioms.md) |
| 7 | ✅ [Arithmetices principia, nova methodo exposita](https://archive.org/details/arithmeticespri00peangoog) — Peano | 1889 | undergrad | historical-text | [Peano axioms (Peano arithmetic)](peano-axioms.md) |
| 8 | 🔒 [Grundlagen der Geometrie (Foundations of Geometry)](https://zbmath.org/2668448) — Hilbert | 1899 | undergrad | historical-text | [The axiomatic method](axiomatic-method.md) |
| 9 | ✅ [Mathematical Problems (English translation of the 1900 Paris ICM address)](https://doi.org/10.1090/S0002-9904-1902-00923-3) — Hilbert | 1902 | undergrad | historical-text | [Hilbert’s 23 problems](hilbert-problems.md) |
| 10 | 🔒 [Formal Proof—The Four-Color Theorem](https://www.ams.org/notices/200811/tx081101382p.pdf) — Gonthier | 2008 | undergrad | paper | [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md) |
| 11 | ✅ [Every planar map is four colorable. Part I: Discharging](https://doi.org/10.1215/ijm/1256049011) — Appel and Haken | 1977 | research | paper | [Computer-assisted proof](computer-assisted-proof.md) |
| 12 | ✅ [A proof of the Kepler conjecture](https://doi.org/10.4007/annals.2005.162.1065) — Hales | 2005 | research | paper | [Computer-assisted proof](computer-assisted-proof.md) |
| 13 | ✅ [A formal proof of the Kepler conjecture](https://arxiv.org/abs/1501.02155) — Hales et al. | 2017 | research | paper | [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md) |
| 14 | ✅ [The Lean Mathematical Library](https://doi.org/10.1145/3372885.3373824) — Community | 2020 | research | paper | [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Mathematical proof](proof.md) | framework | 300 BCE | ★☆☆☆☆ | settled | 3 | 23 |
| [The axiomatic method](axiomatic-method.md) | framework | 300 BCE | ★☆☆☆☆ | settled | 2 | 16 |
| [Arithmetization of analysis](arithmetization-of-analysis.md) | technique | 1872 | ★★☆☆☆ | settled | 1 | 6 |
| [Peano axioms (Peano arithmetic)](peano-axioms.md) | structure | 1889 | ★★☆☆☆ | settled | 2 | 2 |
| [Hilbert’s 23 problems](hilbert-problems.md) | problem | 1900 | ★★☆☆☆ | active-research | 2 | 9 |
| [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md) | technique | 1968 | ★★★☆☆ | active-research | 4 | 15 |
| [Computer-assisted proof](computer-assisted-proof.md) | technique | 1976 | ★★☆☆☆ | settled | 2 | 12 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
