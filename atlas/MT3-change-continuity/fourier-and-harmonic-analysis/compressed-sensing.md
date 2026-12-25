# Compressed sensing

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Fourier and harmonic analysis](README.md) › Compressed sensing

_Also known as:_ compressive sampling, sparse recovery

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 2006 | Candès, Emmanuel; Romberg, Justin; Tao, Terence; Donoho, David |

**Origin work:** ✅ [Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information](https://arxiv.org/abs/math/0409186) (Candès et al., 2006)

## What it is

A method to reconstruct a signal exactly from far fewer measurements than classical theory demands, provided the signal is sparse (made of few active pieces) in some basis. The reconstruction solves an easy optimization problem that minimizes the sum of absolute values.

## Why it matters in the big picture

Candès, Romberg and Tao and independently Donoho showed in 2004-2006 that randomness plus sparsity beats the classical sampling limit. It shortened MRI scans and is a showcase of modern harmonic analysis meeting probability and optimization.

## Builds on

- [Fast Fourier Transform (FFT)](../numerical-and-scientific-computing/fast-fourier-transform.md) _(Numerical analysis and scientific computing)_
- [Fourier analysis (series and transform)](fourier-analysis.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_
- [Wavelets](wavelets.md)

## Leads to

- [Numerical analysis](../numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing)_
- [Statistical inference](../../MT4-chance-information-computation/statistics-and-inference/statistical-inference.md) _(Statistics and inference, Chance, information and computation)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information**. Candès, Emmanuel J.; Romberg, Justin; Tao, Terence, 2006. _IEEE Transactions on Information Theory 52(2), 489-509_. `research · paper · origin`. [link](https://arxiv.org/abs/math/0409186) · [DOI 10.1109/tit.2005.862083](https://doi.org/10.1109/tit.2005.862083) · [arXiv:math/0409186](https://arxiv.org/abs/math/0409186)
   Shows that a sparse signal can be recovered exactly from a small random set of its Fourier coefficients by minimizing the sum of absolute values; one of the two founding papers of compressed sensing.
2. ✅ **Compressed sensing**. Donoho, David L., 2006. _IEEE Transactions on Information Theory 52(4), 1289-1306_. `research · paper · origin`. [DOI 10.1109/tit.2006.871582](https://doi.org/10.1109/tit.2006.871582)
   Names and develops compressed sensing: signals compressible in a known basis can be captured with far fewer non-adaptive measurements than pixels; with Candès-Romberg-Tao it founded the field (Donoho received the 2018 Shaw Prize).

## SHOULD read/watch

1. ⚠️ **A Mathematical Introduction to Compressive Sensing**. Foucart, Simon; Rauhut, Holger, 2013. _Birkhäuser_. `grad · textbook · textbook`. [DOI 10.1007/978-0-8176-4948-7](https://doi.org/10.1007/978-0-8176-4948-7)
   The standard textbook on the mathematics of compressed sensing: sparsity, the restricted isometry property, random matrices and recovery algorithms.
2. ⚠️ **Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control**. Brunton, Steven L.; Kutz, J. Nathan, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108380690](https://doi.org/10.1017/9781108380690)
   A textbook with free lecture videos on SVD, randomized linear algebra, compressed sensing, dynamic mode decomposition and SINDy, the toolbox for learning dynamics from data.
3. **Compressed Sensing: Overview**. Brunton, Steve, 2020. _Steve Brunton (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=SbU1pahbbkc)
   Explains compressed sensing: a signal that is sparse in some basis can be recovered from far fewer random measurements than classical sampling theory demands, by L1 minimization.
4. **Structure and Randomness: Pages from Year One of a Mathematical Blog**. Tao, Terence, 2008. _American Mathematical Society_. `grad · textbook · learning`
   Expository essays from Tao's blog on the dichotomy between structure and randomness behind Szemerédi's theorem, the Green-Tao theorem, ergodic methods and compressed sensing.
5. ⚠️ **A Wavelet Tour of Signal Processing**. Mallat, Stéphane, 1998. _Academic Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL515584W) · ISBN [9780124666061](https://openlibrary.org/isbn/9780124666061)
   The standard engineering-and-mathematics treatment of wavelets and time-frequency analysis, by the inventor of multiresolution analysis; later editions cover sparse representations.

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
