# Philosophy, method and how the fields work

[Atlas index](../../README.md) › [The big picture: unifications, open problems and method](../README.md) › Philosophy, method and how the fields work

How mathematicians and physicists actually think and work: why mathematics describes nature, what makes a proof or theory good, how science changes, and famous essays and reference maps of the whole field.

11 concepts · 18 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_philosophy_of_mathematics["Philosophy of mathematics what are number…"]
  c_proofs_and_refutations["Proofs and refutations how mathematics gr…"]
  c_reductionism["Reductionism"]
  c_scientific_realism["Scientific realism and structural realism"]
  c_conventionalism["Conventionalism Poincare"]
  c_falsifiability["Falsifiability"]
  c_heuristic_problem_solving["Heuristic problem solving Polya"]
  c_proof_as_social_understanding["Proof as human understanding Thurston and…"]
  c_maps_of_knowledge["Maps of the field classification schemes…"]
  c_mathematical_beauty_and_taste["Mathematical beauty, taste and style"]
  c_paradigm_shifts["Paradigm shifts and scientific revolutions"]
  c_axiomatic_method(["The axiomatic method"])
  c_bourbaki_structuralism(["Bourbaki and mathematics as the s…"])
  c_effective_theories(["Effective theories"])
  c_emergence(["Emergence and complex systems"])
  c_euclidean_geometry(["Euclidean geometry"])
  c_godel_incompleteness(["Gödel’s incompleteness theorems"])
  c_mathematical_logic(["Mathematical logic"])
  c_non_euclidean_geometry(["Non-Euclidean hyperbolic and elli…"])
  c_proof(["Mathematical proof"])
  c_quantum_chemistry_unification(["Chemistry from quantum physics"])
  c_unification(["Unification"])
  c_unreasonable_effectiveness(["The unreasonable effectiveness of…"])
  c_conventionalism --> c_scientific_realism
  c_falsifiability --> c_paradigm_shifts
  c_falsifiability --> c_proofs_and_refutations
  c_heuristic_problem_solving --> c_proofs_and_refutations
  c_paradigm_shifts --> c_scientific_realism
  c_proofs_and_refutations --> c_heuristic_problem_solving
  c_proofs_and_refutations --> c_proof_as_social_understanding
  c_axiomatic_method --> c_maps_of_knowledge
  c_bourbaki_structuralism --> c_philosophy_of_mathematics
  c_euclidean_geometry --> c_proofs_and_refutations
  c_maps_of_knowledge --> c_unification
  c_mathematical_beauty_and_taste --> c_unification
  c_mathematical_logic --> c_philosophy_of_mathematics
  c_non_euclidean_geometry --> c_conventionalism
  c_philosophy_of_mathematics --> c_godel_incompleteness
  c_philosophy_of_mathematics --> c_unreasonable_effectiveness
  c_proof --> c_heuristic_problem_solving
  c_proof --> c_mathematical_beauty_and_taste
  c_proof --> c_proof_as_social_understanding
  c_proof --> c_proofs_and_refutations
  c_proof_as_social_understanding --> c_mathematical_logic
  c_quantum_chemistry_unification --> c_reductionism
  c_reductionism --> c_effective_theories
  c_reductionism --> c_emergence
  c_scientific_realism --> c_unreasonable_effectiveness
  c_unification --> c_reductionism
  c_unreasonable_effectiveness --> c_philosophy_of_mathematics
  c_unreasonable_effectiveness --> c_scientific_realism
  classDef here fill:#ebebeb,stroke:#7f7f7f
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_conventionalism,c_falsifiability,c_heuristic_problem_solving,c_maps_of_knowledge,c_mathematical_beauty_and_taste,c_paradigm_shifts,c_philosophy_of_mathematics,c_proof_as_social_understanding,c_proofs_and_refutations,c_reductionism,c_scientific_realism here
  class c_axiomatic_method,c_bourbaki_structuralism,c_effective_theories,c_emergence,c_euclidean_geometry,c_godel_incompleteness,c_mathematical_logic,c_non_euclidean_geometry,c_proof,c_quantum_chemistry_unification,c_unification,c_unreasonable_effectiveness ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔗 [La Science et l'Hypothèse (Science and Hypothesis)](https://archive.org/details/scienceandhypoth00poinuoft) — Poincaré | 1902 | popular | historical-text | [Conventionalism (Poincare)](conventionalism.md) |
| 2 | ✅ [A Mathematician's Apology](https://archive.org/details/dli.ernet.509680) — Hardy | 1940 | popular | popular-book | [Mathematical beauty, taste and style](mathematical-beauty-and-taste.md) |
| 3 | ✅ [How to Solve It: A New Aspect of Mathematical Method](https://doi.org/10.1515/9781400828678) — Polya | 1945 | popular | book | [Heuristic problem solving (Polya)](heuristic-problem-solving.md) |
| 4 | ✅ [The Structure of Scientific Revolutions](https://doi.org/10.7208/chicago/9780226458144.001.0001) — Kuhn | 1962 | popular | book | [Paradigm shifts and scientific revolutions](paradigm-shifts.md) |
| 5 | ✅ [More Is Different](https://doi.org/10.1126/science.177.4047.393) — Anderson | 1972 | popular | paper | [Reductionism](reductionism.md) |
| 6 | ✅ [Dreams of a Final Theory](https://archive.org/details/dreamsoffinalthe0000wein_k3d8) — Weinberg | 1992 | popular | popular-book | [Reductionism](reductionism.md) |
| 7 | ✅ [On proof and progress in mathematics](https://arxiv.org/abs/math/9404236) — Thurston | 1994 | popular | paper | [Proof as human understanding (Thurston and the rigor debate)](proof-as-social-understanding.md) |
| 8 | 🔒 [Birds and Frogs](https://www.ams.org/notices/200902/rtx090200212p.pdf) — Dyson | 2009 | popular | paper | [Mathematical beauty, taste and style](mathematical-beauty-and-taste.md) |
| 9 | ✅ [Proofs and Refutations: The Logic of Mathematical Discovery](https://doi.org/10.1017/CBO9781139171472) — Lakatos | 1976 | intro | book | [Proofs and refutations (how mathematics grows)](proofs-and-refutations.md) |
| 10 | ✅ ["Theoretical mathematics": toward a cultural synthesis of mathematics and theoretical physics](https://doi.org/10.1090/S0273-0979-1993-00413-0) — Jaffe and Quinn | 1993 | intro | paper | [Proof as human understanding (Thurston and the rigor debate)](proof-as-social-understanding.md) |
| 11 | ✅ [What is good mathematics?](https://doi.org/10.1090/S0273-0979-07-01168-8) — Tao | 2007 | intro | paper | [Mathematical beauty, taste and style](mathematical-beauty-and-taste.md) |
| 12 | ✅ [PhySH: Physics Subject Headings](https://physh.org/) — Society | 2016 | intro | encyclopedia | [Maps of the field: classification schemes and reference works](maps-of-knowledge.md) |
| 13 | ✅ [Mathematics Subject Classification 2020 (MSC2020)](https://msc2020.org/) — Open and (AMS) | 2020 | intro | encyclopedia | [Maps of the field: classification schemes and reference works](maps-of-knowledge.md) |
| 14 | ✅ [The Logic of Scientific Discovery (English edition of Logik der Forschung, 1934)](https://doi.org/10.4324/9780203994627) — Popper | 1959 | undergrad | book | [Falsifiability](falsifiability.md) |
| 15 | ✅ [Mathematical Truth](https://doi.org/10.2307/2025075) — Benacerraf | 1973 | undergrad | paper | [Philosophy of mathematics: what are numbers and how do we know them?](philosophy-of-mathematics.md) |
| 16 | ✅ [Structural Realism: The Best of Both Worlds?](https://doi.org/10.1111/j.1746-8361.1989.tb00933.x) — Worrall | 1989 | undergrad | paper | [Scientific realism and structural realism](scientific-realism.md) |
| 17 | ✅ [Philosophy of Mathematics (SEP entry)](https://plato.stanford.edu/entries/philosophy-mathematics/) — Horsten | 2007 | undergrad | encyclopedia | [Philosophy of mathematics: what are numbers and how do we know them?](philosophy-of-mathematics.md) |
| 18 | ✅ [The Princeton Companion to Mathematics](https://zbmath.org/5356592) — Gowers et al. | 2008 | undergrad | encyclopedia | [Maps of the field: classification schemes and reference works](maps-of-knowledge.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Conventionalism (Poincare)](conventionalism.md) | framework | 1902 | ★☆☆☆☆ | settled | 1 | 3 |
| [Falsifiability](falsifiability.md) | framework | 1934 | ★☆☆☆☆ | active-research | 1 | 5 |
| [Maps of the field: classification schemes and reference works](maps-of-knowledge.md) | framework | 1940 | ★☆☆☆☆ | settled | 3 | 10 |
| [Mathematical beauty, taste and style](mathematical-beauty-and-taste.md) | framework | 1940 | ★☆☆☆☆ | active-research | 3 | 6 |
| [Heuristic problem solving (Polya)](heuristic-problem-solving.md) | technique | 1945 | ★☆☆☆☆ | settled | 1 | 5 |
| [Reductionism](reductionism.md) | framework | 1961 | ★★☆☆☆ | active-research | 2 | 8 |
| [Paradigm shifts and scientific revolutions](paradigm-shifts.md) | framework | 1962 | ★☆☆☆☆ | settled | 1 | 8 |
| [Proofs and refutations (how mathematics grows)](proofs-and-refutations.md) | framework | 1963 | ★☆☆☆☆ | settled | 1 | 3 |
| [Philosophy of mathematics: what are numbers and how do we know them?](philosophy-of-mathematics.md) | framework | 1973 | ★★☆☆☆ | active-research | 2 | 4 |
| [Scientific realism and structural realism](scientific-realism.md) | framework | 1989 | ★★☆☆☆ | active-research | 1 | 8 |
| [Proof as human understanding (Thurston and the rigor debate)](proof-as-social-understanding.md) | framework | 1994 | ★★☆☆☆ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
