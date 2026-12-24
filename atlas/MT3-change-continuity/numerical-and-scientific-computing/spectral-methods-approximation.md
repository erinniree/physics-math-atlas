# Approximation theory and spectral methods

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Approximation theory and spectral methods

_Also known as:_ Chebyshev approximation, spectral methods, wavelets

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★☆☆ | 1988 | Chebyshev, Pafnuty; Trefethen, Lloyd N.; Daubechies, Ingrid |

**Origin work:** ✅ [Orthonormal bases of compactly supported wavelets](https://doi.org/10.1002/cpa.3160410705) (Daubechies, 1988)

## What it is

Represent a function by a sum of simple global pieces, like polynomials, sines or wavelets, chosen so few terms capture it very accurately. Spectral methods solve differential equations this way, often with accuracy improving exponentially with more terms.

## Why it matters in the big picture

Approximation theory explains why some numerical methods converge astonishingly fast and others fail. Spectral methods power climate and turbulence codes, and wavelets power modern image compression.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Fast Fourier Transform (FFT)](fast-fourier-transform.md)
- [Fourier analysis (series and transform)](../fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis)_

## Leads to

- [Fast Fourier Transform (FFT)](fast-fourier-transform.md)
- [Scientific computing and computer simulation](scientific-computing.md)
- [Universal approximation theorem](../mathematical-modelling/universal-approximation.md) _(Mathematical modelling)_

## MUST read/watch

1. **Approximation Theory and Approximation Practice**. Trefethen, Lloyd N., 2013. _SIAM (extended ed. 2019)_. `undergrad · textbook · textbook`
   A lively, computation-driven book on approximating functions by polynomials (Chebyshev), explaining why some approximations converge astonishingly fast and others fail.
2. ✅ **Spectral Methods in MATLAB**. Trefethen, Lloyd N., 2000. _SIAM_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898719598](https://doi.org/10.1137/1.9780898719598)
   Short programs that teach spectral methods: solving differential equations with global polynomial or Fourier approximations for extreme accuracy.

## SHOULD read/watch

1. ✅ **Orthonormal bases of compactly supported wavelets**. Daubechies, Ingrid, 1988. _Communications on Pure and Applied Mathematics 41(7), 909-996_. `research · paper · origin`. [DOI 10.1002/cpa.3160410705](https://doi.org/10.1002/cpa.3160410705)
   Constructs wavelets that are zero outside a finite interval yet as smooth as desired, giving fast, practical wavelet transforms; the paper that made wavelets a workhorse of signal and image processing.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
