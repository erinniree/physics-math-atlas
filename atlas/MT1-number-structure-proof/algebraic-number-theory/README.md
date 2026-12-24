# Algebraic number theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Algebraic number theory

Extending ordinary numbers with new ones, like square roots, and studying how unique factorisation can fail. It produced ideals, class field theory and p-adic numbers, tools that eventually cracked Fermat's Last Theorem.

7 concepts · 14 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_class_field_theory["Class field theory and Artin reciprocity"]
  c_algebraic_number_fields_and_ideals["Algebraic number fields, ideals and class…"]
  c_p_adic_numbers["p-adic numbers"]
  c_quadratic_forms_and_class_groups["Binary quadratic forms and Gauss composit…"]
  c_local_global_principle["Local-global Hasse principle"]
  c_class_number_problem["Gauss class number problem"]
  c_cyclotomic_fields_iwasawa_theory["Cyclotomic fields, Kummer’s regular prime…"]
  c_birch_swinnerton_dyer_conjecture(["Birch and Swinnerton-Dyer conject…"])
  c_diophantine_approximation_and_transcendence(["Diophantine approximation and tra…"])
  c_diophantine_equations(["Diophantine equations"])
  c_dirichlet_primes_in_progressions(["Dirichlet’s theorem on primes in…"])
  c_fermats_last_theorem(["Fermat’s Last Theorem"])
  c_fundamental_theorem_of_arithmetic(["Fundamental theorem of arithmetic"])
  c_galois_representations(["Galois representations"])
  c_galois_theory(["Galois theory"])
  c_group_theory(["Group theory"])
  c_langlands_program(["Langlands programme"])
  c_quadratic_reciprocity(["Quadratic reciprocity"])
  c_rings_and_fields(["Rings and fields"])
  c_algebraic_number_fields_and_ideals --> c_class_field_theory
  c_algebraic_number_fields_and_ideals --> c_class_number_problem
  c_algebraic_number_fields_and_ideals --> c_cyclotomic_fields_iwasawa_theory
  c_local_global_principle --> c_class_field_theory
  c_p_adic_numbers --> c_class_field_theory
  c_p_adic_numbers --> c_cyclotomic_fields_iwasawa_theory
  c_p_adic_numbers --> c_local_global_principle
  c_quadratic_forms_and_class_groups --> c_algebraic_number_fields_and_ideals
  c_quadratic_forms_and_class_groups --> c_class_number_problem
  c_quadratic_forms_and_class_groups --> c_local_global_principle
  c_algebraic_number_fields_and_ideals --> c_rings_and_fields
  c_class_field_theory --> c_galois_representations
  c_class_field_theory --> c_langlands_program
  c_class_number_problem --> c_birch_swinnerton_dyer_conjecture
  c_cyclotomic_fields_iwasawa_theory --> c_birch_swinnerton_dyer_conjecture
  c_cyclotomic_fields_iwasawa_theory --> c_fermats_last_theorem
  c_diophantine_approximation_and_transcendence --> c_class_number_problem
  c_diophantine_equations --> c_local_global_principle
  c_dirichlet_primes_in_progressions --> c_class_field_theory
  c_fundamental_theorem_of_arithmetic --> c_algebraic_number_fields_and_ideals
  c_galois_theory --> c_class_field_theory
  c_local_global_principle --> c_birch_swinnerton_dyer_conjecture
  c_quadratic_forms_and_class_groups --> c_group_theory
  c_quadratic_reciprocity --> c_class_field_theory
  c_quadratic_reciprocity --> c_quadratic_forms_and_class_groups
  c_rings_and_fields --> c_algebraic_number_fields_and_ideals
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_algebraic_number_fields_and_ideals,c_class_field_theory,c_class_number_problem,c_cyclotomic_fields_iwasawa_theory,c_local_global_principle,c_p_adic_numbers,c_quadratic_forms_and_class_groups here
  class c_birch_swinnerton_dyer_conjecture,c_diophantine_approximation_and_transcendence,c_diophantine_equations,c_dirichlet_primes_in_progressions,c_fermats_last_theorem,c_fundamental_theorem_of_arithmetic,c_galois_representations,c_galois_theory,c_group_theory,c_langlands_program,c_quadratic_reciprocity,c_rings_and_fields ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Disquisitiones Arithmeticae](https://archive.org/details/disquisitionesa00gaus) — Gauss | 1801 | undergrad | historical-text | [Binary quadratic forms and Gauss composition](quadratic-forms-and-class-groups.md) |
| 2 | ✅ [Number Fields](https://doi.org/10.1007/978-1-4684-9356-6) — Marcus | 1977 | undergrad | textbook | [Algebraic number fields, ideals and class groups](algebraic-number-fields-and-ideals.md) |
| 3 | ✅ [Primes of the Form x^2 + ny^2: Fermat, Class Field Theory, and Complex Multiplication](https://doi.org/10.1002/9781118400722) — Cox | 1989 | undergrad | textbook | [Binary quadratic forms and Gauss composition](quadratic-forms-and-class-groups.md), [Gauss class number problem](class-number-problem.md) |
| 4 | ✅ [p-adic Numbers: An Introduction](https://doi.org/10.1007/978-3-642-59058-0) — Gouvêa | 1997 | undergrad | textbook | [p-adic numbers](p-adic-numbers.md) |
| 5 | Supplement X to Dirichlet's Vorlesungen über Zahlentheorie (theory of ideals) — Dedekind | 1871 | grad | historical-text | [Algebraic number fields, ideals and class groups](algebraic-number-fields-and-ideals.md) |
| 6 | [Algebraic Number Theory (Proceedings of the Brighton instructional conference)](https://openlibrary.org/isbn/9780950273426) — Cassels and Fröhlich | 1967 | grad | textbook | [Class field theory and Artin reciprocity](class-field-theory.md) |
| 7 | ✅ [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) — Serre | 1973 | grad | textbook | [p-adic numbers](p-adic-numbers.md), [Local-global (Hasse) principle](local-global-principle.md) |
| 8 | ✅ [Introduction to Cyclotomic Fields](https://doi.org/10.1007/978-1-4612-1934-7) — Washington | 1997 | grad | textbook | [Cyclotomic fields, Kummer's regular primes and Iwasawa theory](cyclotomic-fields-iwasawa-theory.md) |
| 9 | ✅ [Algebraic Number Theory](https://doi.org/10.1007/978-3-662-03983-0) — Neukirch | 1999 | grad | textbook | [Algebraic number fields, ideals and class groups](algebraic-number-fields-and-ideals.md), [Class field theory and Artin reciprocity](class-field-theory.md) |
| 10 | ✅ [Class Field Theory (course notes)](https://www.jmilne.org/math/CourseNotes/cft.html) — Milne | 2020 | grad | lecture-notes | [Class field theory and Artin reciprocity](class-field-theory.md) |
| 11 | Über eine neue Begründung der Theorie der algebraischen Zahlen — Hensel | 1897 | research | paper | [p-adic numbers](p-adic-numbers.md) |
| 12 | ✅ [Über die Darstellbarkeit von Zahlen durch quadratische Formen im Körper der rationalen Zahlen](https://doi.org/10.1515/crll.1923.152.129) — Hasse | 1923 | research | paper | [Local-global (Hasse) principle](local-global-principle.md) |
| 13 | ✅ [Diophantische Analysis und Modulfunktionen](https://doi.org/10.1007/BF01174749) — Heegner | 1952 | research | paper | [Gauss class number problem](class-number-problem.md) |
| 14 | ✅ [On Gamma-extensions of algebraic number fields](https://doi.org/10.1090/S0002-9904-1959-10317-7) — Iwasawa | 1959 | research | paper | [Cyclotomic fields, Kummer's regular primes and Iwasawa theory](cyclotomic-fields-iwasawa-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Binary quadratic forms and Gauss composition](quadratic-forms-and-class-groups.md) | theory | 1801 | ★★★☆☆ | settled | 2 | 2 |
| [Algebraic number fields, ideals and class groups](algebraic-number-fields-and-ideals.md) | structure | 1871 | ★★★☆☆ | settled | 3 | 5 |
| [p-adic numbers](p-adic-numbers.md) | structure | 1897 | ★★★☆☆ | settled | 3 | 4 |
| [Local-global (Hasse) principle](local-global-principle.md) | theorem | 1923 | ★★★☆☆ | settled | 2 | 2 |
| [Class field theory and Artin reciprocity](class-field-theory.md) | theory | 1927 | ★★★★☆ | settled | 3 | 7 |
| [Gauss class number problem](class-number-problem.md) | problem | 1952 | ★★★★☆ | settled | 2 | 3 |
| [Cyclotomic fields, Kummer's regular primes and Iwasawa theory](cyclotomic-fields-iwasawa-theory.md) | theory | 1959 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
