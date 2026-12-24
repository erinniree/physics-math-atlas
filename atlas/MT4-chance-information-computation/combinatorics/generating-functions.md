# Generating functions and analytic combinatorics

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Generating functions and analytic combinatorics

_Also known as:_ formal power series, analytic combinatorics, symbolic method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1748 | Euler, Leonhard; de Moivre, Abraham; Pólya, George; Flajolet, Philippe; Sedgewick, Robert |

**Origin work:** [Introductio in analysin infinitorum](https://openlibrary.org/works/OL8059251W) (Euler, 1748)

## What it is

A generating function packs an infinite list of counts into a single power series, so that algebra on the series becomes counting on the objects. Analytic combinatorics then reads off how fast the counts grow by studying the series as a function of a complex variable.

## Why it matters in the big picture

Euler used generating functions to study partitions in 1748, turning counting into algebra and analysis; Pólya added symmetry and Flajolet and Sedgewick made the method systematic. Today it is the standard way to count structures and to analyse the average running time of algorithms, and it ties discrete mathematics to complex analysis.

## Builds on

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md)
- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Inclusion-exclusion and Möbius inversion](inclusion-exclusion.md)

## Leads to

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Complex analysis (holomorphic functions)](../../MT3-change-continuity/complex-analysis/complex-analysis.md) _(Complex analysis, Change and continuity)_
- [Integer partitions](integer-partitions.md)

## MUST read/watch

1. 🔒 **generatingfunctionology**. Wilf, Herbert S., 1990. _Academic Press (free online edition)_. `undergrad · textbook · learning`. [link](https://www2.math.upenn.edu/~wilf/DownldGF.html)
   A friendly, famous introduction to generating functions: "a generating function is a clothesline on which we hang up a sequence of numbers for display".
2. 🔗 **Analytic Combinatorics**. Flajolet, Philippe; Sedgewick, Robert, 2009. _Cambridge University Press (free PDF)_. `grad · textbook · textbook`. [link](https://algo.inria.fr/flajolet/Publications/book.pdf)
   Teaches the "symbolic method" for turning a description of objects directly into generating functions, then complex analysis for estimating their growth; the bible of the subject.
3. 🔗 **Enumerative Combinatorics, Volume 1 (2nd ed.)**. Stanley, Richard P., 2011. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://math.mit.edu/~rstan/ec/)
   The standard graduate reference on counting: generating functions, posets and Möbius inversion, with hundreds of graded exercises (first edition 1986).

## SHOULD read/watch

1. **Introductio in analysin infinitorum**. Euler, Leonhard, 1748. _Marcum-Michaelem Bousquet, Lausanne (English: Introduction to Analysis of the Infinite, trans. J. Blanton, Springer 1988)_. `undergrad · historical-text · origin`. [link](https://openlibrary.org/works/OL8059251W) · ISBN [9780387971322](https://openlibrary.org/isbn/9780387971322)
   Euler made the function, not the curve, the central object of analysis, and developed exponentials, logarithms and trigonometric functions through infinite series and products, including the formula linking the exponential with sine and cosine. Often called the most influential textbook since Euclid.
2. ✅ **Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen**. Pólya, George, 1937. _Acta Mathematica_. `research · paper · origin`. [DOI 10.1007/bf02546665](https://doi.org/10.1007/bf02546665)
   Pólya's enumeration theorem counts objects up to symmetry, such as distinct molecules or necklaces, by combining group theory with generating functions.
3. ✅ **On the foundations of combinatorial theory I. Theory of Möbius Functions**. Rota, Gian-Carlo, 1964. _Zeitschrift für Wahrscheinlichkeitstheorie_. `research · paper · origin`. [DOI 10.1007/bf00531932](https://doi.org/10.1007/bf00531932)
   Unifies many counting tricks, including inclusion-exclusion, through Möbius functions on ordered sets. Often credited with turning combinatorics into a respectable, systematic field (Steele Prize 1988).
4. **Concrete Mathematics: A Foundation for Computer Science**. Graham, Ronald L.; Knuth, Donald E.; Patashnik, Oren, 1989. _Addison-Wesley_. `undergrad · textbook · textbook`
   A lively undergraduate course in sums, binomial coefficients, recurrences and generating functions, grown from Knuth's Stanford lectures; the best bridge from school maths to discrete maths.
5. ✅ **The On-Line Encyclopedia of Integer Sequences (OEIS)**. Sloane, Neil J. A., 1964. _OEIS Foundation_. `intro · dataset · learning`. [link](https://oeis.org/)
   A database of over 370,000 integer sequences: type in the first few counts of any combinatorial problem to find what is known about it. An everyday research tool for combinatorics (started by Sloane as a card file in 1964).
6. ✅ **Asymptotic formulae in combinatory analysis**. Hardy, G. H.; Ramanujan, Srinivasa, 1918. _Proceedings of the London Mathematical Society_. `research · paper · origin`. [DOI 10.1112/plms/s2-17.1.75](https://doi.org/10.1112/plms/s2-17.1.75)
   Finds an astonishingly accurate formula for the number of ways to split a whole number into a sum, inventing the "circle method". It showed how analysis can count discrete objects.
7. **The Art of Computer Programming (Vols 1-4B)**. Knuth, Donald E., 1968. _Addison-Wesley_. `grad · textbook · textbook`
   Knuth's monumental, ongoing treatise that created the mathematical analysis of algorithms; it won him the 1974 Turing Award.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
