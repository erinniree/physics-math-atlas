# Eigenvalue and SVD algorithms (QR algorithm)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Eigenvalue and SVD algorithms (QR algorithm)

_Also known as:_ QR algorithm, singular value decomposition, power method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1961 | Francis, J. G. F.; Kublanovskaya, Vera; Golub, Gene H.; Kahan, William; Wilkinson, James H. |

**Origin work:** ✅ [The QR Transformation A Unitary Analogue to the LR Transformation--Part 1](https://doi.org/10.1093/comjnl/4.3.265) (Francis, 1961)

## What it is

Algorithms that compute a matrix's eigenvalues (its natural vibration rates or growth factors) and its singular value decomposition. The QR algorithm repeatedly factors and recombines a matrix until the eigenvalues appear.

## Why it matters in the big picture

Eigenvalues are needed for vibrations, quantum energy levels, stability and Google's PageRank; the SVD underlies data compression and principal components. The QR algorithm (1961) is one of the top 10 algorithms of the century.

## Builds on

- [Gaussian elimination and matrix factorization](gaussian-elimination.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Compressed sensing and randomized numerical linear algebra](compressed-sensing-randomized-numerics.md)
- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](../mathematical-modelling/data-driven-dynamics.md) _(Mathematical modelling)_

## MUST read/watch

1. ✅ **The QR Transformation A Unitary Analogue to the LR Transformation--Part 1**. Francis, J. G. F., 1961. _The Computer Journal 4_. `research · paper · origin`. [DOI 10.1093/comjnl/4.3.265](https://doi.org/10.1093/comjnl/4.3.265)
   The QR algorithm (found independently by Kublanovskaya): repeatedly factor and recombine a matrix until its eigenvalues appear on the diagonal; the standard way all eigenvalues are computed.
2. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.
3. **Matrix Computations**. Golub, Gene H.; Van Loan, Charles F., 1983. _Johns Hopkins University Press (4th ed. 2013)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3261782W) · ISBN [9780801854132](https://openlibrary.org/isbn/9780801854132)
   The bible of numerical linear algebra: how computers actually solve linear systems, least squares and eigenvalue problems accurately and fast.

## SHOULD read/watch

1. ✅ **Calculating the Singular Values and Pseudo-Inverse of a Matrix**. Golub, Gene H.; Kahan, William, 1965. _Journal of the Society for Industrial and Applied Mathematics Series B Numerical Analysis 2_. `research · paper · origin`. [DOI 10.1137/0702016](https://doi.org/10.1137/0702016)
   A stable algorithm for the singular value decomposition, the matrix factorisation behind data compression, least squares and principal component analysis.
2. **The Algebraic Eigenvalue Problem**. Wilkinson, James H., 1965. _Clarendon Press, Oxford_. `research · book · milestone`
   The bible of eigenvalue computation for decades, with a complete error analysis of the methods then in use.
3. ✅ **Unitary Triangularization of a Nonsymmetric Matrix**. Householder, Alston S., 1958. _Journal of the ACM 5_. `research · paper · origin`. [DOI 10.1145/320941.320947](https://doi.org/10.1145/320941.320947)
   Householder reflections: a numerically stable way to factor matrices, the basis of decompositional matrix computation.
4. ✅ **An iteration method for the solution of the eigenvalue problem of linear differential and integral operators**. Lanczos, Cornelius, 1950. _Journal of Research of the National Bureau of Standards 45_. `research · paper · origin`. [DOI 10.6028/jres.045.026](https://doi.org/10.6028/jres.045.026)
   Lanczos's method builds a small matrix capturing the extreme eigenvalues of a huge one, the start of Krylov subspace methods.
5. ✅ **18.06 Linear Algebra (Spring 2010)**. Strang, Gilbert, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
   Gilbert Strang's famous video lectures on matrices, vector spaces, eigenvalues and least squares. One of the most-watched maths courses ever, it teaches the single most useful branch of mathematics for science and computing.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
