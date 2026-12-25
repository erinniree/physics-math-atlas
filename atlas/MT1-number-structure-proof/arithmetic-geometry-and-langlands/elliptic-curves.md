# Elliptic curves and the Mordell-Weil theorem

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Arithmetic geometry and the Langlands programme](README.md) › Elliptic curves and the Mordell-Weil theorem

_Also known as:_ Mordell theorem, rank of an elliptic curve, torsion

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★☆☆ | 1922 | Fermat, Pierre de; Poincaré, Henri; Mordell, Louis; Weil, André; Mazur, Barry |

**Origin work:** ✅ [On the rational solutions of the indeterminate equations of the third and fourth degrees](https://mathshistory.st-andrews.ac.uk/Biographies/Mordell/) (Mordell, 1922)

## What it is

An elliptic curve is the set of solutions of an equation like y^2 = x^3 + ax + b. Its rational points can be 'added' by a chord-and-tangent rule, and Mordell proved (1922) that all of them are generated from finitely many; the number of independent generators is the rank.

## Why it matters in the big picture

Elliptic curves sit at the crossroads of number theory, geometry and complex analysis, and they carried the proof of Fermat's Last Theorem. They also give practical tools: elliptic-curve cryptography and Lenstra's factoring method.

## Builds on

- [Algebraic geometry](../../MT2-space-shape/classical-algebraic-geometry/algebraic-geometry.md) _(Classical algebraic geometry, Space and shape)_
- [Diophantine equations](../elementary-number-theory/diophantine-equations.md) _(Elementary number theory)_
- [Group theory](../groups-and-symmetry/group-theory.md) _(Groups and symmetry)_

## Leads to

- [Birch and Swinnerton-Dyer conjecture](birch-swinnerton-dyer-conjecture.md)
- [Congruent number problem](congruent-number-problem.md)
- [Fermat's Last Theorem](fermats-last-theorem.md)
- [Galois representations](galois-representations.md)
- [Modularity theorem (Taniyama-Shimura-Weil conjecture)](modularity-theorem.md)
- [Mordell conjecture (Faltings theorem)](mordell-conjecture-faltings.md)
- [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](../elementary-number-theory/public-key-cryptography-rsa.md) _(Elementary number theory)_

## MUST read/watch

1. ✅ **Rational Points on Elliptic Curves**. Silverman, Joseph H.; Tate, John, 2015. _Springer, Undergraduate Texts in Mathematics (2nd ed.; 1st ed. 1992)_. `undergrad · textbook · textbook`. [DOI 10.1007/978-3-319-18588-0](https://doi.org/10.1007/978-3-319-18588-0)
   The gentlest serious introduction to elliptic curves, based on Tate's undergraduate lectures: group law, Mordell's theorem, points over finite fields, with BSD in view.
2. ✅ **The Arithmetic of Elliptic Curves**. Silverman, Joseph H., 2009. _Springer, Graduate Texts in Mathematics 106 (2nd ed.; 1st ed. 1986)_. `grad · textbook · textbook`. [DOI 10.1007/978-0-387-09494-6](https://doi.org/10.1007/978-0-387-09494-6)
   The standard graduate textbook on elliptic curves: geometry, the Mordell-Weil theorem, curves over finite, local and global fields.
3. ✅ **On the rational solutions of the indeterminate equations of the third and fourth degrees**. Mordell, Louis J., 1922. _Proceedings of the Cambridge Philosophical Society 21_. `research · paper · origin`. [link](https://mathshistory.st-andrews.ac.uk/Biographies/Mordell/)
   Proves the rational points of an elliptic curve form a finitely generated group (Mordell's theorem) and conjectures finiteness for curves of higher genus.

## SHOULD read/watch

1. ✅ **Modular curves and the Eisenstein ideal**. Mazur, Barry, 1977. _Publications mathématiques de l IHÉS_. `research · paper · milestone`. [DOI 10.1007/bf02684339](https://doi.org/10.1007/bf02684339)
   Determines exactly which finite 'torsion' groups can occur on elliptic curves over the rationals, and develops tools (Hecke algebras, Eisenstein ideal) later used in the proof of Fermat's Last Theorem.
2. ✅ **Elliptic Tales: Curves, Counting, and Number Theory**. Ash, Avner; Gross, Robert, 2012. _Princeton University Press_. `popular · popular-book · learning`. ISBN [9780691151199](https://openlibrary.org/isbn/9780691151199)
   A popular-level route to the Birch and Swinnerton-Dyer conjecture: what elliptic curves are, how to count their points, and what L-functions measure.
3. ✅ **Elliptic Curve Cryptosystems**. Koblitz, Neal, 1987. _Mathematics of Computation_. `undergrad · paper · origin`. [DOI 10.1090/s0025-5718-1987-0866109-5](https://doi.org/10.1090/s0025-5718-1987-0866109-5)
   Proposes (independently of Victor Miller) building cryptography on the group of points of an elliptic curve over a finite field; elliptic-curve cryptography now secures most web traffic.
4. ✅ **Factoring Integers with Elliptic Curves**. Lenstra, Hendrik W., 1987. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1971363](https://doi.org/10.2307/1971363)
   Uses the group of points on random elliptic curves to factor large numbers: a striking practical use of abstract arithmetic geometry.
5. ⚠️ **18.783 Elliptic Curves (Spring 2017)**. Sutherland, Andrew, 2017. _MIT OpenCourseWare_. `grad · course · learning`
   Free MIT course with lecture notes on elliptic curves, with emphasis on algorithms and point counting.
6. ✅ **Modular Elliptic Curves and Fermat's Last Theorem**. Wiles, Andrew, 1995. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/2118559](https://doi.org/10.2307/2118559)
   Proves that a large class of elliptic curves are 'modular' (secretly built from modular forms), which by Ribet's earlier work forces Fermat's Last Theorem to be true. It ended a 358-year hunt and launched the modern era of modularity lifting.
7. **Fermat's Enigma (UK: Fermat's Last Theorem)**. Singh, Simon, 1997. _Walker (US) / Fourth Estate (UK)_. `popular · popular-book · learning`. ISBN [9780802713315](https://openlibrary.org/isbn/9780802713315)
   Best-selling story of the 358-year quest from Fermat's margin note to Wiles's proof, explaining modularity and the Frey-Ribet link in plain language.
8. ✅ **Binary quartic forms having bounded invariants, and the boundedness of the average rank of elliptic curves**. Bhargava, Manjul; Shankar, Arul, 2015. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2015.181.1.3](https://doi.org/10.4007/annals.2015.181.1.3)
   Proves the average rank of elliptic curves over the rationals is bounded (below 1.5), via geometry-of-numbers counting; a new statistical approach to BSD.
9. ✅ **An Introduction to Mathematical Cryptography**. Hoffstein, Jeffrey; Pipher, Jill; Silverman, Joseph H., 2008. _Springer, Undergraduate Texts in Mathematics_. `undergrad · textbook · textbook`. [DOI 10.1007/978-0-387-77993-5](https://doi.org/10.1007/978-0-387-77993-5)
   Undergraduate textbook covering Diffie-Hellman, RSA, factoring and primality algorithms, elliptic-curve and lattice-based cryptography.
10. ✅ **Introduction to Elliptic Curves and Modular Forms**. Koblitz, Neal, 1993. _Springer, Graduate Texts in Mathematics 97 (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1007/978-1-4612-0909-6](https://doi.org/10.1007/978-1-4612-0909-6)
   Uses the ancient congruent number problem as a thread to introduce elliptic curves, modular forms and Tunnell's theorem.

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
