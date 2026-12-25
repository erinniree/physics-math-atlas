# Causal inference

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Statistics and inference](README.md) › Causal inference

_Also known as:_ potential outcomes, Rubin causal model, causal diagrams, do-calculus, randomised controlled trial

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★☆☆ | 1974 | Fisher, Ronald A.; Rubin, Donald B.; Pearl, Judea; Robins, James M.; Imbens, Guido W. |

**Origin work:** ✅ [Estimating causal effects of treatments in randomized and nonrandomized studies](https://doi.org/10.1037/h0037350) (Rubin, 1974)

## What it is

Methods for deciding from data whether one thing causes another, not just whether they are correlated. Fisher's randomised experiments, Rubin's potential outcomes and Pearl's causal diagrams are the three pillars.

## Why it matters in the big picture

Causal inference answers the questions people actually care about (does the drug work? does the policy help?) and earned Turing (Pearl 2011) and Nobel (economics 2021) recognition. It is reshaping epidemiology, economics and AI.

## Builds on

- [Bayesian inference and its revival](bayesian-inference.md)
- [Conditional probability and independence](../classical-probability/conditional-probability.md) _(Classical probability)_
- [Correlation and regression](correlation-regression.md)
- [Graph theory and the Königsberg bridges](../graph-theory/graph-theory.md) _(Graph theory)_
- [Significance and hypothesis testing](hypothesis-testing.md)
- [Statistical inference](statistical-inference.md)

## Leads to

- [High-dimensional statistics and statistical learning](high-dimensional-statistics.md)

## MUST read/watch

1. ✅ **Causal Diagrams for Empirical Research**. Pearl, Judea, 1995. _Biometrika_. `research · paper · origin`. [DOI 10.1093/biomet/82.4.669](https://doi.org/10.1093/biomet/82.4.669)
   Pearl shows how directed graphs and the do-operator let you decide from a diagram whether and how a causal effect can be estimated from observational data (back-door criterion). Cited in his 2011 Turing Award.
2. ✅ **Estimating causal effects of treatments in randomized and nonrandomized studies**. Rubin, Donald B., 1974. _Journal of Educational Psychology_. `research · paper · origin`. [DOI 10.1037/h0037350](https://doi.org/10.1037/h0037350)
   Lays out the potential-outcomes framework (Rubin causal model): a causal effect is the difference between what would happen with and without treatment, and shows when observational data can estimate it.
3. ✅ **Causal Inference: What If**. Hernán, Miguel A.; Robins, James M., 2020. _Chapman & Hall/CRC (free PDF from the authors)_. `grad · textbook · textbook`. [link](https://miguelhernan.org/whatifbook)
   A clear, free modern textbook on estimating cause and effect from randomised and observational data, combining potential outcomes and causal diagrams.
4. 🔗 **Causality: Models, Reasoning, and Inference (2nd edition)**. Pearl, Judea, 2009. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://bayes.cs.ucla.edu/BOOK-2K/index.html) · ISBN [9780521895606](https://openlibrary.org/isbn/9780521895606)
   Pearl's systematic treatment of causal diagrams, the do-calculus and counterfactuals (first edition 2000); the foundation of the graphical approach to causation.

## SHOULD read/watch

1. ✅ **The Design of Experiments**. Fisher, Ronald A., 1935. _Oliver and Boyd, Edinburgh_. `intro · book · origin`
   Introduces randomised experiments and the null hypothesis through the 'lady tasting tea'; randomisation is what lets an experiment establish cause and effect.
2. **Causal Inference for Statistics, Social, and Biomedical Sciences: An Introduction**. Imbens, Guido W.; Rubin, Donald B., 2015. _Cambridge University Press_. `grad · textbook · textbook`
   The potential-outcomes approach to causal inference from experiments and observational studies, by a 2021 economics Nobel laureate and the framework's creator.
3. **Statistical Rethinking: A Bayesian Course with Examples in R and Stan (2nd edition)**. McElreath, Richard, 2020. _Chapman and Hall/CRC_. `undergrad · textbook · textbook`
   A friendly, widely loved Bayesian course for scientists that integrates causal diagrams; with free recorded lectures on YouTube.
4. **All of Statistics: A Concise Course in Statistical Inference**. Wasserman, Larry, 2004. _Springer_. `undergrad · textbook · textbook`
   A fast-paced tour of all of modern statistics (including bootstrap, Bayesian methods, causal inference and machine-learning ideas) for people with some maths background.
5. **The Book of Why: The New Science of Cause and Effect**. Pearl, Judea; Mackenzie, Dana, 2018. _Basic Books_. `popular · popular-book · learning`
   Pearl's popular account of the 'causal revolution': the ladder of association, intervention and counterfactuals and why data alone cannot answer causal questions.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
