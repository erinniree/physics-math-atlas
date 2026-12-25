# Fast Fourier Transform (FFT)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Fast Fourier Transform (FFT)

_Also known as:_ Fast Fourier transform (FFT), Cooley-Tukey algorithm, FFT

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1965 | Cooley, James W.; Tukey, John W.; Gauss, Carl Friedrich |

**Origin work:** ✅ [An Algorithm for the Machine Calculation of Complex Fourier Series](https://doi.org/10.1090/S0025-5718-1965-0178586-1) (Cooley and Tukey, 1965)

## What it is

An algorithm that computes the frequency content of N data samples in about N log N steps instead of N squared, by splitting the problem in halves recursively. Cooley and Tukey published it in 1965 (Gauss had a version around 1805).

## Why it matters in the big picture

The FFT made digital audio, images, MRI, radar, telecommunications and fast spectral simulation possible. Found by Gauss around 1805 and rediscovered by Cooley and Tukey in 1965, it is often called the most important numerical algorithm of our lifetime.

## Builds on

- [Approximation theory and spectral methods](spectral-methods-approximation.md)
- [Fourier analysis (series and transform)](../fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis)_

## Leads to

- [Approximation theory and spectral methods](spectral-methods-approximation.md)
- [Compressed sensing](../fourier-and-harmonic-analysis/compressed-sensing.md) _(Fourier and harmonic analysis)_
- [Numerical analysis](numerical-analysis.md)
- [Scientific computing and computer simulation](scientific-computing.md)

_Also linked, but not yet in the atlas:_ `complex-numbers`

## MUST read/watch

1. ✅ **An Algorithm for the Machine Calculation of Complex Fourier Series**. Cooley, James W.; Tukey, John W., 1965. _Mathematics of Computation_. `research · paper · milestone`. [DOI 10.1090/s0025-5718-1965-0178586-1](https://doi.org/10.1090/s0025-5718-1965-0178586-1)
   The fast Fourier transform, which cuts the work of analysing frequencies from N squared to about N log N steps. A boundary item with numerical analysis; one of the most important algorithms of the 20th century.
2. ✅ **Gauss and the history of the fast Fourier transform**. Heideman, Michael T.; Johnson, Don H.; Burrus, C. Sidney, 1984. _IEEE ASSP Magazine 1(4)_. `undergrad · survey · survey`. [DOI 10.1109/massp.1984.1162257](https://doi.org/10.1109/massp.1984.1162257)
   Revealed that Gauss had found the FFT around 1805 for computing asteroid orbits, a century and a half before Cooley and Tukey.

## SHOULD read/watch

1. ✅ **The Design and Implementation of FFTW3**. Frigo, Matteo; Johnson, Steven G., 2005. _Proceedings of the IEEE 93_. `research · software · milestone`. [DOI 10.1109/jproc.2004.840301](https://doi.org/10.1109/jproc.2004.840301)
   FFTW, the self-tuning FFT library behind most scientific software, showing how algorithm and hardware are optimised together.
2. ✅ **Guest Editors' Introduction: The Top 10 Algorithms**. Dongarra, Jack; Sullivan, Francis, 2000. _Computing in Science & Engineering 2(1)_. `intro · survey · survey`. [DOI 10.1109/mcise.2000.814652](https://doi.org/10.1109/mcise.2000.814652)
   The famous list of the ten algorithms with the greatest influence on 20th-century science and engineering: Monte Carlo, simplex, Krylov methods, matrix decompositions, Fortran, QR, quicksort, FFT, integer relations and fast multipole.
3. ⚠️ **18.085 Computational Science and Engineering I (MIT OpenCourseWare)**. Strang, Gilbert, 2008. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/)
   Strang's video course on the core of applied maths: matrices from physics, differential equations, finite elements and Fourier methods.
4. 🔒 **Fourier Analysis: An Introduction (Princeton Lectures in Analysis I)**. Stein, Elias M.; Shakarchi, Rami, 2003. _Princeton University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1026.42001) · ISBN [9780691113845](https://openlibrary.org/isbn/9780691113845)
   An accessible first course on Fourier series and transforms with applications to the heat and wave equations, finite Fourier analysis and number theory; volume 1 of a four-volume series written to show analysis as one story.

---

_Filed by: m06-analysis-pde, m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
