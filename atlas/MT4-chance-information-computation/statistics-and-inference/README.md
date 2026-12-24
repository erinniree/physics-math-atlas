# Statistics and inference

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Statistics and inference

How to learn from data: least squares, estimation, hypothesis tests, Bayesian reasoning, the bootstrap and causal inference. The bridge from probability to real evidence.

10 concepts · 25 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_statistical_inference["Statistical inference"]
  c_bayesian_inference["Bayesian inference and its revival"]
  c_hypothesis_testing["Significance and hypothesis testing"]
  c_causal_inference["Causal inference"]
  c_high_dimensional_statistics["High-dimensional statistics and statistic…"]
  c_least_squares["Method of least squares"]
  c_maximum_likelihood["Maximum likelihood and Fisher information"]
  c_confidence_intervals["Confidence intervals"]
  c_correlation_regression["Correlation and regression"]
  c_bootstrap["Bootstrap resampling"]
  c_bayes_theorem(["Bayes’ theorem"])
  c_calculus(["Calculus differential and integral"])
  c_central_limit_theorem(["Central limit theorem"])
  c_compressed_sensing(["Compressed sensing"])
  c_conditional_probability(["Conditional probability and indep…"])
  c_interpretations_of_probability(["Interpretations of probability fr…"])
  c_kl_divergence_relative_entropy(["Relative entropy Kullback-Leibler…"])
  c_linear_algebra(["Linear algebra"])
  c_markov_chain_monte_carlo(["Markov chain Monte Carlo MCMC"])
  c_maximum_entropy_principle(["Maximum entropy principle"])
  c_monte_carlo_method(["Monte Carlo simulation Metropolis…"])
  c_normal_distribution(["Normal Gaussian distribution"])
  c_bayesian_inference --> c_causal_inference
  c_bootstrap --> c_high_dimensional_statistics
  c_causal_inference --> c_high_dimensional_statistics
  c_confidence_intervals --> c_bootstrap
  c_confidence_intervals --> c_hypothesis_testing
  c_correlation_regression --> c_causal_inference
  c_correlation_regression --> c_high_dimensional_statistics
  c_correlation_regression --> c_hypothesis_testing
  c_hypothesis_testing --> c_causal_inference
  c_hypothesis_testing --> c_confidence_intervals
  c_hypothesis_testing --> c_high_dimensional_statistics
  c_least_squares --> c_correlation_regression
  c_least_squares --> c_maximum_likelihood
  c_maximum_likelihood --> c_bayesian_inference
  c_maximum_likelihood --> c_hypothesis_testing
  c_statistical_inference --> c_bayesian_inference
  c_statistical_inference --> c_bootstrap
  c_statistical_inference --> c_causal_inference
  c_statistical_inference --> c_confidence_intervals
  c_statistical_inference --> c_hypothesis_testing
  c_statistical_inference --> c_maximum_likelihood
  c_bayes_theorem --> c_bayesian_inference
  c_bayesian_inference --> c_markov_chain_monte_carlo
  c_bayesian_inference --> c_maximum_entropy_principle
  c_calculus --> c_least_squares
  c_calculus --> c_maximum_likelihood
  c_central_limit_theorem --> c_confidence_intervals
  c_central_limit_theorem --> c_hypothesis_testing
  c_central_limit_theorem --> c_statistical_inference
  c_compressed_sensing --> c_statistical_inference
  c_conditional_probability --> c_bayesian_inference
  c_conditional_probability --> c_causal_inference
  c_interpretations_of_probability --> c_bayesian_inference
  c_interpretations_of_probability --> c_statistical_inference
  c_kl_divergence_relative_entropy --> c_bayesian_inference
  c_linear_algebra --> c_high_dimensional_statistics
  c_linear_algebra --> c_least_squares
  c_markov_chain_monte_carlo --> c_bayesian_inference
  c_maximum_entropy_principle --> c_statistical_inference
  c_maximum_likelihood --> c_kl_divergence_relative_entropy
  c_monte_carlo_method --> c_bootstrap
  c_monte_carlo_method --> c_statistical_inference
  c_normal_distribution --> c_correlation_regression
  c_normal_distribution --> c_hypothesis_testing
  c_normal_distribution --> c_least_squares
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_bayesian_inference,c_bootstrap,c_causal_inference,c_confidence_intervals,c_correlation_regression,c_high_dimensional_statistics,c_hypothesis_testing,c_least_squares,c_maximum_likelihood,c_statistical_inference here
  class c_bayes_theorem,c_calculus,c_central_limit_theorem,c_compressed_sensing,c_conditional_probability,c_interpretations_of_probability,c_kl_divergence_relative_entropy,c_linear_algebra,c_markov_chain_monte_carlo,c_maximum_entropy_principle,c_monte_carlo_method,c_normal_distribution ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | The History of Statistics: The Measurement of Uncertainty before 1900 — Stigler | 1986 | intro | book | [Method of least squares](least-squares.md), [Correlation and regression](correlation-regression.md) |
