# Newton's method for solving equations

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Newton's method for solving equations

_Also known as:_ Newton-Raphson method, Newton iteration

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★☆☆☆☆ | 1690 | Newton, Isaac; Raphson, Joseph; Simpson, Thomas; Kantorovich, Leonid V. |

**Origin work:** ⚠️ Analysis Aequationum Universalis (Raphson, 1690)

## What it is

To solve an equation, start with a guess, replace the curve by its tangent line, and jump to where the tangent hits zero; repeat. Near a solution, the number of correct digits roughly doubles each step.

## Why it matters in the big picture

It is the prototype of fast iterative algorithms and still the core of solvers for nonlinear equations and optimisation everywhere. On complex numbers its basins of attraction are fractals, a bridge to dynamics.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Complex dynamics: Julia and Mandelbrot sets](../dynamical-systems-and-chaos/complex-dynamics.md) _(Dynamical systems and chaos)_

## Leads to

- [Complex dynamics: Julia and Mandelbrot sets](../dynamical-systems-and-chaos/complex-dynamics.md) _(Dynamical systems and chaos)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Historical Development of the Newton-Raphson Method**. Ypma, Tjalling J., 1995. _SIAM Review 37(4)_. `undergrad · survey · survey`. [DOI 10.1137/1037125](https://doi.org/10.1137/1037125)
   Traces how Newton's 1669 technique for polynomial roots, Raphson's 1690 version and Simpson's 1740 generalisation became today's Newton's method.
2. **Newton's fractal (which Newton knew nothing about)**. Sanderson, Grant (3Blue1Brown), 2021. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=-RdOwhmqP5s)
   Shows how Newton's root-finding method works and why, on complex numbers, the regions of starting points that lead to each root form a fractal.

## SHOULD read/watch

1. ⚠️ **Analysis Aequationum Universalis**. Raphson, Joseph, 1690. _London_. `research · historical-text · origin`
   Raphson published the iterative root-finding scheme in the form used today: improve a guess by following the tangent line to where it crosses zero.
2. **Functional analysis and applied mathematics**. Kantorovich, Leonid V., 1948. _Uspekhi Matematicheskikh Nauk 3(6)_. `research · paper · milestone`
   Kantorovich proved when Newton's method converges in infinite-dimensional spaces and argued that functional analysis is the natural language of numerical computation.
3. **Numerical Optimization**. Nocedal, Jorge; Wright, Stephen J., 2006. _Springer (2nd ed.)_. `grad · textbook · textbook`
   The standard textbook on numerical optimisation algorithms: Newton and quasi-Newton methods, line searches, constrained optimisation (boundary item).

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
