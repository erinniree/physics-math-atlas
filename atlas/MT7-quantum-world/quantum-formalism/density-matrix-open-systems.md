# Density matrix and open quantum systems

[Atlas index](../../README.md) › [The quantum world](../README.md) › [Quantum mechanics: the formalism](README.md) › Density matrix and open quantum systems

_Also known as:_ mixed states, von Neumann entropy, Lindblad master equation, quantum channels

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★★☆ | 1932 | von Neumann, John; Landau, Lev; Lindblad, Göran; Gorini, Vittorio; Kossakowski, Andrzej; Sudarshan, E. C. G. |

**Origin work:** 🔒 [Mathematische Grundlagen der Quantenmechanik](https://zbmath.org/?q=an%3A58.0929.06) (von Neumann, 1932)

## What it is

A density matrix describes a quantum system when we know it only statistically, or when it is entangled with something else we are ignoring. Open-system theory, culminating in the Lindblad equation (1976), describes how such a system evolves while exchanging energy and information with its environment.

## Why it matters in the big picture

Introduced by von Neumann (and Landau) around 1927-1932, it is how real, noisy quantum systems are described: it defines quantum entropy, underlies decoherence and quantum thermodynamics, and models the errors that quantum computers must correct.

## Builds on

- [Entropy](../../MT6-energy-heat-many-bodies/thermodynamics/entropy.md) _(Thermodynamics, Energy, heat and many bodies)_
- [Hilbert-space formalism of quantum mechanics](quantum-hilbert-space-formalism.md)
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_

## Leads to

- [Decoherence](../interpretations-and-foundations/decoherence.md) _(What quantum mechanics means)_
- [Quantum error correction and fault tolerance](../quantum-information-and-computation/quantum-error-correction.md) _(Quantum information and computing)_
- [Quantum information theory](../quantum-information-and-computation/quantum-information.md) _(Quantum information and computing)_

## MUST read/watch

1. 🔒 **Mathematische Grundlagen der Quantenmechanik**. von Neumann, John, 1932. _Springer, Berlin (English: Mathematical Foundations of Quantum Mechanics, Princeton 1955)_. `research · book · origin`. [link](https://zbmath.org/?q=an%3A58.0929.06) · ISBN [9780691080031](https://openlibrary.org/isbn/9780691080031)
   Von Neumann puts quantum mechanics on rigorous footing: states as vectors in Hilbert space, observables as self-adjoint operators, the density matrix, quantum entropy, and a precise account of measurement and 'collapse'. It also contains his famous (and later criticised) no-hidden-variables proof.
2. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.

## SHOULD read/watch

1. ✅ **On the generators of quantum dynamical semigroups**. Lindblad, G., 1976. _Communications in Mathematical Physics 48, 119-130_. `research · paper · origin`. [DOI 10.1007/bf01608499](https://doi.org/10.1007/bf01608499)
   Gives the general form of the equation for a quantum system that leaks information to its environment (the Lindblad or GKSL master equation), found alongside Gorini, Kossakowski and Sudarshan. It is the workhorse of open quantum systems and noisy qubits.
2. **Decoherence and the Quantum-to-Classical Transition**. Schlosshauer, Maximilian, 2007. _Springer_. `grad · textbook · textbook`
   The standard textbook on decoherence, covering theory, models, experiments and implications for interpretations.
3. ⚠️ **Quantum Information Theory (2nd ed.)**. Wilde, Mark M., 2017. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an:1379.81005) · ISBN [9781107176164](https://openlibrary.org/isbn/9781107176164)
   Comprehensive textbook on quantum Shannon theory: how much classical and quantum information can be sent through noisy quantum channels.
4. ⚠️ **Completely positive dynamical semigroups of N-level systems**. Gorini, Vittorio; Kossakowski, Andrzej; Sudarshan, E. C. G., 1976. _Journal of Mathematical Physics 17(5), 821-825_. `research · paper · origin`. [DOI 10.1063/1.522979](https://doi.org/10.1063/1.522979)
   Derives the general master equation for finite quantum systems in contact with an environment, simultaneously with Lindblad (hence GKSL equation).
5. **Something Deeply Hidden: Quantum Worlds and the Emergence of Spacetime**. Carroll, Sean, 2019. _Dutton_. `popular · popular-book · learning`
   A clear popular case for the many-worlds interpretation and the measurement problem at the heart of quantum mechanics.
6. **The Density Matrix - An Introduction**. QuTech Academy, 2021. _YouTube (QuTech Academy)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=xC5PvbbU-TI)
   Six-minute introduction to density matrices for mixed and partly known quantum states.
7. **Density Matrices | Understanding Quantum Information & Computation | Lesson 09**. Watrous, John, 2024. _YouTube (Qiskit)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=CeK9ry8G8HQ)
   John Watrous's lesson on density matrices, mixed states and partial trace.
8. ⚠️ **Quantum Mechanics: The Theoretical Minimum**. Susskind, Leonard; Friedman, Art, 2014. _Basic Books_. `intro · popular-book · learning`. [link](https://zbmath.org/?q=an:1327.81003) · ISBN [9780465036677](https://openlibrary.org/isbn/9780465036677)
   For adults who want the real thing with only basic maths: states, operators, spin, entanglement, taught step by step; with matching free Stanford video lectures.
9. **How Quantum Entanglement Creates Entropy**. PBS Space Time, 2021. _YouTube (PBS Space Time)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=vgYQglmYU-8)
   Entanglement entropy explained from scratch, the bridge to the idea that entanglement builds spacetime geometry (Ryu-Takayanagi).

---

_Filed by: p05-quantum-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
