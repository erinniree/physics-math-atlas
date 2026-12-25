# Gröbner bases

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Rings, fields and modules](README.md) › Gröbner bases

_Also known as:_ Gröbner bases and computational algebraic geometry, Buchberger algorithm

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1965 | Buchberger, Bruno |

**Origin work:** ✅ [Bruno Buchberger's PhD thesis 1965: An algorithm for finding the basis elements of the residue class ring of a zero dimensional polynomial ideal (English translation)](https://doi.org/10.1016/j.jsc.2005.09.007) (Buchberger, 2006)

## What it is

A Gröbner basis is a specially well-behaved set of generators for a system of polynomial equations, computed by Buchberger's algorithm. It lets a computer decide membership, eliminate variables and solve systems.

## Why it matters in the big picture

Buchberger's 1965 algorithm turned Hilbert's and Noether's abstract ideal theory into something computable, and is the engine of computer algebra systems. It is used in robotics, coding theory and cryptanalysis.

## Builds on

- [Hilbert's Nullstellensatz and basis theorem](../../MT2-space-shape/classical-algebraic-geometry/hilbert-nullstellensatz.md) _(Classical algebraic geometry, Space and shape)_
- [Ideals](ideals.md)
- [Linear algebra](../linear-algebra/linear-algebra.md) _(Linear algebra)_
- [Noetherian rings and Hilbert's basis theorem](noetherian-rings.md)

## Leads to

- [Algebraic geometry](../../MT2-space-shape/classical-algebraic-geometry/algebraic-geometry.md) _(Classical algebraic geometry, Space and shape)_
- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_

## MUST read/watch

1. ✅ **Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra (4th edition)**. Cox, David A.; Little, John; O'Shea, Donal, 2015. _Springer, Undergraduate Texts in Mathematics (1st ed 1992)_. `undergrad · textbook · textbook`. [link](https://link.springer.com/10.1007/978-3-319-16721-3) · [DOI 10.1007/978-3-319-16721-3](https://doi.org/10.1007/978-3-319-16721-3) · ISBN [9783319167206](https://openlibrary.org/isbn/9783319167206)
   The most accessible entry point: polynomial equations, Gröbner bases and computer algebra, building up to the dictionary between ideals and varieties. Suits anyone with linear algebra.
2. ✅ **Bruno Buchberger's PhD thesis 1965: An algorithm for finding the basis elements of the residue class ring of a zero dimensional polynomial ideal (English translation)**. Buchberger, Bruno, 2006. _Journal of Symbolic Computation 41_. `research · paper · origin`. [DOI 10.1016/j.jsc.2005.09.007](https://doi.org/10.1016/j.jsc.2005.09.007)
   Translation of the 1965 thesis that introduced Gröbner bases and the algorithm to compute them, turning ideal theory into something computers can do; the basis of computer-algebra systems.

## SHOULD read/watch

1. ⚠️ **Commutative Algebra with a View Toward Algebraic Geometry**. Eisenbud, David, 1995. _Springer (Graduate Texts in Mathematics 150)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL473824W) · ISBN [9780387942698](https://openlibrary.org/isbn/9780387942698)
   A large, motivated graduate text on commutative rings that keeps the geometry in view and includes Gröbner bases and homological methods.
2. **Ein Algorithmus zum Auffinden der Basiselemente des Restklassenringes nach einem nulldimensionalen Polynomideal**. Buchberger, Bruno, 1965. _PhD thesis, University of Innsbruck_. `research · historical-text · origin`
   Buchberger's thesis introduces Gröbner bases and the algorithm to compute them, founding computational algebraic geometry.

---

_Filed by: m03-algebra, m05-algebraic-geometry._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
