# Integer partitions

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Integer partitions

_Also known as:_ Integer partitions and the Hardy-Ramanujan formula, partition function, Hardy-Ramanujan formula, Rogers-Ramanujan identities, Ramanujan congruences

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1748 | Euler, Leonhard; Hardy, G. H.; Ramanujan, Srinivasa; Rademacher, Hans |

**Origin work:** ✅ [Introductio in analysin infinitorum](https://openlibrary.org/works/OL8059251W) (Euler, 1748)

## What it is

A partition of n is a way to write it as a sum of positive whole numbers regardless of order (4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1, so p(4)=5). Hardy and Ramanujan found a formula that computes p(n) almost exactly, and Ramanujan found surprising divisibility patterns.

## Why it matters in the big picture

Euler discovered surprising identities about partitions with generating functions; Hardy and Ramanujan in 1918 found a near-exact formula by inventing the circle method, a tool now central in number theory. Partitions connect counting to modular forms, physics (counting quantum states) and representation theory.

## Builds on

- [Generating functions and analytic combinatorics](generating-functions.md)
- [Hardy-Littlewood circle method](../../MT1-number-structure-proof/analytic-number-theory/hardy-littlewood-circle-method.md) _(Analytic number theory, Number, structure and proof)_

## Leads to

- [Modular forms and Hecke operators](../../MT1-number-structure-proof/arithmetic-geometry-and-langlands/modular-forms.md) _(Arithmetic geometry and the Langlands programme, Number, structure and proof)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_
- [Representation theory](../../MT1-number-structure-proof/representation-and-lie-theory/representation-theory.md) _(Lie theory and representations, Number, structure and proof)_
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **Asymptotic formulae in combinatory analysis**. Hardy, G. H.; Ramanujan, Srinivasa, 1918. _Proceedings of the London Mathematical Society_. `research · paper · origin`. [DOI 10.1112/plms/s2-17.1.75](https://doi.org/10.1112/plms/s2-17.1.75)
   Finds an astonishingly accurate formula for the number of ways to split a whole number into a sum, inventing the "circle method". It showed how analysis can count discrete objects.
2. ✅ **The Theory of Partitions**. Andrews, George E., 1976. _Addison-Wesley (CUP reprint 1984/1998; DOI is the CUP edition)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511608650](https://doi.org/10.1017/cbo9780511608650)
   The standard reference on partitions: generating functions, the Rogers-Ramanujan identities and the Hardy-Ramanujan-Rademacher formula.

## SHOULD read/watch

1. ✅ **Introductio in analysin infinitorum**. Euler, Leonhard, 1748. _Marcum-Michaelem Bousquet, Lausanne (English: Introduction to Analysis of the Infinite, trans. J. Blanton, Springer 1988)_. `undergrad · historical-text · origin`. [link](https://openlibrary.org/works/OL8059251W) · ISBN [9780387971322](https://openlibrary.org/isbn/9780387971322)
   Euler made the function, not the curve, the central object of analysis, and developed exponentials, logarithms and trigonometric functions through infinite series and products, including the formula linking the exponential with sine and cosine. Often called the most influential textbook since Euclid.
2. **The Man Who Knew Infinity: A Life of the Genius Ramanujan**. Kanigel, Robert, 1991. _Charles Scribner's Sons_. `popular · popular-book · learning`
   Biography of Ramanujan and his collaboration with Hardy, conveying partitions, modular forms and the culture of Cambridge mathematics.
3. **The On-Line Encyclopedia of Integer Sequences (OEIS)**. Sloane, Neil J. A., 1964. _OEIS Foundation_. `intro · dataset · learning`. [link](https://oeis.org/)
   A database of over 370,000 integer sequences: type in the first few counts of any combinatorial problem to find what is known about it. An everyday research tool for combinatorics (started by Sloane as a card file in 1964).
4. **An Introduction to the Theory of Numbers**. Hardy, G. H.; Wright, E. M., 2008. _Oxford University Press (6th ed., revised by D. R. Heath-Brown and J. H. Silverman; 1st ed. 1938)_. `undergrad · textbook · textbook`. [link](https://india.oup.com/product/an-introduction-to-the-theory-of-numbers-sixth-edition-9780199219865) · ISBN [9780199219865](https://openlibrary.org/isbn/9780199219865)
   The classic tour of elementary and analytic number theory since 1938: primes, congruences, continued fractions, partitions, transcendence; the 6th edition adds elliptic curves.
5. **On certain arithmetical functions**. Ramanujan, Srinivasa, 1916. _Transactions of the Cambridge Philosophical Society_. `research · paper · origin`
   Introduces the tau function and conjectures its multiplicativity and size bound (the Ramanujan conjecture), foreshadowing Hecke theory and Deligne's work.

---

_Filed by: m02-number-theory, m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
