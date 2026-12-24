# Matrices, matrix multiplication and determinants

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Linear algebra](README.md) › Matrices, matrix multiplication and determinants

_Also known as:_ matrix algebra, Cayley-Hamilton theorem, Gaussian elimination

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★☆☆☆ | 1858 | Cayley, Arthur; Sylvester, James Joseph; Frobenius, Georg; Strassen, Volker |

**Origin work:** ✅ [A memoir on the theory of matrices](https://doi.org/10.1098/rstl.1858.0002) (Cayley, 1858)

## What it is

A matrix is a rectangular table of numbers that encodes a linear transformation; multiplying matrices means doing one transformation after another. The determinant is a single number telling how much the transformation stretches area or volume, and whether it can be undone.

## Why it matters in the big picture

Determinants came first (Seki and Leibniz, 1680s, Cramer 1750) as tools for solving equations; Cayley (1858) made matrices objects with their own algebra. How fast matrices can be multiplied (Strassen 1969, AlphaTensor 2022) is still an open problem with huge practical stakes.

## Builds on

- [Linear algebra](linear-algebra.md)

## Leads to

- [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md)
- [Jordan normal form](jordan-normal-form.md)
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_

## MUST read/watch

1. ✅ **A memoir on the theory of matrices**. Cayley, Arthur, 1858. _Philosophical Transactions of the Royal Society of London 148_. `research · paper · origin`. [DOI 10.1098/rstl.1858.0002](https://doi.org/10.1098/rstl.1858.0002)
   Cayley treated matrices as objects you can add and multiply, an algebra in their own right, and stated the Cayley-Hamilton theorem. This turned arrays of numbers into the matrix algebra used everywhere today.
2. **Introduction to Linear Algebra**. Strang, Gilbert, 1993. _Wellesley-Cambridge Press (6th ed. 2023)_. `intro · textbook · textbook`. [link](https://openlibrary.org/works/OL3285486W) · ISBN [9781733146654](https://openlibrary.org/isbn/9781733146654)
   The friendliest serious introduction: the four fundamental subspaces, elimination, eigenvalues and the SVD, with applications. The companion to MIT 18.06.
3. ✅ **Essence of Linear Algebra (video series)**. Sanderson, Grant, 2016. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
   Sixteen short animated videos showing what vectors, matrices, determinants and eigenvectors mean geometrically: matrices as transformations of space. The best visual introduction.

## SHOULD read/watch

1. ✅ **Ueber lineare Substitutionen und bilineare Formen**. Frobenius, Georg, 1878. _Journal für die reine und angewandte Mathematik 84_. `research · paper · milestone`. [DOI 10.1515/crll.1878.84.1](https://doi.org/10.1515/crll.1878.84.1)
   Frobenius developed matrix theory systematically (minimal polynomial, Cayley-Hamilton in general) and proved that the only finite-dimensional real division algebras are the reals, complex numbers and quaternions.
2. ✅ **Gaussian elimination is not optimal**. Strassen, Volker, 1969. _Numerische Mathematik 13_. `research · paper · milestone`. [DOI 10.1007/bf02165411](https://doi.org/10.1007/bf02165411)
   Showed that two matrices can be multiplied faster than the obvious method, launching the still-open search for the true cost of matrix multiplication.
3. ✅ **Discovering faster matrix multiplication algorithms with reinforcement learning**. Fawzi, Alhussein; Balog, Matej; Huang, Aja, 2022. _Nature 610_. `research · paper · milestone`. [DOI 10.1038/s41586-022-05172-4](https://doi.org/10.1038/s41586-022-05172-4)
   DeepMind's AlphaTensor found new fast ways to multiply small matrices, a striking 2020s example of AI contributing to a classical algebra problem.
4. ✅ **18.06 Linear Algebra (Spring 2010)**. Strang, Gilbert, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
   Gilbert Strang's famous video lectures on matrices, vector spaces, eigenvalues and least squares. One of the most-watched maths courses ever, it teaches the single most useful branch of mathematics for science and computing.
5. 🔒 **The Nine Chapters on the Mathematical Art: Companion and Commentary (Jiuzhang suanshu)**. Shen, Kangshen; Crossley, John N.; Lun, Anthony W.-C., 1999. _Oxford University Press / Science Press Beijing (original text c. 200 BC-100 AD; commentary Liu Hui 263)_. `popular · historical-text · origin`. [link](https://academic.oup.com/book/52966/chapter/421961621) · ISBN [9780198539360](https://openlibrary.org/isbn/9780198539360)
   Full English translation of the Nine Chapters (compiled by about 100 AD) with Liu Hui's 263 AD commentary: 246 practical problems on fields, grain, taxes and engineering, including elimination for systems of linear equations (fangcheng) with negative numbers and square and cube roots.

---

_Filed by: m03-algebra._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
