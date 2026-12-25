# Stochastic differential equations

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Stochastic differential equations

_Also known as:_ SDE, Langevin equation, Ornstein-Uhlenbeck process, SPDE

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 1944 | Langevin, Paul; Uhlenbeck, George E.; Ornstein, Leonard S.; Itô, Kiyosi; Hairer, Martin |

**Origin work:** ✅ [Stochastic integral](https://doi.org/10.3792/pia/1195572786) (Itô, 1944)

## What it is

Differential equations with a random noise term, describing how a system evolves under both deterministic forces and random kicks. Langevin and Ornstein-Uhlenbeck wrote physical versions; Itô gave the rigorous theory.

## Why it matters in the big picture

SDEs are the standard models of noisy dynamics, from particles in fluids to neurons, populations, climate and asset prices. Their infinite-dimensional cousins (random PDEs such as KPZ) were tamed by Hairer's regularity structures (Fields Medal 2014).

## Builds on

- [Brownian motion (Wiener process)](brownian-motion.md)
- [Itô calculus (stochastic integration)](ito-calculus.md)
- [Martingales](../measure-theoretic-probability/martingales.md) _(Modern probability theory)_
- [Ordinary differential equations (ODE)](../../MT3-change-continuity/functional-analysis-and-pde/ordinary-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_

## Leads to

- [Fluid dynamics](../../MT5-motion-fields-forces/continuum-and-fluid-mechanics/fluid-dynamics.md) _(Fluids and continuous materials, Motion, fields and forces (classical physics))_
- [Partial differential equations (PDE)](../../MT3-change-continuity/functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **Stochastic Differential Equations: An Introduction with Applications (6th edition)**. Øksendal, Bernt, 2003. _Springer (Universitext)_. `grad · textbook · textbook`
   The most popular first book on stochastic differential equations: Itô integrals, Itô's formula, SDEs, and applications to filtering, optimal stopping and finance.
2. ✅ **Stochastic integral**. Itô, Kiyosi, 1944. _Proceedings of the Imperial Academy (Tokyo)_. `research · paper · origin`. [DOI 10.3792/pia/1195572786](https://doi.org/10.3792/pia/1195572786)
   Itô defines integration with respect to Brownian motion, creating stochastic calculus: the language of random dynamics in physics, biology and finance (Black-Scholes). Cited for his 2006 Gauss Prize.
3. ✅ **On the Theory of the Brownian Motion**. Uhlenbeck, George E.; Ornstein, Leonard S., 1930. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.36.823](https://doi.org/10.1103/physrev.36.823)
   Introduces the Ornstein-Uhlenbeck process, Brownian motion with friction that pulls back to equilibrium; the basic model of noisy relaxation in physics.

## SHOULD read/watch

1. ✅ **A theory of regularity structures**. Hairer, Martin, 2014. _Inventiones mathematicae_. `research · paper · milestone`. [DOI 10.1007/s00222-014-0505-4](https://doi.org/10.1007/s00222-014-0505-4)
   Hairer builds a framework that makes sense of very rough random partial differential equations (such as the KPZ equation), cited for his 2014 Fields Medal and 2021 Breakthrough Prize.
2. ✅ **Dynamic Scaling of Growing Interfaces**. Kardar, Mehran; Parisi, Giorgio; Zhang, Yi-Cheng, 1986. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.56.889](https://doi.org/10.1103/physrevlett.56.889)
   Introduces the KPZ equation for randomly growing surfaces (bacterial colonies, burning paper); its fluctuations turned out to follow the Tracy-Widom law.
3. ✅ **The Pricing of Options and Corporate Liabilities**. Black, Fischer; Scholes, Myron, 1973. _Journal of Political Economy_. `research · paper · milestone`. [DOI 10.1086/260062](https://doi.org/10.1086/260062)
   Uses Itô calculus on a Brownian model of stock prices to price options (Black-Scholes formula), Nobel Memorial Prize in Economics 1997; the most famous application of stochastic calculus.
4. **Brownian Motion and Stochastic Calculus (2nd edition)**. Karatzas, Ioannis; Shreve, Steven E., 1991. _Springer (Graduate Texts in Mathematics 113)_. `grad · textbook · textbook`
   The standard rigorous graduate text on continuous-time martingales, Brownian motion and Itô calculus.
5. ✅ **An Introduction to Stochastic Differential Equations**. Evans, Lawrence C., 2013. _American Mathematical Society_. `undergrad · textbook · textbook`
   Short, famously clear notes that build Brownian motion, the Itô integral and Itô's formula, then solve stochastic differential equations, for readers with a probability course behind them.
6. **21. Stochastic Differential Equations**. MIT OpenCourseWare, 2015. _MIT OpenCourseWare (YouTube), 18.S096 Topics in Mathematics with Applications in Finance_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=qdbkvD4N-us)
   An MIT lecture on stochastic differential equations and Itô calculus as used in finance.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
