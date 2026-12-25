# Initial-value problem and 3+1 (ADM) formulation of GR

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › [General relativity](README.md) › Initial-value problem and 3+1 (ADM) formulation of GR

_Also known as:_ Cauchy problem, ADM formalism, well-posedness of Einstein's equations

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★★ | 1952 | Choquet-Bruhat, Yvonne; Arnowitt, Richard; Deser, Stanley; Misner, Charles W. |

**Origin work:** ✅ [Théorème d'existence pour certains systèmes d'équations aux dérivées partielles non linéaires](https://doi.org/10.1007/BF02392131) (Fourès-Bruhat, 1952)

## What it is

The question of whether, given the state of space at one moment, Einstein's equations uniquely fix the whole future. Choquet-Bruhat proved in 1952 that they do, and Arnowitt, Deser and Misner rewrote GR as space evolving in time.

## Why it matters in the big picture

This made GR a predictive theory like other physics, and the 3+1 split is exactly what computers use to simulate black-hole mergers. It is also the starting point of canonical approaches to quantum gravity and of the mathematical stability results proved since 1993.

## Builds on

- [Einstein-Hilbert action](einstein-hilbert-action.md)
- [General relativity and the Einstein field equations](general-relativity.md)
- [Hamiltonian mechanics](../../MT5-motion-fields-forces/analytical-mechanics/hamiltonian-mechanics.md) _(Analytical mechanics, Motion, fields and forces (classical physics))_
- [Partial differential equations (PDE)](../../MT3-change-continuity/functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_

## Leads to

- [Numerical relativity and binary black-hole simulations](../gravitational-waves-and-tests/numerical-relativity.md) _(Gravitational waves and tests of gravity)_
- [Positive mass (energy) theorem](positive-mass-theorem.md)
- [Quantum gravity](../quantum-gravity-approaches/quantum-gravity.md) _(Approaches to quantum gravity)_
- [Stability of black holes and of Minkowski space](../black-holes-topic/black-hole-stability.md) _(Black holes)_

## MUST read/watch

1. ✅ **Théorème d'existence pour certains systèmes d'équations aux dérivées partielles non linéaires**. Fourès-Bruhat, Yvonne, 1952. _Acta Mathematica 88, 141-225_. `research · paper · origin`. [DOI 10.1007/bf02392131](https://doi.org/10.1007/bf02392131)
   Proves that Einstein's equations have a well-defined future evolution from suitable starting data: GR is a predictive theory, like other wave equations.
2. ✅ **The Dynamics of General Relativity (republication of the 1962 ADM article)**. Arnowitt, R.; Deser, S.; Misner, C. W., 2008. _General Relativity and Gravitation 40, 1997-2027 (original 1962)_. `research · paper · origin`. [DOI 10.1007/s10714-008-0661-1](https://doi.org/10.1007/s10714-008-0661-1) · [arXiv:gr-qc/0405109](https://arxiv.org/abs/gr-qc/0405109)
   The ADM formalism splits spacetime into space evolving in time and defines total energy of a gravitating system; foundation of numerical relativity and canonical quantum gravity.
3. **General Relativity**. Wald, Robert M., 1984. _University of Chicago Press_. `grad · textbook · textbook`. ISBN [9780226870335](https://openlibrary.org/isbn/9780226870335)
   The rigorous, mathematically careful graduate standard, strongest on causal structure, singularity theorems, black holes and the initial-value problem.

## SHOULD read/watch

1. ✅ **3+1 Formalism and Bases of Numerical Relativity**. Gourgoulhon, Éric, 2007. _arXiv lecture notes_. `grad · lecture-notes · learning`. [link](https://arxiv.org/abs/gr-qc/0703035) · [arXiv:gr-qc/0703035](https://arxiv.org/abs/gr-qc/0703035)
   Free, detailed lecture notes on splitting spacetime into space plus time, the starting point of every numerical-relativity code.
2. ✅ **The Global Nonlinear Stability of the Minkowski Space**. Christodoulou, Demetrios; Klainerman, Sergiu, 1993. _Princeton University Press_. `research · book · origin`. [DOI 10.1515/9781400863174](https://doi.org/10.1515/9781400863174)
   Proves that flat spacetime is stable: small gravitational disturbances spread out and die away. A landmark of mathematical relativity.
3. ✅ **A Relativist's Toolkit: The Mathematics of Black-Hole Mechanics**. Poisson, Eric, 2004. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511606601](https://doi.org/10.1017/cbo9780511606601)
   A practical toolkit of the mathematics used in black-hole research: congruences, hypersurfaces, actions and horizons.
4. ✅ **Computational Methods for Numerical Relativity, Part 2 - Frans Pretorius**. Pretorius, Frans, 2017. _YouTube (Institute for Advanced Study)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=wOXXUJfHHpg)
   Lecture by the first person to simulate a full binary black-hole merger (2005) on splitting spacetime into space plus time and evolving it on computers.
5. **Canonical Quantization of Gravity and the Wheeler-DeWitt Equation - T. Daniel**. Rutgers Graduate-Undergrad Seminar in Math-Phys, 2023. _YouTube (Rutgers Graduate-Undergrad Seminar in Math-Phys)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=5BMQCZj0ml8)
   Student seminar deriving the ADM Hamiltonian form of GR and the Wheeler-DeWitt equation.
6. ✅ **Numerical Relativity: Starting from Scratch**. Baumgarte, Thomas W.; Shapiro, Stuart L., 2021. _Cambridge University Press_. `undergrad · textbook · textbook`
   Undergraduate-level textbook introducing the 3+1 split of spacetime, initial data and evolving black holes on a computer.

<details><summary>Also worth a look (COULD)</summary>

- 🔗 **Part 3 General Relativity lecture notes**. Reall, Harvey S., 2021. _University of Cambridge (DAMTP)_. `grad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/hsr1000/part3_gr_lectures.pdf)

</details>

---

_Filed by: p04-relativity-gravitation._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
