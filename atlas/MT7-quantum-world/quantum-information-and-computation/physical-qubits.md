# Physical qubit platforms

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Physical qubit platforms

_Also known as:_ trapped ions, superconducting qubits, transmon, spin qubits, neutral atom arrays, DiVincenzo criteria

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1995 | Cirac, Ignacio; Zoller, Peter; Wineland, David; Nakamura, Yasunobu; Loss, Daniel; DiVincenzo, David; Martinis, John; Devoret, Michel |

**Origin work:** ✅ [Quantum Computations with Cold Trapped Ions](https://doi.org/10.1103/PhysRevLett.74.4091) (Cirac and Zoller, 1995)

## What it is

The real hardware used to build qubits: ions held in electromagnetic traps (Cirac-Zoller 1995), superconducting circuits (Nakamura 1999, rooted in the 1985 macroscopic tunnelling experiments), electron spins in semiconductors (Loss-DiVincenzo 1998), neutral atoms in laser tweezers, and photons. DiVincenzo's criteria (2000) list what any platform must deliver.

## Why it matters in the big picture

These platforms turned quantum computing from theory into engineering, and controlling single quantum systems won Nobel Prizes in 2012 (Haroche, Wineland) and 2025 (Clarke, Devoret, Martinis). Each platform trades off speed, fidelity and scalability, and which will win is still open.

## Builds on

- [Decoherence](../interpretations-and-foundations/decoherence.md) _(What quantum mechanics means)_
- [Maser and laser](../light-matter-and-lasers/lasers.md) _(Light, matter and lasers)_
- [Quantum error correction and fault tolerance](quantum-error-correction.md)
- [Quantum tunnelling](../quantum-formalism/quantum-tunneling.md) _(Quantum mechanics: the formalism)_
- [Spin](../old-quantum-theory/spin.md) _(The birth of quantum theory)_
- [Superconductivity](../../MT6-energy-heat-many-bodies/magnetism-and-superconductivity/superconductivity.md) _(Magnetism, superconductivity and superfluids, Energy, heat and many bodies)_
- [The quantum atom (atomic structure)](../atoms-and-spectra/atomic-structure.md) _(Atoms and their light)_

## Leads to

- [Quantum error correction and fault tolerance](quantum-error-correction.md)
- [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md)

## MUST read/watch

1. ✅ **Quantum Computations with Cold Trapped Ions**. Cirac, J. I.; Zoller, P., 1995. _Physical Review Letters 74(20), 4091-4094_. `research · paper · origin`. [DOI 10.1103/physrevlett.74.4091](https://doi.org/10.1103/physrevlett.74.4091)
   First realistic blueprint for a quantum computer: ions held in an electromagnetic trap, controlled by lasers, with logic gates mediated by their shared vibrations. Trapped ions remain one of the best qubit platforms.
2. ✅ **Energy-Level Quantization in the Zero-Voltage State of a Current-Biased Josephson Junction**. Martinis, John M.; Devoret, Michel H.; Clarke, John, 1985. _Physical Review Letters 55(15), 1543-1546_. `research · paper · experiment`. [DOI 10.1103/physrevlett.55.1543](https://doi.org/10.1103/physrevlett.55.1543)
   Shows that an entire electric circuit, with billions of electrons, behaves as a single quantum object with discrete energy levels and tunnelling. This is the foundation of superconducting qubits and won the 2025 Nobel Prize.
3. ⚠️ **The Physical Implementation of Quantum Computation**. DiVincenzo, David P., 2000. _Fortschritte der Physik 48(9-11), 771-783_. `grad · paper · survey`. [link](https://arxiv.org/abs/quant-ph/0002077) · [arXiv:quant-ph/0002077](https://arxiv.org/abs/quant-ph/0002077)
   The 'DiVincenzo criteria': five requirements (scalable qubits, initialisation, long coherence, universal gates, measurement) any quantum computer hardware must meet; still the standard checklist.

## SHOULD read/watch

1. ✅ **Coherent control of macroscopic quantum states in a single-Cooper-pair box**. Nakamura, Y.; Pashkin, Yu. A.; Tsai, J. S., 1999. _Nature 398, 786-788_. `research · paper · experiment`. [DOI 10.1038/19718](https://doi.org/10.1038/19718)
   First superconducting qubit: a tiny superconducting island whose charge state is put into controlled superposition, the ancestor of the transmon qubits used by Google and IBM.
2. ⚠️ **Quantum computation with quantum dots**. Loss, Daniel; DiVincenzo, David P., 1998. _Physical Review A 57(1), 120-126_. `research · paper · origin`. [DOI 10.1103/physreva.57.120](https://doi.org/10.1103/physreva.57.120) · [arXiv:cond-mat/9701055](https://arxiv.org/abs/cond-mat/9701055)
   Proposes using the spin of single electrons trapped in semiconductor quantum dots as qubits, the basis of silicon spin-qubit efforts.
3. ✅ **The Nobel Prize in Physics 2012 (Haroche, Wineland)**. Nobel Foundation, 2012. _NobelPrize.org_. `popular · encyclopedia · milestone`. [link](https://www.nobelprize.org/prizes/physics/2012/summary/)
   Prize 'for ground-breaking experimental methods that enable measuring and manipulation of individual quantum systems': trapping single ions and single photons, and watching decoherence happen.
4. ✅ **The Nobel Prize in Physics 2025 (Clarke, Devoret, Martinis)**. Nobel Foundation, 2025. _NobelPrize.org_. `popular · encyclopedia · milestone`. [link](https://www.nobelprize.org/prizes/physics/2025/summary/)
   Prize 'for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit'; the popular and advanced background documents explain how this led to superconducting quantum computers.
5. ⚠️ **Logical quantum processor based on reconfigurable atom arrays**. Bluvstein, Dolev; et al., 2024. _Nature 626, 58-65_. `research · paper · experiment`. [DOI 10.1038/s41586-023-06927-3](https://doi.org/10.1038/s41586-023-06927-3) · [arXiv:2312.03982](https://arxiv.org/abs/2312.03982)
   Harvard/QuEra run algorithms on up to 48 error-detected logical qubits made of neutral atoms moved around by laser tweezers, a milestone for logical-level computing.
6. ✅ **Fault-tolerant quantum computation by anyons**. Kitaev, A. Yu., 2003. _Annals of Physics 303(1), 2-30_. `research · paper · origin`. [link](https://doi.org/10.1016/S0003-4916%2802%2900018-0) · [DOI 10.1016/s0003-4916(02)00018-0](https://doi.org/10.1016/s0003-4916%2802%2900018-0) · [arXiv:quant-ph/9707021](https://arxiv.org/abs/quant-ph/9707021)
   Introduces the toric code and topological quantum computation: information stored in global, knot-like properties of a many-body system, naturally immune to local noise. Its planar version, the surface code, is the leading design for real machines (preprint 1997).
7. ✅ **Demonstration of a Fundamental Quantum Logic Gate**. Monroe, C.; Meekhof, D. M.; King, B. E. et al., 1995. _Physical Review Letters 75(25), 4714-4717_. `research · paper · experiment`. [DOI 10.1103/physrevlett.75.4714](https://doi.org/10.1103/physrevlett.75.4714)
   Wineland's group realises the first two-qubit quantum logic gate with a trapped ion, months after the Cirac-Zoller proposal (part of the 2012 Nobel work).
8. ⚠️ **The Nobel Prize in Physics 2012 - Popular information (controlling single quantum systems)**. Royal Swedish Academy of Sciences, 2012. _NobelPrize.org_. `popular · survey · learning`. [link](https://www.nobelprize.org/prizes/physics/2012/popular-information/)
   Explains Wineland's trapped ions and Haroche's Rydberg atoms with photons in a cavity: measuring and controlling single quantum systems, the road to quantum computers.
9. **Mikhail Lukin: Programmable quantum simulators based on Rydberg atom arrays**. Lukin, Mikhail, 2019. _YouTube (QuICS)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=fGF93VRAzzs)
   Talk by Mikhail Lukin on arrays of tweezer-held atoms excited to Rydberg states as programmable quantum simulators.
10. **Steve Girvin - Introduction to Quantum Error Correction**. Girvin, Steven, 2019. _YouTube (Yale University)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=uD69GCYF9Zg)
   Lecture by Steve Girvin introducing quantum error correction with superconducting-qubit examples.
11. **Demonstrating Quantum Error Correction**. Google Quantum AI, 2023. _YouTube (Google Quantum AI)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=_ugJLuJ1_gM)
   Short video on Google's surface-code experiment where a larger code gave fewer logical errors.
12. ⚠️ **Nobel Prize in Physics 2025 - Popular information (macroscopic quantum tunnelling)**. Royal Swedish Academy of Sciences, 2025. _NobelPrize.org_. `popular · survey · learning`. [link](https://www.nobelprize.org/prizes/physics/2025/popular-information/)
   Explains Clarke, Devoret and Martinis's 1984-85 experiments showing quantum tunnelling and energy levels in a hand-sized superconducting circuit, the basis of superconducting qubits.

<details><summary>Also worth a look (COULD)</summary>

- **Neutral Atom Quantum Computers - Concept of Operation**. QuEra Computing, 2025. _YouTube (QuEra Computing)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=JmnZVhQc-H8)

</details>

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
