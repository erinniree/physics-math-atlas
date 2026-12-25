# Boltzmann transport equation

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Statistical mechanics](README.md) › Boltzmann transport equation

_Also known as:_ Boltzmann equation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| law | active-research | ★★★★☆ | 1872 | Boltzmann, Ludwig |

**Origin work:** ⚠️ Weitere Studien uber das Warmegleichgewicht unter Gasmolekulen (Boltzmann, 1872)

## What it is

An equation for how the distribution of molecular positions and velocities in a dilute gas changes in time through streaming and collisions.

## Why it matters in the big picture

It explains viscosity, heat conduction and the approach to equilibrium, and is still used for plasmas, neutrons and electrons in chips. Deriving it rigorously from Newton's laws (Lanford 1975, and later work on Hilbert's sixth problem) is a long-running mathematical programme; Villani's Fields Medal work studied it.

## Builds on

- [Kinetic theory of gases](kinetic-theory-of-gases.md)
- [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md)
- [Partial differential equations (PDE)](../../MT3-change-continuity/functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_

## Leads to

- [Boltzmann H-theorem](boltzmann-h-theorem.md)
- [Fluid dynamics](../../MT5-motion-fields-forces/continuum-and-fluid-mechanics/fluid-dynamics.md) _(Fluids and continuous materials, Motion, fields and forces (classical physics))_

## MUST read/watch

1. ⚠️ **Weitere Studien uber das Warmegleichgewicht unter Gasmolekulen**. Boltzmann, Ludwig, 1872. _Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften Wien 66, 275-370; English in Brush, Kinetic Theory vol. 2_. `research · paper · origin`
   Introduces the Boltzmann transport equation and the H-theorem: collisions drive any gas toward the Maxwell distribution while a quantity H only decreases, a mechanical picture of the second law.
2. ✅ **Lectures on Kinetic Theory**. Tong, David, 2012. _University of Cambridge, DAMTP_. `grad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/kinetic.html)
   Notes on how macroscopic irreversible behaviour emerges: Brownian motion and the Langevin and Fokker-Planck equations, the Boltzmann equation and H-theorem, and the derivation of fluid equations.

## SHOULD read/watch

1. **Statistical Mechanics**. Huang, Kerson, 1963. _Wiley (2nd ed. 1987)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL1855408W) · ISBN [9780471859130](https://openlibrary.org/isbn/9780471859130)
   Classic graduate text with strong treatment of kinetic theory, the Boltzmann equation and quantum statistical mechanics.
2. ✅ **Statistical Physics of Particles**. Kardar, Mehran, 2007. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL8332705W) · ISBN [9780511815898](https://openlibrary.org/isbn/9780511815898)
   Compact MIT graduate course book: thermodynamics, probability, kinetic theory with the H-theorem, ensembles and quantum gases.
3. ✅ **Time evolution of large classical systems**. Lanford, Oscar E., 1975. _Lecture Notes in Physics 38, Springer_. `research · paper · milestone`. [DOI 10.1007/3-540-07171-7_1](https://doi.org/10.1007/3-540-07171-7_1)
   First rigorous derivation of the Boltzmann equation from Newtonian hard spheres, valid for a short time; showed where irreversibility enters.
4. ✅ **Hilbert's sixth problem: derivation of fluid equations via Boltzmann's kinetic theory**. Deng, Yu; Hani, Zaher; Ma, Xiao, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2503.01800) · [arXiv:2503.01800](https://arxiv.org/abs/2503.01800)
   Claims a full derivation of the equations of fluid flow from colliding hard spheres via the Boltzmann equation over long times, a major step on Hilbert's 1900 problem of axiomatising physics; scope disputed in a 2025 comment.
5. ✅ **On the Cauchy Problem for Boltzmann Equations: Global Existence and Weak Stability**. DiPerna, R. J.; Lions, P. L., 1989. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1971423](https://doi.org/10.2307/1971423)
   Global solutions of the Boltzmann equation of gas dynamics, part of Lions's cited work on nonlinear PDE.
6. ✅ **Long time derivation of Boltzmann equation from hard sphere dynamics**. Deng, Yu; Hani, Zaher; Ma, Xiao, 2024. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2408.07818) · [arXiv:2408.07818](https://arxiv.org/abs/2408.07818)
   A rigorous derivation of the Boltzmann gas equation from Newtonian colliding balls for long times, major progress on Hilbert's sixth problem.

---

_Filed by: p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
