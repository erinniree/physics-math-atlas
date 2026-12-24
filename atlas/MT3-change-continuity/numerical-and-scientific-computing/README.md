# Numerical analysis and scientific computing

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Numerical analysis and scientific computing

How to solve equations approximately but reliably on a computer: Newton's method, matrix algorithms, the fast Fourier transform, finite elements and Monte Carlo simulation, and how to keep rounding errors under control.

15 concepts · 29 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_numerical_analysis["Numerical analysis"]
  c_scientific_computing["Scientific computing and computer simulat…"]
  c_fast_fourier_transform["Fast Fourier Transform FFT"]
  c_finite_element_method["Finite element method"]
  c_floating_point_and_conditioning["Floating-point arithmetic, conditioning a…"]
  c_spectral_methods_approximation["Approximation theory and spectral methods"]
  c_finite_difference_methods["Finite differences, the CFL condition and…"]
  c_compressed_sensing_randomized_numerics["Compressed sensing and randomized numeric…"]
  c_eigenvalue_algorithms["Eigenvalue and SVD algorithms QR algorithm"]
  c_gaussian_elimination["Gaussian elimination and matrix factoriza…"]
  c_krylov_iterative_methods["Krylov iterative methods conjugate gradie…"]
  c_multigrid_fast_solvers["Multigrid and fast multipole methods"]
  c_runge_kutta_ode_solvers["Numerical solution of ODEs Runge-Kutta, m…"]
  c_geometric_integration["Geometric symplectic numerical integration"]
  c_newton_method["Newton’s method for solving equations"]
  c_calculus(["Calculus differential and integral"])
  c_calculus_of_variations(["Calculus of variations"])
  c_complex_dynamics(["Complex dynamics Julia and Mandel…"])
  c_compressed_sensing(["Compressed sensing"])
  c_computational_celestial_mechanics(["Long-term numerical integration o…"])
  c_data_driven_dynamics(["Data-driven dynamics embedding, D…"])
  c_density_functional_theory(["Density functional theory DFT"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_grobner_bases(["Gröbner bases"])
  c_linear_algebra(["Linear algebra"])
  c_numerical_weather_prediction(["Numerical weather prediction"])
  c_partial_differential_equations(["Partial differential equations PDE"])
  c_eigenvalue_algorithms --> c_compressed_sensing_randomized_numerics
  c_fast_fourier_transform --> c_numerical_analysis
  c_fast_fourier_transform --> c_scientific_computing
  c_fast_fourier_transform --> c_spectral_methods_approximation
  c_finite_difference_methods --> c_multigrid_fast_solvers
  c_finite_difference_methods --> c_scientific_computing
  c_finite_element_method --> c_multigrid_fast_solvers
  c_finite_element_method --> c_scientific_computing
  c_floating_point_and_conditioning --> c_numerical_analysis
  c_floating_point_and_conditioning --> c_scientific_computing
  c_gaussian_elimination --> c_eigenvalue_algorithms
  c_gaussian_elimination --> c_floating_point_and_conditioning
  c_gaussian_elimination --> c_krylov_iterative_methods
  c_krylov_iterative_methods --> c_multigrid_fast_solvers
  c_krylov_iterative_methods --> c_scientific_computing
  c_multigrid_fast_solvers --> c_scientific_computing
  c_numerical_analysis --> c_finite_difference_methods
  c_numerical_analysis --> c_finite_element_method
  c_numerical_analysis --> c_floating_point_and_conditioning
  c_numerical_analysis --> c_runge_kutta_ode_solvers
  c_numerical_analysis --> c_scientific_computing
  c_runge_kutta_ode_solvers --> c_geometric_integration
  c_runge_kutta_ode_solvers --> c_scientific_computing
  c_spectral_methods_approximation --> c_fast_fourier_transform
  c_spectral_methods_approximation --> c_scientific_computing
  c_calculus --> c_newton_method
  c_calculus --> c_numerical_analysis
  c_calculus --> c_spectral_methods_approximation
  c_calculus_of_variations --> c_finite_element_method
  c_complex_dynamics --> c_newton_method
  c_compressed_sensing --> c_numerical_analysis
  c_compressed_sensing_randomized_numerics --> c_data_driven_dynamics
  c_eigenvalue_algorithms --> c_data_driven_dynamics
  c_fast_fourier_transform --> c_compressed_sensing
  c_finite_difference_methods --> c_numerical_weather_prediction
  c_fourier_analysis --> c_fast_fourier_transform
  c_fourier_analysis --> c_spectral_methods_approximation
  c_grobner_bases --> c_numerical_analysis
  c_linear_algebra --> c_compressed_sensing_randomized_numerics
  c_linear_algebra --> c_eigenvalue_algorithms
  c_linear_algebra --> c_finite_element_method
  c_linear_algebra --> c_floating_point_and_conditioning
  c_linear_algebra --> c_gaussian_elimination
  c_linear_algebra --> c_krylov_iterative_methods
  c_linear_algebra --> c_numerical_analysis
  c_newton_method --> c_complex_dynamics
  c_numerical_analysis --> c_computational_celestial_mechanics
  c_numerical_analysis --> c_density_functional_theory
  c_partial_differential_equations --> c_finite_difference_methods
  c_partial_differential_equations --> c_finite_element_method
  c_scientific_computing --> c_data_driven_dynamics
  c_scientific_computing --> c_numerical_weather_prediction
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_compressed_sensing_randomized_numerics,c_eigenvalue_algorithms,c_fast_fourier_transform,c_finite_difference_methods,c_finite_element_method,c_floating_point_and_conditioning,c_gaussian_elimination,c_geometric_integration,c_krylov_iterative_methods,c_multigrid_fast_solvers,c_newton_method,c_numerical_analysis,c_runge_kutta_ode_solvers,c_scientific_computing,c_spectral_methods_approximation here
  class c_calculus,c_calculus_of_variations,c_complex_dynamics,c_compressed_sensing,c_computational_celestial_mechanics,c_data_driven_dynamics,c_density_functional_theory,c_fourier_analysis,c_grobner_bases,c_linear_algebra,c_numerical_weather_prediction,c_partial_differential_equations ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Newton's fractal (which Newton knew nothing about)](https://www.youtube.com/watch?v=-RdOwhmqP5s) — Sanderson | 2021 | popular | video | [Newton's method for solving equations](newton-method.md) |
| 2 | ✅ [Guest Editors' Introduction: The Top 10 Algorithms](https://doi.org/10.1109/MCISE.2000.814652) — Dongarra and Sullivan | 2000 | intro | survey | [Scientific computing and computer simulation](scientific-computing.md) |
| 3 | 🔗 [Numerical Analysis (essay in The Princeton Companion to Mathematics)](https://people.maths.ox.ac.uk/trefethen/NAessay.pdf) — Trefethen | 2008 | intro | encyclopedia | [Numerical analysis](numerical-analysis.md) |
| 4 | ✅ [18.06 Linear Algebra (Spring 2010)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) — Strang | 2010 | intro | course | [Gaussian elimination and matrix factorization](gaussian-elimination.md) |
| 5 | ✅ [Gauss and the history of the fast Fourier transform](https://doi.org/10.1109/MASSP.1984.1162257) — Heideman et al. | 1984 | undergrad | survey | [Fast Fourier Transform (FFT)](fast-fourier-transform.md) |
| 6 | Numerical Recipes: The Art of Scientific Computing — Press et al. | 1986 | undergrad | textbook | [Scientific computing and computer simulation](scientific-computing.md) |
| 7 | ✅ [What every computer scientist should know about floating-point arithmetic](https://doi.org/10.1145/103162.103163) — Goldberg | 1991 | undergrad | survey | [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md) |
| 8 | ✅ [Historical Development of the Newton-Raphson Method](https://doi.org/10.1137/1037125) — Ypma | 1995 | undergrad | survey | [Newton's method for solving equations](newton-method.md) |
| 9 | ✅ [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) — Trefethen and Bau | 1997 | undergrad | textbook | [Gaussian elimination and matrix factorization](gaussian-elimination.md), [Numerical analysis](numerical-analysis.md), [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md) |
| 10 | Approximation Theory and Approximation Practice — Trefethen | 2013 | undergrad | textbook | [Approximation theory and spectral methods](spectral-methods-approximation.md) |
| 11 | ✅ [The Princeton Companion to Applied Mathematics](https://doi.org/10.1515/9781400874477) — Higham and Dennis | 2015 | undergrad | encyclopedia | [Numerical analysis](numerical-analysis.md), [Scientific computing and computer simulation](scientific-computing.md) |
| 12 | An Analysis of the Finite Element Method — Strang and Fix | 1973 | grad | textbook | [Finite element method](finite-element-method.md) |
| 13 | [Matrix Computations](https://openlibrary.org/works/OL3261782W) — Golub and Van Loan | 1983 | grad | textbook | [Gaussian elimination and matrix factorization](gaussian-elimination.md), [Eigenvalue and SVD algorithms (QR algorithm)](eigenvalue-algorithms.md) |
| 14 | Solving Ordinary Differential Equations I: Nonstiff Problems — Hairer et al. | 1987 | grad | textbook | [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md) |
| 15 | ✅ [Spectral Methods in MATLAB](https://doi.org/10.1137/1.9780898719598) — Trefethen | 2000 | grad | textbook | [Approximation theory and spectral methods](spectral-methods-approximation.md) |
| 16 | ✅ [Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations](https://doi.org/10.1007/3-540-30666-8) — Hairer et al. | 2006 | grad | textbook | [Geometric (symplectic) numerical integration](geometric-integration.md) |
| 17 | ✅ [Finite Difference Methods for Ordinary and Partial Differential Equations](https://doi.org/10.1137/1.9780898717839) — LeVeque | 2007 | grad | textbook | [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md), [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md) |
| 18 | ✅ [Ueber die numerische Auflösung von Differentialgleichungen](https://doi.org/10.1007/BF01446807) — Runge | 1895 | research | paper | [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md) |
| 19 | ✅ [Über die partiellen Differenzengleichungen der mathematischen Physik](https://doi.org/10.1007/BF01448839) — Courant et al. | 1928 | research | paper | [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md) |
| 20 | ✅ [Variational methods for the solution of problems of equilibrium and vibrations](https://doi.org/10.1090/S0002-9904-1943-07818-4) — Courant | 1943 | research | paper | [Finite element method](finite-element-method.md) |
| 21 | ✅ [Rounding-off errors in matrix processes](https://doi.org/10.1093/qjmam/1.1.287) — Turing | 1948 | research | paper | [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md) |
| 22 | ✅ [Methods of conjugate gradients for solving linear systems](https://doi.org/10.6028/jres.049.044) — Hestenes and Stiefel | 1952 | research | paper | [Krylov iterative methods (conjugate gradients, GMRES)](krylov-iterative-methods.md) |
| 23 | ✅ [Survey of the stability of linear finite difference equations](https://doi.org/10.1002/cpa.3160090206) — Lax and Richtmyer | 1956 | research | paper | [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md) |
| 24 | ✅ [The QR Transformation A Unitary Analogue to the LR Transformation--Part 1](https://doi.org/10.1093/comjnl/4.3.265) — Francis | 1961 | research | paper | [Eigenvalue and SVD algorithms (QR algorithm)](eigenvalue-algorithms.md) |
| 25 | ✅ [An Algorithm for the Machine Calculation of Complex Fourier Series](https://doi.org/10.1090/S0025-5718-1965-0178586-1) — Cooley and Tukey | 1965 | research | paper | [Fast Fourier Transform (FFT)](fast-fourier-transform.md) |
| 26 | ✅ [Multi-level adaptive solutions to boundary-value problems](https://doi.org/10.1090/S0025-5718-1977-0431719-X) — Brandt | 1977 | research | paper | [Multigrid and fast multipole methods](multigrid-fast-solvers.md) |
| 27 | ✅ [A fast algorithm for particle simulations](https://doi.org/10.1016/0021-9991%2887%2990140-9) — Greengard and Rokhlin | 1987 | research | paper | [Multigrid and fast multipole methods](multigrid-fast-solvers.md) |
| 28 | ✅ [Compressed sensing](https://doi.org/10.1109/TIT.2006.871582) — Donoho | 2006 | research | paper | [Compressed sensing and randomized numerical linear algebra](compressed-sensing-randomized-numerics.md) |
| 29 | ✅ [Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information](https://arxiv.org/abs/math/0409186) — Candès et al. | 2006 | research | paper | [Compressed sensing and randomized numerical linear algebra](compressed-sensing-randomized-numerics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Newton's method for solving equations](newton-method.md) | technique | 1690 | ★☆☆☆☆ | settled | 2 | 3 |
| [Gaussian elimination and matrix factorization](gaussian-elimination.md) | technique | 1809 | ★★☆☆☆ | settled | 3 | 7 |
| [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](runge-kutta-ode-solvers.md) | technique | 1895 | ★★☆☆☆ | settled | 3 | 7 |
| [Finite differences, the CFL condition and stability of PDE schemes](finite-difference-methods.md) | technique | 1928 | ★★★☆☆ | settled | 3 | 9 |
| [Finite element method](finite-element-method.md) | technique | 1943 | ★★★☆☆ | settled | 2 | 3 |
| [Numerical analysis](numerical-analysis.md) | framework | 1947 | ★★☆☆☆ | active-research | 3 | 6 |
| [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md) | theory | 1948 | ★★☆☆☆ | settled | 3 | 5 |
| [Krylov iterative methods (conjugate gradients, GMRES)](krylov-iterative-methods.md) | technique | 1952 | ★★★☆☆ | settled | 2 | 4 |
| [Scientific computing and computer simulation](scientific-computing.md) | framework | 1955 | ★★☆☆☆ | active-research | 3 | 5 |
| [Eigenvalue and SVD algorithms (QR algorithm)](eigenvalue-algorithms.md) | technique | 1961 | ★★★☆☆ | settled | 3 | 5 |
| [Fast Fourier Transform (FFT)](fast-fourier-transform.md) | technique | 1965 | ★★★☆☆ | settled | 2 | 4 |
| [Multigrid and fast multipole methods](multigrid-fast-solvers.md) | technique | 1977 | ★★★★☆ | settled | 2 | 2 |
| [Approximation theory and spectral methods](spectral-methods-approximation.md) | technique | 1988 | ★★★☆☆ | active-research | 2 | 1 |
| [Geometric (symplectic) numerical integration](geometric-integration.md) | technique | 1991 | ★★★★☆ | active-research | 1 | 4 |
| [Compressed sensing and randomized numerical linear algebra](compressed-sensing-randomized-numerics.md) | technique | 2006 | ★★★★☆ | active-research | 2 | 4 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
