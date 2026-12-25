# Compressed sensing and randomized numerical linear algebra

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Compressed sensing and randomized numerical linear algebra

_Also known as:_ sparse recovery, compressive sampling, randomized SVD

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 2006 | Candès, Emmanuel J.; Tao, Terence; Donoho, David L.; Tropp, Joel A. |

**Origin work:** ✅ [Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information](https://arxiv.org/abs/math/0409186) (Candès et al., 2006)

## What it is

Compressed sensing recovers a signal exactly from far fewer measurements than once thought necessary, provided the signal is sparse. Randomized linear algebra uses random sampling to factor enormous matrices quickly and reliably.

## Why it matters in the big picture

These 21st-century ideas showed randomness and sparsity are computational resources. Compressed sensing cut MRI scan times, and randomized methods handle the giant matrices of data science.

## Builds on

- [Eigenvalue and SVD algorithms (QR algorithm)](eigenvalue-algorithms.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](../mathematical-modelling/data-driven-dynamics.md) _(Mathematical modelling)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information**. Candès, Emmanuel J.; Romberg, Justin; Tao, Terence, 2006. _IEEE Transactions on Information Theory 52(2), 489-509_. `research · paper · origin`. [link](https://arxiv.org/abs/math/0409186) · [DOI 10.1109/tit.2005.862083](https://doi.org/10.1109/tit.2005.862083) · [arXiv:math/0409186](https://arxiv.org/abs/math/0409186)
   Shows that a sparse signal can be recovered exactly from a small random set of its Fourier coefficients by minimizing the sum of absolute values; one of the two founding papers of compressed sensing.
2. ✅ **Compressed sensing**. Donoho, David L., 2006. _IEEE Transactions on Information Theory 52(4), 1289-1306_. `research · paper · origin`. [DOI 10.1109/tit.2006.871582](https://doi.org/10.1109/tit.2006.871582)
   Names and develops compressed sensing: signals compressible in a known basis can be captured with far fewer non-adaptive measurements than pixels; with Candès-Romberg-Tao it founded the field (Donoho received the 2018 Shaw Prize).

## SHOULD read/watch

1. ✅ **Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions**. Halko, Nathan; Martinsson, Per-Gunnar; Tropp, Joel A., 2011. _SIAM Review 53_. `research · paper · survey`. [DOI 10.1137/090771806](https://doi.org/10.1137/090771806)
   Showed random sampling gives fast, reliable approximate matrix factorizations for huge data, the start of randomized numerical linear algebra.
2. ✅ **Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control**. Brunton, Steven L.; Kutz, J. Nathan, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108380690](https://doi.org/10.1017/9781108380690)
   A textbook with free lecture videos on SVD, randomized linear algebra, compressed sensing, dynamic mode decomposition and SINDy, the toolbox for learning dynamics from data.
3. ✅ **Compressed Sensing: Overview**. Brunton, Steve, 2020. _Steve Brunton (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=SbU1pahbbkc)
   Explains compressed sensing: a signal that is sparse in some basis can be recovered from far fewer random measurements than classical sampling theory demands, by L1 minimization.
4. **Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions**. Halko, Nathan; Martinsson, Per-Gunnar; Tropp, Joel A., 2009. _arXiv (SIAM Review 2011)_. `grad · survey · learning`. [link](https://arxiv.org/abs/0909.4061) · [arXiv:0909.4061](https://arxiv.org/abs/0909.4061)
   The standard tutorial survey on randomized SVD and related algorithms that compute low-rank matrix approximations quickly using random projections.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
