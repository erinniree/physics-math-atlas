# Grover's search algorithm

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Grover's search algorithm

_Also known as:_ quantum search, amplitude amplification

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1996 | Grover, Lov |

**Origin work:** ✅ [A fast quantum mechanical algorithm for database search](https://doi.org/10.1145/237814.237866) (Grover, 1996)

## What it is

Grover's 1996 algorithm finds a marked item among N unsorted possibilities using about the square root of N steps instead of about N, by repeatedly nudging the amplitude of the right answer upward through interference.

## Why it matters in the big picture

The speed-up is modest (quadratic) but applies to an enormous class of search and optimisation problems, and it is provably the best possible, which shows both the power and the limits of quantum computers. 3Blue1Brown's 2025 video makes it the clearest entry point to how quantum algorithms really work.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Quantum computing](quantum-computation.md)

## Leads to

- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **A fast quantum mechanical algorithm for database search**. Grover, Lov K., 1996. _Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC), 212-219_. `research · paper · origin`. [DOI 10.1145/237814.237866](https://doi.org/10.1145/237814.237866) · [arXiv:quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043)
   Grover's algorithm finds a marked item among N possibilities in about the square root of N steps instead of N. The speed-up is only quadratic but applies to a huge range of search problems and is provably optimal.
2. ✅ **But what is quantum computing? (Grover's Algorithm)**. Sanderson, Grant, 2025. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.3blue1brown.com/lessons/grover)
   A beautifully animated explanation of qubits, state vectors and Grover's search that dispels the myth that quantum computers just 'try every answer in parallel'. With its follow-up 'Where my explanation of Grover's algorithm failed'.
3. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.

## SHOULD read/watch

1. ✅ **Quantum Mechanics Helps in Searching for a Needle in a Haystack**. Grover, Lov K., 1997. _Physical Review Letters 79(2), 325-328_. `research · paper · origin`. [DOI 10.1103/physrevlett.79.325](https://doi.org/10.1103/physrevlett.79.325)
   Physics-journal presentation of Grover search.
2. ⚠️ **Quantum Computer Science: An Introduction**. Mermin, N. David, 2007. _Cambridge University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an:1148.81001) · ISBN [9780521876582](https://openlibrary.org/isbn/9780521876582)
   Concise introduction to quantum computing written for computer scientists, assuming no physics.

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
