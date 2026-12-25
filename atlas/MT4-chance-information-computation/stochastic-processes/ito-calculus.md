# Itô calculus (stochastic integration)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Itô calculus (stochastic integration)

_Also known as:_ stochastic calculus, Itô's lemma, Feynman-Kac formula

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1944 | Itô, Kiyosi; Kac, Mark; Doob, Joseph L. |

**Origin work:** ✅ [Stochastic integral](https://doi.org/10.3792/pia/1195572786) (Itô, 1944)

## What it is

A calculus for quantities driven by Brownian motion, whose paths are too rough for ordinary derivatives. Itô defined the stochastic integral in 1944, and Itô's formula is the chain rule with an extra correction term from the noise.

## Why it matters in the big picture

It made it possible to do calculus with randomness, and so to write and solve equations for noisy systems in physics, biology, engineering and finance (Black-Scholes). The Feynman-Kac formula ties it to partial differential equations and quantum mechanics.

## Builds on

- [Brownian motion (Wiener process)](brownian-motion.md)
- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Martingales](../measure-theoretic-probability/martingales.md) _(Modern probability theory)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Stochastic processes](stochastic-processes.md)

## Leads to

- [Partial differential equations (PDE)](../../MT3-change-continuity/functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [Stochastic differential equations](stochastic-differential-equations.md)

## MUST read/watch

1. ✅ **Stochastic integral**. Itô, Kiyosi, 1944. _Proceedings of the Imperial Academy (Tokyo)_. `research · paper · origin`. [DOI 10.3792/pia/1195572786](https://doi.org/10.3792/pia/1195572786)
   Itô defines integration with respect to Brownian motion, creating stochastic calculus: the language of random dynamics in physics, biology and finance (Black-Scholes). Cited for his 2006 Gauss Prize.
2. ✅ **Stochastic Differential Equations: An Introduction with Applications (6th edition)**. Øksendal, Bernt, 2003. _Springer (Universitext)_. `grad · textbook · textbook`
   The most popular first book on stochastic differential equations: Itô integrals, Itô's formula, SDEs, and applications to filtering, optimal stopping and finance.
3. **Brownian Motion and Stochastic Calculus (2nd edition)**. Karatzas, Ioannis; Shreve, Steven E., 1991. _Springer (Graduate Texts in Mathematics 113)_. `grad · textbook · textbook`
   The standard rigorous graduate text on continuous-time martingales, Brownian motion and Itô calculus.

## SHOULD read/watch

1. ✅ **On Distributions of Certain Wiener Functionals**. Kac, Mark, 1949. _Transactions of the American Mathematical Society_. `research · paper · origin`. [DOI 10.1090/s0002-9947-1949-0027960-x](https://doi.org/10.1090/s0002-9947-1949-0027960-x)
   Proves the Feynman-Kac formula, which writes solutions of diffusion-type equations (and Schrödinger's equation in imaginary time) as averages over random Brownian paths.
2. ✅ **The Pricing of Options and Corporate Liabilities**. Black, Fischer; Scholes, Myron, 1973. _Journal of Political Economy_. `research · paper · milestone`. [DOI 10.1086/260062](https://doi.org/10.1086/260062)
   Uses Itô calculus on a Brownian model of stock prices to price options (Black-Scholes formula), Nobel Memorial Prize in Economics 1997; the most famous application of stochastic calculus.
3. **Probability with Martingales**. Williams, David, 1991. _Cambridge University Press_. `grad · textbook · textbook`
   A short, witty introduction to measure-theoretic probability built around martingales; the favourite first graduate text of many.
4. ✅ **An Introduction to Stochastic Differential Equations**. Evans, Lawrence C., 2013. _American Mathematical Society_. `undergrad · textbook · textbook`
   Short, famously clear notes that build Brownian motion, the Itô integral and Itô's formula, then solve stochastic differential equations, for readers with a probability course behind them.
5. **21. Stochastic Differential Equations**. MIT OpenCourseWare, 2015. _MIT OpenCourseWare (YouTube), 18.S096 Topics in Mathematics with Applications in Finance_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=qdbkvD4N-us)
   An MIT lecture on stochastic differential equations and Itô calculus as used in finance.
6. **Itô integrals: an Intuitive Introduction | Stochastic Calculus ep.1**. Math with Ming, 2026. _YouTube_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=ErJp91YBXbo)
   An intuitive animated introduction to integrating against Brownian motion and why the ordinary chain rule gains an extra term.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
