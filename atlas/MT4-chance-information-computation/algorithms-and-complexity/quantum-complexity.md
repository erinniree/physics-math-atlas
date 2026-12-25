# Quantum computing and quantum complexity

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Quantum computing and quantum complexity

_Also known as:_ BQP, Shor algorithm, Grover search, quantum supremacy

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 1985 | Feynman, Richard; Deutsch, David; Bernstein, Ethan; Vazirani, Umesh; Shor, Peter; Grover, Lov |

**Origin work:** ✅ [Quantum theory, the Church-Turing principle and the universal quantum computer](https://doi.org/10.1098/rspa.1985.0070) (Deutsch, 1985)

## What it is

Quantum complexity asks which problems a computer obeying quantum mechanics can solve efficiently; the class of such problems is called BQP. Shor's algorithm factors numbers quickly and Grover's algorithm speeds up search, but quantum computers are not believed to solve NP-complete problems quickly.

## Why it matters in the big picture

Feynman (1982) and Deutsch (1985) suggested that nature could compute beyond classical machines; Bernstein-Vazirani (1993) defined BQP and Shor (1994) showed RSA would fall. This joined physics and computer science, drove the global race to build quantum hardware (2019 supremacy experiment) and the switch to post-quantum cryptography.

## Builds on

- [Computational complexity theory](computational-complexity.md)
- [Quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-mechanics.md) _(Quantum mechanics: the formalism, The quantum world)_

## Leads to

- [Lattice-based and post-quantum cryptography](../cryptography-and-coding/lattice-cryptography.md) _(Cryptography and error-correcting codes)_
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_

## MUST read/watch

1. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
2. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.
3. ⚠️ **Quantum Computing since Democritus**. Aaronson, Scott, 2013. _Cambridge University Press_. `undergrad · popular-book · learning`. [link](https://zbmath.org/?q=an:1353.68003) · ISBN [9780521199568](https://openlibrary.org/isbn/9780521199568)
   A witty, opinionated tour from logic and computability through complexity to quantum computing, grown from lecture notes that are free online.

## SHOULD read/watch

1. ✅ **Quantum theory, the Church-Turing principle and the universal quantum computer**. Deutsch, D., 1985. _Proceedings of the Royal Society A 400, 97-117_. `research · paper · origin`. [DOI 10.1098/rspa.1985.0070](https://doi.org/10.1098/rspa.1985.0070)
   Defines the universal quantum computer, a quantum Turing machine, and gives the first task where it beats any classical computer. It made quantum computing a branch of computer science.
2. ✅ **Quantum Complexity Theory**. Bernstein, Ethan; Vazirani, Umesh, 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539796300921](https://doi.org/10.1137/s0097539796300921)
   Defines the quantum Turing machine and the class BQP of problems quantum computers solve efficiently, giving early evidence that quantum computers beat classical ones.
3. ✅ **A fast quantum mechanical algorithm for database search**. Grover, Lov K., 1996. _Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC), 212-219_. `research · paper · origin`. [DOI 10.1145/237814.237866](https://doi.org/10.1145/237814.237866) · [arXiv:quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043)
   Grover's algorithm finds a marked item among N possibilities in about the square root of N steps instead of N. The speed-up is only quadratic but applies to a huge range of search problems and is provably optimal.
4. ⚠️ **Quantum supremacy using a programmable superconducting processor**. Arute, Frank; et al., 2019. _Nature 574, 505-510_. `research · paper · experiment`. [DOI 10.1038/s41586-019-1666-5](https://doi.org/10.1038/s41586-019-1666-5) · [arXiv:1910.11333](https://arxiv.org/abs/1910.11333)
   Google's 53-qubit Sycamore chip performed a sampling task claimed to be infeasible for classical supercomputers, the first experimental test of the quantum complexity advantage; classical simulations later narrowed the gap, which shows the claim depends on complexity assumptions.
5. ✅ **Oracle separation of BQP and PH**. Raz, Ran; Tal, Avishay, 2019. _Proceedings of the 51st ACM STOC_. `research · paper · milestone`. [DOI 10.1145/3313276.3316315](https://doi.org/10.1145/3313276.3316315)
   Shows that, relative to an oracle, quantum computers can solve problems outside the whole "polynomial hierarchy", strong evidence that quantum computing reaches beyond classical complexity.
6. ✅ **MIP* = RE**. Ji, Zhengfeng; Natarajan, Anand; Vidick, Thomas et al., 2020. _arXiv_. `research · paper · milestone`. [link](https://arxiv.org/abs/2001.04383) · [arXiv:2001.04383](https://arxiv.org/abs/2001.04383)
   Shows that verifiers interrogating two quantum-entangled provers can check answers to any problem a computer can recognise, even the halting problem. As a corollary it refutes Connes's embedding conjecture, a major problem in operator algebras.
7. ✅ **The Nature of Computation**. Moore, Cristopher; Mertens, Stephan, 2011. _Oxford University Press_. `undergrad · textbook · learning`. [link](https://nature-of-computation.org/)
   A witty, physics-friendly tour of complexity theory, phase transitions in random problems and quantum computing.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
