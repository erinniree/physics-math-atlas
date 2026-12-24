# Correlation and regression

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Correlation and regression

_Also known as:_ regression to the mean, Pearson correlation, linear regression, proportional hazards

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1886 | Galton, Francis; Pearson, Karl; Yule, George Udny; Cox, David R. |

**Origin work:** ✅ [Regression Towards Mediocrity in Hereditary Stature](https://doi.org/10.2307/2841583) (Galton, 1886)

## What it is

Regression describes how the average of one variable changes with another; correlation measures how tightly two variables move together. Galton discovered regression to the mean in 1886 and Pearson made correlation precise.

## Why it matters in the big picture

These tools let scientists study relationships in messy data from heredity to economics and medicine, and regression remains the most used statistical method. They also carry the classic warning: correlation is not causation.

## Builds on

- [Method of least squares](least-squares.md)
- [Normal (Gaussian) distribution](../classical-probability/normal-distribution.md) _(Classical probability)_

## Leads to

- [Causal inference](causal-inference.md)
- [High-dimensional statistics and statistical learning](high-dimensional-statistics.md)
- [Significance and hypothesis testing](hypothesis-testing.md)

## MUST read/watch

1. ✅ **Regression Towards Mediocrity in Hereditary Stature**. Galton, Francis, 1886. _Journal of the Anthropological Institute of Great Britain and Ireland_. `research · paper · origin`. [DOI 10.2307/2841583](https://doi.org/10.2307/2841583)
   Galton notices that children of very tall parents are tall but less extreme ('regression to the mean') and draws the first regression line; with his later work on correlation it opened statistical study of relationships between variables.
2. **The History of Statistics: The Measurement of Uncertainty before 1900**. Stigler, Stephen M., 1986. _Harvard University Press_. `intro · book · survey`
   The standard history of how astronomers and social scientists combined observations, from least squares (Legendre, Gauss, Laplace) to Galton's regression and Pearson's correlation.
3. ✅ **The Elements of Statistical Learning (2nd edition)**. Hastie, Trevor; Tibshirani, Robert; Friedman, Jerome, 2009. _Springer_. `grad · textbook · textbook`. [link](https://web.stanford.edu/~hastie/ElemStatLearn/) · [DOI 10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) · ISBN [9780387848570](https://openlibrary.org/isbn/9780387848570)
   The standard reference on statistical learning: regression, classification, the lasso, trees, boosting, kernels and model assessment, written by statisticians who invented several of these methods; the PDF is free from the authors.

## SHOULD read/watch

1. ✅ **On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling**. Pearson, Karl, 1900. _The London, Edinburgh and Dublin Philosophical Magazine_. `research · paper · origin`. [DOI 10.1080/14786440009463897](https://doi.org/10.1080/14786440009463897)
   Introduces the chi-squared test of goodness of fit, the first general significance test: how surprising are the observed counts if a model were true?
2. ✅ **Regression Models and Life-Tables**. Cox, David R., 1972. _Journal of the Royal Statistical Society B_. `research · paper · milestone`. [DOI 10.1111/j.2517-6161.1972.tb00899.x](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x)
   Introduces the proportional hazards model for survival data, among the most cited statistics papers ever and central to medical research; it was the work honoured by the first International Prize in Statistics (2017).
3. **Statistical Inference (2nd edition)**. Casella, George; Berger, Roger L., 2002. _Duxbury_. `undergrad · textbook · textbook`
   The standard first-year graduate textbook of mathematical statistics: estimation, sufficiency, likelihood, testing and interval estimation.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
