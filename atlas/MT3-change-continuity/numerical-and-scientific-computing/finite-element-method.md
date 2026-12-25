# Finite element method

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Finite element method

_Also known as:_ FEM, Galerkin method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1943 | Courant, Richard; Clough, Ray W.; Turner, M. J.; Strang, Gilbert; Zienkiewicz, Olgierd C. |

**Origin work:** ✅ [Variational methods for the solution of problems of equilibrium and vibrations](https://doi.org/10.1090/S0002-9904-1943-07818-4) (Courant, 1943)

## What it is

Break a complicated shape into many small simple pieces (triangles or tetrahedra), approximate the unknown by a simple function on each piece, and stitch them together using an energy or variational principle. It handles irregular geometries that grids cannot.

## Why it matters in the big picture

Invented independently by mathematicians (Courant 1943) and aircraft engineers (1950s), it is now how bridges, cars, implants and chips are designed. Strang and Fix gave it a mathematical theory linking it to functional analysis.

## Builds on

- [Calculus of variations](../functional-analysis-and-pde/calculus-of-variations.md) _(Functional analysis and partial differential equations)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Numerical analysis](numerical-analysis.md)
- [Partial differential equations (PDE)](../functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Multigrid and fast multipole methods](multigrid-fast-solvers.md)
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Variational methods for the solution of problems of equilibrium and vibrations**. Courant, Richard, 1943. _Bulletin of the American Mathematical Society 49_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1943-07818-4](https://doi.org/10.1090/s0002-9904-1943-07818-4)
   Courant proposed splitting a domain into triangles and using simple piecewise functions to approximate the solution of a variational problem, the mathematical seed of the finite element method.
2. **An Analysis of the Finite Element Method**. Strang, Gilbert; Fix, George J., 1973. _Prentice-Hall_. `grad · textbook · textbook`
   The book that gave the engineers' finite element method a rigorous mathematical analysis of its accuracy and convergence.

## SHOULD read/watch

1. ✅ **Stiffness and Deflection Analysis of Complex Structures**. Turner, M. J.; Clough, R. W.; Martin, H. C. et al., 1956. _Journal of the Aeronautical Sciences 23_. `research · paper · origin`. [DOI 10.2514/8.3664](https://doi.org/10.2514/8.3664)
   Boeing engineers' method for computing stresses in aircraft wings by assembling small triangular elements, the engineering origin of finite elements (named by Clough in 1960).
2. ✅ **The Mathematical Theory of Finite Element Methods**. Brenner, Susanne C.; Scott, L. Ridgway, 2008. _Springer (Texts in Applied Mathematics 15, 3rd ed.)_. `grad · textbook · textbook`. [DOI 10.1007/978-0-387-75934-0](https://doi.org/10.1007/978-0-387-75934-0)
   The standard graduate text on the functional-analytic theory of finite elements (Sobolev spaces, error estimates, multigrid).
3. ⚠️ **18.085 Computational Science and Engineering I (MIT OpenCourseWare)**. Strang, Gilbert, 2008. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/)
   Strang's video course on the core of applied maths: matrices from physics, differential equations, finite elements and Fourier methods.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
