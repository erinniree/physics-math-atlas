# Brownian motion (Wiener process)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Brownian motion (Wiener process)

_Also known as:_ Brownian motion (Einstein-Smoluchowski theory), Wiener process, Brownian motion, random walk of particles, diffusion

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★☆☆ | 1905 | Einstein, Albert; Bachelier, Louis; Smoluchowski, Marian; Wiener, Norbert; Lévy, Paul; Perrin, Jean; Langevin, Paul |

**Origin work:** ✅ [Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen](https://doi.org/10.1002/andp.19053220806) (Einstein, 1905)

## What it is

The jittery random path of a small particle in a fluid, and its mathematical idealisation: a continuous path whose increments are independent and normally distributed. Bachelier and Einstein described it, and Wiener constructed it rigorously in 1923.

## Why it matters in the big picture

Einstein's theory of it, confirmed by Perrin, proved atoms are real. Mathematically it is the universal limit of random walks and the building block of stochastic calculus, finance, diffusion and the path-integral view of quantum mechanics.

## Builds on

- [Central limit theorem](../classical-probability/central-limit-theorem.md) _(Classical probability)_
- [Kinetic theory of gases](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/kinetic-theory-of-gases.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Normal (Gaussian) distribution](../classical-probability/normal-distribution.md) _(Classical probability)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Random walk](random-walk.md)
- [Stochastic processes](stochastic-processes.md)

## Leads to

- [Experimental proof that atoms exist (Perrin)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/atomic-hypothesis-confirmed.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Fluctuation-dissipation theorem and linear response](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/fluctuation-dissipation-theorem.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Itô calculus (stochastic integration)](ito-calculus.md)
- [Langevin equation](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/langevin-equation.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md)
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Stochastic differential equations](stochastic-differential-equations.md)
- [Stochastic processes](stochastic-processes.md)

## MUST read/watch

