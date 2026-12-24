# Set theory and infinity

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Set theory and infinity

Cantor discovered that some infinities are bigger than others. Set theory turned that into the common foundation of mathematics, and showed that some questions, like the continuum hypothesis, cannot be settled by the usual rules.

10 concepts · 21 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_set_theory["Set theory"]
  c_zfc_axioms["Zermelo–Fraenkel set theory with Choice Z…"]
  c_continuum_hypothesis["Continuum Hypothesis"]
  c_russells_paradox["Russell’s paradox and the foundational cr…"]
  c_cardinality_and_countability["Cardinality, countability and the diagona…"]
  c_forcing["Forcing"]
  c_large_cardinals["Large cardinals"]
  c_axiom_of_choice["Axiom of Choice"]
  c_transfinite_ordinals_and_cardinals["Transfinite ordinal and cardinal numbers"]
  c_banach_tarski_paradox["Banach–Tarski paradox"]
  c_arithmetization_of_analysis(["Arithmetization of analysis"])
  c_axiomatic_method(["The axiomatic method"])
  c_bourbaki_structuralism(["Bourbaki and mathematics as the s…"])
  c_category_theory(["Category theory"])
  c_category_theory_as_unifying_language(["Category theory as the common lan…"])
  c_concept_of_function(["The concept of a function"])
  c_etcs_structural_set_theory(["Elementary Theory of the Category…"])
  c_first_order_logic(["First-order predicate logic"])
  c_godel_incompleteness(["Gödel’s incompleteness theorems"])
  c_halting_problem(["Halting problem and undecidability"])
  c_hilbert_problems(["Hilbert’s 23 problems"])
  c_measure_theory(["Measure theory"])
  c_axiom_of_choice --> c_banach_tarski_paradox
  c_axiom_of_choice --> c_forcing
  c_axiom_of_choice --> c_zfc_axioms
  c_cardinality_and_countability --> c_continuum_hypothesis
  c_cardinality_and_countability --> c_russells_paradox
  c_cardinality_and_countability --> c_transfinite_ordinals_and_cardinals
  c_continuum_hypothesis --> c_forcing
  c_continuum_hypothesis --> c_large_cardinals
  c_forcing --> c_large_cardinals
  c_large_cardinals --> c_continuum_hypothesis
  c_russells_paradox --> c_zfc_axioms
  c_set_theory --> c_axiom_of_choice
  c_set_theory --> c_cardinality_and_countability
  c_set_theory --> c_russells_paradox
  c_set_theory --> c_zfc_axioms
  c_transfinite_ordinals_and_cardinals --> c_continuum_hypothesis
  c_transfinite_ordinals_and_cardinals --> c_large_cardinals
  c_zfc_axioms --> c_continuum_hypothesis
  c_zfc_axioms --> c_forcing
  c_zfc_axioms --> c_large_cardinals
  c_arithmetization_of_analysis --> c_set_theory
  c_axiomatic_method --> c_set_theory
  c_banach_tarski_paradox --> c_measure_theory
  c_cardinality_and_countability --> c_godel_incompleteness
  c_cardinality_and_countability --> c_halting_problem
  c_concept_of_function --> c_set_theory
  c_first_order_logic --> c_zfc_axioms
  c_hilbert_problems --> c_continuum_hypothesis
  c_hilbert_problems --> c_set_theory
  c_measure_theory --> c_banach_tarski_paradox
  c_set_theory --> c_bourbaki_structuralism
  c_set_theory --> c_category_theory
  c_set_theory --> c_category_theory_as_unifying_language
  c_set_theory --> c_measure_theory
  c_zfc_axioms --> c_etcs_structural_set_theory
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_axiom_of_choice,c_banach_tarski_paradox,c_cardinality_and_countability,c_continuum_hypothesis,c_forcing,c_large_cardinals,c_russells_paradox,c_set_theory,c_transfinite_ordinals_and_cardinals,c_zfc_axioms here
  class c_arithmetization_of_analysis,c_axiomatic_method,c_bourbaki_structuralism,c_category_theory,c_category_theory_as_unifying_language,c_concept_of_function,c_etcs_structural_set_theory,c_first_order_logic,c_godel_incompleteness,c_halting_problem,c_hilbert_problems,c_measure_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | Logicomix: An Epic Search for Truth — Doxiadis and Papadimitriou | 2009 | popular | popular-book | [Russell’s paradox and the foundational crisis](russells-paradox.md) |
