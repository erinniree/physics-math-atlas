# Carleson's theorem (almost-everywhere convergence of Fourier series)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Fourier and harmonic analysis](README.md) › Carleson's theorem (almost-everywhere convergence of Fourier series)

_Also known as:_ Lusin's conjecture, Carleson-Hunt theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★★ | 1966 | Carleson, Lennart; Lusin, Nikolai; Hunt, Richard A.; Kolmogorov, Andrey |

**Origin work:** ✅ [On convergence and growth of partial sums of Fourier series](https://doi.org/10.1007/BF02392815) (Carleson, 1966)

## What it is

The Fourier series of any square-integrable function converges to the function at almost every point (everywhere except a set of zero length). Lusin conjectured it in 1915 and Carleson proved it in 1966; Hunt extended it to Lp in 1968.

## Why it matters in the big picture

It settled the oldest question in Fourier analysis, asked since Fourier's time, which Kolmogorov's 1923 example of a divergent series had made seem hopeless. The proof's 'time-frequency' techniques shaped modern harmonic analysis, and Carleson received the Abel Prize in 2006 partly for it.

## Builds on

- [Fourier analysis (series and transform)](fourier-analysis.md)
- [Lebesgue integral](../measure-and-integration/lebesgue-integral.md) _(Measure and integration)_
- [Lp spaces and the Riesz-Fischer theorem](../measure-and-integration/lp-spaces.md) _(Measure and integration)_

## Leads to

- [Singular integrals and Calderón-Zygmund theory](singular-integrals.md)

## MUST read/watch

1. ✅ **On convergence and growth of partial sums of Fourier series**. Carleson, Lennart, 1966. _Acta Mathematica 116, 135-157_. `research · paper · origin`. [DOI 10.1007/bf02392815](https://doi.org/10.1007/bf02392815)
   Proves Lusin's conjecture: the Fourier series of any square-integrable function converges almost everywhere. A landmark that settled a 150-year-old question and was cited in Carleson's 2006 Abel Prize.

## SHOULD read/watch

1. ⚠️ **On the convergence of Fourier series**. Hunt, Richard A., 1968. _Orthogonal Expansions and their Continuous Analogues (Proc. Conf. Edwardsville 1967), Southern Illinois University Press, 235-255_. `research · paper · milestone`. [link](https://zbmath.org/?q=an%3A0159.35701)
   Extends Carleson's theorem from square-integrable functions to all Lp functions with p greater than 1.
2. ⚠️ **A proof of boundedness of the Carleson operator**. Lacey, Michael; Thiele, Christoph, 2000. _Mathematical Research Letters 7(4), 361-370_. `research · paper · milestone`. [DOI 10.4310/mrl.2000.v7.n4.a1](https://doi.org/10.4310/mrl.2000.v7.n4.a1)
   A short new proof of Carleson's theorem using time-frequency 'tile' decompositions developed for the bilinear Hilbert transform; the modern way the theorem is taught.
3. ⚠️ **Classical Fourier Analysis (2nd ed.)**. Grafakos, Loukas, 2008. _Springer (Graduate Texts in Mathematics 249)_. `research · textbook · textbook`. [link](https://openlibrary.org/works/OL7945288W) · ISBN [9780387094311](https://openlibrary.org/isbn/9780387094311)
   Comprehensive modern graduate text on real-variable harmonic analysis, including singular integrals, Littlewood-Paley theory and a full proof of Carleson's theorem.
4. ⚠️ **Une série de Fourier-Lebesgue divergente presque partout**. Kolmogorov, Andrey N., 1923. _Fundamenta Mathematicae 4, 324-328_. `research · paper · critique`. [link](https://zbmath.org/?q=an%3A49.0205.02)
   A 19-year-old Kolmogorov builds an integrable function whose Fourier series diverges almost everywhere (later everywhere), showing that Carleson's theorem cannot extend to all integrable functions.
5. 🔒 **Real Analysis: Measure Theory, Integration, and Hilbert Spaces**. Stein, Elias M.; Shakarchi, Rami, 2005. _Princeton University Press (Princeton Lectures in Analysis III)_. `undergrad · textbook · textbook`
   The standard readable course on Lebesgue integration, L1 and L2 spaces with Riesz-Fischer, and the differentiation and Hilbert-transform ideas that lead to singular integrals.
6. ⚠️ **Fourier Analysis**. Körner, T. W., 1988. _Cambridge University Press_. `undergrad · textbook · learning`. [link](https://openlibrary.org/works/OL25683645W) · ISBN [9781009230056](https://openlibrary.org/isbn/9781009230056)
   A famously readable collection of short chapters on Fourier series and their uses, including the long story of pointwise convergence that ended with Carleson's 1966 theorem and an introduction to distributions.

<details><summary>Also worth a look (COULD)</summary>

- **Floris van Doorn: Towards a formalized proof of Carleson's theorem**. van Doorn, Floris, 2024. _Hausdorff Center for Mathematics (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=PNaOSAPtvv0)

</details>

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
