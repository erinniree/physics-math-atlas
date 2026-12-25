# Statistical inference

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Statistical inference

_Also known as:_ mathematical statistics

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★☆☆ | 1922 | Fisher, Ronald A.; Neyman, Jerzy; Pearson, Egon S.; Laplace, Pierre-Simon |

**Origin work:** ✅ [On the mathematical foundations of theoretical statistics](https://doi.org/10.1098/rsta.1922.0009) (Fisher, 1922)

## What it is

Drawing conclusions about a whole population or a hidden mechanism from limited, noisy data, with a statement of how uncertain the conclusion is. Its main tools are estimation, testing and interval estimation, in frequentist or Bayesian versions.

## Why it matters in the big picture

Statistics is how every empirical science turns data into knowledge, from clinical trials to the Higgs discovery. Fisher, Neyman and Pearson made it a mathematical discipline in the 1920s and 1930s; the computer then transformed it again.

## Builds on

- [Central limit theorem](../classical-probability/central-limit-theorem.md) _(Classical probability)_
- [Compressed sensing](../../MT3-change-continuity/fourier-and-harmonic-analysis/compressed-sensing.md) _(Fourier and harmonic analysis, Change and continuity)_
- [Expected value](../classical-probability/expected-value.md) _(Classical probability)_
- [Interpretations of probability (frequency vs degree of belief)](../classical-probability/interpretations-of-probability.md) _(Classical probability)_
- [Law of large numbers](../classical-probability/law-of-large-numbers.md) _(Classical probability)_
- [Martingales](../measure-theoretic-probability/martingales.md) _(Modern probability theory)_
- [Maximum entropy principle](../information-theory/maximum-entropy-principle.md) _(Information theory)_
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Singular value decomposition (SVD)](../../MT1-number-structure-proof/linear-algebra/singular-value-decomposition.md) _(Linear algebra, Number, structure and proof)_
- [The Pascal-Fermat theory of chance and expected value](../../MT0-origins/premodern-mathematics/pascal-fermat-probability.md) _(Mathematics before 1700, Origins: ancient to early-modern)_

## Leads to

- [Bayesian inference and its revival](bayesian-inference.md)
- [Bootstrap resampling](bootstrap.md)
- [Causal inference](causal-inference.md)
- [Computational and data-driven materials discovery](../../MT6-energy-heat-many-bodies/soft-matter-and-materials/computational-materials-discovery.md) _(Soft matter and materials, Energy, heat and many bodies)_
- [Confidence intervals](confidence-intervals.md)
- [Falsifiability](../../MT9-big-picture/philosophy-and-method/falsifiability.md) _(Philosophy, method and how the fields work, The big picture: unifications, open problems and method)_
- [Maximum likelihood and Fisher information](maximum-likelihood.md)
- [Significance and hypothesis testing](hypothesis-testing.md)

## MUST read/watch

