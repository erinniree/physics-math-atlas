# Significance and hypothesis testing

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Significance and hypothesis testing

_Also known as:_ p-value, t-test, chi-squared test, Neyman-Pearson lemma, false discovery rate

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★☆☆ | 1900 | Pearson, Karl; Gosset, William Sealy; Fisher, Ronald A.; Neyman, Jerzy; Pearson, Egon S. |

**Origin work:** ✅ [On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling](https://doi.org/10.1080/14786440009463897) (Pearson, 1900)

## What it is

Procedures for deciding whether data are consistent with a hypothesis: Pearson's chi-squared test, Student's t-test and Fisher's p-values measure surprise; Neyman and Pearson recast testing as choosing between hypotheses with controlled error rates.

## Why it matters in the big picture

Testing became the gatekeeper of scientific claims in medicine, psychology and physics (the 'five sigma' rule). Its misuse fuelled the replication crisis and a continuing debate about p-values.

## Builds on

- [Central limit theorem](../classical-probability/central-limit-theorem.md) _(Classical probability)_
- [Confidence intervals](confidence-intervals.md)
- [Correlation and regression](correlation-regression.md)
- [Maximum likelihood and Fisher information](maximum-likelihood.md)
- [Normal (Gaussian) distribution](../classical-probability/normal-distribution.md) _(Classical probability)_
- [Statistical inference](statistical-inference.md)

## Leads to

- [Causal inference](causal-inference.md)
- [Confidence intervals](confidence-intervals.md)
- [High-dimensional statistics and statistical learning](high-dimensional-statistics.md)

## MUST read/watch

1. ✅ **On the problem of the most efficient tests of statistical hypotheses**. Neyman, Jerzy; Pearson, Egon S., 1933. _Philosophical Transactions of the Royal Society A_. `research · paper · origin`. [DOI 10.1098/rsta.1933.0009](https://doi.org/10.1098/rsta.1933.0009)
   Introduces the Neyman-Pearson lemma: frames a test as a choice between two hypotheses with controlled error rates (type I and type II) and shows the likelihood ratio gives the most powerful test. This is the backbone of the frequentist testing framework.
2. ✅ **Statistical Methods for Research Workers**. Fisher, Ronald A., 1925. _Oliver and Boyd, Edinburgh_. `undergrad · book · origin`. [link](https://psychclassics.yorku.ca/Fisher/Methods/)
   Fisher's handbook that brought significance tests, p-values, analysis of variance and small-sample methods to working scientists; for decades the most influential statistics book.
3. ✅ **The Probable Error of a Mean**. Student (Gosset, William Sealy), 1908. _Biometrika_. `research · paper · origin`. [DOI 10.2307/2331554](https://doi.org/10.2307/2331554)
   Gosset, a Guinness brewer writing as 'Student', derives the t-distribution for small samples, making it possible to draw conclusions from a handful of measurements; the t-test is still the most used test in science.
4. ✅ **On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling**. Pearson, Karl, 1900. _The London, Edinburgh and Dublin Philosophical Magazine_. `research · paper · origin`. [DOI 10.1080/14786440009463897](https://doi.org/10.1080/14786440009463897)
   Introduces the chi-squared test of goodness of fit, the first general significance test: how surprising are the observed counts if a model were true?
5. **Statistical Inference (2nd edition)**. Casella, George; Berger, Roger L., 2002. _Duxbury_. `undergrad · textbook · textbook`
   The standard first-year graduate textbook of mathematical statistics: estimation, sufficiency, likelihood, testing and interval estimation.

## SHOULD read/watch

1. ✅ **The Design of Experiments**. Fisher, Ronald A., 1935. _Oliver and Boyd, Edinburgh_. `intro · book · origin`
   Introduces randomised experiments and the null hypothesis through the 'lady tasting tea'; randomisation is what lets an experiment establish cause and effect.
2. ✅ **Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing**. Benjamini, Yoav; Hochberg, Yosef, 1995. _Journal of the Royal Statistical Society B_. `research · paper · milestone`. [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
   Introduces the false discovery rate and a simple procedure to control it when testing thousands of hypotheses at once (genomics, imaging).
3. ✅ **Why Most Published Research Findings Are False**. Ioannidis, John P. A., 2005. _PLoS Medicine_. `intro · paper · critique`. [DOI 10.1371/journal.pmed.0020124](https://doi.org/10.1371/journal.pmed.0020124)
   Argues with a simple probability model that low prior odds, small studies and flexible analyses make many 'significant' findings false; a trigger of the replication crisis debate.
4. ✅ **The ASA Statement on p-Values: Context, Process, and Purpose**. Wasserstein, Ronald L.; Lazar, Nicole A., 2016. _The American Statistician_. `intro · paper · critique`. [DOI 10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108)
   The American Statistical Association's official statement on what p-values do and do not mean, a landmark in the controversy over significance testing.
5. **Testing Statistical Hypotheses (3rd edition)**. Lehmann, Erich L.; Romano, Joseph P., 2005. _Springer_. `grad · textbook · textbook`
   The definitive graduate treatise on the Neyman-Pearson theory of testing (first ed. 1959).
6. **The Lady Tasting Tea: How Statistics Revolutionized Science in the Twentieth Century**. Salsburg, David, 2001. _W. H. Freeman_. `popular · popular-book · learning`
   Story-based popular history of 20th-century statistics: Pearson, Gosset, Fisher, Neyman, Kolmogorov, Tukey and others, starting from Fisher's tea-tasting experiment.
7. **The Art of Statistics: Learning from Data**. Spiegelhalter, David, 2019. _Pelican / Basic Books_. `popular · popular-book · learning`
   A clear modern introduction to statistical thinking for the general reader, using real questions (e.g. survival on the Titanic, harmful drugs) to explain estimation, uncertainty and testing.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
