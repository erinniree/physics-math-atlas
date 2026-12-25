# Finite differences, the CFL condition and stability of PDE schemes

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Finite differences, the CFL condition and stability of PDE schemes

_Also known as:_ CFL condition, von Neumann stability analysis, Lax equivalence theorem, Crank-Nicolson

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1928 | Courant, Richard; Friedrichs, Kurt; Lewy, Hans; von Neumann, John; Lax, Peter D.; Richtmyer, Robert D. |

**Origin work:** ✅ [Über die partiellen Differenzengleichungen der mathematischen Physik](https://doi.org/10.1007/BF01448839) (Courant et al., 1928)

## What it is

Approximate a partial differential equation on a grid by replacing derivatives with differences between neighbouring grid values. Such a scheme only works if it is stable: the CFL condition and von Neumann's analysis say when errors stay bounded.

## Why it matters in the big picture

Finite differences gave the first computer simulations of weather, bombs and fluids. The Lax equivalence theorem (stability plus consistency equals convergence) is the founding principle of numerical PDEs.

## Builds on

- [Numerical analysis](numerical-analysis.md)
- [Partial differential equations (PDE)](../functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Multigrid and fast multipole methods](multigrid-fast-solvers.md)
- [Numerical weather prediction](../mathematical-modelling/numerical-weather-prediction.md) _(Mathematical modelling)_
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Über die partiellen Differenzengleichungen der mathematischen Physik**. Courant, Richard; Friedrichs, Kurt; Lewy, Hans, 1928. _Mathematische Annalen 100_. `research · paper · origin`. [DOI 10.1007/bf01448839](https://doi.org/10.1007/bf01448839)
   Contains the CFL condition: a simulation on a grid is only stable if information in the numerical scheme can travel at least as fast as in the real physics (time step small enough for the grid size).
2. ✅ **Survey of the stability of linear finite difference equations**. Lax, Peter D.; Richtmyer, Robert D., 1956. _Communications on Pure and Applied Mathematics 9_. `research · paper · origin`. [DOI 10.1002/cpa.3160090206](https://doi.org/10.1002/cpa.3160090206)
   The Lax equivalence theorem: for a consistent linear scheme, stability is exactly what is needed for the computed answer to converge to the true one; the central theorem of numerical PDEs.
3. ✅ **Finite Difference Methods for Ordinary and Partial Differential Equations**. LeVeque, Randall J., 2007. _SIAM_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898717839](https://doi.org/10.1137/1.9780898717839)
   A clear modern textbook on finite differences: accuracy, stability, stiffness, and the heat, wave and advection equations.

## SHOULD read/watch

1. ✅ **A practical method for numerical evaluation of solutions of partial differential equations of the heat-conduction type**. Crank, John; Nicolson, Phyllis, 1947. _Mathematical Proceedings of the Cambridge Philosophical Society 43_. `research · paper · origin`. [DOI 10.1017/s0305004100023197](https://doi.org/10.1017/s0305004100023197)
   The Crank-Nicolson scheme for heat-flow equations: an accurate, unconditionally stable way to step a diffusion problem in time, still a workhorse.
2. ✅ **A Study of the Numerical Solution of Partial Differential Equations**. O'Brien, George G.; Hyman, Morton A.; Kaplan, Sidney, 1951. _Journal of Mathematics and Physics 29_. `research · paper · origin`. [DOI 10.1002/sapm1950291223](https://doi.org/10.1002/sapm1950291223)
   The first published account of von Neumann's Fourier method for testing whether a finite-difference scheme is stable (von Neumann stability analysis), developed at Los Alamos during the war.
3. ✅ **Systems of conservation laws**. Lax, Peter D.; Wendroff, Burton, 1960. _Communications on Pure and Applied Mathematics 13_. `research · paper · origin`. [DOI 10.1002/cpa.3160130205](https://doi.org/10.1002/cpa.3160130205)
   The Lax-Wendroff scheme and theorem for computing flows with shocks, the foundation of modern 'shock-capturing' methods.
4. ✅ **A Method for the Numerical Calculation of Hydrodynamic Shocks**. von Neumann, John; Richtmyer, Robert D., 1950. _Journal of Applied Physics 21_. `research · paper · origin`. [DOI 10.1063/1.1699639](https://doi.org/10.1063/1.1699639)
   Introduced artificial viscosity so computer simulations could handle shock waves, a key technique of early computational fluid dynamics.
5. ✅ **Finite Volume Methods for Hyperbolic Problems**. LeVeque, Randall J., 2002. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511791253](https://doi.org/10.1017/cbo9780511791253)
   The standard textbook on computing waves and shocks with finite-volume methods.
6. 🔒 **Partial Differential Equations: An Introduction**. Strauss, Walter A., 1992. _Wiley (2nd ed. 2008)_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0817.35001) · ISBN [9780471548683](https://openlibrary.org/isbn/9780471548683)
   The standard undergraduate PDE text: heat, wave and Laplace equations, Dirichlet's principle as energy minimization, distributions and an introduction to finite-difference methods.
7. ✅ **A First Course in the Numerical Analysis of Differential Equations**. Iserles, Arieh, 2009. _Cambridge University Press (2nd ed.)_. `undergrad · textbook · textbook`
   The standard undergraduate text on numerical ODEs and PDEs: Runge-Kutta and multistep methods, stiffness, finite differences, stability and the CFL condition, with a chapter on geometric numerical integration.
8. **The CFL Number and Stability of finite difference methods for first order equations**. Aerodynamic CFD, 2018. _YouTube_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=JmZMsDamTZY)
   A lecture on the Courant-Friedrichs-Lewy condition: a time-stepping scheme is stable only if information cannot travel more than one grid cell per step.
9. **The Emergence of Numerical Weather Prediction: Richardson's Dream**. Lynch, Peter, 2006. _Cambridge University Press_. `undergrad · textbook · learning`
   Reconstructs Richardson's 1922 hand-computed forecast, explains why it failed (unbalanced initial data and the CFL limit) and how the first computer forecasts of 1950 succeeded.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
