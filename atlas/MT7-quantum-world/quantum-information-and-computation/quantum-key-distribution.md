# Quantum key distribution (quantum cryptography)

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Quantum key distribution (quantum cryptography)

_Also known as:_ BB84, E91, quantum cryptography, QKD

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1984 | Bennett, Charles; Brassard, Gilles; Ekert, Artur; Wiesner, Stephen |

**Origin work:** ✅ [Quantum cryptography: Public key distribution and coin tossing](https://doi.org/10.1016/j.tcs.2014.05.025) (Bennett and Brassard, 2014)

## What it is

Methods for two parties to create a shared secret key using single photons or entangled pairs, where the laws of quantum physics guarantee that any eavesdropping leaves detectable traces. BB84 (Bennett and Brassard 1984) and Ekert's entanglement-based E91 (1991) are the founding protocols.

## Why it matters in the big picture

It was the first practical quantum technology for information: commercial systems exist and the Micius satellite (2017) showed it at continental scale. Its security rests on no-cloning and Bell's theorem rather than on unproven assumptions about computing power.

## Builds on

- [Bell test experiments](../interpretations-and-foundations/bell-test-experiments.md) _(What quantum mechanics means)_
- [Bell's theorem](../interpretations-and-foundations/bell-theorem.md) _(What quantum mechanics means)_
- [Heisenberg uncertainty principle](../quantum-formalism/uncertainty-principle.md) _(Quantum mechanics: the formalism)_
- [Light quanta and the photoelectric effect](../old-quantum-theory/photoelectric-effect-light-quanta.md) _(The birth of quantum theory)_
- [No-cloning theorem](no-cloning-theorem.md)
- [Quantum entanglement](../interpretations-and-foundations/quantum-entanglement.md) _(What quantum mechanics means)_
- [Quantum information theory](quantum-information.md)

## Leads to

- [Quantum information theory](quantum-information.md)

## MUST read/watch

1. ✅ **Quantum cryptography: Public key distribution and coin tossing**. Bennett, Charles H.; Brassard, Gilles, 2014. _Theoretical Computer Science (reprint of 1984 IEEE conference paper)_. `grad · paper · origin`. [DOI 10.1016/j.tcs.2014.05.025](https://doi.org/10.1016/j.tcs.2014.05.025) · [arXiv:2003.06557](https://arxiv.org/abs/2003.06557)
   BB84: two parties share a secret key by sending single photons in randomly chosen polarisation bases; any eavesdropper unavoidably disturbs them and is detected. The first quantum cryptography protocol and today's commercial standard.
2. ✅ **Quantum cryptography based on Bell's theorem**. Ekert, Artur K., 1991. _Physical Review Letters 67(6), 661-663_. `research · paper · origin`. [DOI 10.1103/physrevlett.67.661](https://doi.org/10.1103/physrevlett.67.661)
   E91: uses entangled pairs and a Bell test to distribute keys, tying the security of cryptography to the violation of Bell inequalities; the root of device-independent cryptography.
3. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.

## SHOULD read/watch

1. **Conjugate coding**. Wiesner, Stephen, 1983. _ACM SIGACT News 15(1), 78-88_. `research · paper · origin`
   Written around 1970 but published only in 1983, it proposes quantum money that cannot be forged, the seed idea of quantum cryptography.
2. ⚠️ **Quantum cryptography**. Gisin, Nicolas; Ribordy, Grégoire; Tittel, Wolfgang et al., 2002. _Reviews of Modern Physics 74(1), 145-195_. `research · survey · survey`. [DOI 10.1103/revmodphys.74.145](https://doi.org/10.1103/revmodphys.74.145) · [arXiv:quant-ph/0101098](https://arxiv.org/abs/quant-ph/0101098)
   The standard review of quantum key distribution: protocols, security and photonic implementations.
3. ⚠️ **Satellite-based entanglement distribution over 1200 kilometers**. Yin, Juan; et al., 2017. _Science 356(6343), 1140-1144_. `research · paper · experiment`. [DOI 10.1126/science.aan3211](https://doi.org/10.1126/science.aan3211) · [arXiv:1707.01339](https://arxiv.org/abs/1707.01339)
   China's Micius satellite sends entangled photons to ground stations 1200 km apart, showing entanglement survives at continental scale and opening the way to space-based quantum networks.
4. **Quantum Computing for Everyone**. Bernhardt, Chris, 2019. _MIT Press_. `intro · popular-book · learning`
   Gentle introduction using only high-school mathematics: qubits, entanglement, Bell, teleportation, Shor and Grover.

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
