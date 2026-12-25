# Shor's algorithm

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Shor's algorithm

_Also known as:_ quantum factoring, quantum Fourier transform, period finding

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1994 | Shor, Peter |

**Origin work:** ✅ [Algorithms for quantum computation: discrete logarithms and factoring](https://doi.org/10.1109/SFCS.1994.365700) (Shor, 1994)

## What it is

Shor's 1994 quantum algorithm factors large whole numbers and computes discrete logarithms exponentially faster than any known classical method, by using interference (via the quantum Fourier transform) to find hidden periodic patterns.

## Why it matters in the big picture

It showed that a quantum computer would break the RSA and elliptic-curve cryptography protecting the internet, which made quantum computing a global priority and drove the new field of post-quantum cryptography. It remains the flagship example of an exponential quantum speed-up.

## Builds on

- [Fourier analysis (series and transform)](../../MT3-change-continuity/fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis, Change and continuity)_
- [Modular arithmetic (congruences)](../../MT1-number-structure-proof/elementary-number-theory/modular-arithmetic.md) _(Elementary number theory, Number, structure and proof)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_
- [Quantum computing](quantum-computation.md)

## Leads to

- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Quantum error correction and fault tolerance](quantum-error-correction.md)

## MUST read/watch

1. ✅ **Algorithms for quantum computation: discrete logarithms and factoring**. Shor, Peter W., 1994. _Proceedings 35th Annual Symposium on Foundations of Computer Science (FOCS), IEEE, 124-134_. `research · paper · origin`. [DOI 10.1109/sfcs.1994.365700](https://doi.org/10.1109/sfcs.1994.365700)
   Shor shows that a quantum computer could factor large numbers and compute discrete logarithms exponentially faster than any known classical method, which would break the RSA and elliptic-curve cryptography protecting the internet. It turned quantum computing into a global research race.
2. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.

## SHOULD read/watch

1. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
2. ⚠️ **Quantum Computer Science: An Introduction**. Mermin, N. David, 2007. _Cambridge University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an:1148.81001) · ISBN [9780521876582](https://openlibrary.org/isbn/9780521876582)
   Concise introduction to quantum computing written for computer scientists, assuming no physics.
3. **Quantum Computing for Everyone**. Bernhardt, Chris, 2019. _MIT Press_. `intro · popular-book · learning`
   Gentle introduction using only high-school mathematics: qubits, entanglement, Bell, teleportation, Shor and Grover.
4. ⚠️ **On the power of quantum computation**. Simon, Daniel R., 1994. _Proceedings 35th Annual Symposium on Foundations of Computer Science (FOCS), IEEE_. `research · paper · origin`. [DOI 10.1109/sfcs.1994.365701](https://doi.org/10.1109/sfcs.1994.365701)
   Simon's problem: an exponential quantum speed-up for finding a hidden pattern, which directly inspired Shor's period-finding approach to factoring.

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
