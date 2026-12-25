# High-dimensional statistics and statistical learning

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › High-dimensional statistics and statistical learning

_Also known as:_ lasso, sparsity, statistical learning, multiple testing

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 1996 | Tibshirani, Robert; Benjamini, Yoav; Hochberg, Yosef; Breiman, Leo; Efron, Bradley |

**Origin work:** ✅ [Regression Shrinkage and Selection Via the Lasso](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) (Tibshirani, 1996)

## What it is

Statistics for data with as many or more variables than observations, such as genomes or images, where classical methods break down. Tools include the lasso (1996), false discovery rates (1995) and the algorithmic methods of machine learning.

## Why it matters in the big picture

This is where statistics meets machine learning and data science. It changed what statistics means (Breiman's two cultures) and connects to random matrix theory and information theory.

## Builds on

- [Bootstrap resampling](bootstrap.md)
- [Causal inference](causal-inference.md)
- [Correlation and regression](correlation-regression.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Significance and hypothesis testing](hypothesis-testing.md)

## Leads to

- [Random matrix theory](../measure-theoretic-probability/random-matrix-theory.md) _(Modern probability theory)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **The Elements of Statistical Learning (2nd edition)**. Hastie, Trevor; Tibshirani, Robert; Friedman, Jerome, 2009. _Springer_. `grad · textbook · textbook`. [link](https://web.stanford.edu/~hastie/ElemStatLearn/) · [DOI 10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) · ISBN [9780387848570](https://openlibrary.org/isbn/9780387848570)
   The standard reference on statistical learning: regression, classification, the lasso, trees, boosting, kernels and model assessment, written by statisticians who invented several of these methods; the PDF is free from the authors.
2. ✅ **Regression Shrinkage and Selection Via the Lasso**. Tibshirani, Robert, 1996. _Journal of the Royal Statistical Society B_. `research · paper · milestone`. [DOI 10.1111/j.2517-6161.1996.tb02080.x](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x)
   Introduces the lasso: fit a regression while penalising the total size of coefficients, so most become exactly zero. It launched modern sparse, high-dimensional statistics.
3. ✅ **Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing**. Benjamini, Yoav; Hochberg, Yosef, 1995. _Journal of the Royal Statistical Society B_. `research · paper · milestone`. [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
   Introduces the false discovery rate and a simple procedure to control it when testing thousands of hypotheses at once (genomics, imaging).

## SHOULD read/watch

1. ✅ **Statistical Modeling: The Two Cultures**. Breiman, Leo, 2001. _Statistical Science_. `intro · paper · critique`. [DOI 10.1214/ss/1009213726](https://doi.org/10.1214/ss/1009213726)
   Contrasts the classical 'data model' culture with the 'algorithmic' prediction culture of machine learning and urges statisticians to embrace the latter; a much-debated manifesto.
2. ✅ **Computer Age Statistical Inference: Algorithms, Evidence, and Data Science**. Efron, Bradley; Hastie, Trevor, 2016. _Cambridge University Press_. `grad · textbook · survey`. [link](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37)
   A history-minded tour of how statistics evolved from Fisher and Neyman through the bootstrap, empirical Bayes and false discovery rates to machine learning; explains the big ideas behind each era.
3. ✅ **An Introduction to Statistical Learning**. James, Gareth; Witten, Daniela; Hastie, Trevor et al., 2021. _Springer (free PDF, 2nd ed.)_. `intro · textbook · textbook`. [link](https://www.statlearning.com/)
   The standard free introduction to statistical learning: least squares regression, the lasso and ridge for many variables, cross-validation, trees and more, with code.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
