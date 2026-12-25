# Geometric (symplectic) numerical integration

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Geometric (symplectic) numerical integration

_Also known as:_ symplectic integrators, structure-preserving algorithms

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1991 | Hairer, Ernst; Lubich, Christian; Wanner, Gerhard; Wisdom, Jack |

**Origin work:** ✅ [Symplectic maps for the n-body problem](https://doi.org/10.1086/115978) (Wisdom and Holman, 1991)

## What it is

Numerical methods built to respect a system's hidden structure, such as conservation of energy or the symplectic geometry of mechanics. They keep long simulations physically faithful even when each step is slightly wrong.

## Why it matters in the big picture

Ordinary methods slowly leak energy, ruining billion-year solar-system or molecular simulations; symplectic methods do not. They made long-term studies of solar-system chaos possible and link numerics to Hamiltonian mechanics.

## Builds on

- [Hamiltonian mechanics](../../MT5-motion-fields-forces/analytical-mechanics/hamiltonian-mechanics.md) _(Analytical mechanics, Motion, fields and forces (classical physics))_
- [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md)

## Leads to

- [The three-body problem](../dynamical-systems-and-chaos/three-body-problem.md) _(Dynamical systems and chaos)_

## MUST read/watch

1. ✅ **Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations**. Hairer, Ernst; Lubich, Christian; Wanner, Gerhard, 2006. _Springer (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
   The standard book on numerical methods that respect a system's physics, such as energy and symplectic structure, so simulations stay faithful over very long times.

## SHOULD read/watch

1. ✅ **Symplectic maps for the n-body problem**. Wisdom, Jack; Holman, Matthew, 1991. _The Astronomical Journal 102_. `research · paper · milestone`. [DOI 10.1086/115978](https://doi.org/10.1086/115978)
   A symplectic integrator tailored to planetary systems that made billion-year solar-system simulations practical.
2. ✅ **Chaotic Evolution of the Solar System**. Sussman, Gerald Jay; Wisdom, Jack, 1992. _Science 257_. `research · paper · milestone`. [DOI 10.1126/science.257.5066.56](https://doi.org/10.1126/science.257.5066.56)
   A 100-million-year integration on a special-purpose computer confirmed that the whole planetary system is chaotic, using symplectic integrators designed for long-time accuracy.
3. ✅ **A First Course in the Numerical Analysis of Differential Equations**. Iserles, Arieh, 2009. _Cambridge University Press (2nd ed.)_. `undergrad · textbook · textbook`
   The standard undergraduate text on numerical ODEs and PDEs: Runge-Kutta and multistep methods, stiffness, finite differences, stability and the CFL condition, with a chapter on geometric numerical integration.
4. **The Code That Revolutionized Orbital Simulation**. braintruffle, 2025. _braintruffle (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=nCg3aXn5F3M)
   An animated explanation of why ordinary integrators make simulated planets drift and how symplectic integrators fix this.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
