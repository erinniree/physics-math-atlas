# Multigrid and fast multipole methods

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Multigrid and fast multipole methods

_Also known as:_ multigrid, fast multipole method, optimal-complexity solvers

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1977 | Fedorenko, Radii P.; Brandt, Achi; Greengard, Leslie; Rokhlin, Vladimir |

**Origin work:** ✅ [Multi-level adaptive solutions to boundary-value problems](https://doi.org/10.1090/S0025-5718-1977-0431719-X) (Brandt, 1977)

## What it is

Algorithms that solve the equations of n unknowns in roughly n operations, the best possible. Multigrid fixes errors on a hierarchy of coarse and fine grids; the fast multipole method groups distant particles together when computing forces.

## Why it matters in the big picture

These 'optimal' algorithms turned simulations with millions of grid points or particles from impossible into routine, in astrophysics, electromagnetics and fluids. Fast multipole is on the top 10 algorithms list of the century.

## Builds on

- [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md)
- [Finite element method](finite-element-method.md)
- [Krylov iterative methods (conjugate gradients, GMRES)](krylov-iterative-methods.md)

## Leads to

- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Multi-level adaptive solutions to boundary-value problems**. Brandt, Achi, 1977. _Mathematics of Computation 31_. `research · paper · origin`. [DOI 10.1090/s0025-5718-1977-0431719-x](https://doi.org/10.1090/s0025-5718-1977-0431719-x)
   Brandt made multigrid practical: fix the smooth part of the error on coarse grids and the rough part on fine ones, solving the equations of a grid of n points in about n operations.
2. ✅ **A fast algorithm for particle simulations**. Greengard, Leslie; Rokhlin, Vladimir, 1987. _Journal of Computational Physics 73_. `research · paper · origin`. [link](https://doi.org/10.1016/0021-9991%2887%2990140-9) · [DOI 10.1016/0021-9991(87)90140-9](https://doi.org/10.1016/0021-9991%2887%2990140-9)
   The fast multipole method computes gravitational or electric forces among n particles in about n steps instead of n squared by grouping distant particles; a top-10 algorithm of the century.

## SHOULD read/watch

1. ✅ **A Multigrid Tutorial**. Briggs, William L.; Henson, Van Emden; McCormick, Steve F., 2000. _SIAM (2nd ed.)_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719505](https://doi.org/10.1137/1.9780898719505)
   The short standard introduction to multigrid methods.
2. ✅ **Guest Editors' Introduction: The Top 10 Algorithms**. Dongarra, Jack; Sullivan, Francis, 2000. _Computing in Science & Engineering 2(1)_. `intro · survey · survey`. [DOI 10.1109/mcise.2000.814652](https://doi.org/10.1109/mcise.2000.814652)
   The famous list of the ten algorithms with the greatest influence on 20th-century science and engineering: Monte Carlo, simplex, Krylov methods, matrix decompositions, Fortran, QR, quicksort, FFT, integer relations and fast multipole.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
