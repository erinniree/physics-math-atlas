# Quantum error correction and fault tolerance

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum information and computing](README.md) › Quantum error correction and fault tolerance

_Also known as:_ QEC, surface code, toric code, threshold theorem, logical qubits, stabilizer codes

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1995 | Shor, Peter; Steane, Andrew; Calderbank, Robert; Gottesman, Daniel; Kitaev, Alexei; Aharonov, Dorit; Ben-Or, Michael; Preskill, John |

**Origin work:** ✅ [Scheme for reducing decoherence in quantum computer memory](https://doi.org/10.1103/PhysRevA.52.R2493) (Shor, 1995)

## What it is

Techniques that spread one 'logical' qubit's information across many physical qubits so that errors can be detected and corrected without measuring (and so destroying) the information. Shor's 1995 nine-qubit code was first; the threshold theorem (1996-1997) shows arbitrarily long computations are possible if hardware errors are below a fixed rate.

## Why it matters in the big picture

Without it, decoherence would make large quantum computers impossible. Kitaev's toric code linked it to topological phases of matter, and its planar 'surface code' became the leading design; in 2023-2025 experiments by Google and Harvard/QuEra showed logical qubits that improve as they grow, the first operation below threshold.

## Builds on

- [Decoherence](../interpretations-and-foundations/decoherence.md) _(What quantum mechanics means)_
- [Density matrix and open quantum systems](../quantum-formalism/density-matrix-open-systems.md) _(Quantum mechanics: the formalism)_
- [No-cloning theorem](no-cloning-theorem.md)
- [Physical qubit platforms](physical-qubits.md)
- [Quantum computing](quantum-computation.md)
- [Quantum information theory](quantum-information.md)
- [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md)
- [Shor's algorithm](shor-algorithm.md)

## Leads to

- [Physical qubit platforms](physical-qubits.md)
- [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md)
- [Topological phases of matter](../../MT6-energy-heat-many-bodies/quantum-matter-and-topology/topological-phases.md) _(Quantum matter and topological phases, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **Scheme for reducing decoherence in quantum computer memory**. Shor, Peter W., 1995. _Physical Review A 52(4), R2493-R2496_. `research · paper · origin`. [DOI 10.1103/physreva.52.r2493](https://doi.org/10.1103/physreva.52.r2493)
   The first quantum error-correcting code: one logical qubit spread over nine physical qubits so that errors can be detected and fixed without looking at the protected information. It showed that fragile quantum computers might nevertheless be made reliable.
2. ✅ **Fault-tolerant quantum computation by anyons**. Kitaev, A. Yu., 2003. _Annals of Physics 303(1), 2-30_. `research · paper · origin`. [link](https://doi.org/10.1016/S0003-4916%2802%2900018-0) · [DOI 10.1016/s0003-4916(02)00018-0](https://doi.org/10.1016/s0003-4916%2802%2900018-0) · [arXiv:quant-ph/9707021](https://arxiv.org/abs/quant-ph/9707021)
   Introduces the toric code and topological quantum computation: information stored in global, knot-like properties of a many-body system, naturally immune to local noise. Its planar version, the surface code, is the leading design for real machines (preprint 1997).
3. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.
4. ⚠️ **Quantum error correction below the surface code threshold**. Google Quantum AI and Collaborators, 2025. _Nature 638, 920-926_. `research · paper · experiment`. [DOI 10.1038/s41586-024-08449-y](https://doi.org/10.1038/s41586-024-08449-y) · [arXiv:2408.13687](https://arxiv.org/abs/2408.13687)
   On the 105-qubit Willow chip, each step up in code size (distance 3, 5, 7) roughly halves the logical error rate: the first convincing operation below the error-correction threshold, the long-sought proof that scalable quantum computing is physically possible.

## SHOULD read/watch

1. ✅ **Error Correcting Codes in Quantum Theory**. Steane, A. M., 1996. _Physical Review Letters 77(5), 793-797_. `research · paper · origin`. [DOI 10.1103/physrevlett.77.793](https://doi.org/10.1103/physrevlett.77.793)
   The seven-qubit Steane code, which with Calderbank-Shor builds quantum codes from classical ones (CSS codes).
2. ✅ **Good quantum error-correcting codes exist**. Calderbank, A. R.; Shor, Peter W., 1996. _Physical Review A 54(2), 1098-1105_. `research · paper · origin`. [DOI 10.1103/physreva.54.1098](https://doi.org/10.1103/physreva.54.1098)
   Shows how to build families of efficient quantum codes from classical linear codes (CSS construction).
3. ⚠️ **Stabilizer Codes and Quantum Error Correction**. Gottesman, Daniel, 1997. _PhD thesis, California Institute of Technology_. `grad · lecture-notes · origin`. [link](https://arxiv.org/abs/quant-ph/9705052) · [arXiv:quant-ph/9705052](https://arxiv.org/abs/quant-ph/9705052)
   The stabilizer formalism: a compact algebraic language that describes almost all practical quantum codes, including the surface code.
4. ⚠️ **Fault-tolerant quantum computation with constant error**. Aharonov, Dorit; Ben-Or, Michael, 1997. _Proceedings of the 29th ACM Symposium on Theory of Computing (STOC), 176-188_. `research · paper · origin`. [link](https://arxiv.org/abs/quant-ph/9611025) · [arXiv:quant-ph/9611025](https://arxiv.org/abs/quant-ph/9611025)
   One of the threshold theorems (with Knill-Laflamme-Zurek and Kitaev): if each physical operation fails less often than a fixed threshold, arbitrarily long quantum computations are possible.
5. ⚠️ **Topological quantum memory**. Dennis, Eric; Kitaev, Alexei; Landahl, Andrew et al., 2002. _Journal of Mathematical Physics 43(9), 4452-4505_. `research · paper · milestone`. [DOI 10.1063/1.1499754](https://doi.org/10.1063/1.1499754) · [arXiv:quant-ph/0110143](https://arxiv.org/abs/quant-ph/0110143)
   Works out the surface code as a practical quantum memory and estimates its error threshold (about 1 percent), linking it to statistical-mechanics phase transitions.
6. ⚠️ **Suppressing quantum errors by scaling a surface code logical qubit**. Google Quantum AI, 2023. _Nature 614, 676-681_. `research · paper · experiment`. [DOI 10.1038/s41586-022-05434-1](https://doi.org/10.1038/s41586-022-05434-1) · [arXiv:2207.06431](https://arxiv.org/abs/2207.06431)
   First evidence that making a surface-code logical qubit bigger (distance 5 versus 3) reduces its error rate, the key promise of error correction.
7. ⚠️ **Logical quantum processor based on reconfigurable atom arrays**. Bluvstein, Dolev; et al., 2024. _Nature 626, 58-65_. `research · paper · experiment`. [DOI 10.1038/s41586-023-06927-3](https://doi.org/10.1038/s41586-023-06927-3) · [arXiv:2312.03982](https://arxiv.org/abs/2312.03982)
   Harvard/QuEra run algorithms on up to 48 error-detected logical qubits made of neutral atoms moved around by laser tweezers, a milestone for logical-level computing.
8. ⚠️ **Lecture Notes for Physics 219/Computer Science 219: Quantum Computation**. Preskill, John, 1998. _California Institute of Technology_. `grad · lecture-notes · learning`. [link](https://www.preskill.caltech.edu/ph219/)
   Famous free lecture notes covering quantum information, entanglement, algorithms and fault tolerance, regularly updated by a leading figure in the field.
9. ⚠️ **Resilient Quantum Computation**. Knill, Emanuel; Laflamme, Raymond; Zurek, Wojciech H., 1998. _Science 279(5349), 342-345_. `research · paper · origin`. [DOI 10.1126/science.279.5349.342](https://doi.org/10.1126/science.279.5349.342)
   One of the independent proofs of the threshold theorem: below a fixed error rate per operation, quantum computation can be made arbitrarily reliable.
10. **Correcting Quantum Errors | Understanding Quantum Information & Computation | Lesson 13**. Watrous, John, 2024. _YouTube (Qiskit)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=OoQSdcKAIZc)
   John Watrous's course lesson on repetition and Shor codes, stabilisers and why quantum errors can be corrected at all.
11. **Steve Girvin - Introduction to Quantum Error Correction**. Girvin, Steven, 2019. _YouTube (Yale University)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=uD69GCYF9Zg)
   Lecture by Steve Girvin introducing quantum error correction with superconducting-qubit examples.
12. **Demonstrating Quantum Error Correction**. Google Quantum AI, 2023. _YouTube (Google Quantum AI)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=_ugJLuJ1_gM)
   Short video on Google's surface-code experiment where a larger code gave fewer logical errors.

<details><summary>Also worth a look (COULD)</summary>

- **Topological Quantum Computer - Professor John Preskill, Caltech**. Preskill, John, 2013. _YouTube (Muon Ray)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=igPXzKjqrNg)

</details>

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