1. ✅ **On the mathematical foundations of theoretical statistics**. Fisher, Ronald Aylmer, 1922. _Philosophical Transactions of the Royal Society A_. `research · paper · origin`. [DOI 10.1098/rsta.1922.0009](https://doi.org/10.1098/rsta.1922.0009)
   Fisher's founding paper of modern mathematical statistics: introduces maximum likelihood, sufficiency, consistency and efficiency as the criteria for a good estimate. It turned statistics from a bag of tricks into a theory.
2. **Statistical Inference (2nd edition)**. Casella, George; Berger, Roger L., 2002. _Duxbury_. `undergrad · textbook · textbook`
   The standard first-year graduate textbook of mathematical statistics: estimation, sufficiency, likelihood, testing and interval estimation.
3. **All of Statistics: A Concise Course in Statistical Inference**. Wasserman, Larry, 2004. _Springer_. `undergrad · textbook · textbook`
   A fast-paced tour of all of modern statistics (including bootstrap, Bayesian methods, causal inference and machine-learning ideas) for people with some maths background.

## SHOULD read/watch

1. ✅ **Computer Age Statistical Inference: Algorithms, Evidence, and Data Science**. Efron, Bradley; Hastie, Trevor, 2016. _Cambridge University Press_. `grad · textbook · survey`. [link](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37)
   A history-minded tour of how statistics evolved from Fisher and Neyman through the bootstrap, empirical Bayes and false discovery rates to machine learning; explains the big ideas behind each era.
2. ✅ **The Future of Data Analysis**. Tukey, John W., 1962. _The Annals of Mathematical Statistics_. `research · paper · critique`. [DOI 10.1214/aoms/1177704711](https://doi.org/10.1214/aoms/1177704711)
   Tukey's manifesto that statistics should be an empirical science of data analysis rather than pure mathematics; it prefigures exploratory data analysis and data science.
3. ✅ **Statistical Modeling: The Two Cultures**. Breiman, Leo, 2001. _Statistical Science_. `intro · paper · critique`. [DOI 10.1214/ss/1009213726](https://doi.org/10.1214/ss/1009213726)
   Contrasts the classical 'data model' culture with the 'algorithmic' prediction culture of machine learning and urges statisticians to embrace the latter; a much-debated manifesto.
4. ✅ **Statistical Methods for Research Workers**. Fisher, Ronald A., 1925. _Oliver and Boyd, Edinburgh_. `undergrad · book · origin`. [link](https://psychclassics.yorku.ca/Fisher/Methods/)
   Fisher's handbook that brought significance tests, p-values, analysis of variance and small-sample methods to working scientists; for decades the most influential statistics book.
5. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
6. ✅ **Compressed sensing**. Donoho, David L., 2006. _IEEE Transactions on Information Theory 52(4), 1289-1306_. `research · paper · origin`. [DOI 10.1109/tit.2006.871582](https://doi.org/10.1109/tit.2006.871582)
   Names and develops compressed sensing: signals compressible in a known basis can be captured with far fewer non-adaptive measurements than pixels; with Candès-Romberg-Tao it founded the field (Donoho received the 2018 Shaw Prize).
7. ✅ **Probability Theory: The Logic of Science**. Jaynes, Edwin T., 2003. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511790423](https://doi.org/10.1017/cbo9780511790423) · ISBN [9780521592710](https://openlibrary.org/isbn/9780521592710)
   Jaynes's passionate case that probability is extended logic: derives the rules from Cox's theorem and develops Bayesian inference and maximum entropy; famous and opinionated.
8. 🔗 **Theoria motus corporum coelestium in sectionibus conicis solem ambientium**. Gauss, Carl Friedrich, 1809. _Perthes and Besser, Hamburg_. `research · historical-text · origin`. [link](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ)
   Gauss's work on planetary orbits in which he justified the method of least squares and used systematic elimination to solve its equations, the source of the name Gaussian elimination.
9. **The Lady Tasting Tea: How Statistics Revolutionized Science in the Twentieth Century**. Salsburg, David, 2001. _W. H. Freeman_. `popular · popular-book · learning`
   Story-based popular history of 20th-century statistics: Pearson, Gosset, Fisher, Neyman, Kolmogorov, Tukey and others, starting from Fisher's tea-tasting experiment.
10. **The Art of Statistics: Learning from Data**. Spiegelhalter, David, 2019. _Pelican / Basic Books_. `popular · popular-book · learning`
   A clear modern introduction to statistical thinking for the general reader, using real questions (e.g. survival on the Titanic, harmful drugs) to explain estimation, uncertainty and testing.
11. ✅ **The Probable Error of a Mean**. Student (Gosset, William Sealy), 1908. _Biometrika_. `research · paper · origin`. [DOI 10.2307/2331554](https://doi.org/10.2307/2331554)
   Gosset, a Guinness brewer writing as 'Student', derives the t-distribution for small samples, making it possible to draw conclusions from a handful of measurements; the t-test is still the most used test in science.
12. 🔗 **Introduction to Probability (2nd edition)**. Blitzstein, Joseph K.; Hwang, Jessica, 2019. _Chapman and Hall/CRC (free online edition)_. `undergrad · textbook · textbook`. [link](http://probabilitybook.net)
   The textbook for Harvard's popular Stat 110 course, with free lecture videos and a free book; builds strong probabilistic intuition through stories.
13. ✅ **18.05 Introduction to Probability and Statistics (Spring 2022)**. Orloff, Jeremy; Bloom, Jonathan, 2022. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)
   A gentle first course in probability and both frequentist and Bayesian statistics, with class slides and problem sets. Gives the language of chance used from quantum mechanics to data science.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **How Not to Be Wrong: The Power of Mathematical Thinking**. Ellenberg, Jordan, 2014. _Penguin Press_. `popular · popular-book · learning`. [link](https://archive.org/details/hownottobewrongp0000elle_e9m3) · ISBN [9780143127536](https://openlibrary.org/isbn/9780143127536)

</details>

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