| 2 | ✅ [Math’s Fundamental Flaw](https://www.youtube.com/watch?v=HeQX2HjkcNo) — Veritasium (Muller | 2021 | popular | video | [Cardinality, countability and the diagonal argument](cardinality-and-countability.md) |
| 3 | 🔒 [Über eine elementare Frage der Mannigfaltigkeitslehre](https://eudml.org/doc/144383) — Cantor | 1891 | undergrad | paper | [Cardinality, countability and the diagonal argument](cardinality-and-countability.md) |
| 4 | ✅ [What is Cantor’s Continuum Problem?](https://doi.org/10.1080/00029890.1947.11991877) — Gödel | 1947 | undergrad | paper | [Continuum Hypothesis](continuum-hypothesis.md) |
| 5 | ✅ [Naive Set Theory](https://doi.org/10.1007/978-1-4757-1645-0) — Halmos | 1960 | undergrad | textbook | [Set theory](set-theory.md), [Transfinite ordinal and cardinal numbers](transfinite-ordinals-and-cardinals.md) |
| 6 | Elements of Set Theory — Enderton | 1977 | undergrad | textbook | [Zermelo–Fraenkel set theory with Choice (ZFC)](zfc-axioms.md) |
| 7 | ✅ [Russell’s Paradox](https://plato.stanford.edu/entries/russell-paradox/) — Philosophy | 1995 | undergrad | encyclopedia | [Russell’s paradox and the foundational crisis](russells-paradox.md) |
| 8 | ✅ [The Axiom of Choice](https://plato.stanford.edu/entries/axiom-choice/) — Philosophy | 2008 | undergrad | encyclopedia | [Axiom of Choice](axiom-of-choice.md) |
| 9 | ✅ [Large Cardinals and Determinacy](https://plato.stanford.edu/entries/large-cardinals-determinacy/) — Philosophy | 2013 | undergrad | encyclopedia | [Large cardinals](large-cardinals.md) |
| 10 | ✅ [The Continuum Hypothesis](https://plato.stanford.edu/entries/continuum-hypothesis/) — Philosophy | 2013 | undergrad | encyclopedia | [Continuum Hypothesis](continuum-hypothesis.md) |
| 11 | ✅ [Set Theory](https://plato.stanford.edu/entries/set-theory/) — Philosophy | 2014 | undergrad | encyclopedia | [Set theory](set-theory.md) |
| 12 | [Set Theory](https://openlibrary.org/isbn/9781848900509) — Kunen | 2011 | grad | textbook | [Zermelo–Fraenkel set theory with Choice (ZFC)](zfc-axioms.md), [Forcing](forcing.md) |
| 13 | ✅ [Ueber eine Eigenschaft des Inbegriffs aller reellen algebraischen Zahlen](https://archive.org/download/crossref-pre-1909-scholarly-works/10.1515%252Fcrll.1870.72.370.zip/10.1515%252Fcrll.1874.77.258.pdf) — Cantor | 1874 | research | paper | [Cardinality, countability and the diagonal argument](cardinality-and-countability.md), [Set theory](set-theory.md) |
| 14 | ✅ [Beiträge zur Begründung der transfiniten Mengenlehre (Contributions to the Founding of the Theory of Transfinite Numbers)](https://doi.org/10.1007/BF02124929) — Cantor | 1895 | research | paper | [Transfinite ordinal and cardinal numbers](transfinite-ordinals-and-cardinals.md) |
| 15 | ✅ [Beweis, daß jede Menge wohlgeordnet werden kann](https://doi.org/10.1007/BF01445300) — Zermelo | 1904 | research | paper | [Axiom of Choice](axiom-of-choice.md) |
| 16 | ✅ [Mathematical Logic as Based on the Theory of Types](https://archive.org/download/jstor-2369948/2369948.pdf) — Russell | 1908 | research | paper | [Russell’s paradox and the foundational crisis](russells-paradox.md) |
| 17 | ✅ [Untersuchungen über die Grundlagen der Mengenlehre I](https://doi.org/10.1007/BF01449999) — Zermelo | 1908 | research | paper | [Zermelo–Fraenkel set theory with Choice (ZFC)](zfc-axioms.md) |
| 18 | ✅ [Sur la décomposition des ensembles de points en parties respectivement congruentes](https://doi.org/10.4064/fm-6-1-244-277) — Banach and Tarski | 1924 | research | paper | [Banach–Tarski paradox](banach-tarski-paradox.md) |
| 19 | ✅ [The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis](https://pmc.ncbi.nlm.nih.gov/articles/PMC1077160/) — Gödel | 1938 | research | paper | [Continuum Hypothesis](continuum-hypothesis.md) |
| 20 | ✅ [The Independence of the Continuum Hypothesis](https://europepmc.org/articles/PMC221287) — Cohen | 1963 | research | paper | [Continuum Hypothesis](continuum-hypothesis.md), [Forcing](forcing.md) |
| 21 | ✅ [The Higher Infinite: Large Cardinals in Set Theory from Their Beginnings](https://doi.org/10.1007/978-3-540-88867-3) — Kanamori | 1994 | research | textbook | [Large cardinals](large-cardinals.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Cardinality, countability and the diagonal argument](cardinality-and-countability.md) | theorem | 1874 | ★☆☆☆☆ | settled | 3 | 4 |
| [Set theory](set-theory.md) | theory | 1874 | ★★☆☆☆ | settled | 3 | 23 |
| [Continuum Hypothesis](continuum-hypothesis.md) | problem | 1878 | ★★★★☆ | open-problem | 4 | 13 |
| [Transfinite ordinal and cardinal numbers](transfinite-ordinals-and-cardinals.md) | structure | 1883 | ★★★☆☆ | settled | 2 | 2 |
| [Russell’s paradox and the foundational crisis](russells-paradox.md) | discovery | 1901 | ★☆☆☆☆ | settled | 3 | 2 |
| [Axiom of Choice](axiom-of-choice.md) | structure | 1904 | ★★★☆☆ | settled | 2 | 4 |
| [Zermelo–Fraenkel set theory with Choice (ZFC)](zfc-axioms.md) | framework | 1908 | ★★★☆☆ | settled | 3 | 3 |
| [Banach–Tarski paradox](banach-tarski-paradox.md) | theorem | 1924 | ★★★☆☆ | settled | 1 | 4 |
| [Large cardinals](large-cardinals.md) | structure | 1930 | ★★★★★ | active-research | 2 | 9 |
| [Forcing](forcing.md) | technique | 1963 | ★★★★☆ | active-research | 2 | 9 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
