# Monte Carlo simulation (Metropolis algorithm)

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Statistical mechanics](README.md) › Monte Carlo simulation (Metropolis algorithm)

_Also known as:_ Monte Carlo methods, Monte Carlo method, Markov chain Monte Carlo, MCMC, Metropolis-Hastings, Metropolis algorithm, stochastic simulation, random sampling

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1953 | Metropolis, Nicholas; Rosenbluth, Arianna; Rosenbluth, Marshall; Teller, Augusta; Teller, Edward; Ulam, Stanislaw; von Neumann, John; Rosenbluth, Arianna W.; Rosenbluth, Marshall N.; Ulam, Stanislaw M. |

**Origin work:** ✅ [Equation of State Calculations by Fast Computing Machines](https://doi.org/10.1063/1.1699114) (Metropolis et al., 1953)

## What it is

Compute hard quantities, such as high-dimensional integrals or properties of materials, by averaging over many random samples. The Metropolis algorithm generates samples by a random walk that favours more probable states.

## Why it matters in the big picture

Invented at Los Alamos in 1953, it became one of the most important algorithms of the twentieth century: it lets physicists measure critical exponents, chemists simulate liquids and statisticians do Bayesian inference. Cluster algorithms and simulated annealing are its descendants.

## Builds on

- [Expected value](../../MT4-chance-information-computation/classical-probability/expected-value.md) _(Classical probability, Chance, information and computation)_
- [Gibbs ensembles and the partition function](gibbs-ensembles.md)
- [Ising model](../phase-transitions-and-critical-phenomena/ising-model.md) _(Phase transitions and the renormalisation group)_
- [Law of large numbers](../../MT4-chance-information-computation/classical-probability/law-of-large-numbers.md) _(Classical probability, Chance, information and computation)_
- [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md)
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_
- [Stochastic processes](../../MT4-chance-information-computation/stochastic-processes/stochastic-processes.md) _(Random processes, Chance, information and computation)_

## Leads to

- [Bootstrap resampling](../../MT4-chance-information-computation/statistics-and-inference/bootstrap.md) _(Statistics and inference, Chance, information and computation)_
- [Markov chain Monte Carlo (MCMC)](../../MT4-chance-information-computation/stochastic-processes/markov-chain-monte-carlo.md) _(Random processes, Chance, information and computation)_
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_
- [Statistical inference](../../MT4-chance-information-computation/statistics-and-inference/statistical-inference.md) _(Statistics and inference, Chance, information and computation)_
- [Statistical mechanics](statistical-mechanics.md)
- [Stochastic processes](../../MT4-chance-information-computation/stochastic-processes/stochastic-processes.md) _(Random processes, Chance, information and computation)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Equation of State Calculations by Fast Computing Machines**. Metropolis, Nicholas; Rosenbluth, Arianna W.; Rosenbluth, Marshall N. et al., 1953. _The Journal of Chemical Physics_. `research · paper · origin`. [DOI 10.1063/1.1699114](https://doi.org/10.1063/1.1699114)
   Introduces the Metropolis algorithm: a random walk that samples states with the right probabilities so averages can be computed by simulation. It is the origin of Markov chain Monte Carlo, used in physics, chemistry and Bayesian statistics.
2. **Monte Carlo Methods in Statistical Physics**. Newman, M. E. J.; Barkema, G. T., 1999. _Oxford University Press_. `grad · textbook · textbook`
   Practical textbook on simulating statistical systems: Metropolis, cluster algorithms, finite-size scaling.
3. ✅ **The Monte Carlo Method**. Metropolis, Nicholas; Ulam, Stanislaw, 1949. _Journal of the American Statistical Association 44_. `research · paper · origin`. [DOI 10.1080/01621459.1949.10483310](https://doi.org/10.1080/01621459.1949.10483310)
   The paper that named and described the Monte Carlo method: estimate hard quantities by random sampling, as invented at Los Alamos by Ulam and von Neumann.
4. **Monte Carlo Statistical Methods (2nd edition)**. Robert, Christian P.; Casella, George, 2004. _Springer_. `grad · textbook · textbook`
   Graduate text on simulation-based statistics: random variable generation, Monte Carlo integration, Metropolis-Hastings and Gibbs sampling.

## SHOULD read/watch

1. ✅ **Nonuniversal critical dynamics in Monte Carlo simulations**. Swendsen, Robert H.; Wang, Jian-Sheng, 1987. _Physical Review Letters 58, 86_. `research · paper · milestone`. [DOI 10.1103/physrevlett.58.86](https://doi.org/10.1103/physrevlett.58.86)
   Cluster algorithm that flips whole clusters of spins at once, beating the critical slowing-down that cripples simple Monte Carlo near transitions.
2. ✅ **Optimization by Simulated Annealing**. Kirkpatrick, Scott; Gelatt, C. D.; Vecchi, Mario P., 1983. _Science_. `research · paper · origin`. [DOI 10.1126/science.220.4598.671](https://doi.org/10.1126/science.220.4598.671)
   Borrows the physics of slowly cooling metal to search huge combinatorial spaces such as chip layouts and travelling-salesman tours. A bridge between statistical mechanics and optimisation.
3. ✅ **Phase Transition for a Hard Sphere System**. Alder, B. J.; Wainwright, T. E., 1957. _Journal of Chemical Physics 27, 1208_. `research · paper · origin`. [DOI 10.1063/1.1743957](https://doi.org/10.1063/1.1743957)
   Molecular-dynamics simulation shows even hard billiard-ball spheres freeze into a crystal, an early triumph of computer experiments.
4. ✅ **Scaling Theory for Finite-Size Effects in the Critical Region**. Fisher, Michael E.; Barber, Michael N., 1972. _Physical Review Letters 28, 1516_. `research · paper · origin`. [DOI 10.1103/physrevlett.28.1516](https://doi.org/10.1103/physrevlett.28.1516)
   Finite-size scaling: how a phase transition in a finite sample is smeared, and how to extract infinite-system exponents from it; the key to reading computer simulations.
5. ✅ **Guest Editors' Introduction: The Top 10 Algorithms**. Dongarra, Jack; Sullivan, Francis, 2000. _Computing in Science & Engineering 2(1)_. `intro · survey · survey`. [DOI 10.1109/mcise.2000.814652](https://doi.org/10.1109/mcise.2000.814652)
   The famous list of the ten algorithms with the greatest influence on 20th-century science and engineering: Monte Carlo, simplex, Krylov methods, matrix decompositions, Fortran, QR, quicksort, FFT, integer relations and fast multipole.
6. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
7. **How Do Magnets Work? An Introduction to the Ising Model**. ThoughtBucket, 2026. _YouTube (ThoughtBucket)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=BHHoTagq03A)
   Introductory video on the Ising model of magnetism and its phase transition (content inferred from title).
8. ✅ **The algorithm that (eventually) revolutionized statistics - #SoMEpi**. Very Normal, 2024. _YouTube (Very Normal)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=Jr1GdNI3Vfo)
   Explains the 1953 Metropolis algorithm and Markov chain Monte Carlo from scratch.

---

_Filed by: m07-probability-statistics-information, m09-dynamics-applied-numerical, p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
