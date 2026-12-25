# Halting problem and undecidability

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Halting problem and undecidability

_Also known as:_ undecidable problems

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1936 | Turing, Alan M. |

**Origin work:** ✅ [On Computable Numbers, with an Application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) (Turing, 1936)

## What it is

No algorithm can decide, for every program and input, whether the program will eventually stop. Many other problems are shown unsolvable by reducing the halting problem to them.

## Why it matters in the big picture

It is the computational twin of Gödel’s theorem, proved with the same diagonal trick. Undecidability turned up later in group theory, tilings, Hilbert’s tenth problem and even in questions about physical systems such as the spectral gap.

## Builds on

- [Cardinality, countability and the diagonal argument](../set-theory-and-infinity/cardinality-and-countability.md) _(Set theory and infinity)_
- [Entscheidungsproblem (decision problem)](entscheidungsproblem.md)
- [Gödel’s incompleteness theorems](../logic-and-incompleteness/godel-incompleteness.md) _(Logic and incompleteness)_
- [Turing machine and universal machine](turing-machine.md)

## Leads to

- [Busy Beaver function](busy-beaver.md)
- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Hilbert's tenth problem](../elementary-number-theory/hilberts-tenth-problem.md) _(Elementary number theory)_

## MUST read/watch

1. ✅ **On Computable Numbers, with an Application to the Entscheidungsproblem**. Turing, Alan M., 1936. _Proceedings of the London Mathematical Society s2-42_. `research · paper · origin`. [DOI 10.1112/plms/s2-42.1.230](https://doi.org/10.1112/plms/s2-42.1.230)
   Turing describes an imaginary machine that captures everything a human calculator can do, a universal machine that can simulate any other, and proves no machine can decide every mathematical question. It founded computer science.
2. ✅ **Introduction to the Theory of Computation**. Sipser, Michael, 1996. _PWS Publishing; later Cengage_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontoth00sips) · ISBN [9780534947286](https://openlibrary.org/isbn/9780534947286)
   The most widely used undergraduate text on automata, Turing machines, decidability and complexity, famous for clear proof ideas before each proof.
3. ✅ **Math’s Fundamental Flaw**. Veritasium (Muller, Derek), 2021. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=HeQX2HjkcNo)
   A 34-minute story of Cantor, Hilbert, Gödel and Turing: how the dream of a complete, consistent, decidable mathematics collapsed, told with excellent visuals.

## SHOULD read/watch

1. ✅ **Turing Machines**. Stanford Encyclopedia of Philosophy, 2018. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/turing-machine/)
   Turing’s machine model, the universal machine and the halting problem, with history.
2. **The Annotated Turing**. Petzold, Charles, 2008. _Wiley_. `intro · popular-book · learning`
   Turing’s 1936 paper reproduced line by line with patient explanations for readers without a logic background.
3. ✅ **A Theory of Program Size Formally Identical to Information Theory**. Chaitin, Gregory J., 1975. _Journal of the ACM 22_. `research · paper · origin`. [DOI 10.1145/321892.321894](https://doi.org/10.1145/321892.321894)
   Algorithmic information theory: measures the complexity of a string by the shortest program that prints it, and defines Chaitin’s Omega, a number whose digits are unknowable. Links incompleteness to randomness.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
