# Bootstrap resampling

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Bootstrap resampling

_Also known as:_ resampling, jackknife

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1979 | Efron, Bradley; Tukey, John W.; Quenouille, Maurice |

**Origin work:** ✅ [Bootstrap Methods: Another Look at the Jackknife](https://doi.org/10.1214/aos/1176344552) (Efron, 1979)

## What it is

Estimate how uncertain a statistic is by repeatedly resampling the observed data with replacement, recomputing the statistic each time, and looking at the spread. Efron introduced it in 1979.

## Why it matters in the big picture

It replaced hard formulas with computing power and works for almost any statistic, symbolising the shift to computer-age statistics. Efron received the International Prize in Statistics (announced 2018) for it.

## Builds on

- [Confidence intervals](confidence-intervals.md)
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Statistical inference](statistical-inference.md)

## Leads to

- [High-dimensional statistics and statistical learning](high-dimensional-statistics.md)

## MUST read/watch

1. ✅ **Bootstrap Methods: Another Look at the Jackknife**. Efron, Bradley, 1979. _The Annals of Statistics_. `research · paper · origin`. [DOI 10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
   Introduces the bootstrap: estimate the uncertainty of any statistic by resampling your own data with replacement many times on a computer. It replaced difficult formulas with computation and won Efron the International Prize in Statistics (announced 2018).
2. ✅ **Computer Age Statistical Inference: Algorithms, Evidence, and Data Science**. Efron, Bradley; Hastie, Trevor, 2016. _Cambridge University Press_. `grad · textbook · survey`. [link](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37)
   A history-minded tour of how statistics evolved from Fisher and Neyman through the bootstrap, empirical Bayes and false discovery rates to machine learning; explains the big ideas behind each era.

## SHOULD read/watch

1. **All of Statistics: A Concise Course in Statistical Inference**. Wasserman, Larry, 2004. _Springer_. `undergrad · textbook · textbook`
   A fast-paced tour of all of modern statistics (including bootstrap, Bayesian methods, causal inference and machine-learning ideas) for people with some maths background.
2. ✅ **The Elements of Statistical Learning (2nd edition)**. Hastie, Trevor; Tibshirani, Robert; Friedman, Jerome, 2009. _Springer_. `grad · textbook · textbook`. [link](https://web.stanford.edu/~hastie/ElemStatLearn/) · [DOI 10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) · ISBN [9780387848570](https://openlibrary.org/isbn/9780387848570)
   The standard reference on statistical learning: regression, classification, the lasso, trees, boosting, kernels and model assessment, written by statisticians who invented several of these methods; the PDF is free from the authors.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
