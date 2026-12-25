# Numerical analysis

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Numerical analysis

_Also known as:_ numerical methods, numerical mathematics

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★☆☆☆ | 1947 | Newton, Isaac; Gauss, Carl Friedrich; von Neumann, John; Turing, Alan M.; Wilkinson, James H. |

**Origin work:** ✅ [Numerical inverting of matrices of high order](https://doi.org/10.1090/S0002-9904-1947-08909-6) (von Neumann and Goldstine, 1947)

## What it is

The design and study of algorithms that compute approximate answers to problems of continuous mathematics, such as equations, integrals and differential equations. It asks how fast an algorithm converges and how errors, including computer rounding, affect the result.

## Why it matters in the big picture

Numerical analysis turns the equations of physics and engineering into numbers a computer can produce, and is why simulation became a third pillar of science beside theory and experiment. It grew from hand methods of Newton and Gauss into a rigorous field with von Neumann and Turing in the 1940s.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Chinese numerical solution of polynomial equations](../../MT0-origins/premodern-mathematics/horner-ruffini-numerical-method.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Compressed sensing](../fourier-and-harmonic-analysis/compressed-sensing.md) _(Fourier and harmonic analysis)_
- [Fast Fourier Transform (FFT)](fast-fourier-transform.md)
- [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md)
- [Gröbner bases](../../MT1-number-structure-proof/rings-fields-modules/grobner-bases.md) _(Rings, fields and modules, Number, structure and proof)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Matrices, matrix multiplication and determinants](../../MT1-number-structure-proof/linear-algebra/matrices-and-determinants.md) _(Linear algebra, Number, structure and proof)_
- [Method of least squares](../../MT4-chance-information-computation/statistics-and-inference/least-squares.md) _(Statistics and inference, Chance, information and computation)_
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Singular value decomposition (SVD)](../../MT1-number-structure-proof/linear-algebra/singular-value-decomposition.md) _(Linear algebra, Number, structure and proof)_
- [Sobolev spaces and weak solutions](../functional-analysis-and-pde/sobolev-spaces.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Density functional theory (DFT)](../../MT6-energy-heat-many-bodies/crystals-and-electrons/density-functional-theory.md) _(Crystals and electrons in solids, Energy, heat and many bodies)_
- [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md)
- [Finite element method](finite-element-method.md)
- [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md)
- [Lattice gauge theory and lattice QCD](../../MT7-quantum-world/gauge-theories-and-forces/lattice-gauge-theory.md) _(Gauge theories and the forces, The quantum world)_
- [Long-term numerical integration of the planets](../../MT5-motion-fields-forces/celestial-mechanics/computational-celestial-mechanics.md) _(Celestial mechanics, Motion, fields and forces (classical physics))_
- [Numerical relativity and binary black-hole simulations](../../MT8-spacetime-cosmos/gravitational-waves-and-tests/numerical-relativity.md) _(Gravitational waves and tests of gravity, Spacetime and the cosmos)_
- [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md)
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. 🔗 **Numerical Analysis (essay in The Princeton Companion to Mathematics)**. Trefethen, Lloyd N., 2008. _Princeton Companion to Mathematics, Princeton University Press_. `intro · encyclopedia · survey`. [link](https://people.maths.ox.ac.uk/trefethen/NAessay.pdf)
   A short, readable map of the whole field of numerical analysis, arguing it is the study of algorithms for the problems of continuous mathematics.
2. ✅ **The Princeton Companion to Applied Mathematics**. Higham, Nicholas J.; Dennis, Mark R., 2015. _Princeton University Press_. `undergrad · encyclopedia · survey`. [DOI 10.1515/9781400874477](https://doi.org/10.1515/9781400874477) · ISBN [9780691150390](https://openlibrary.org/isbn/9780691150390)
   A one-volume encyclopedia of applied mathematics: core ideas, equations, algorithms and applications from biology to finance, written by leading experts for a broad audience.
3. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.

## SHOULD read/watch

1. ✅ **Numerical inverting of matrices of high order**. von Neumann, John; Goldstine, Herman H., 1947. _Bulletin of the American Mathematical Society 53_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1947-08909-6](https://doi.org/10.1090/s0002-9904-1947-08909-6)
   Often called the first paper of modern numerical analysis: a rigorous study of how rounding errors grow when a computer solves large linear systems, introducing ideas behind the condition number.
2. ✅ **Guest Editors' Introduction: The Top 10 Algorithms**. Dongarra, Jack; Sullivan, Francis, 2000. _Computing in Science & Engineering 2(1)_. `intro · survey · survey`. [DOI 10.1109/mcise.2000.814652](https://doi.org/10.1109/mcise.2000.814652)
   The famous list of the ten algorithms with the greatest influence on 20th-century science and engineering: Monte Carlo, simplex, Krylov methods, matrix decompositions, Fortran, QR, quicksort, FFT, integer relations and fast multipole.
3. **Numerical Recipes: The Art of Scientific Computing**. Press, William H.; Teukolsky, Saul A.; Vetterling, William T. et al., 1986. _Cambridge University Press (3rd ed. 2007)_. `undergrad · textbook · textbook`
   The practical scientist's cookbook of numerical methods with code and candid advice; the most widely used book in computational science.
4. **Functional analysis and applied mathematics**. Kantorovich, Leonid V., 1948. _Uspekhi Matematicheskikh Nauk 3(6)_. `research · paper · milestone`
   Kantorovich proved when Newton's method converges in infinite-dimensional spaces and argued that functional analysis is the natural language of numerical computation.
5. ⚠️ **18.085 Computational Science and Engineering I (MIT OpenCourseWare)**. Strang, Gilbert, 2008. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/)
   Strang's video course on the core of applied maths: matrices from physics, differential equations, finite elements and Fourier methods.
6. ✅ **Weak solutions of nonlinear hyperbolic equations and their numerical computation**. Lax, Peter D., 1954. _Communications on Pure and Applied Mathematics_. `research · paper · origin`. [DOI 10.1002/cpa.3160070112](https://doi.org/10.1002/cpa.3160070112)
   How to compute shock waves in fluids correctly; with the Lax equivalence theorem it set the foundations of numerical PDE.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
