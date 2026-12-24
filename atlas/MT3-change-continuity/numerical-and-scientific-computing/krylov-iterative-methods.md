# Krylov iterative methods (conjugate gradients, GMRES)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Krylov iterative methods (conjugate gradients, GMRES)

_Also known as:_ conjugate gradient method, Lanczos method, GMRES, preconditioning

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1952 | Hestenes, Magnus R.; Stiefel, Eduard; Lanczos, Cornelius; Saad, Yousef |

**Origin work:** ✅ [Methods of conjugate gradients for solving linear systems](https://doi.org/10.6028/jres.049.044) (Hestenes and Stiefel, 1952)

## What it is

Methods that solve enormous linear systems by improving a guess step by step, using only repeated multiplication by the matrix. Conjugate gradients chooses each new search direction so it never undoes earlier progress.

## Why it matters in the big picture

Direct elimination is too slow for the billions of unknowns in modern simulations; Krylov methods with good preconditioners are how such systems are solved. Conjugate gradients is on the list of top 10 algorithms of the 20th century.

## Builds on

- [Gaussian elimination and matrix factorization](gaussian-elimination.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Multigrid and fast multipole methods](multigrid-fast-solvers.md)
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Methods of conjugate gradients for solving linear systems**. Hestenes, Magnus R.; Stiefel, Eduard, 1952. _Journal of Research of the National Bureau of Standards 49_. `research · paper · origin`. [DOI 10.6028/jres.049.044](https://doi.org/10.6028/jres.049.044)
   The conjugate gradient method: solve huge symmetric linear systems by a sequence of cleverly chosen search directions, needing only matrix-vector products; one of the top 10 algorithms of the century.
2. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.

## SHOULD read/watch

1. ✅ **An iteration method for the solution of the eigenvalue problem of linear differential and integral operators**. Lanczos, Cornelius, 1950. _Journal of Research of the National Bureau of Standards 45_. `research · paper · origin`. [DOI 10.6028/jres.045.026](https://doi.org/10.6028/jres.045.026)
   Lanczos's method builds a small matrix capturing the extreme eigenvalues of a huge one, the start of Krylov subspace methods.
2. ✅ **GMRES: A Generalized Minimal Residual Algorithm for Solving Nonsymmetric Linear Systems**. Saad, Youcef; Schultz, Martin H., 1986. _SIAM Journal on Scientific and Statistical Computing 7_. `research · paper · origin`. [DOI 10.1137/0907058](https://doi.org/10.1137/0907058)
   GMRES extended Krylov iteration to non-symmetric systems and became the default iterative solver in engineering codes.
3. ✅ **Iterative Methods for Sparse Linear Systems**. Saad, Yousef, 2003. _SIAM (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898718003](https://doi.org/10.1137/1.9780898718003)
   The standard text on Krylov methods (CG, GMRES) and preconditioning for the giant sparse systems of scientific computing.
4. **Matrix Computations**. Golub, Gene H.; Van Loan, Charles F., 1983. _Johns Hopkins University Press (4th ed. 2013)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3261782W) · ISBN [9780801854132](https://openlibrary.org/isbn/9780801854132)
   The bible of numerical linear algebra: how computers actually solve linear systems, least squares and eigenvalue problems accurately and fast.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
