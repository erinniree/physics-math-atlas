# Solving equations: the birth of algebra

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Solving equations: the birth of algebra

From al-Khwarizmi's rules for unknowns to the Renaissance formulas for cubic and quartic equations, and the discovery that no such formula exists for the quintic. This search created algebra as we know it.

5 concepts · 12 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_galois_theory["Galois theory"]
  c_symbolic_algebra["Symbolic algebra letters for numbers"]
  c_unsolvability_of_the_quintic["Abel-Ruffini theorem the quintic is unsol…"]
  c_cubic_and_quartic_formulas["Formulas for cubic and quartic equations"]
  c_quadratic_equations["Solving quadratic equations"]
  c_al_khwarizmi_algebra(["Al-Khwarizmi’s algebra"])
  c_algebraic_geometry(["Algebraic geometry"])
  c_analytic_geometry(["Analytic coordinate geometry"])
  c_brahmagupta_negative_numbers(["Zero and negative numbers as numb…"])
  c_calculus(["Calculus differential and integral"])
  c_class_field_theory(["Class field theory and Artin reci…"])
  c_cubic_equation_solution(["Solution of cubic and quartic equ…"])
  c_diophantine_equations(["Diophantine equations"])
  c_galois_representations(["Galois representations"])
  c_group_theory(["Group theory"])
  c_langlands_programme_as_unification(["Langlands programme as a grand un…"])
  c_rings_and_fields(["Rings and fields"])
  c_cubic_and_quartic_formulas --> c_unsolvability_of_the_quintic
  c_quadratic_equations --> c_cubic_and_quartic_formulas
  c_quadratic_equations --> c_symbolic_algebra
  c_symbolic_algebra --> c_cubic_and_quartic_formulas
  c_symbolic_algebra --> c_unsolvability_of_the_quintic
  c_unsolvability_of_the_quintic --> c_galois_theory
  c_al_khwarizmi_algebra --> c_symbolic_algebra
  c_brahmagupta_negative_numbers --> c_symbolic_algebra
  c_cubic_equation_solution --> c_galois_theory
  c_cubic_equation_solution --> c_symbolic_algebra
  c_diophantine_equations --> c_symbolic_algebra
  c_galois_theory --> c_algebraic_geometry
  c_galois_theory --> c_class_field_theory
  c_galois_theory --> c_galois_representations
  c_galois_theory --> c_group_theory
  c_galois_theory --> c_langlands_programme_as_unification
  c_galois_theory --> c_rings_and_fields
  c_group_theory --> c_galois_theory
  c_rings_and_fields --> c_galois_theory
  c_symbolic_algebra --> c_analytic_geometry
  c_symbolic_algebra --> c_calculus
  c_symbolic_algebra --> c_rings_and_fields
  c_unsolvability_of_the_quintic --> c_group_theory
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_cubic_and_quartic_formulas,c_galois_theory,c_quadratic_equations,c_symbolic_algebra,c_unsolvability_of_the_quintic here
  class c_al_khwarizmi_algebra,c_algebraic_geometry,c_analytic_geometry,c_brahmagupta_negative_numbers,c_calculus,c_class_field_theory,c_cubic_equation_solution,c_diophantine_equations,c_galois_representations,c_group_theory,c_langlands_programme_as_unification,c_rings_and_fields ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | 🔗 [The Compendious Book on Calculation by Completion and Balancing (al-Kitab al-mukhtasar fi hisab al-jabr wal-muqabala); English: The Algebra of Mohammed ben Musa, tr. F. Rosen 1831](https://archive.org/details/algebraofmohamme00khuwuoft) — al-Khwarizmi | 820 | popular | historical-text | [Solving quadratic equations](quadratic-equations.md) |
| 2 | ✅ [Ars Magna, or The Rules of Algebra](https://openlibrary.org/works/OL784254W) — Cardano | 1545 | popular | historical-text | [Formulas for cubic and quartic equations](cubic-and-quartic-formulas.md) |
| 3 | ✅ [MacTutor History of Mathematics: Francois Viete](https://mathshistory.st-andrews.ac.uk/Biographies/Viete/) — O'Connor and Robertson | 2000 | popular | encyclopedia | [Symbolic algebra (letters for numbers)](symbolic-algebra.md) |
| 4 | ⚠️ [The Equation That Couldn't Be Solved: How Mathematical Genius Discovered the Language of Symmetry](https://openlibrary.org/works/OL8227995W) — Livio | 2005 | popular | popular-book | [Abel-Ruffini theorem (the quintic is unsolvable by radicals)](unsolvability-of-the-quintic.md) |
| 5 | [Unknown Quantity: A Real and Imaginary History of Algebra](https://openlibrary.org/works/OL2939204W) — Derbyshire | 2006 | popular | popular-book | [Solving quadratic equations](quadratic-equations.md), [Symbolic algebra (letters for numbers)](symbolic-algebra.md) |
| 6 | 🔗 [In artem analyticem isagoge (Introduction to the Analytic Art; English tr. T. R. Witmer, The Analytic Art, 1983)](https://archive.org/details/bub_gb_BWTyywN39KEC) — Viète and Witmer | 1591 | undergrad | historical-text | [Symbolic algebra (letters for numbers)](symbolic-algebra.md) |
| 7 | 🔗 [La Géométrie (appendix to Discours de la méthode; English tr. D. E. Smith and M. L. Latham 1925)](https://archive.org/details/discoursdelamet00desca) — Descartes et al. | 1637 | undergrad | historical-text | [Symbolic algebra (letters for numbers)](symbolic-algebra.md) |
| 8 | ⚠️ [Galois Theory (Notre Dame Mathematical Lectures 2)](https://openlibrary.org/works/OL1207126W) — Artin | 1942 | undergrad | textbook | [Galois theory](galois-theory.md) |
| 9 | [Galois Theory](https://openlibrary.org/works/OL175884W) — Stewart | 1973 | undergrad | textbook | [Abel-Ruffini theorem (the quintic is unsolvable by radicals)](unsolvability-of-the-quintic.md), [Galois theory](galois-theory.md) |
| 10 | ⚠️ [Galois' Theory of Algebraic Equations](https://openlibrary.org/works/OL22321543W) — Tignol | 1988 | undergrad | textbook | [Formulas for cubic and quartic equations](cubic-and-quartic-formulas.md) |
| 11 | ✅ [Beweis der Unmöglichkeit, algebraische Gleichungen von höheren Graden als dem vierten allgemein aufzulösen](https://doi.org/10.1515/crll.1826.1.65) — Abel | 1826 | research | paper | [Abel-Ruffini theorem (the quintic is unsolvable by radicals)](unsolvability-of-the-quintic.md) |
| 12 | 🔗 [Œuvres mathématiques d'Évariste Galois (incl. 'Mémoire sur les conditions de résolubilité des équations par radicaux', written 1830-1832)](https://archive.org/details/oeuvresmathmatiq40213gut) — Galois | 1846 | research | historical-text | [Galois theory](galois-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Solving quadratic equations](quadratic-equations.md) | technique | 820 | ★☆☆☆☆ | settled | 2 | 3 |
| [Formulas for cubic and quartic equations](cubic-and-quartic-formulas.md) | theorem | 1545 | ★★☆☆☆ | settled | 2 | 3 |
| [Symbolic algebra (letters for numbers)](symbolic-algebra.md) | framework | 1591 | ★☆☆☆☆ | settled | 4 | 5 |
| [Abel-Ruffini theorem (the quintic is unsolvable by radicals)](unsolvability-of-the-quintic.md) | theorem | 1824 | ★★★☆☆ | settled | 3 | 4 |
| [Galois theory](galois-theory.md) | theory | 1832 | ★★★☆☆ | settled | 3 | 18 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
