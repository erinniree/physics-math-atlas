# Markov chain Monte Carlo (MCMC)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Markov chain Monte Carlo (MCMC)

_Also known as:_ Metropolis algorithm, Metropolis-Hastings, Gibbs sampling, simulated annealing

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★☆☆ | 1953 | Metropolis, Nicholas; Rosenbluth, Arianna W.; Rosenbluth, Marshall N.; Teller, Augusta H.; Teller, Edward; Hastings, W. Keith; Geman, Stuart; Geman, Donald |

**Origin work:** ✅ [Equation of State Calculations by Fast Computing Machines](https://doi.org/10.1063/1.1699114) (Metropolis et al., 1953)

## What it is

Sample from a complicated probability distribution by running a cleverly designed random walk (a Markov chain) whose long-run behaviour is that distribution. The Metropolis algorithm of 1953 is the original.

## Why it matters in the big picture

Listed among the top algorithms of the 20th century, MCMC made statistical physics simulations and practical Bayesian statistics possible, from the Ising model to cosmology and genetics.

## Builds on

- [Bayes' theorem](../classical-probability/bayes-theorem.md) _(Classical probability)_
- [Bayesian inference and its revival](../statistics-and-inference/bayesian-inference.md) _(Statistics and inference)_
- [Markov chains](markov-chains.md)
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_

## Leads to

- [Bayesian inference and its revival](../statistics-and-inference/bayesian-inference.md) _(Statistics and inference)_
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Equation of State Calculations by Fast Computing Machines**. Metropolis, Nicholas; Rosenbluth, Arianna W.; Rosenbluth, Marshall N. et al., 1953. _The Journal of Chemical Physics_. `research · paper · origin`. [DOI 10.1063/1.1699114](https://doi.org/10.1063/1.1699114)
   Introduces the Metropolis algorithm: a random walk that samples states with the right probabilities so averages can be computed by simulation. It is the origin of Markov chain Monte Carlo, used in physics, chemistry and Bayesian statistics.
2. ✅ **The Markov chain Monte Carlo revolution**. Diaconis, Persi, 2008. _Bulletin of the American Mathematical Society_. `undergrad · survey · survey`. [DOI 10.1090/s0273-0979-08-01238-x](https://doi.org/10.1090/s0273-0979-08-01238-x)
   A readable survey (starting with decoding a prison message) of how MCMC works and why it converges, and how it changed science.
3. ✅ **Bayesian Data Analysis (3rd edition)**. Gelman, Andrew; Carlin, John B.; Stern, Hal S. et al., 2013. _Chapman and Hall/CRC_. `grad · textbook · textbook`. [link](https://sites.stat.columbia.edu/gelman/book/) · ISBN [9781439840955](https://openlibrary.org/isbn/9781439840955)
   The standard textbook of applied Bayesian statistics: building hierarchical models, computing posteriors with MCMC, and checking models against data. Free PDF for non-commercial use.

## SHOULD read/watch

1. ✅ **Monte Carlo Sampling Methods Using Markov Chains and Their Applications**. Hastings, W. Keith, 1970. _Biometrika_. `research · paper · milestone`. [DOI 10.1093/biomet/57.1.97](https://doi.org/10.1093/biomet/57.1.97)
   Generalises the Metropolis algorithm to arbitrary proposal moves (Metropolis-Hastings), bringing MCMC to statisticians.
2. ✅ **Stochastic Relaxation, Gibbs Distributions, and the Bayesian Restoration of Images**. Geman, Stuart; Geman, Donald, 1984. _IEEE Transactions on Pattern Analysis and Machine Intelligence_. `research · paper · origin`. [DOI 10.1109/tpami.1984.4767596](https://doi.org/10.1109/tpami.1984.4767596)
   Introduces the Gibbs sampler (and simulated annealing for images): update one variable at a time from its conditional distribution.
3. ✅ **Sampling-Based Approaches to Calculating Marginal Densities**. Gelfand, Alan E.; Smith, Adrian F. M., 1990. _Journal of the American Statistical Association_. `research · paper · milestone`. [DOI 10.1080/01621459.1990.10476213](https://doi.org/10.1080/01621459.1990.10476213)
   Showed statisticians that Gibbs sampling can compute Bayesian answers for realistic models, sparking the MCMC revolution and the Bayesian revival of the 1990s.
4. **Monte Carlo Statistical Methods (2nd edition)**. Robert, Christian P.; Casella, George, 2004. _Springer_. `grad · textbook · textbook`
   Graduate text on simulation-based statistics: random variable generation, Monte Carlo integration, Metropolis-Hastings and Gibbs sampling.
5. **Markov Chains and Mixing Times (2nd edition)**. Levin, David A.; Peres, Yuval; Wilmer, Elizabeth L., 2017. _American Mathematical Society_. `grad · textbook · textbook`
   How fast does a random process forget where it started (how many shuffles mix a deck)? The standard modern text on mixing times, free PDF from the authors.
6. ✅ **Optimization by Simulated Annealing**. Kirkpatrick, Scott; Gelatt, C. D.; Vecchi, Mario P., 1983. _Science_. `research · paper · origin`. [DOI 10.1126/science.220.4598.671](https://doi.org/10.1126/science.220.4598.671)
   Borrows the physics of slowly cooling metal to search huge combinatorial spaces such as chip layouts and travelling-salesman tours. A bridge between statistical mechanics and optimisation.
7. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
8. **Markov Chain Monte Carlo Explained in 10 Minutes**. SISL, 2025. _YouTube_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=3qodjHRUxAo)
   A short explanation of how a cleverly designed random walk, such as Metropolis-Hastings, samples from a distribution that cannot be computed directly.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