1. ✅ **Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen**. Einstein, Albert, 1905. _Annalen der Physik_. `research · paper · origin`. [DOI 10.1002/andp.19053220806](https://doi.org/10.1002/andp.19053220806)
   Einstein explains the jittering of pollen grains (Brownian motion) as kicks from invisible molecules and predicts how far they drift, linking diffusion to random walks. Perrin's experiments confirming it convinced the world that atoms exist.
2. ⚠️ **Differential-Space**. Wiener, Norbert, 1923. _Journal of Mathematics and Physics (MIT)_. `research · paper · origin`. [DOI 10.1002/sapm192321131](https://doi.org/10.1002/sapm192321131)
   Wiener gives the first rigorous mathematical construction of Brownian motion as a probability measure on the space of continuous paths (the Wiener process), the first major stochastic process built rigorously.
3. **Brownian Motion**. Mörters, Peter; Peres, Yuval, 2010. _Cambridge University Press_. `grad · textbook · textbook`
   A modern, beautifully illustrated graduate account of Brownian motion's path properties, its link to random walks and harmonic functions, and its fractal geometry.
4. ✅ **Mouvement brownien et grandeurs moleculaires**. Perrin, Jean, 1909. _Le Radium 6, 353 (also Annales de Chimie et de Physique 18, 5, 1909)_. `research · paper · milestone`. [DOI 10.1051/radium:01909006012035300](https://doi.org/10.1051/radium:01909006012035300)
   Careful experiments on suspended particles confirm Einstein's predictions and give consistent values of Avogadro's number, convincing sceptics that atoms are real; Nobel Prize 1926.
5. ✅ **Lectures on Kinetic Theory**. Tong, David, 2012. _University of Cambridge, DAMTP_. `grad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/kinetic.html)
   Notes on how macroscopic irreversible behaviour emerges: Brownian motion and the Langevin and Fokker-Planck equations, the Boltzmann equation and H-theorem, and the derivation of fluid equations.

## SHOULD read/watch

1. ✅ **Théorie de la spéculation**. Bachelier, Louis, 1900. _Annales scientifiques de l'École Normale Supérieure_. `research · paper · origin`. [DOI 10.24033/asens.476](https://doi.org/10.24033/asens.476)
   Bachelier's thesis models stock prices as a random walk and in effect describes Brownian motion mathematically five years before Einstein; the forgotten origin of mathematical finance.
2. **Brownian Motion and Stochastic Calculus (2nd edition)**. Karatzas, Ioannis; Shreve, Steven E., 1991. _Springer (Graduate Texts in Mathematics 113)_. `grad · textbook · textbook`
   The standard rigorous graduate text on continuous-time martingales, Brownian motion and Itô calculus.
3. ✅ **On the Theory of the Brownian Motion**. Uhlenbeck, George E.; Ornstein, Leonard S., 1930. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.36.823](https://doi.org/10.1103/physrev.36.823)
   Introduces the Ornstein-Uhlenbeck process, Brownian motion with friction that pulls back to equilibrium; the basic model of noisy relaxation in physics.
4. ✅ **On Distributions of Certain Wiener Functionals**. Kac, Mark, 1949. _Transactions of the American Mathematical Society_. `research · paper · origin`. [DOI 10.1090/s0002-9947-1949-0027960-x](https://doi.org/10.1090/s0002-9947-1949-0027960-x)
   Proves the Feynman-Kac formula, which writes solutions of diffusion-type equations (and Schrödinger's equation in imaginary time) as averages over random Brownian paths.
5. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.
6. ✅ **Zur kinetischen Theorie der Brownschen Molekularbewegung und der Suspensionen**. Smoluchowski, Marian, 1906. _Annalen der Physik 326, 756_. `research · paper · origin`. [DOI 10.1002/andp.19063261405](https://doi.org/10.1002/andp.19063261405)
   Independent kinetic theory of Brownian motion, reaching essentially Einstein's result by a different route.
7. ✅ **Paul Langevin's 1908 paper "On the Theory of Brownian Motion"**. Lemons, Don S.; Gythiel, Anthony, 1997. _American Journal of Physics 65, 1079_. `undergrad · paper · origin`. [DOI 10.1119/1.18725](https://doi.org/10.1119/1.18725)
   English translation of Langevin's 1908 note, which writes Newton's law with friction plus a random force: the first stochastic differential equation in physics.
8. **Stochastic Processes in Physics and Chemistry**. van Kampen, N. G., 1981. _North-Holland_. `grad · textbook · textbook`
   Classic text on random processes in physics: master equations, Fokker-Planck and Langevin equations.
9. ⚠️ **The Feynman Lectures on Physics, Vol. I, ch. 39-46 (kinetic theory, statistical mechanics, Brownian motion, laws of thermodynamics, ratchet and pawl)**. Feynman, Richard P.; Leighton, Robert B.; Sands, Matthew, 1963. _Addison-Wesley; free online at Caltech_. `intro · lecture-notes · learning`. [link](https://www.feynmanlectures.caltech.edu/I_44.html)
   Feynman's free lectures on heat: kinetic theory, the Boltzmann law, Brownian motion, the laws of thermodynamics, and the famous ratchet-and-pawl chapter on why you cannot extract work from equilibrium noise.
10. ⚠️ **Fields Medal 2006 citation: Wendelin Werner**. International Mathematical Union, 2006. _IMU_. `intro · encyclopedia · survey`. [link](https://www.maths.tcd.ie/EMIS/mirror/IMU/medals/2006/WernerENG.pdf)
   Prize citation: 'for his contributions to the development of stochastic Loewner evolution, the geometry of two-dimensional Brownian motion, and conformal field theory'. The first Fields Medal for probability.
11. **Probability and Measure (3rd edition)**. Billingsley, Patrick, 1995. _Wiley_. `grad · textbook · textbook`
   The standard bridge from measure theory to probability: builds Kolmogorov's framework carefully and proves the main limit theorems, with a famous chapter on Brownian motion (first ed. 1979).
12. ⚠️ **Values of Brownian intersection exponents, I: Half-plane exponents**. Lawler, Gregory F.; Schramm, Oded; Werner, Wendelin, 2001. _Acta Mathematica_. `research · paper · origin`. [DOI 10.1007/bf02392618](https://doi.org/10.1007/bf02392618) · [arXiv:math/9911084](https://arxiv.org/abs/math/9911084)
   SLE computes exact exponents for Brownian paths, confirming physicists' conjectures (Fields 2006 for Werner).

---

_Filed by: m07-probability-statistics-information, p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
