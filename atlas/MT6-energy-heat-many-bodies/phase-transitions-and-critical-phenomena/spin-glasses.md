# Spin glasses

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Phase transitions and the renormalisation group](README.md) › Spin glasses

_Also known as:_ Spin glasses and replica symmetry breaking, disordered magnets, frustrated systems, Edwards-Anderson model, Sherrington-Kirkpatrick model, Parisi solution, complex systems, replica method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | active-research | ★★★★☆ | 1975 | Edwards, Sam; Anderson, Philip W.; Sherrington, David; Kirkpatrick, Scott; Parisi, Giorgio; Edwards, Samuel F.; Talagrand, Michel; Mézard, Marc |

**Origin work:** ✅ [Theory of spin glasses](https://doi.org/10.1088/0305-4608/5/5/017) (Edwards and Anderson, 1975)

## What it is

A spin glass is a magnet with random, conflicting interactions, so spins cannot all be satisfied and freeze into a disordered pattern. Parisi's solution showed such systems have a vast, nested landscape of nearly equal frozen states.

## Why it matters in the big picture

Spin glasses started as an oddity of dilute magnetic alloys and became a general theory of complex disordered systems. Parisi's replica symmetry breaking (Nobel 2021) now informs optimization problems in computer science, neural networks and machine learning, and protein folding.

## Builds on

- [Ferromagnetism and the exchange interaction](../magnetism-and-superconductivity/ferromagnetism-exchange.md) _(Magnetism, superconductivity and superfluids)_
- [Glass transition and jamming](../soft-matter-and-materials/glass-and-jamming.md) _(Soft matter and materials)_
- [Ising model](ising-model.md)
- [Phase transitions](phase-transitions.md)
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_
- [Statistical mechanics](../kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics)_

## Leads to

- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Glass transition and jamming](../soft-matter-and-materials/glass-and-jamming.md) _(Soft matter and materials)_
- [Hopfield networks and Boltzmann machines](hopfield-network.md)
- [Replica symmetry breaking (Parisi solution)](replica-symmetry-breaking.md)
- [The glass transition](glass-transition.md)

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Theory of spin glasses**. Edwards, Samuel F.; Anderson, Philip W., 1975. _Journal of Physics F_. `research · paper · origin`. [DOI 10.1088/0305-4608/5/5/017](https://doi.org/10.1088/0305-4608/5/5/017)
   Defines spin glasses (magnets with random, conflicting couplings that freeze into disordered patterns) and the replica trick to average over randomness.
2. ✅ **Infinite Number of Order Parameters for Spin-Glasses**. Parisi, Giorgio, 1979. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.43.1754](https://doi.org/10.1103/physrevlett.43.1754)
   Parisi's 'replica symmetry breaking' solves the SK model, revealing a hierarchy of frozen states; the ideas spread to optimization, neural networks and biology (Nobel 2021).
3. **Spin Glass Theory and Beyond**. Mezard, M.; Parisi, G.; Virasoro, M. A., 1987. _World Scientific_. `research · book · survey`
   The reference collection on replica-symmetry breaking with reprints of the key papers and applications to optimisation and neural networks.
4. **Magnetism in Condensed Matter**. Blundell, Stephen, 2001. _Oxford University Press_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/isbn/9780198505921) · ISBN [9780198505921](https://openlibrary.org/isbn/9780198505921)
   The standard accessible textbook on magnetism, from atoms to exchange, order, domains and spin glasses.
5. ✅ **The Parisi formula**. Talagrand, Michel, 2006. _Annals of Mathematics 163, 221_. `research · paper · milestone`. [DOI 10.4007/annals.2006.163.221](https://doi.org/10.4007/annals.2006.163.221)
   Rigorous proof, building on Guerra, that Parisi's replica-symmetry-breaking formula for the Sherrington-Kirkpatrick spin glass is correct; part of Talagrand's 2024 Abel Prize.

## SHOULD read/watch

1. ✅ **Solvable Model of a Spin-Glass**. Sherrington, David; Kirkpatrick, Scott, 1975. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.35.1792](https://doi.org/10.1103/physrevlett.35.1792)
   The SK model, a mean-field spin glass where every spin talks to every other; its solution proved unexpectedly hard.
2. ✅ **Neural networks and physical systems with emergent collective computational abilities**. Hopfield, J. J., 1982. _PNAS 79, 2554_. `research · paper · origin`. [DOI 10.1073/pnas.79.8.2554](https://doi.org/10.1073/pnas.79.8.2554)
   A memory network built like a spin system, whose stored memories are low-energy states; a bridge from statistical physics to neural networks, cited for the 2024 Nobel Prize.
3. ✅ **Analytic and Algorithmic Solution of Random Satisfiability Problems**. Mezard, M.; Parisi, G.; Zecchina, R., 2002. _Science 297, 812_. `research · paper · milestone`. [DOI 10.1126/science.1073287](https://doi.org/10.1126/science.1073287)
   Spin-glass methods export to computer science: they predict where hard random logic puzzles become unsolvable and give a fast algorithm (survey propagation).
4. **Information, Physics, and Computation**. Mezard, Marc; Montanari, Andrea, 2009. _Oxford University Press_. `grad · textbook · textbook`
   Graduate text joining spin-glass physics, coding theory and computer science.
5. ✅ **Optimization by Simulated Annealing**. Kirkpatrick, Scott; Gelatt, C. D.; Vecchi, Mario P., 1983. _Science_. `research · paper · origin`. [DOI 10.1126/science.220.4598.671](https://doi.org/10.1126/science.220.4598.671)
   Borrows the physics of slowly cooling metal to search huge combinatorial spaces such as chip layouts and travelling-salesman tours. A bridge between statistical mechanics and optimisation.
6. ✅ **The Nobel Prize in Physics 2021: press release (Parisi, Manabe, Hasselmann)**. Royal Swedish Academy of Sciences, 2021. _nobelprize.org_. `popular · encyclopedia · learning`. [link](https://www.nobelprize.org/prizes/physics/2021/press-release/)
   Official plain-language account of the 2021 prize "for the discovery of the interplay of disorder and fluctuations in physical systems from atomic to planetary scales", explaining spin glasses and complex systems.
7. ✅ **Random-energy model: An exactly solvable model of disordered systems**. Derrida, Bernard, 1981. _Physical Review B_. `research · paper · origin`. [DOI 10.1103/physrevb.24.2613](https://doi.org/10.1103/physrevb.24.2613)
   The simplest solvable spin-glass model (Dirac 2026).

---

_Filed by: p03-thermo-statmech-complex, p08-condensed-matter, s1-prizes._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