| 2 | 🔗 [Nouvelles méthodes pour la détermination des orbites des comètes (appendix: Sur la méthode des moindres quarrés)](https://www.york.ac.uk/depts/maths/histstat/legendre2.pdf) — Legendre | 1805 | undergrad | historical-text | [Method of least squares](least-squares.md) |
| 3 | ✅ [Statistical Methods for Research Workers](https://psychclassics.yorku.ca/Fisher/Methods/) — Fisher | 1925 | undergrad | book | [Significance and hypothesis testing](hypothesis-testing.md) |
| 4 | Statistical Inference (2nd edition) — Casella and Berger | 2002 | undergrad | textbook | [Significance and hypothesis testing](hypothesis-testing.md), [Maximum likelihood and Fisher information](maximum-likelihood.md), [Statistical inference](statistical-inference.md) |
| 5 | All of Statistics: A Concise Course in Statistical Inference — Wasserman | 2004 | undergrad | textbook | [Statistical inference](statistical-inference.md) |
| 6 | Statistical Rethinking: A Bayesian Course with Examples in R and Stan (2nd edition) — McElreath | 2020 | undergrad | textbook | [Bayesian inference and its revival](bayesian-inference.md) |
| 7 | ✅ [Probability Theory: The Logic of Science](https://doi.org/10.1017/CBO9780511790423) — Jaynes | 2003 | grad | textbook | [Bayesian inference and its revival](bayesian-inference.md) |
| 8 | 🔗 [Causality: Models, Reasoning, and Inference (2nd edition)](https://bayes.cs.ucla.edu/BOOK-2K/index.html) — Pearl | 2009 | grad | textbook | [Causal inference](causal-inference.md) |
| 9 | ✅ [The Elements of Statistical Learning (2nd edition)](https://web.stanford.edu/~hastie/ElemStatLearn/) — Hastie et al. | 2009 | grad | textbook | [Correlation and regression](correlation-regression.md), [High-dimensional statistics and statistical learning](high-dimensional-statistics.md) |
| 10 | ✅ [Bayesian Data Analysis (3rd edition)](https://sites.stat.columbia.edu/gelman/book/) — Gelman et al. | 2013 | grad | textbook | [Bayesian inference and its revival](bayesian-inference.md) |
| 11 | ✅ [Computer Age Statistical Inference: Algorithms, Evidence, and Data Science](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37) — Efron and Hastie | 2016 | grad | textbook | [Bootstrap resampling](bootstrap.md) |
| 12 | ✅ [Causal Inference: What If](https://miguelhernan.org/whatifbook) — Hernán and Robins | 2020 | grad | textbook | [Causal inference](causal-inference.md) |
| 13 | ✅ [An essay towards solving a problem in the doctrine of chances](https://doi.org/10.1098/rstl.1763.0053) — Bayes | 1763 | research | historical-text | [Bayesian inference and its revival](bayesian-inference.md) |
| 14 | 🔗 [Theoria motus corporum coelestium in sectionibus conicis solem ambientium](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ) — Gauss | 1809 | research | historical-text | [Method of least squares](least-squares.md) |
| 15 | ✅ [Regression Towards Mediocrity in Hereditary Stature](https://doi.org/10.2307/2841583) — Galton | 1886 | research | paper | [Correlation and regression](correlation-regression.md) |
| 16 | ✅ [On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling](https://doi.org/10.1080/14786440009463897) — Pearson | 1900 | research | paper | [Significance and hypothesis testing](hypothesis-testing.md) |
| 17 | ✅ [The Probable Error of a Mean](https://doi.org/10.2307/2331554) — Student (Gosset | 1908 | research | paper | [Significance and hypothesis testing](hypothesis-testing.md) |
| 18 | ✅ [On the mathematical foundations of theoretical statistics](https://doi.org/10.1098/rsta.1922.0009) — Fisher | 1922 | research | paper | [Maximum likelihood and Fisher information](maximum-likelihood.md), [Statistical inference](statistical-inference.md) |
| 19 | ✅ [On the problem of the most efficient tests of statistical hypotheses](https://doi.org/10.1098/rsta.1933.0009) — Neyman and Pearson | 1933 | research | paper | [Significance and hypothesis testing](hypothesis-testing.md) |
| 20 | ✅ [Outline of a Theory of Statistical Estimation Based on the Classical Theory of Probability](https://doi.org/10.1098/rsta.1937.0005) — Neyman | 1937 | research | paper | [Confidence intervals](confidence-intervals.md) |
| 21 | ✅ [Estimating causal effects of treatments in randomized and nonrandomized studies](https://doi.org/10.1037/h0037350) — Rubin | 1974 | research | paper | [Causal inference](causal-inference.md) |
| 22 | ✅ [Bootstrap Methods: Another Look at the Jackknife](https://doi.org/10.1214/aos/1176344552) — Efron | 1979 | research | paper | [Bootstrap resampling](bootstrap.md) |
| 23 | ✅ [Causal Diagrams for Empirical Research](https://doi.org/10.1093/biomet/82.4.669) — Pearl | 1995 | research | paper | [Causal inference](causal-inference.md) |
| 24 | ✅ [Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) — Benjamini and Hochberg | 1995 | research | paper | [High-dimensional statistics and statistical learning](high-dimensional-statistics.md) |
| 25 | ✅ [Regression Shrinkage and Selection Via the Lasso](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) — Tibshirani | 1996 | research | paper | [High-dimensional statistics and statistical learning](high-dimensional-statistics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Bayesian inference and its revival](bayesian-inference.md) | framework | 1774 | ★★★☆☆ | active-research | 4 | 10 |
| [Method of least squares](least-squares.md) | technique | 1805 | ★★☆☆☆ | settled | 3 | 6 |
| [Correlation and regression](correlation-regression.md) | technique | 1886 | ★★☆☆☆ | settled | 3 | 3 |
| [Significance and hypothesis testing](hypothesis-testing.md) | framework | 1900 | ★★★☆☆ | active-research | 5 | 7 |
| [Maximum likelihood and Fisher information](maximum-likelihood.md) | technique | 1922 | ★★★☆☆ | settled | 2 | 3 |
| [Statistical inference](statistical-inference.md) | framework | 1922 | ★★★☆☆ | settled | 3 | 13 |
| [Confidence intervals](confidence-intervals.md) | technique | 1937 | ★★★☆☆ | settled | 2 | 2 |
| [Causal inference](causal-inference.md) | framework | 1974 | ★★★☆☆ | active-research | 4 | 5 |
| [Bootstrap resampling](bootstrap.md) | technique | 1979 | ★★★☆☆ | settled | 2 | 2 |
| [High-dimensional statistics and statistical learning](high-dimensional-statistics.md) | framework | 1996 | ★★★★☆ | active-research | 3 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
