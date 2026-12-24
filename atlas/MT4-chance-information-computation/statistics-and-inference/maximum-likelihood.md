# Maximum likelihood and Fisher information

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Maximum likelihood and Fisher information

_Also known as:_ MLE, likelihood, sufficiency, Fisher information, EM algorithm

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1922 | Fisher, Ronald A.; Rao, C. R.; Cramér, Harald |

**Origin work:** ✅ [On the mathematical foundations of theoretical statistics](https://doi.org/10.1098/rsta.1922.0009) (Fisher, 1922)

## What it is

Estimate unknown parameters by the values that make the observed data most probable. Fisher (1922) showed this is, for large samples, the most efficient method, with precision measured by the 'Fisher information'.

## Why it matters in the big picture

Likelihood is the common language of frequentist and Bayesian statistics and of fitting models in physics and machine learning. Fisher information also links statistics to information theory and geometry (the Cramér-Rao bound).

## Builds on

- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Method of least squares](least-squares.md)
- [Statistical inference](statistical-inference.md)

## Leads to

- [Bayesian inference and its revival](bayesian-inference.md)
- [Relative entropy (Kullback-Leibler divergence)](../information-theory/kl-divergence-relative-entropy.md) _(Information theory)_
- [Significance and hypothesis testing](hypothesis-testing.md)

## MUST read/watch

1. ✅ **On the mathematical foundations of theoretical statistics**. Fisher, Ronald Aylmer, 1922. _Philosophical Transactions of the Royal Society A_. `research · paper · origin`. [DOI 10.1098/rsta.1922.0009](https://doi.org/10.1098/rsta.1922.0009)
   Fisher's founding paper of modern mathematical statistics: introduces maximum likelihood, sufficiency, consistency and efficiency as the criteria for a good estimate. It turned statistics from a bag of tricks into a theory.
2. **Statistical Inference (2nd edition)**. Casella, George; Berger, Roger L., 2002. _Duxbury_. `undergrad · textbook · textbook`
   The standard first-year graduate textbook of mathematical statistics: estimation, sufficiency, likelihood, testing and interval estimation.

## SHOULD read/watch

1. ✅ **Maximum Likelihood from Incomplete Data Via the EM Algorithm**. Dempster, Arthur P.; Laird, Nan M.; Rubin, Donald B., 1977. _Journal of the Royal Statistical Society B_. `research · paper · milestone`. [DOI 10.1111/j.2517-6161.1977.tb01600.x](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x)
   Unifies the expectation-maximisation (EM) algorithm for fitting models with missing or hidden data; a workhorse of statistics and machine learning.
2. **All of Statistics: A Concise Course in Statistical Inference**. Wasserman, Larry, 2004. _Springer_. `undergrad · textbook · textbook`
   A fast-paced tour of all of modern statistics (including bootstrap, Bayesian methods, causal inference and machine-learning ideas) for people with some maths background.
3. ✅ **Computer Age Statistical Inference: Algorithms, Evidence, and Data Science**. Efron, Bradley; Hastie, Trevor, 2016. _Cambridge University Press_. `grad · textbook · survey`. [link](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37)
   A history-minded tour of how statistics evolved from Fisher and Neyman through the bootstrap, empirical Bayes and false discovery rates to machine learning; explains the big ideas behind each era.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
