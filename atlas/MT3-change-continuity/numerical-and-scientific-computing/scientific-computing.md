# Scientific computing and computer simulation

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Scientific computing and computer simulation

_Also known as:_ computational science, computer experiment, simulation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★☆☆☆ | 1955 | von Neumann, John; Fermi, Enrico; Ulam, Stanislaw; Dongarra, Jack |

**Origin work:** Studies of nonlinear problems (Fermi et al., 1955)

## What it is

Using computers to simulate physical, biological and engineered systems by combining mathematical models, numerical algorithms and software. Simulation is now a way of doing science alongside theory and experiment.

## Why it matters in the big picture

From the Fermi-Pasta-Ulam experiment and the first ENIAC weather forecast to climate models and molecular dynamics, simulation has led to discoveries (solitons, chaos) and replaced many physical tests. Libraries like LAPACK and NumPy carry decades of numerical analysis into everyday use.

## Builds on

- [Approximation theory and spectral methods](spectral-methods-approximation.md)
- [Fast Fourier Transform (FFT)](fast-fourier-transform.md)
- [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md)
- [Finite element method](finite-element-method.md)
- [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md)
- [Krylov iterative methods (conjugate gradients, GMRES)](krylov-iterative-methods.md)
- [Multigrid and fast multipole methods](multigrid-fast-solvers.md)
- [Numerical analysis](numerical-analysis.md)
- [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md)
- [Solitons and integrable systems](../dynamical-systems-and-chaos/solitons-integrable-systems.md) _(Dynamical systems and chaos)_

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](../mathematical-modelling/data-driven-dynamics.md) _(Mathematical modelling)_
- [Numerical weather prediction](../mathematical-modelling/numerical-weather-prediction.md) _(Mathematical modelling)_

## MUST read/watch

1. ✅ **Guest Editors' Introduction: The Top 10 Algorithms**. Dongarra, Jack; Sullivan, Francis, 2000. _Computing in Science & Engineering 2(1)_. `intro · survey · survey`. [DOI 10.1109/mcise.2000.814652](https://doi.org/10.1109/mcise.2000.814652)
   The famous list of the ten algorithms with the greatest influence on 20th-century science and engineering: Monte Carlo, simplex, Krylov methods, matrix decompositions, Fortran, QR, quicksort, FFT, integer relations and fast multipole.
2. ✅ **The Princeton Companion to Applied Mathematics**. Higham, Nicholas J.; Dennis, Mark R., 2015. _Princeton University Press_. `undergrad · encyclopedia · survey`. [DOI 10.1515/9781400874477](https://doi.org/10.1515/9781400874477) · ISBN [9780691150390](https://openlibrary.org/isbn/9780691150390)
   A one-volume encyclopedia of applied mathematics: core ideas, equations, algorithms and applications from biology to finance, written by leading experts for a broad audience.
3. **Numerical Recipes: The Art of Scientific Computing**. Press, William H.; Teukolsky, Saul A.; Vetterling, William T. et al., 1986. _Cambridge University Press (3rd ed. 2007)_. `undergrad · textbook · textbook`
   The practical scientist's cookbook of numerical methods with code and candid advice; the most widely used book in computational science.

## SHOULD read/watch

1. **Studies of nonlinear problems**. Fermi, Enrico; Pasta, John; Ulam, Stanislaw, 1955. _Los Alamos Scientific Laboratory report LA-1940_. `research · paper · origin`
   One of the first scientific computer experiments: a chain of nonlinearly coupled masses did not share energy evenly as expected but almost returned to its start, a puzzle that led to solitons and fed chaos theory.
2. **Numerical Integration of the Barotropic Vorticity Equation**. Charney, Jule G.; Fjørtoft, Ragnar; von Neumann, John, 1950. _Tellus 2_. `research · paper · milestone`
   The first successful computer weather forecast, made on ENIAC, which launched numerical weather prediction and computational science.
3. ✅ **Array programming with NumPy**. Harris, Charles R.; Millman, K. Jarrod; van der Walt, Stéfan J., 2020. _Nature 585_. `undergrad · software · learning`. [DOI 10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2)
   Describes NumPy, the array library on which nearly all scientific Python (and much modern data science and machine learning) is built.
4. ✅ **LAPACK Users' Guide**. Anderson, E.; Bai, Z.; Bischof, C., 1999. _SIAM (3rd ed.)_. `grad · software · learning`. [DOI 10.1137/1.9780898719604](https://doi.org/10.1137/1.9780898719604)
   LAPACK, the library of tested linear-algebra routines underneath MATLAB, NumPy and most scientific software.
5. ⚠️ **18.085 Computational Science and Engineering I (MIT OpenCourseWare)**. Strang, Gilbert, 2008. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/)
   Strang's video course on the core of applied maths: matrices from physics, differential equations, finite elements and Fourier methods.

<details><summary>Also worth a look (COULD)</summary>

- ✅ **A Method for the Numerical Calculation of Hydrodynamic Shocks**. von Neumann, John; Richtmyer, Robert D., 1950. _Journal of Applied Physics 21_. `research · paper · origin`. [DOI 10.1063/1.1699639](https://doi.org/10.1063/1.1699639)

</details>

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
