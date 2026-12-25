# Quantum computing

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Quantum computing

_Also known as:_ quantum computer, quantum circuit model, quantum simulation, quantum Turing machine

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★☆☆ | 1982 | Feynman, Richard; Deutsch, David; Jozsa, Richard; Lloyd, Seth |

**Origin work:** ✅ [Simulating physics with computers](https://doi.org/10.1007/BF02650179) (Feynman, 1982)

## What it is

Computation using qubits and quantum logic gates, in which superposition, entanglement and interference let some problems be solved far faster than on any known ordinary computer. Feynman (1982) proposed it for simulating physics; Deutsch (1985) defined the universal quantum computer.

## Why it matters in the big picture

It turned quantum theory's strangeness into a potential technology and created the field of quantum complexity theory. Its most promising uses are simulating molecules and materials, factoring (Shor) and search (Grover); building a large, error-corrected machine is one of the main engineering quests of the 21st century.

## Builds on

- [Computability theory](../../MT1-number-structure-proof/computability-and-type-theory/computability.md) _(Computability and type theory, Number, structure and proof)_
- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Kochen-Specker theorem and contextuality](../interpretations-and-foundations/kochen-specker-contextuality.md) _(What quantum mechanics means)_
- [Many-worlds (Everett) interpretation](../interpretations-and-foundations/many-worlds-interpretation.md) _(What quantum mechanics means)_
- [Quantum entanglement](../interpretations-and-foundations/quantum-entanglement.md) _(What quantum mechanics means)_
- [Quantum information theory](quantum-information.md)
- [Quantum teleportation and superdense coding](quantum-teleportation.md)

## Leads to

