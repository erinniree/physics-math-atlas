# Entscheidungsproblem (decision problem)

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Entscheidungsproblem (decision problem)

_Also known as:_ decision problem for first-order logic

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | settled | ★★★☆☆ | 1928 | Hilbert, David; Ackermann, Wilhelm; Church, Alonzo; Turing, Alan M. |

**Origin work:** ✅ Grundzüge der theoretischen Logik (Principles of Mathematical Logic) (Hilbert and Ackermann, 1928)

## What it is

Hilbert and Ackermann asked for a mechanical method that decides, for any statement of first-order logic, whether it is logically valid. Church and Turing independently proved in 1936 that no such method exists.

## Why it matters in the big picture

Answering it required first defining "mechanical method" precisely, which is how computability theory and the idea of a general-purpose computer were born.

## Builds on

- [First-order (predicate) logic](../logic-and-incompleteness/first-order-logic.md) _(Logic and incompleteness)_
- [Hilbert’s programme](../logic-and-incompleteness/hilberts-program.md) _(Logic and incompleteness)_

## Leads to

- [Computability theory](computability.md)
- [Halting problem and undecidability](halting-problem.md)

## MUST read/watch

1. ✅ **Grundzüge der theoretischen Logik (Principles of Mathematical Logic)**. Hilbert, David; Ackermann, Wilhelm, 1928. _Springer_. `research · book · origin`
   The first modern logic textbook; it isolates first-order logic, asks whether it is complete (answered by Gödel 1930) and poses the Entscheidungsproblem (answered by Church and Turing 1936).
2. ✅ **On Computable Numbers, with an Application to the Entscheidungsproblem**. Turing, Alan M., 1936. _Proceedings of the London Mathematical Society s2-42_. `research · paper · origin`. [DOI 10.1112/plms/s2-42.1.230](https://doi.org/10.1112/plms/s2-42.1.230)
   Turing describes an imaginary machine that captures everything a human calculator can do, a universal machine that can simulate any other, and proves no machine can decide every mathematical question. It founded computer science.
3. ✅ **An Unsolvable Problem of Elementary Number Theory**. Church, Alonzo, 1936. _American Journal of Mathematics 58_. `research · paper · origin`. [DOI 10.2307/2371045](https://doi.org/10.2307/2371045)
   Church proposes that "effectively calculable" means definable in his lambda calculus, and shows that some problems have no such solution. It is one half of the founding of computability theory (Church’s thesis).

## SHOULD read/watch

1. **The Universal Computer: The Road from Leibniz to Turing (Engines of Logic)**. Davis, Martin, 2000. _W. W. Norton_. `popular · popular-book · learning`
   A logician tells the story from Leibniz’s dream of a calculus of reasoning through Boole, Frege, Cantor, Hilbert and Gödel to Turing and the computer.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
