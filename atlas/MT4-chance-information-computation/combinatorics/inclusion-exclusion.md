# Inclusion-exclusion and Möbius inversion

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Inclusion-exclusion and Möbius inversion

_Also known as:_ sieve principle, Möbius function of a poset

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1964 | de Moivre, Abraham; Sylvester, James Joseph; Rota, Gian-Carlo |

**Origin work:** ✅ [On the foundations of combinatorial theory I. Theory of Möbius Functions](https://doi.org/10.1007/BF00531932) (Rota, 1964)

## What it is

A way to count things by adding the sizes of overlapping groups, subtracting the double-counted overlaps, adding back the triple overlaps, and so on. Rota showed it is one case of a general inversion formula on ordered sets.

## Why it matters in the big picture

Inclusion-exclusion solves classic puzzles such as how many ways letters can all go into wrong envelopes, and its sieve form counts primes. Rota's 1964 Möbius-function paper unified dozens of such tricks and is often called the start of modern, systematic combinatorics.

## Builds on

- [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md)
- [Set theory](../../MT1-number-structure-proof/set-theory-and-infinity/set-theory.md) _(Set theory and infinity, Number, structure and proof)_

## Leads to

- [Generating functions and analytic combinatorics](generating-functions.md)
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_

## MUST read/watch

1. ✅ **On the foundations of combinatorial theory I. Theory of Möbius Functions**. Rota, Gian-Carlo, 1964. _Zeitschrift für Wahrscheinlichkeitstheorie_. `research · paper · origin`. [DOI 10.1007/bf00531932](https://doi.org/10.1007/bf00531932)
   Unifies many counting tricks, including inclusion-exclusion, through Möbius functions on ordered sets. Often credited with turning combinatorics into a respectable, systematic field (Steele Prize 1988).
2. 🔗 **Enumerative Combinatorics, Volume 1 (2nd ed.)**. Stanley, Richard P., 2011. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://math.mit.edu/~rstan/ec/)
   The standard graduate reference on counting: generating functions, posets and Möbius inversion, with hundreds of graded exercises (first edition 1986).

## SHOULD read/watch

1. **Concrete Mathematics: A Foundation for Computer Science**. Graham, Ronald L.; Knuth, Donald E.; Patashnik, Oren, 1989. _Addison-Wesley_. `undergrad · textbook · textbook`
   A lively undergraduate course in sums, binomial coefficients, recurrences and generating functions, grown from Knuth's Stanford lectures; the best bridge from school maths to discrete maths.
2. **A Course in Combinatorics**. van Lint, J. H.; Wilson, R. M., 1992. _Cambridge University Press_. `undergrad · textbook · textbook`
   A broad, rigorous one-volume survey of combinatorics, from graphs and designs to codes and partitions.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