- [Grover's search algorithm](grover-algorithm.md)
- [Quantum error correction and fault tolerance](quantum-error-correction.md)
- [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md)
- [Shor's algorithm](shor-algorithm.md)

## MUST read/watch

1. ✅ **Simulating physics with computers**. Feynman, Richard P., 1982. _International Journal of Theoretical Physics 21, 467-488_. `research · paper · origin`. [DOI 10.1007/bf02650179](https://doi.org/10.1007/bf02650179)
   Feynman argues that ordinary computers need exponentially many resources to simulate quantum systems, so we should build computers out of quantum parts. The founding vision of quantum computing and quantum simulation.
2. ✅ **Quantum theory, the Church-Turing principle and the universal quantum computer**. Deutsch, D., 1985. _Proceedings of the Royal Society A 400, 97-117_. `research · paper · origin`. [DOI 10.1098/rspa.1985.0070](https://doi.org/10.1098/rspa.1985.0070)
   Defines the universal quantum computer, a quantum Turing machine, and gives the first task where it beats any classical computer. It made quantum computing a branch of computer science.
3. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.
4. ✅ **But what is quantum computing? (Grover's Algorithm)**. Sanderson, Grant, 2025. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.3blue1brown.com/lessons/grover)
   A beautifully animated explanation of qubits, state vectors and Grover's search that dispels the myth that quantum computers just 'try every answer in parallel'. With its follow-up 'Where my explanation of Grover's algorithm failed'.

## SHOULD read/watch

1. ✅ **Rapid solution of problems by quantum computation**. Deutsch, David; Jozsa, Richard, 1992. _Proceedings of the Royal Society A 439, 553-558_. `research · paper · origin`. [DOI 10.1098/rspa.1992.0167](https://doi.org/10.1098/rspa.1992.0167)
   The Deutsch-Jozsa algorithm: an exponential quantum speed-up for a contrived but clean problem, a stepping stone to Simon's and Shor's algorithms.
2. ✅ **Universal quantum simulators**. Lloyd, Seth, 1996. _Science 273(5278), 1073-1078_. `research · paper · origin`. [DOI 10.1126/science.273.5278.1073](https://doi.org/10.1126/science.273.5278.1073)
   Proves Feynman's conjecture: a quantum computer can efficiently simulate any quantum system with local interactions, the most natural 'killer application' of quantum computers.
3. ⚠️ **Quantum Computer Science: An Introduction**. Mermin, N. David, 2007. _Cambridge University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an:1148.81001) · ISBN [9780521876582](https://openlibrary.org/isbn/9780521876582)
   Concise introduction to quantum computing written for computer scientists, assuming no physics.
4. ⚠️ **Quantum Computing since Democritus**. Aaronson, Scott, 2013. _Cambridge University Press_. `undergrad · popular-book · learning`. [link](https://zbmath.org/?q=an:1353.68003) · ISBN [9780521199568](https://openlibrary.org/isbn/9780521199568)
   A witty, opinionated tour from logic and computability through complexity to quantum computing, grown from lecture notes that are free online.
5. **Quantum Computing for Everyone**. Bernhardt, Chris, 2019. _MIT Press_. `intro · popular-book · learning`
   Gentle introduction using only high-school mathematics: qubits, entanglement, Bell, teleportation, Shor and Grover.
6. ⚠️ **Quantum Computing in the NISQ era and beyond**. Preskill, John, 2018. _Quantum 2, 79_. `undergrad · paper · survey`. [DOI 10.22331/q-2018-08-06-79](https://doi.org/10.22331/q-2018-08-06-79) · [arXiv:1801.00862](https://arxiv.org/abs/1801.00862)
   Names the 'NISQ' (Noisy Intermediate-Scale Quantum) era of 50 to a few hundred imperfect qubits and gives a sober, readable assessment of what such machines might and might not do.
7. ⚠️ **Quantum Algorithm for Linear Systems of Equations**. Harrow, Aram W.; Hassidim, Avinatan; Lloyd, Seth, 2009. _Physical Review Letters 103(15), 150502_. `research · paper · origin`. [DOI 10.1103/physrevlett.103.150502](https://doi.org/10.1103/physrevlett.103.150502) · [arXiv:0811.3171](https://arxiv.org/abs/0811.3171)
   The HHL algorithm for solving huge linear systems, the starting point of quantum machine-learning proposals (with important caveats about input and output).
8. ⚠️ **A variational eigenvalue solver on a photonic quantum processor**. Peruzzo, Alberto; et al., 2014. _Nature Communications 5, 4213_. `research · paper · origin`. [DOI 10.1038/ncomms5213](https://doi.org/10.1038/ncomms5213) · [arXiv:1304.3061](https://arxiv.org/abs/1304.3061)
   Introduces the variational quantum eigensolver (VQE), a hybrid quantum-classical method for chemistry designed for noisy near-term devices.
9. ⚠️ **Understanding Quantum Information and Computation (Basics of Quantum Information and following courses)**. Watrous, John, 2023. _IBM Quantum Learning / Qiskit YouTube_. `undergrad · course · learning`. [link](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information)
   Free video course by a leading theorist: single and multiple systems, circuits, entanglement in action (teleportation, superdense coding, CHSH game), then algorithms and error correction.
10. ⚠️ **Quantum Computing**. Hagar, Amit; Cuffaro, Michael, 2024. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/qt-quantcomp/)
   Philosophical and historical overview of quantum computing, including what (if anything) explains quantum speed-ups.
11. ⚠️ **On the power of quantum computation**. Simon, Daniel R., 1994. _Proceedings 35th Annual Symposium on Foundations of Computer Science (FOCS), IEEE_. `research · paper · origin`. [DOI 10.1109/sfcs.1994.365701](https://doi.org/10.1109/sfcs.1994.365701)
   Simon's problem: an exponential quantum speed-up for finding a hidden pattern, which directly inspired Shor's period-finding approach to factoring.
12. ✅ **Quantum Complexity Theory**. Bernstein, Ethan; Vazirani, Umesh, 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539796300921](https://doi.org/10.1137/s0097539796300921)
   Defines the quantum Turing machine and the class BQP of problems quantum computers solve efficiently, giving early evidence that quantum computers beat classical ones.
13. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
14. ✅ **Quantum Computations with Cold Trapped Ions**. Cirac, J. I.; Zoller, P., 1995. _Physical Review Letters 74(20), 4091-4094_. `research · paper · origin`. [DOI 10.1103/physrevlett.74.4091](https://doi.org/10.1103/physrevlett.74.4091)
   First realistic blueprint for a quantum computer: ions held in an electromagnetic trap, controlled by lasers, with logic gates mediated by their shared vibrations. Trapped ions remain one of the best qubit platforms.
15. ✅ **Demonstration of a Fundamental Quantum Logic Gate**. Monroe, C.; Meekhof, D. M.; King, B. E. et al., 1995. _Physical Review Letters 75(25), 4714-4717_. `research · paper · experiment`. [DOI 10.1103/physrevlett.75.4714](https://doi.org/10.1103/physrevlett.75.4714)
   Wineland's group realises the first two-qubit quantum logic gate with a trapped ion, months after the Cirac-Zoller proposal (part of the 2012 Nobel work).

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
