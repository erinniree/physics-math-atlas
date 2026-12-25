# Gaussian elimination and matrix factorization

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Gaussian elimination and matrix factorization

_Also known as:_ LU decomposition, QR factorization, Householder reflections, direct linear solvers

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1809 | Gauss, Carl Friedrich; Turing, Alan M.; von Neumann, John; Householder, Alston S. |

**Origin work:** 🔗 [Theoria motus corporum coelestium in sectionibus conicis solem ambientium](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ) (Gauss, 1809)

## What it is

The method for solving a system of linear equations by subtracting multiples of one equation from others until the system is triangular and easy to solve. Seen as factoring the matrix into simple pieces (LU, QR), it is the basis of all matrix computation.

## Why it matters in the big picture

Known in China around 200 BCE and named after Gauss, it became the first algorithm analysed for computer rounding errors by von Neumann and Turing. Nearly every simulation ends up solving linear systems, so its efficiency and stability matter everywhere.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Eigenvalue and SVD algorithms (QR algorithm)](eigenvalue-algorithms.md)
- [Floating-point arithmetic, conditioning and numerical stability](floating-point-and-conditioning.md)
- [Krylov iterative methods (conjugate gradients, GMRES)](krylov-iterative-methods.md)

## MUST read/watch

1. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.
2. **Matrix Computations**. Golub, Gene H.; Van Loan, Charles F., 1983. _Johns Hopkins University Press (4th ed. 2013)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3261782W) · ISBN [9780801854132](https://openlibrary.org/isbn/9780801854132)
   The bible of numerical linear algebra: how computers actually solve linear systems, least squares and eigenvalue problems accurately and fast.
3. ✅ **18.06 Linear Algebra (Spring 2010)**. Strang, Gilbert, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
   Gilbert Strang's famous video lectures on matrices, vector spaces, eigenvalues and least squares. One of the most-watched maths courses ever, it teaches the single most useful branch of mathematics for science and computing.

## SHOULD read/watch

1. ⚠️ **Mathematicians of Gaussian Elimination**. Grcar, Joseph F., 2011. _Notices of the American Mathematical Society 58(6)_. `undergrad · survey · survey`. [link](https://www.ams.org/notices/201106/rtx110600782p.pdf)
   A readable history of solving linear equations from the Chinese Nine Chapters (about 200 BCE) through Newton, Gauss and the computer age.
2. ✅ **How ordinary elimination became Gaussian elimination**. Grcar, Joseph F., 2011. _Historia Mathematica 38_. `research · paper · survey`. [DOI 10.1016/j.hm.2010.06.003](https://doi.org/10.1016/j.hm.2010.06.003)
   The scholarly history of how a schoolbook method acquired Gauss's name and became the basis of matrix computation.
3. ✅ **Rounding-off errors in matrix processes**. Turing, Alan M., 1948. _Quarterly Journal of Mechanics and Applied Mathematics 1_. `research · paper · origin`. [DOI 10.1093/qjmam/1.1.287](https://doi.org/10.1093/qjmam/1.1.287)
   Turing named the 'condition number' and introduced the LU factorisation view of elimination, explaining when small rounding errors can be hugely amplified.
4. ✅ **Unitary Triangularization of a Nonsymmetric Matrix**. Householder, Alston S., 1958. _Journal of the ACM 5_. `research · paper · origin`. [DOI 10.1145/320941.320947](https://doi.org/10.1145/320941.320947)
   Householder reflections: a numerically stable way to factor matrices, the basis of decompositional matrix computation.
5. ✅ **LAPACK Users' Guide**. Anderson, E.; Bai, Z.; Bischof, C., 1999. _SIAM (3rd ed.)_. `grad · software · learning`. [DOI 10.1137/1.9780898719604](https://doi.org/10.1137/1.9780898719604)
   LAPACK, the library of tested linear-algebra routines underneath MATLAB, NumPy and most scientific software.
6. 🔗 **Theoria motus corporum coelestium in sectionibus conicis solem ambientium**. Gauss, Carl Friedrich, 1809. _Perthes and Besser, Hamburg_. `research · historical-text · origin`. [link](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ)
   Gauss's work on planetary orbits in which he justified the method of least squares and used systematic elimination to solve its equations, the source of the name Gaussian elimination.
7. ✅ **Numerical inverting of matrices of high order**. von Neumann, John; Goldstine, Herman H., 1947. _Bulletin of the American Mathematical Society 53_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1947-08909-6](https://doi.org/10.1090/s0002-9904-1947-08909-6)
   Often called the first paper of modern numerical analysis: a rigorous study of how rounding errors grow when a computer solves large linear systems, introducing ideas behind the condition number.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
