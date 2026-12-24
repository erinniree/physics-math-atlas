# Classical probability

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Classical probability

From dice problems discussed by Pascal and Fermat to the law of large numbers, the bell curve and Bayes' rule for updating beliefs. The first mathematics of chance.

8 concepts · 16 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_law_of_large_numbers["Law of large numbers"]
  c_central_limit_theorem["Central limit theorem"]
  c_classical_probability_foundations["Classical probability counting equally li…"]
  c_expected_value["Expected value"]
  c_normal_distribution["Normal Gaussian distribution"]
  c_conditional_probability["Conditional probability and independence"]
  c_interpretations_of_probability["Interpretations of probability frequency…"]
  c_bayes_theorem["Bayes’ theorem"]
  c_bayesian_inference(["Bayesian inference and its revival"])
  c_brownian_motion(["Brownian motion Wiener process"])
  c_calculus(["Calculus differential and integral"])
  c_hypothesis_testing(["Significance and hypothesis testi…"])
  c_large_deviations(["Large deviations"])
  c_markov_chains(["Markov chains"])
  c_martingales(["Martingales"])
  c_monte_carlo_method(["Monte Carlo simulation Metropolis…"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_random_walk(["Random walk"])
  c_shannon_entropy(["Shannon entropy information conte…"])
  c_statistical_inference(["Statistical inference"])
  c_bayes_theorem --> c_interpretations_of_probability
  c_classical_probability_foundations --> c_conditional_probability
  c_classical_probability_foundations --> c_expected_value
  c_classical_probability_foundations --> c_interpretations_of_probability
  c_classical_probability_foundations --> c_law_of_large_numbers
  c_conditional_probability --> c_bayes_theorem
  c_expected_value --> c_law_of_large_numbers
  c_expected_value --> c_normal_distribution
  c_law_of_large_numbers --> c_central_limit_theorem
  c_normal_distribution --> c_central_limit_theorem
  c_bayes_theorem --> c_bayesian_inference
  c_calculus --> c_normal_distribution
  c_central_limit_theorem --> c_brownian_motion
  c_central_limit_theorem --> c_hypothesis_testing
  c_central_limit_theorem --> c_large_deviations
  c_central_limit_theorem --> c_statistical_inference
  c_classical_probability_foundations --> c_probability_theory
  c_classical_probability_foundations --> c_random_walk
  c_classical_probability_foundations --> c_shannon_entropy
  c_conditional_probability --> c_bayesian_inference
  c_conditional_probability --> c_markov_chains
  c_conditional_probability --> c_martingales
  c_expected_value --> c_martingales
  c_expected_value --> c_monte_carlo_method
  c_expected_value --> c_shannon_entropy
  c_expected_value --> c_statistical_inference
  c_interpretations_of_probability --> c_bayesian_inference
  c_interpretations_of_probability --> c_statistical_inference
  c_law_of_large_numbers --> c_large_deviations
  c_law_of_large_numbers --> c_markov_chains
  c_law_of_large_numbers --> c_monte_carlo_method
  c_law_of_large_numbers --> c_probability_theory
  c_law_of_large_numbers --> c_random_walk
  c_law_of_large_numbers --> c_statistical_inference
  c_normal_distribution --> c_brownian_motion
  c_normal_distribution --> c_hypothesis_testing
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_bayes_theorem,c_central_limit_theorem,c_classical_probability_foundations,c_conditional_probability,c_expected_value,c_interpretations_of_probability,c_law_of_large_numbers,c_normal_distribution here
  class c_bayesian_inference,c_brownian_motion,c_calculus,c_hypothesis_testing,c_large_deviations,c_markov_chains,c_martingales,c_monte_carlo_method,c_probability_theory,c_random_walk,c_shannon_entropy,c_statistical_inference ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | Essai philosophique sur les probabilités (A Philosophical Essay on Probabilities) — Laplace | 1814 | popular | historical-text | [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md) |
| 2 | ✅ [Bayes theorem, the geometry of changing beliefs](https://www.3blue1brown.com/lessons/bayes-theorem) — Sanderson | 2019 | popular | video | [Bayes' theorem](bayes-theorem.md) |
| 3 | ✅ [But what is the Central Limit Theorem?](https://www.3blue1brown.com/lessons/clt) — Sanderson | 2023 | popular | video | [Normal (Gaussian) distribution](normal-distribution.md), [Central limit theorem](central-limit-theorem.md) |
| 4 | Correspondence between Pascal and Fermat on the problem of points — Pascal and Fermat | 1654 | intro | historical-text | [Classical probability (counting equally likely cases)](classical-probability-foundations.md), [Expected value](expected-value.md) |
| 5 | ✅ [De ratiociniis in ludo aleae (On Reasoning in Games of Chance)](https://web.universiteitleiden.nl/fsw/verduin/stathist/huygens/factfigs.htm) — Huygens | 1657 | intro | historical-text | [Classical probability (counting equally likely cases)](classical-probability-foundations.md), [Expected value](expected-value.md) |
| 6 | 🔒 [Liber de ludo aleae (The Book on Games of Chance)](https://press.princeton.edu/isbn/9780691607085) — Cardano | 1663 | intro | historical-text | [Classical probability (counting equally likely cases)](classical-probability-foundations.md) |
| 7 | The Emergence of Probability — Hacking | 1975 | intro | book | [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md) |
| 8 | [Ars Conjectandi (The Art of Conjecturing)](https://openlibrary.org/isbn/9780801882357) — Bernoulli | 1713 | undergrad | historical-text | [Law of large numbers](law-of-large-numbers.md) |
| 9 | ✅ [The Doctrine of Chances: or, A Method of Calculating the Probability of Events in Play](https://archive.org/details/b30412390) — de Moivre | 1718 | undergrad | historical-text | [Normal (Gaussian) distribution](normal-distribution.md), [Central limit theorem](central-limit-theorem.md) |
| 10 | ✅ [Statistics 110: Probability (Harvard), lecture videos and handouts](https://stat110.hsites.harvard.edu/) — Blitzstein | 2013 | undergrad | course | [Conditional probability and independence](conditional-probability.md) |
| 11 | 🔗 [Introduction to Probability (2nd edition)](http://probabilitybook.net) — Blitzstein and Hwang | 2019 | undergrad | textbook | [Classical probability (counting equally likely cases)](classical-probability-foundations.md), [Expected value](expected-value.md), [Law of large numbers](law-of-large-numbers.md) |
| 12 | ✅ [Probability: Theory and Examples (5th edition)](https://sites.math.duke.edu/~rtd/PTE/pte.html) — Durrett | 2019 | grad | textbook | [Law of large numbers](law-of-large-numbers.md), [Central limit theorem](central-limit-theorem.md) |
| 13 | ✅ [An essay towards solving a problem in the doctrine of chances](https://doi.org/10.1098/rstl.1763.0053) — Bayes | 1763 | research | historical-text | [Bayes' theorem](bayes-theorem.md) |
| 14 | 🔗 [Theoria motus corporum coelestium in sectionibus conicis solem ambientium](https://www.deutsche-digitale-bibliothek.de/item/E7SLYTM4YCZMDOJWNL3BGN23Y34JGYXJ) — Gauss | 1809 | research | historical-text | [Normal (Gaussian) distribution](normal-distribution.md) |
| 15 | ✅ [Théorie analytique des probabilités](https://archive.org/details/thorieanalytiqu01laplgoog) — Laplace | 1812 | research | historical-text | [Central limit theorem](central-limit-theorem.md) |
| 16 | ✅ [Probability, Frequency and Reasonable Expectation](https://doi.org/10.1119/1.1990764) — Cox | 1946 | research | paper | [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Classical probability (counting equally likely cases)](classical-probability-foundations.md) | framework | 1654 | ★☆☆☆☆ | settled | 4 | 7 |
| [Expected value](expected-value.md) | structure | 1657 | ★☆☆☆☆ | settled | 3 | 3 |
| [Law of large numbers](law-of-large-numbers.md) | theorem | 1713 | ★★☆☆☆ | settled | 3 | 3 |
| [Conditional probability and independence](conditional-probability.md) | structure | 1718 | ★☆☆☆☆ | settled | 2 | 2 |
| [Normal (Gaussian) distribution](normal-distribution.md) | structure | 1738 | ★★☆☆☆ | settled | 3 | 3 |
| [Bayes' theorem](bayes-theorem.md) | theorem | 1763 | ★☆☆☆☆ | settled | 3 | 4 |
| [Central limit theorem](central-limit-theorem.md) | theorem | 1810 | ★★☆☆☆ | settled | 4 | 6 |
| [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md) | framework | 1814 | ★★☆☆☆ | active-research | 3 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
