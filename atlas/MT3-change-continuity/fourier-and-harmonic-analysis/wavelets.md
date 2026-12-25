# Wavelets

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Fourier and harmonic analysis](README.md) › Wavelets

_Also known as:_ wavelet transform, multiresolution analysis, Daubechies wavelets

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1988 | Daubechies, Ingrid; Meyer, Yves; Mallat, Stéphane; Morlet, Jean; Grossmann, Alex |

**Origin work:** ✅ [Orthonormal bases of compactly supported wavelets](https://doi.org/10.1002/cpa.3160410705) (Daubechies, 1988)

## What it is

Building blocks that are short, localized wiggles at many scales, instead of Fourier's endless sine waves. Any signal can be written as a combination of shifted and stretched copies of one wavelet, showing both when and at which frequency something happens.

## Why it matters in the big picture

Developed in the 1980s by Morlet, Grossmann, Meyer, Mallat and Daubechies, wavelets unified ideas from harmonic analysis, signal processing and physics. They power the JPEG 2000 image standard and the FBI's fingerprint compression, and Meyer won the 2017 Abel Prize for the theory.

## Builds on

- [Fourier analysis (series and transform)](fourier-analysis.md)
- [Hilbert space](../functional-analysis-and-pde/hilbert-space.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Compressed sensing](compressed-sensing.md)

## MUST read/watch

1. ✅ **Orthonormal bases of compactly supported wavelets**. Daubechies, Ingrid, 1988. _Communications on Pure and Applied Mathematics 41(7), 909-996_. `research · paper · origin`. [DOI 10.1002/cpa.3160410705](https://doi.org/10.1002/cpa.3160410705)
   Constructs wavelets that are zero outside a finite interval yet as smooth as desired, giving fast, practical wavelet transforms; the paper that made wavelets a workhorse of signal and image processing.
2. **Ten Lectures on Wavelets**. Daubechies, Ingrid, 1992. _SIAM (CBMS-NSF Regional Conference Series in Applied Mathematics 61)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL4285930W) · ISBN [9780898712742](https://openlibrary.org/isbn/9780898712742)
   The classic exposition of wavelet theory by its key architect: continuous and discrete wavelet transforms, frames, multiresolution analysis and compactly supported wavelets.

## SHOULD read/watch

1. ⚠️ **A Wavelet Tour of Signal Processing**. Mallat, Stéphane, 1998. _Academic Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL515584W) · ISBN [9780124666061](https://openlibrary.org/isbn/9780124666061)
   The standard engineering-and-mathematics treatment of wavelets and time-frequency analysis, by the inventor of multiresolution analysis; later editions cover sparse representations.
2. **The World According to Wavelets: The Story of a Mathematical Technique in the Making**. Hubbard, Barbara Burke, 1996. _A K Peters_. `popular · popular-book · learning`
   A science writer's clear account of how wavelets emerged from geophysics, quantum physics and pure harmonic analysis, with a gentle explanation of Fourier analysis first.
3. ✅ **Wavelets and Operators**. Meyer, Yves, 1992. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511662294.012](https://doi.org/10.1017/cbo9780511662294.012)
   Meyer's theory of wavelets, which break signals into localised wiggles, behind JPEG2000 and the LIGO data analysis.

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
