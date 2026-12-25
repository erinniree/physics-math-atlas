# Method of least squares

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Method of least squares

_Also known as:_ least squares, Gauss-Markov

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1805 | Legendre, Adrien-Marie; Gauss, Carl Friedrich; Laplace, Pierre-Simon |

**Origin work:** 🔗 [Nouvelles méthodes pour la détermination des orbites des comètes (appendix: Sur la méthode des moindres quarrés)](https://www.york.ac.uk/depts/maths/histstat/legendre2.pdf) (Legendre, 1805)

## What it is

Fit a line or curve to data by choosing the parameters that make the sum of the squared errors as small as possible. Legendre published it in 1805 and Gauss justified it with the normal law of errors in 1809.

## Why it matters in the big picture

It was the first systematic way to combine many imperfect observations, created to compute orbits of comets and planets, and is still the basis of regression, curve fitting and much of machine learning.

## Builds on

- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Normal (Gaussian) distribution](../classical-probability/normal-distribution.md) _(Classical probability)_

## Leads to

- [Correlation and regression](correlation-regression.md)
- [Maximum likelihood and Fisher information](maximum-likelihood.md)
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. 🔗 **Nouvelles méthodes pour la détermination des orbites des comètes (appendix: Sur la méthode des moindres quarrés)**. Legendre, Adrien-Marie, 1805. _Firmin Didot, Paris_. `undergrad · historical-text · origin`. [link](https://www.york.ac.uk/depts/maths/histstat/legendre2.pdf)
   Legendre publishes the method of least squares: choose the curve that makes the sum of squared errors smallest. It became the standard way to combine imperfect measurements.
2. 🔗 **Theoria motus corporum coelestium in sectionibus conicis solem ambientium**. Gauss, Carl Friedrich, 1809. _Perthes and Besser, Hamburg_. `research · historical-text · origin`. [link](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ)
   Gauss's work on planetary orbits in which he justified the method of least squares and used systematic elimination to solve its equations, the source of the name Gaussian elimination.
3. **The History of Statistics: The Measurement of Uncertainty before 1900**. Stigler, Stephen M., 1986. _Harvard University Press_. `intro · book · survey`
   The standard history of how astronomers and social scientists combined observations, from least squares (Legendre, Gauss, Laplace) to Galton's regression and Pearson's correlation.

## SHOULD read/watch

1. ✅ **Théorie analytique des probabilités**. Laplace, Pierre-Simon, 1812. _Courcier, Paris_. `research · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu01laplgoog)
   Laplace's great synthesis of probability: generating functions, the general central limit theorem, inverse (Bayesian) probability, and least squares justified by probability. It defined the field for a century.
2. ✅ **The Elements of Statistical Learning (2nd edition)**. Hastie, Trevor; Tibshirani, Robert; Friedman, Jerome, 2009. _Springer_. `grad · textbook · textbook`. [link](https://web.stanford.edu/~hastie/ElemStatLearn/) · [DOI 10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) · ISBN [9780387848570](https://openlibrary.org/isbn/9780387848570)
   The standard reference on statistical learning: regression, classification, the lasso, trees, boosting, kernels and model assessment, written by statisticians who invented several of these methods; the PDF is free from the authors.
3. **Matrix Analysis and Applied Linear Algebra**. Meyer, Carl D., 2000. _SIAM_. `undergrad · textbook · textbook`
   A widely used applied linear algebra text whose final chapter gives a full, readable treatment of Perron-Frobenius theory, alongside least squares and matrix factorizations.
4. ✅ **An Introduction to Statistical Learning**. James, Gareth; Witten, Daniela; Hastie, Trevor et al., 2021. _Springer (free PDF, 2nd ed.)_. `intro · textbook · textbook`. [link](https://www.statlearning.com/)
   The standard free introduction to statistical learning: least squares regression, the lasso and ridge for many variables, cross-validation, trees and more, with code.
5. ✅ **16. Projection Matrices and Least Squares**. Strang, Gilbert, 2009. _MIT OpenCourseWare 18.06 (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=osh80YCg_GM)
   Gilbert Strang's lecture showing least squares as projecting a vector onto a subspace, the geometric heart of fitting lines to data.
6. ✅ **Convex Optimization**. Boyd, Stephen; Vandenberghe, Lieven, 2004. _Cambridge University Press (free PDF)_. `undergrad · textbook · textbook`. [link](https://web.stanford.edu/~boyd/cvxbook/)
   The standard free textbook: convex sets and functions, duality (including minimax and saddle points), least squares, and interior-point methods that solve convex problems efficiently.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
