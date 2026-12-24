# Singular value decomposition (SVD)

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Linear algebra](README.md) › Singular value decomposition (SVD)

_Also known as:_ SVD, Eckart-Young theorem, low-rank approximation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1936 | Beltrami, Eugenio; Jordan, Camille; Eckart, Carl; Young, Gale; Golub, Gene H. |

**Origin work:** ✅ [The Approximation of One Matrix by Another of Lower Rank](https://doi.org/10.1007/BF02288367) (Eckart and Young, 1936)

## What it is

Every matrix, even a non-square one, can be written as a rotation, then a stretch along perpendicular axes, then another rotation. Keeping only the largest stretches gives the best simple approximation of the matrix.

## Why it matters in the big picture

Found by Beltrami and Jordan in the 1870s and shown optimal for approximation by Eckart and Young (1936), the SVD is the workhorse of data science: compression, principal component analysis, recommender systems and solving least-squares problems stably on computers.

## Builds on

- [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md)
- [Spectral theorem](spectral-theorem.md)

## Leads to

- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_
- [Statistical inference](../../MT4-chance-information-computation/statistics-and-inference/statistical-inference.md) _(Statistics and inference, Chance, information and computation)_

## MUST read/watch

1. **Introduction to Linear Algebra**. Strang, Gilbert, 1993. _Wellesley-Cambridge Press (6th ed. 2023)_. `intro · textbook · textbook`. [link](https://openlibrary.org/works/OL3285486W) · ISBN [9781733146654](https://openlibrary.org/isbn/9781733146654)
   The friendliest serious introduction: the four fundamental subspaces, elimination, eigenvalues and the SVD, with applications. The companion to MIT 18.06.
2. ✅ **The Approximation of One Matrix by Another of Lower Rank**. Eckart, Carl; Young, Gale, 1936. _Psychometrika 1_. `research · paper · milestone`. [DOI 10.1007/bf02288367](https://doi.org/10.1007/bf02288367)
   Shows that the singular value decomposition gives the best simple (low-rank) approximation of any table of data, the theorem behind data compression, principal component analysis and recommender systems.

## SHOULD read/watch

1. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.
2. **Matrix Computations**. Golub, Gene H.; Van Loan, Charles F., 1983. _Johns Hopkins University Press (4th ed. 2013)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3261782W) · ISBN [9780801854132](https://openlibrary.org/isbn/9780801854132)
   The bible of numerical linear algebra: how computers actually solve linear systems, least squares and eigenvalue problems accurately and fast.
3. ✅ **18.06 Linear Algebra (Spring 2010)**. Strang, Gilbert, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
   Gilbert Strang's famous video lectures on matrices, vector spaces, eigenvalues and least squares. One of the most-watched maths courses ever, it teaches the single most useful branch of mathematics for science and computing.

---

_Filed by: m03-algebra._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
