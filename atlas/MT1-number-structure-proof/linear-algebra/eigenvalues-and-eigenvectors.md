# Eigenvalues and eigenvectors

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Linear algebra](README.md) › Eigenvalues and eigenvectors

_Also known as:_ characteristic values, spectrum of a matrix

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1829 | Euler, Leonhard; Lagrange, Joseph-Louis; Cauchy, Augustin-Louis; Hilbert, David |

## What it is

An eigenvector of a transformation is a direction that is only stretched, not turned; the stretch factor is its eigenvalue. Knowing them breaks a complicated transformation into simple independent stretches.

## Why it matters in the big picture

They arose from Euler's and Lagrange's study of rotating bodies and vibrations and Cauchy's work on quadratic forms, and are everywhere: vibration frequencies, stability, quantum energy levels, Google's PageRank and principal component analysis. Recent striking uses include the proof of the Sensitivity Conjecture (2019) and the Kadison-Singer problem (2015).

## Builds on

- [Linear algebra](linear-algebra.md)
- [Matrices, matrix multiplication and determinants](matrices-and-determinants.md)

## Leads to

- [Jordan normal form](jordan-normal-form.md)
- [Perron-Frobenius theorem](perron-frobenius-theorem.md)
- [Quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-mechanics.md) _(Quantum mechanics: the formalism, The quantum world)_
- [Singular value decomposition (SVD)](singular-value-decomposition.md)
- [Spectral theorem](spectral-theorem.md)

## MUST read/watch

1. **Introduction to Linear Algebra**. Strang, Gilbert, 1993. _Wellesley-Cambridge Press (6th ed. 2023)_. `intro · textbook · textbook`. [link](https://openlibrary.org/works/OL3285486W) · ISBN [9781733146654](https://openlibrary.org/isbn/9781733146654)
   The friendliest serious introduction: the four fundamental subspaces, elimination, eigenvalues and the SVD, with applications. The companion to MIT 18.06.
2. ✅ **Essence of Linear Algebra (video series)**. Sanderson, Grant, 2016. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
   Sixteen short animated videos showing what vectors, matrices, determinants and eigenvectors mean geometrically: matrices as transformations of space. The best visual introduction.
3. ✅ **Linear Algebra Done Right**. Axler, Sheldon, 1996. _Springer (Undergraduate Texts in Mathematics; 4th ed. 2024 open access)_. `undergrad · textbook · textbook`. [link](https://linear.axler.net/) · ISBN [9783319110806](https://openlibrary.org/isbn/9783319110806)
   A second course in linear algebra centred on linear maps rather than matrices, proving the spectral theorem cleanly with determinants postponed to the end. The newest edition is free online.

## SHOULD read/watch

1. ⚠️ **Matrix Analysis**. Horn, Roger A.; Johnson, Charles R., 1985. _Cambridge University Press (2nd ed. 2012)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL21367998W) · ISBN [9780521386326](https://openlibrary.org/isbn/9780521386326)
   The standard reference for the theory of matrices: canonical forms, eigenvalue inequalities, positive matrices and norms.
2. **Matrix Computations**. Golub, Gene H.; Van Loan, Charles F., 1983. _Johns Hopkins University Press (4th ed. 2013)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3261782W) · ISBN [9780801854132](https://openlibrary.org/isbn/9780801854132)
   The bible of numerical linear algebra: how computers actually solve linear systems, least squares and eigenvalue problems accurately and fast.
3. ✅ **Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture**. Huang, Hao, 2019. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2019.190.3.6](https://doi.org/10.4007/annals.2019.190.3.6) · [arXiv:1907.00847](https://arxiv.org/abs/1907.00847)
   A two-page proof of a 30-year-old conjecture about how sensitive yes/no functions are to flipping single input bits, using a clever signed matrix. Celebrated as a model of a short, surprising proof.
4. ✅ **Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem**. Marcus, Adam W.; Spielman, Daniel A.; Srivastava, Nikhil, 2015. _Annals of Mathematics 182_. `research · paper · milestone`. [DOI 10.4007/annals.2015.182.1.8](https://doi.org/10.4007/annals.2015.182.1.8)
   Solved the 1959 Kadison-Singer problem by controlling eigenvalues of sums of random matrices; awarded the 2021 Pólya Prize and cited in Spielman's Breakthrough Prize.
5. ✅ **18.06 Linear Algebra (Spring 2010)**. Strang, Gilbert, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
   Gilbert Strang's famous video lectures on matrices, vector spaces, eigenvalues and least squares. One of the most-watched maths courses ever, it teaches the single most useful branch of mathematics for science and computing.

---

_Filed by: m03-algebra._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
