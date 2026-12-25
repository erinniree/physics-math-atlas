# Heat (diffusion) equation

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Functional analysis and partial differential equations](README.md) › Heat (diffusion) equation

_Also known as:_ diffusion equation, parabolic equations

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| law | settled | ★★★☆☆ | 1822 | Fourier, Joseph |

**Origin work:** ✅ [Théorie analytique de la chaleur](https://archive.org/details/thorieanalytiqu00fourgoog) (Fourier, 1822)

## What it is

The equation saying that temperature changes at each point in proportion to how much hotter or colder the surroundings are on average. It describes any spreading process, from heat to ink in water to random walks.

## Why it matters in the big picture

Fourier wrote it down and solved it in 1807-1822, inventing Fourier series to do so. It is the model of smoothing and irreversibility, connects to probability (Brownian motion), and in geometry Perelman's proof of the Poincaré conjecture used a heat-like flow of shapes.

## Builds on

- [Fourier analysis (series and transform)](../fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis)_
- [Partial differential equations (PDE)](partial-differential-equations.md)

## Leads to

- [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md)
- [Entropy](../../MT6-energy-heat-many-bodies/thermodynamics/entropy.md) _(Thermodynamics, Energy, heat and many bodies)_
- [Stochastic processes](../../MT4-chance-information-computation/stochastic-processes/stochastic-processes.md) _(Random processes, Chance, information and computation)_

## MUST read/watch

1. ✅ **Théorie analytique de la chaleur**. Fourier, Joseph, 1822. _Firmin Didot, Paris_. `undergrad · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu00fourgoog)
   Fourier derives the heat equation and solves it by writing any temperature profile as a sum of sines and cosines. The claim that 'arbitrary' functions have such expansions forced mathematicians to ask what a function, a limit and an integral really are, and launched Fourier analysis.
2. 🔒 **Partial Differential Equations: An Introduction**. Strauss, Walter A., 1992. _Wiley (2nd ed. 2008)_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0817.35001) · ISBN [9780471548683](https://openlibrary.org/isbn/9780471548683)
   The standard undergraduate PDE text: heat, wave and Laplace equations, Dirichlet's principle as energy minimization, distributions and an introduction to finite-difference methods.

## SHOULD read/watch

1. 🔒 **Partial Differential Equations**. Evans, Lawrence C., 1998. _American Mathematical Society (Graduate Studies in Mathematics 19; 2nd ed. 2010)_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0902.35002) · ISBN [9780821807729](https://openlibrary.org/isbn/9780821807729)
   The standard graduate PDE text: explicit formulas for the classic equations, then Sobolev spaces, weak solutions and regularity, nonlinear methods and the calculus of variations.
2. ⚠️ **Introduction to Partial Differential Equations**. Olver, Peter J., 2014. _Springer (Undergraduate Texts in Mathematics)_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL26500425W) · ISBN [9783319347448](https://openlibrary.org/isbn/9783319347448)
   A modern undergraduate PDE text that combines classical analytical methods with numerical approximation and nonlinear waves.
3. 🔒 **Fourier Analysis: An Introduction (Princeton Lectures in Analysis I)**. Stein, Elias M.; Shakarchi, Rami, 2003. _Princeton University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1026.42001) · ISBN [9780691113845](https://openlibrary.org/isbn/9780691113845)
   An accessible first course on Fourier series and transforms with applications to the heat and wave equations, finite Fourier analysis and number theory; volume 1 of a four-volume series written to show analysis as one story.
4. ⚠️ **But what is a Fourier series? From heat flow to drawing with circles (Differential Equations, chapter 4)**. Sanderson, Grant (3Blue1Brown), 2019. _3Blue1Brown (YouTube)_. `popular · video · learning`. [link](https://3blue1brown.com/lessons/fourier-series)
   An animated explanation of how Fourier solved the heat equation by breaking temperature into waves, and how sums of rotating circles can draw any shape.

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
