# Rings, fields and modules

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Rings, fields and modules

Abstract number systems where you can add and multiply. Emmy Noether and others showed that working with these structures directly, rather than with specific numbers, makes hard problems in algebra and geometry clear.

7 concepts · 14 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_rings_and_fields["Rings and fields"]
  c_grobner_bases["Gröbner bases"]
  c_modules["Modules"]
  c_noetherian_rings["Noetherian rings and Hilbert’s basis theo…"]
  c_artin_wedderburn_theorem["Artin-Wedderburn theorem semisimple algeb…"]
  c_ideals["Ideals"]
  c_quaternions_and_division_algebras["Quaternions and division algebras"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_k_theory(["K-theory"])
  c_algebraic_number_fields_and_ideals(["Algebraic number fields, ideals a…"])
  c_axiomatic_method(["The axiomatic method"])
  c_cap_set_problem(["The cap set problem and the polyn…"])
  c_character_theory(["Character theory of finite groups"])
  c_chinese_remainder_theorem(["Chinese remainder theorem"])
  c_galois_theory(["Galois theory"])
  c_hilbert_nullstellensatz(["Hilbert’s Nullstellensatz and bas…"])
  c_homological_algebra(["Homological algebra"])
  c_linear_algebra(["Linear algebra"])
  c_representation_theory(["Representation theory"])
  c_ideals --> c_grobner_bases
  c_ideals --> c_noetherian_rings
  c_modules --> c_artin_wedderburn_theorem
  c_noetherian_rings --> c_grobner_bases
  c_quaternions_and_division_algebras --> c_artin_wedderburn_theorem
  c_rings_and_fields --> c_artin_wedderburn_theorem
  c_rings_and_fields --> c_ideals
  c_rings_and_fields --> c_modules
  c_rings_and_fields --> c_noetherian_rings
  c_rings_and_fields --> c_quaternions_and_division_algebras
  c_algebraic_number_fields_and_ideals --> c_rings_and_fields
  c_artin_wedderburn_theorem --> c_character_theory
  c_artin_wedderburn_theorem --> c_representation_theory
  c_chinese_remainder_theorem --> c_rings_and_fields
  c_galois_theory --> c_rings_and_fields
  c_grobner_bases --> c_algebraic_geometry
  c_hilbert_nullstellensatz --> c_grobner_bases
  c_ideals --> c_algebraic_geometry
  c_linear_algebra --> c_grobner_bases
  c_linear_algebra --> c_modules
  c_modules --> c_algebraic_k_theory
  c_modules --> c_homological_algebra
  c_modules --> c_representation_theory
  c_noetherian_rings --> c_algebraic_geometry
  c_noetherian_rings --> c_axiomatic_method
  c_noetherian_rings --> c_homological_algebra
  c_rings_and_fields --> c_algebraic_geometry
  c_rings_and_fields --> c_algebraic_number_fields_and_ideals
  c_rings_and_fields --> c_cap_set_problem
  c_rings_and_fields --> c_galois_theory
  c_rings_and_fields --> c_hilbert_nullstellensatz
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_artin_wedderburn_theorem,c_grobner_bases,c_ideals,c_modules,c_noetherian_rings,c_quaternions_and_division_algebras,c_rings_and_fields here
  class c_algebraic_geometry,c_algebraic_k_theory,c_algebraic_number_fields_and_ideals,c_axiomatic_method,c_cap_set_problem,c_character_theory,c_chinese_remainder_theorem,c_galois_theory,c_hilbert_nullstellensatz,c_homological_algebra,c_linear_algebra,c_representation_theory ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Abstract Algebra](https://openlibrary.org/works/OL1968605W) — Dummit and Foote | 1991 | undergrad | textbook | [Modules](modules.md), [Rings and fields](rings-and-fields.md) |
| 2 | [Algebra](https://openlibrary.org/works/OL19825343W) — Artin | 1991 | undergrad | textbook | [Rings and fields](rings-and-fields.md) |
| 3 | ⚠️ [Naive Lie Theory](https://openlibrary.org/works/OL890725W) — Stillwell | 2008 | undergrad | textbook | [Quaternions and division algebras](quaternions-and-division-algebras.md) |
| 4 | ✅ [Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra (4th edition)](https://link.springer.com/10.1007/978-3-319-16721-3) — Cox et al. | 2015 | undergrad | textbook | [Gröbner bases](grobner-bases.md) |
| 5 | [Moderne Algebra (English: Algebra)](https://openlibrary.org/works/OL1304732W) — van der Waerden | 1930 | grad | textbook | [Rings and fields](rings-and-fields.md) |
| 6 | [Introduction to Commutative Algebra](https://openlibrary.org/works/OL4475224W) — Atiyah and Macdonald | 1969 | grad | textbook | [Ideals](ideals.md), [Modules](modules.md), [Noetherian rings and Hilbert's basis theorem](noetherian-rings.md) |
| 7 | ✅ [Algebra (revised third edition)](https://doi.org/10.1007/978-1-4613-0041-0) — Lang | 2002 | grad | textbook | [Artin-Wedderburn theorem (semisimple algebras)](artin-wedderburn-theorem.md) |
| 8 | ✅ [On quaternions; or on a new system of imaginaries in algebra](https://doi.org/10.1080/14786444408644923) — Hamilton | 1844 | research | paper | [Quaternions and division algebras](quaternions-and-division-algebras.md) |
| 9 | 🔗 [Supplement XI to Dirichlet's Vorlesungen über Zahlentheorie (theory of ideals; 2nd ed. 1871, 4th ed. 1894)](https://archive.org/details/vorlesungenber00lejeuoft) — Dedekind | 1871 | research | historical-text | [Ideals](ideals.md) |
| 10 | ✅ [Ueber die Theorie der algebraischen Formen](https://doi.org/10.1007/BF01208503) — Hilbert | 1890 | research | paper | [Noetherian rings and Hilbert's basis theorem](noetherian-rings.md) |
| 11 | ✅ [On Hypercomplex Numbers](https://doi.org/10.1112/plms/s2-6.1.77) — Wedderburn | 1908 | research | paper | [Artin-Wedderburn theorem (semisimple algebras)](artin-wedderburn-theorem.md) |
| 12 | ✅ [Algebraische Theorie der Körper](https://doi.org/10.1515/crll.1910.137.167) — Steinitz | 1910 | research | paper | [Rings and fields](rings-and-fields.md) |
| 13 | ✅ [Idealtheorie in Ringbereichen](https://doi.org/10.1007/BF01464225) — Noether | 1921 | research | paper | [Noetherian rings and Hilbert's basis theorem](noetherian-rings.md) |
| 14 | ✅ [Bruno Buchberger's PhD thesis 1965: An algorithm for finding the basis elements of the residue class ring of a zero dimensional polynomial ideal (English translation)](https://doi.org/10.1016/j.jsc.2005.09.007) — Buchberger | 2006 | research | paper | [Gröbner bases](grobner-bases.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Quaternions and division algebras](quaternions-and-division-algebras.md) | structure | 1843 | ★★☆☆☆ | settled | 2 | 5 |
| [Ideals](ideals.md) | structure | 1871 | ★★★☆☆ | settled | 2 | 5 |
| [Modules](modules.md) | structure | 1871 | ★★★☆☆ | settled | 2 | 4 |
| [Artin-Wedderburn theorem (semisimple algebras)](artin-wedderburn-theorem.md) | theorem | 1908 | ★★★★☆ | settled | 2 | 2 |
| [Rings and fields](rings-and-fields.md) | structure | 1910 | ★★★☆☆ | settled | 4 | 12 |
| [Noetherian rings and Hilbert's basis theorem](noetherian-rings.md) | theorem | 1921 | ★★★★☆ | settled | 3 | 4 |
| [Gröbner bases](grobner-bases.md) | technique | 1965 | ★★★☆☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
