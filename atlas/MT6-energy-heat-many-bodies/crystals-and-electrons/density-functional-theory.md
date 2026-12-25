# Density functional theory (DFT)

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Crystals and electrons in solids](README.md) › Density functional theory (DFT)

_Also known as:_ Kohn-Sham equations, Hohenberg-Kohn theorem, first-principles calculation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1964 | Hohenberg, Pierre; Kohn, Walter; Sham, Lu Jeu |

**Origin work:** ✅ [Inhomogeneous Electron Gas](https://doi.org/10.1103/PhysRev.136.B864) (Hohenberg and Kohn, 1964)

## What it is

A method that computes the properties of molecules and solids from the density of electrons rather than the full, impossibly complicated many-electron wavefunction. The Kohn-Sham equations turn this into a practical computer calculation.

## Why it matters in the big picture

DFT (1964-1965) made it possible to predict material properties from quantum mechanics with a laptop or supercomputer, and it is now used in tens of thousands of studies a year in physics, chemistry and materials science (Nobel Chemistry 1998). Its weak spot, the approximate 'exchange-correlation' term, is where strongly correlated materials still defeat it.

## Builds on

- [Band theory of solids](band-theory.md)
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_
- [Quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-mechanics.md) _(Quantum mechanics: the formalism, The quantum world)_

## Leads to

- [Computational and data-driven materials discovery](../soft-matter-and-materials/computational-materials-discovery.md) _(Soft matter and materials)_

## MUST read/watch

1. ✅ **Inhomogeneous Electron Gas**. Hohenberg, Pierre C.; Kohn, Walter, 1964. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.136.b864](https://doi.org/10.1103/physrev.136.b864)
   Proves that the ground-state energy of any group of electrons is fixed by their density alone, a three-dimensional function rather than a hugely complex wavefunction. This is the theorem behind density functional theory (Nobel Chemistry 1998).
2. ✅ **Self-Consistent Equations Including Exchange and Correlation Effects**. Kohn, Walter; Sham, Lu Jeu, 1965. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.140.a1133](https://doi.org/10.1103/physrev.140.a1133)
   Gives the practical recipe (Kohn-Sham equations) that turns DFT into a computer method; it is among the most cited physics papers ever and underpins most computational materials science.
3. ⚠️ **Electronic Structure: Basic Theory and Practical Methods**. Martin, Richard M., 2004. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/isbn/9780521782852) · ISBN [9780521782852](https://openlibrary.org/isbn/9780521782852)
   The standard reference on how band structures and DFT calculations are actually done.

## SHOULD read/watch

1. ✅ **Nobel Lecture: Electronic structure of matter: wave functions and density functionals**. Kohn, Walter, 1999. _Reviews of Modern Physics_. `grad · survey · learning`. [DOI 10.1103/revmodphys.71.1253](https://doi.org/10.1103/revmodphys.71.1253)
   Kohn's own clear explanation of why wavefunctions become unmanageable for many electrons and how densities solve this.
2. ✅ **Generalized Gradient Approximation Made Simple**. Perdew, John P.; Burke, Kieron; Ernzerhof, Matthias, 1996. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.77.3865](https://doi.org/10.1103/physrevlett.77.3865)
   The PBE approximation, the default recipe for the unknown 'exchange-correlation' piece of DFT in materials work and one of the most cited papers in all of science.
3. ✅ **Unified Approach for Molecular Dynamics and Density-Functional Theory**. Car, Roberto; Parrinello, Michele, 1985. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.55.2471](https://doi.org/10.1103/physrevlett.55.2471)
   Lets atoms move while their electrons are computed with DFT on the fly ('first-principles molecular dynamics'), making simulations of liquids, chemistry and materials possible from quantum mechanics alone.
4. **Density Functional Theory: A Practical Introduction**. Sholl, David S.; Steckel, Janice A., 2009. _Wiley_. `undergrad · textbook · textbook`
   A gentle hands-on introduction to running DFT calculations for real materials problems.
5. ✅ **On the Constitution of Metallic Sodium**. Wigner, Eugene P.; Seitz, Frederick, 1933. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.43.804](https://doi.org/10.1103/physrev.43.804)
   First realistic calculation of a metal's band structure and cohesion (the Wigner-Seitz cell), the start of quantitative electronic-structure calculation.

<details><summary>Also worth a look (COULD)</summary>

- ✅ **8.511 Theory of Solids I (MIT OpenCourseWare)**. MIT OpenCourseWare, 2004. _MIT OpenCourseWare_. `grad · course · learning`. [link](https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/)

</details>

---

_Filed by: p08-condensed-matter._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
