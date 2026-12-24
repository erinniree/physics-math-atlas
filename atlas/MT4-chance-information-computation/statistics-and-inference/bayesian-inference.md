# Bayesian inference and its revival

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Bayesian inference and its revival

_Also known as:_ Bayesian statistics, inverse probability, posterior distribution

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★☆☆ | 1774 | Bayes, Thomas; Laplace, Pierre-Simon; Jeffreys, Harold; de Finetti, Bruno; Savage, Leonard J.; Jaynes, Edwin T. |

**Origin work:** ✅ [Théorie analytique des probabilités](https://archive.org/details/thorieanalytiqu01laplgoog) (Laplace, 1812)

## What it is

Treat unknown quantities as uncertain, describe beliefs with probabilities, and update them with data using Bayes' theorem to get a posterior distribution. Laplace used it widely; it fell from favour in the 20th century and returned once computers made it practical.

## Why it matters in the big picture

The Bayesian revival after 1990, powered by MCMC, transformed fields from genetics to cosmology and underlies much of machine learning. It offers a unified logic of learning but requires choosing prior beliefs, the source of long controversy.

## Builds on

- [Bayes' theorem](../classical-probability/bayes-theorem.md) _(Classical probability)_
- [Conditional probability and independence](../classical-probability/conditional-probability.md) _(Classical probability)_
- [Interpretations of probability (frequency vs degree of belief)](../classical-probability/interpretations-of-probability.md) _(Classical probability)_
- [Markov chain Monte Carlo (MCMC)](../stochastic-processes/markov-chain-monte-carlo.md) _(Random processes)_
- [Maximum likelihood and Fisher information](maximum-likelihood.md)
- [Relative entropy (Kullback-Leibler divergence)](../information-theory/kl-divergence-relative-entropy.md) _(Information theory)_
- [Statistical inference](statistical-inference.md)

## Leads to

- [Causal inference](causal-inference.md)
- [Markov chain Monte Carlo (MCMC)](../stochastic-processes/markov-chain-monte-carlo.md) _(Random processes)_
- [Maximum entropy principle](../information-theory/maximum-entropy-principle.md) _(Information theory)_

## MUST read/watch

1. ✅ **Bayesian Data Analysis (3rd edition)**. Gelman, Andrew; Carlin, John B.; Stern, Hal S. et al., 2013. _Chapman and Hall/CRC_. `grad · textbook · textbook`. [link](https://sites.stat.columbia.edu/gelman/book/) · ISBN [9781439840955](https://openlibrary.org/isbn/9781439840955)
   The standard textbook of applied Bayesian statistics: building hierarchical models, computing posteriors with MCMC, and checking models against data. Free PDF for non-commercial use.
2. ✅ **An essay towards solving a problem in the doctrine of chances**. Bayes, Thomas, 1763. _Philosophical Transactions of the Royal Society_. `research · historical-text · origin`. [DOI 10.1098/rstl.1763.0053](https://doi.org/10.1098/rstl.1763.0053)
   Published posthumously by Richard Price: Bayes works out how to infer the unknown chance of an event from observed outcomes, the first use of what we now call Bayes' theorem to learn from data.
3. ✅ **Probability Theory: The Logic of Science**. Jaynes, Edwin T., 2003. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511790423](https://doi.org/10.1017/cbo9780511790423) · ISBN [9780521592710](https://openlibrary.org/isbn/9780521592710)
   Jaynes's passionate case that probability is extended logic: derives the rules from Cox's theorem and develops Bayesian inference and maximum entropy; famous and opinionated.
4. **Statistical Rethinking: A Bayesian Course with Examples in R and Stan (2nd edition)**. McElreath, Richard, 2020. _Chapman and Hall/CRC_. `undergrad · textbook · textbook`
   A friendly, widely loved Bayesian course for scientists that integrates causal diagrams; with free recorded lectures on YouTube.

## SHOULD read/watch

1. ✅ **Théorie analytique des probabilités**. Laplace, Pierre-Simon, 1812. _Courcier, Paris_. `research · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu01laplgoog)
   Laplace's great synthesis of probability: generating functions, the general central limit theorem, inverse (Bayesian) probability, and least squares justified by probability. It defined the field for a century.
2. ✅ **Sampling-Based Approaches to Calculating Marginal Densities**. Gelfand, Alan E.; Smith, Adrian F. M., 1990. _Journal of the American Statistical Association_. `research · paper · milestone`. [DOI 10.1080/01621459.1990.10476213](https://doi.org/10.1080/01621459.1990.10476213)
   Showed statisticians that Gibbs sampling can compute Bayesian answers for realistic models, sparking the MCMC revolution and the Bayesian revival of the 1990s.
3. ✅ **Probability, Frequency and Reasonable Expectation**. Cox, Richard T., 1946. _American Journal of Physics_. `research · paper · origin`. [DOI 10.1119/1.1990764](https://doi.org/10.1119/1.1990764)
   Cox's theorem: any consistent way of grading plausibility must obey the rules of probability, a key argument for the Bayesian view of probability as logic.
4. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
5. ✅ **Computer Age Statistical Inference: Algorithms, Evidence, and Data Science**. Efron, Bradley; Hastie, Trevor, 2016. _Cambridge University Press_. `grad · textbook · survey`. [link](https://www.cambridge.org/core/books/computer-age-statistical-inference/E32C1911ED937D75CE159BBD21684D37)
   A history-minded tour of how statistics evolved from Fisher and Neyman through the bootstrap, empirical Bayes and false discovery rates to machine learning; explains the big ideas behind each era.
6. **All of Statistics: A Concise Course in Statistical Inference**. Wasserman, Larry, 2004. _Springer_. `undergrad · textbook · textbook`
   A fast-paced tour of all of modern statistics (including bootstrap, Bayesian methods, causal inference and machine-learning ideas) for people with some maths background.
7. **The Theory That Would Not Die: How Bayes' Rule Cracked the Enigma Code, Hunted Down Russian Submarines, and Emerged Triumphant from Two Centuries of Controversy**. McGrayne, Sharon Bertsch, 2011. _Yale University Press_. `popular · popular-book · learning`. ISBN [9780300169690](https://openlibrary.org/isbn/9780300169690)
   Popular history of Bayes' rule: its invention, its banishment by 20th-century statisticians, its secret wartime uses and its computer-age comeback.
8. **The Art of Statistics: Learning from Data**. Spiegelhalter, David, 2019. _Pelican / Basic Books_. `popular · popular-book · learning`
   A clear modern introduction to statistical thinking for the general reader, using real questions (e.g. survival on the Titanic, harmful drugs) to explain estimation, uncertainty and testing.
9. ✅ **MIT 6.041SC Probabilistic Systems Analysis and Applied Probability (OCW Scholar)**. Tsitsiklis, John N., 2013. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/)
   Complete free MIT course with lectures by Tsitsiklis plus worked recitation videos; follows Bertsekas and Tsitsiklis's Introduction to Probability.
10. **Essai philosophique sur les probabilités (A Philosophical Essay on Probabilities)**. Laplace, Pierre-Simon, 1814. _Courcier, Paris_. `popular · historical-text · origin`
   Laplace's non-technical essay: probability is 'common sense reduced to calculation', with the famous all-knowing 'demon' of determinism and the classical view of probability as degree of ignorance.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
