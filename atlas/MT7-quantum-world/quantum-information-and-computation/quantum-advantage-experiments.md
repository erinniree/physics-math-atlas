# Quantum supremacy and advantage experiments

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Quantum supremacy and advantage experiments

_Also known as:_ quantum supremacy, quantum advantage, random circuit sampling, boson sampling, NISQ

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| experiment | active-research | ★★★★☆ | 2019 | Preskill, John; Aaronson, Scott; Arkhipov, Alex; Martinis, John |

**Origin work:** ⚠️ [Quantum supremacy using a programmable superconducting processor](https://doi.org/10.1038/s41586-019-1666-5) (Arute and al., 2019)

## What it is

Experiments that try to show a quantum device performing a well-defined task beyond the reach of any classical supercomputer. Google's Sycamore (2019, random circuit sampling) and China's Jiuzhang (2020, photonic boson sampling) were the first major claims; Google's 2025 'Quantum Echoes' claims a verifiable advantage.

## Why it matters in the big picture

They mark the transition from theory to machines that challenge classical computing, in what Preskill named the noisy intermediate-scale (NISQ) era. Each claim has been met by improved classical algorithms, so the frontier keeps moving; a clearly useful advantage, probably needing error correction, is the field's next goal.

## Builds on

- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Physical qubit platforms](physical-qubits.md)
- [Quantum computing](quantum-computation.md)
- [Quantum error correction and fault tolerance](quantum-error-correction.md)

## Leads to

- [Quantum error correction and fault tolerance](quantum-error-correction.md)

## MUST read/watch

1. ⚠️ **Quantum supremacy using a programmable superconducting processor**. Arute, Frank; et al., 2019. _Nature 574, 505-510_. `research · paper · experiment`. [DOI 10.1038/s41586-019-1666-5](https://doi.org/10.1038/s41586-019-1666-5) · [arXiv:1910.11333](https://arxiv.org/abs/1910.11333)
   Google's 53-qubit Sycamore chip performed a sampling task claimed to be infeasible for classical supercomputers, the first experimental test of the quantum complexity advantage; classical simulations later narrowed the gap, which shows the claim depends on complexity assumptions.
2. ⚠️ **Quantum Computing in the NISQ era and beyond**. Preskill, John, 2018. _Quantum 2, 79_. `undergrad · paper · survey`. [DOI 10.22331/q-2018-08-06-79](https://doi.org/10.22331/q-2018-08-06-79) · [arXiv:1801.00862](https://arxiv.org/abs/1801.00862)
   Names the 'NISQ' (Noisy Intermediate-Scale Quantum) era of 50 to a few hundred imperfect qubits and gives a sober, readable assessment of what such machines might and might not do.

## SHOULD read/watch

1. ⚠️ **Quantum computing and the entanglement frontier**. Preskill, John, 2012. _arXiv preprint (talk at 25th Solvay Conference)_. `research · paper · origin`. [link](https://arxiv.org/abs/1203.5813) · [arXiv:1203.5813](https://arxiv.org/abs/1203.5813)
   Coins the term 'quantum supremacy' for the point where a quantum device performs a task beyond any classical computer.
2. ⚠️ **The computational complexity of linear optics**. Aaronson, Scott; Arkhipov, Alex, 2011. _Proceedings of the 43rd ACM Symposium on Theory of Computing (STOC), 333-342_. `research · paper · origin`. [DOI 10.1145/1993636.1993682](https://doi.org/10.1145/1993636.1993682) · [arXiv:1011.3245](https://arxiv.org/abs/1011.3245)
   Boson sampling: a simple optical task that is easy for photons but, under plausible assumptions, hard for classical computers; the theory behind photonic advantage experiments.
3. ⚠️ **Quantum computational advantage using photons**. Zhong, Han-Sen; et al., 2020. _Science 370(6523), 1460-1463_. `research · paper · experiment`. [DOI 10.1126/science.abe8770](https://doi.org/10.1126/science.abe8770) · [arXiv:2012.01625](https://arxiv.org/abs/2012.01625)
   The Jiuzhang photonic processor performs Gaussian boson sampling with up to 76 detected photons, a second, photonic route to quantum advantage.
4. ✅ **Evidence for the utility of quantum computing before fault tolerance**. Kim, Youngseok; et al., 2023. _Nature 618, 500-505_. `research · paper · experiment`. [DOI 10.1038/s41586-023-06096-3](https://doi.org/10.1038/s41586-023-06096-3)
   IBM's 127-qubit processor with error mitigation simulates a magnetic model at a scale beyond brute-force classical simulation; quickly followed by clever classical rebuttals, typical of the advantage debate.
5. ✅ **Observation of constructive interference at the edge of quantum ergodicity**. Google Quantum AI and Collaborators, 2025. _Nature (published 22 October 2025)_. `research · paper · experiment`. [link](https://research.google/blog/a-verifiable-quantum-advantage/)
   The 'Quantum Echoes' experiment measures an out-of-time-order correlator on the 105-qubit Willow chip, claimed to be about 13,000 times faster than the best classical method and, unlike random-circuit sampling, verifiable; an independent assessment is still pending.
6. ⚠️ **Quantum Computing since Democritus**. Aaronson, Scott, 2013. _Cambridge University Press_. `undergrad · popular-book · learning`. [link](https://zbmath.org/?q=an:1353.68003) · ISBN [9780521199568](https://openlibrary.org/isbn/9780521199568)
   A witty, opinionated tour from logic and computability through complexity to quantum computing, grown from lecture notes that are free online.

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
