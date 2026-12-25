# Stochastic processes

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Stochastic processes

_Also known as:_ random processes

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★☆☆ | 1931 | Kolmogorov, Andrey N.; Wiener, Norbert; Lévy, Paul; Doob, Joseph L. |

**Origin work:** ✅ [Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01457949) (Kolmogorov, 1931)

## What it is

A stochastic process is a quantity that evolves randomly in time or space, such as a stock price, a particle's position or a queue length. The theory describes such random evolutions as a whole, not one step at a time.

## Why it matters in the big picture

Random processes are how probability models change: from the diffusion of molecules to evolution of genes, noise in circuits and financial markets. Kolmogorov, Wiener, Lévy, Doob and Itô built the theory between 1923 and 1953.

## Builds on

- [Brownian motion (Wiener process)](brownian-motion.md)
- [Continuous nowhere-differentiable functions (Weierstrass function)](../../MT3-change-continuity/real-analysis-and-rigor/weierstrass-nowhere-differentiable-function.md) _(Real analysis and rigour, Change and continuity)_
- [Heat (diffusion) equation](../../MT3-change-continuity/functional-analysis-and-pde/heat-equation.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [KPZ universality of growing interfaces](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/kpz-universality.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Langevin equation](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/langevin-equation.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Markov chains](markov-chains.md)
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Perron-Frobenius theorem](../../MT1-number-structure-proof/linear-algebra/perron-frobenius-theorem.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_

## Leads to

- [Brownian motion (Wiener process)](brownian-motion.md)
- [Itô calculus (stochastic integration)](ito-calculus.md)
- [Markov chains](markov-chains.md)
- [Martingales](../measure-theoretic-probability/martingales.md) _(Modern probability theory)_
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Physical climate modelling](climate-modelling.md)
- [Polymer physics and scaling](../../MT6-energy-heat-many-bodies/soft-matter-and-materials/polymer-physics.md) _(Soft matter and materials, Energy, heat and many bodies)_
- [Random walk](random-walk.md)

## MUST read/watch

1. ✅ **Stochastic Processes**. Doob, Joseph L., 1953. _Wiley_. `research · textbook · origin`
   Doob's treatise put the theory of stochastic processes on Kolmogorov's foundations and developed martingale theory (convergence theorems, optional stopping), which became one of probability's main tools.
2. **Probability and Random Processes (3rd edition)**. Grimmett, Geoffrey; Stirzaker, David, 2001. _Oxford University Press_. `undergrad · textbook · textbook`
   A comprehensive undergraduate-to-graduate text on probability and random processes (Markov chains, queues, martingales, diffusion), with a large companion problem book.
3. ✅ **Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung**. Kolmogorov, Andrey N., 1931. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01457949](https://doi.org/10.1007/bf01457949)
   Founds the general theory of continuous-time Markov processes and derives the Kolmogorov forward and backward equations, linking random processes to differential equations (diffusion).

## SHOULD read/watch

1. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.
2. **Brownian Motion and Stochastic Calculus (2nd edition)**. Karatzas, Ioannis; Shreve, Steven E., 1991. _Springer (Graduate Texts in Mathematics 113)_. `grad · textbook · textbook`
   The standard rigorous graduate text on continuous-time martingales, Brownian motion and Itô calculus.
3. ⚠️ **Differential-Space**. Wiener, Norbert, 1923. _Journal of Mathematics and Physics (MIT)_. `research · paper · origin`. [DOI 10.1002/sapm192321131](https://doi.org/10.1002/sapm192321131)
   Wiener gives the first rigorous mathematical construction of Brownian motion as a probability measure on the space of continuous paths (the Wiener process), the first major stochastic process built rigorously.
4. ✅ **Stochastic integral**. Itô, Kiyosi, 1944. _Proceedings of the Imperial Academy (Tokyo)_. `research · paper · origin`. [DOI 10.3792/pia/1195572786](https://doi.org/10.3792/pia/1195572786)
   Itô defines integration with respect to Brownian motion, creating stochastic calculus: the language of random dynamics in physics, biology and finance (Black-Scholes). Cited for his 2006 Gauss Prize.
5. ✅ **Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen**. Einstein, Albert, 1905. _Annalen der Physik_. `research · paper · origin`. [DOI 10.1002/andp.19053220806](https://doi.org/10.1002/andp.19053220806)
   Einstein explains the jittering of pollen grains (Brownian motion) as kicks from invisible molecules and predicts how far they drift, linking diffusion to random walks. Perrin's experiments confirming it convinced the world that atoms exist.
6. ✅ **Stochastic climate models Part I. Theory**. Hasselmann, K., 1976. _Tellus_. `research · paper · origin`. [DOI 10.1111/j.2153-3490.1976.tb00696.x](https://doi.org/10.1111/j.2153-3490.1976.tb00696.x)
   Hasselmann showed how fast random weather drives slow climate changes, and how to separate human fingerprints from natural noise.
7. ✅ **An Introduction to Probability Theory and Its Applications, Vol. 1**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontopr0001fell_edi2) · ISBN [9780471257097](https://openlibrary.org/isbn/9780471257097)
   The classic that made probability a mainstream mathematical subject, rich in random walks and surprising examples.
8. ✅ **6.041 Probabilistic Systems Analysis and Applied Probability (Fall 2010)**. Tsitsiklis, John, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/6-041-probabilistic-systems-analysis-and-applied-probability-fall-2010/)
   John Tsitsiklis's clear video lectures on probability, random processes and inference, following the Bertsekas-Tsitsiklis textbook.

<details><summary>Also worth a look (COULD)</summary>

- **Physical Kinetics (Course of Theoretical Physics, Vol. 10)**. Lifshitz, Evgeny M.; Pitaevskii, Lev P., 1981. _Pergamon Press_. `grad · textbook · textbook`. ISBN [9788181477958](https://openlibrary.org/isbn/9788181477958)

</details>

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
