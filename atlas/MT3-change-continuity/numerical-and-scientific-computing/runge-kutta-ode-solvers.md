# Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)

_Also known as:_ Runge-Kutta methods, Euler method, stiff equations, Dahlquist theory

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1895 | Runge, Carl; Kutta, Wilhelm; Dahlquist, Germund; Butcher, John C. |

**Origin work:** ✅ [Ueber die numerische Auflösung von Differentialgleichungen](https://doi.org/10.1007/BF01446807) (Runge, 1895)

## What it is

Methods that follow the solution of a differential equation forward in small time steps, sampling the slope cleverly to stay accurate. Stiff problems, which mix very fast and slow processes, need special implicit methods.

## Why it matters in the big picture

Runge-Kutta and multistep methods are how orbits, circuits, chemical reactions and epidemics are simulated. Dahlquist's theory explained when such methods converge and are stable, making ODE software reliable.

## Builds on

- [Numerical analysis](numerical-analysis.md)
- [Ordinary differential equations (ODE)](../functional-analysis-and-pde/ordinary-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Geometric (symplectic) numerical integration](geometric-integration.md)
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Ueber die numerische Auflösung von Differentialgleichungen**. Runge, Carl, 1895. _Mathematische Annalen 46_. `research · paper · origin`. [DOI 10.1007/bf01446807](https://doi.org/10.1007/bf01446807)
   Runge's method for stepping a differential equation forward in time with better accuracy than Euler's simple straight-line step, by sampling the slope at intermediate points; extended by Kutta in 1901.
2. **Solving Ordinary Differential Equations I: Nonstiff Problems**. Hairer, Ernst; Nørsett, Syvert P.; Wanner, Gerhard, 1987. _Springer (2nd ed. 1993); volume II Stiff and Differential-Algebraic Problems_. `grad · textbook · textbook`
   The authoritative two-volume reference on numerical methods for ODEs, with history, theory and tested codes.
3. ✅ **Finite Difference Methods for Ordinary and Partial Differential Equations**. LeVeque, Randall J., 2007. _SIAM_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898717839](https://doi.org/10.1137/1.9780898717839)
   A clear modern textbook on finite differences: accuracy, stability, stiffness, and the heat, wave and advection equations.

## SHOULD read/watch

1. **Beitrag zur näherungsweisen Integration totaler Differentialgleichungen**. Kutta, Wilhelm, 1901. _Zeitschrift für Mathematik und Physik 46_. `research · paper · origin`
   Kutta systematised Runge's idea and gave the classical fourth-order Runge-Kutta method still taught and used everywhere.
2. ✅ **A history of Runge-Kutta methods**. Butcher, John C., 1996. _Applied Numerical Mathematics 20_. `grad · survey · survey`. [link](https://doi.org/10.1016/0168-9274%2895%2900108-5) · [DOI 10.1016/0168-9274(95)00108-5](https://doi.org/10.1016/0168-9274%2895%2900108-5)
   The history of Runge-Kutta methods by the mathematician whose algebraic theory (Butcher tableaux) organised them.
3. ✅ **Convergence and stability in the numerical integration of ordinary differential equations**. Dahlquist, Germund, 1956. _Mathematica Scandinavica 4_. `research · paper · origin`. [DOI 10.7146/math.scand.a-10454](https://doi.org/10.7146/math.scand.a-10454)
   Dahlquist proved that a step-by-step ODE method converges exactly when it is consistent and stable, the founding theorem of numerical ODE theory, and found limits on how accurate stable multistep methods can be.
4. ✅ **Integration of Stiff Equations**. Curtiss, C. F.; Hirschfelder, J. O., 1952. _Proceedings of the National Academy of Sciences 38_. `research · paper · origin`. [DOI 10.1073/pnas.38.3.235](https://doi.org/10.1073/pnas.38.3.235)
   Identified 'stiff' equations, where fast and slow processes mix so that ordinary methods must take absurdly tiny steps, and introduced implicit backward-difference methods to cure it.
5. ✅ **Runge-Kutta Integrator Overview: All Purpose Numerical Integration of Differential Equations**. Brunton, Steve, 2022. _Steve Brunton (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=HOWJp8NV5xU)
   A clear lecture on Runge-Kutta methods: how sampling the slope at several points inside each step gives far more accurate numerical solutions of ODEs than Euler's method.
6. ✅ **A First Course in the Numerical Analysis of Differential Equations**. Iserles, Arieh, 2009. _Cambridge University Press (2nd ed.)_. `undergrad · textbook · textbook`
   The standard undergraduate text on numerical ODEs and PDEs: Runge-Kutta and multistep methods, stiffness, finite differences, stability and the CFL condition, with a chapter on geometric numerical integration.
7. ✅ **Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations**. Hairer, Ernst; Lubich, Christian; Wanner, Gerhard, 2006. _Springer (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1007/3-540-30666-8](https://doi.org/10.1007/3-540-30666-8)
   The standard book on numerical methods that respect a system's physics, such as energy and symplectic structure, so simulations stay faithful over very long times.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
