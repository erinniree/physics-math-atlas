# Relative entropy (Kullback-Leibler divergence)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Relative entropy (Kullback-Leibler divergence)

_Also known as:_ KL divergence, information divergence, cross-entropy

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★☆☆ | 1951 | Kullback, Solomon; Leibler, Richard A. |

**Origin work:** ✅ [On Information and Sufficiency](https://doi.org/10.1214/aoms/1177729694) (Kullback and Leibler, 1951)

## What it is

A measure of how different one probability distribution is from another: the extra bits wasted if you use the wrong distribution to encode data. Kullback and Leibler introduced it in 1951.

## Why it matters in the big picture

It connects information theory to statistics (likelihood, hypothesis testing), large deviations (Sanov's theorem) and physics (free energy), and is the loss function behind most of modern machine learning.

## Builds on

- [Large deviations](../measure-theoretic-probability/large-deviations.md) _(Modern probability theory)_
- [Maximum likelihood and Fisher information](../statistics-and-inference/maximum-likelihood.md) _(Statistics and inference)_
- [Shannon entropy (information content)](shannon-entropy.md)

## Leads to

- [Bayesian inference and its revival](../statistics-and-inference/bayesian-inference.md) _(Statistics and inference)_
- [Large deviations](../measure-theoretic-probability/large-deviations.md) _(Modern probability theory)_
- [Maximum entropy principle](maximum-entropy-principle.md)

## MUST read/watch

1. ✅ **On Information and Sufficiency**. Kullback, Solomon; Leibler, Richard A., 1951. _The Annals of Mathematical Statistics_. `research · paper · origin`. [DOI 10.1214/aoms/1177729694](https://doi.org/10.1214/aoms/1177729694)
   Defines the Kullback-Leibler divergence (relative entropy), a measure of how different two probability distributions are; it links statistics, information theory, physics and machine learning.
2. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.

## SHOULD read/watch

1. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
2. **Large Deviations Techniques and Applications (2nd edition)**. Dembo, Amir; Zeitouni, Ofer, 1998. _Springer_. `grad · textbook · textbook`
   The standard reference for large deviations theory: Cramér's and Sanov's theorems, Varadhan's lemma, and applications.
3. ✅ **Intuitively Understanding the KL Divergence**. Adian Liusie, 2021. _YouTube_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=SxGYPqCgJWM)
   Derives the Kullback-Leibler divergence from the question of how surprised you are when you assume the wrong probability distribution.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
