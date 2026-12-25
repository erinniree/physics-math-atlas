# Random processes

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Random processes

Randomness that unfolds in time: random walks, Markov chains and Brownian motion, and the stochastic calculus used in physics, biology and finance.

10 concepts · 29 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_stochastic_processes["Stochastic processes"]
  c_brownian_motion["Brownian motion Wiener process"]
  c_markov_chains["Markov chains"]
  c_percolation["Percolation"]
  c_ito_calculus["Itô calculus stochastic integration"]
  c_random_walk["Random walk"]
  c_stochastic_differential_equations["Stochastic differential equations"]
  c_markov_chain_monte_carlo["Markov chain Monte Carlo MCMC"]
  c_schramm_loewner_evolution["Schramm-Loewner evolution SLE and conform…"]
  c_climate_modelling["Physical climate modelling"]
  c_atomic_hypothesis_confirmed(["Experimental proof that atoms exi…"])
  c_bayes_theorem(["Bayes’ theorem"])
  c_bayesian_inference(["Bayesian inference and its revival"])
  c_fluid_dynamics(["Fluid dynamics"])
  c_langevin_equation(["Langevin equation"])
  c_law_of_large_numbers(["Law of large numbers"])
  c_martingales(["Martingales"])
  c_monte_carlo_method(["Monte Carlo simulation Metropolis…"])
  c_partial_differential_equations(["Partial differential equations PDE"])
  c_phase_transitions(["Phase transitions"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_brownian_motion --> c_ito_calculus
  c_brownian_motion --> c_schramm_loewner_evolution
  c_brownian_motion --> c_stochastic_differential_equations
  c_brownian_motion --> c_stochastic_processes
  c_ito_calculus --> c_stochastic_differential_equations
  c_markov_chains --> c_markov_chain_monte_carlo
  c_markov_chains --> c_stochastic_processes
  c_percolation --> c_schramm_loewner_evolution
  c_random_walk --> c_brownian_motion
  c_random_walk --> c_markov_chains
  c_random_walk --> c_percolation
  c_random_walk --> c_schramm_loewner_evolution
  c_stochastic_processes --> c_brownian_motion
  c_stochastic_processes --> c_climate_modelling
  c_stochastic_processes --> c_ito_calculus
  c_stochastic_processes --> c_markov_chains
  c_stochastic_processes --> c_random_walk
  c_bayes_theorem --> c_markov_chain_monte_carlo
  c_bayesian_inference --> c_markov_chain_monte_carlo
  c_brownian_motion --> c_atomic_hypothesis_confirmed
  c_brownian_motion --> c_langevin_equation
  c_brownian_motion --> c_statistical_mechanics
  c_fluid_dynamics --> c_climate_modelling
  c_ito_calculus --> c_partial_differential_equations
  c_langevin_equation --> c_stochastic_processes
  c_law_of_large_numbers --> c_markov_chains
  c_law_of_large_numbers --> c_random_walk
  c_markov_chain_monte_carlo --> c_bayesian_inference
  c_markov_chain_monte_carlo --> c_statistical_mechanics
  c_markov_chains --> c_statistical_mechanics
  c_martingales --> c_ito_calculus
  c_martingales --> c_stochastic_differential_equations
  c_monte_carlo_method --> c_markov_chain_monte_carlo
  c_monte_carlo_method --> c_stochastic_processes
  c_percolation --> c_phase_transitions
  c_probability_theory --> c_brownian_motion
  c_probability_theory --> c_ito_calculus
  c_probability_theory --> c_percolation
  c_probability_theory --> c_stochastic_processes
  c_schramm_loewner_evolution --> c_phase_transitions
  c_stochastic_differential_equations --> c_fluid_dynamics
  c_stochastic_differential_equations --> c_partial_differential_equations
  c_stochastic_differential_equations --> c_statistical_mechanics
  c_stochastic_processes --> c_martingales
  c_stochastic_processes --> c_monte_carlo_method
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_brownian_motion,c_climate_modelling,c_ito_calculus,c_markov_chain_monte_carlo,c_markov_chains,c_percolation,c_random_walk,c_schramm_loewner_evolution,c_stochastic_differential_equations,c_stochastic_processes here
  class c_atomic_hypothesis_confirmed,c_bayes_theorem,c_bayesian_inference,c_fluid_dynamics,c_langevin_equation,c_law_of_large_numbers,c_martingales,c_monte_carlo_method,c_partial_differential_equations,c_phase_transitions,c_probability_theory,c_statistical_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)](https://openlibrary.org/isbn/9780471257080) — Feller | 1950 | undergrad | textbook | [Random walk](random-walk.md) |
| 2 | Markov Chains — Norris | 1997 | undergrad | textbook | [Markov chains](markov-chains.md) |
| 3 | Probability and Random Processes (3rd edition) — Grimmett and Stirzaker | 2001 | undergrad | textbook | [Stochastic processes](stochastic-processes.md) |
| 4 | ✅ [The Markov chain Monte Carlo revolution](https://doi.org/10.1090/S0273-0979-08-01238-X) — Diaconis | 2008 | undergrad | survey | [Markov chain Monte Carlo (MCMC)](markov-chain-monte-carlo.md) |
| 5 | ✅ [Statistics 110: Probability (Harvard), lecture videos and handouts](https://stat110.hsites.harvard.edu/) — Blitzstein | 2013 | undergrad | course | [Markov chains](markov-chains.md) |
| 6 | ✅ [Thermal Equilibrium of the Atmosphere with a Given Distribution of Relative Humidity](https://doi.org/10.1175/1520-0469%281967%29024%3C0241:TEOTAW%3E2.0.CO;2) — Manabe and Wetherald | 1967 | grad | paper | [Physical climate modelling](climate-modelling.md) |
| 7 | Brownian Motion and Stochastic Calculus (2nd edition) — Karatzas and Shreve | 1991 | grad | textbook | [Itô calculus (stochastic integration)](ito-calculus.md) |
| 8 | Scaling and Renormalization in Statistical Physics — Cardy | 1996 | grad | textbook | [Percolation](percolation.md) |
| 9 | Percolation (2nd edition) — Grimmett | 1999 | grad | textbook | [Percolation](percolation.md) |
| 10 | ✅ Stochastic Differential Equations: An Introduction with Applications (6th edition) — Øksendal | 2003 | grad | textbook | [Itô calculus (stochastic integration)](ito-calculus.md), [Stochastic differential equations](stochastic-differential-equations.md) |
| 11 | Brownian Motion — Mörters and Peres | 2010 | grad | textbook | [Brownian motion (Wiener process)](brownian-motion.md) |
| 12 | ✅ [Lectures on Kinetic Theory](https://www.damtp.cam.ac.uk/user/tong/kinetic.html) — Tong | 2012 | grad | lecture-notes | [Brownian motion (Wiener process)](brownian-motion.md) |
| 13 | ✅ [Bayesian Data Analysis (3rd edition)](https://sites.stat.columbia.edu/gelman/book/) — Gelman et al. | 2013 | grad | textbook | [Markov chain Monte Carlo (MCMC)](markov-chain-monte-carlo.md) |
| 14 | ✅ [Théorie de la spéculation](https://doi.org/10.24033/asens.476) — Bachelier | 1900 | research | paper | [Random walk](random-walk.md) |
| 15 | ✅ [Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen](https://doi.org/10.1002/andp.19053220806) — Einstein | 1905 | research | paper | [Brownian motion (Wiener process)](brownian-motion.md) |
| 16 | 🔒 [Extension of the law of large numbers to quantities depending on each other (Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga)](https://eudml.org/doc/128778) — Markov | 1906 | research | paper | [Markov chains](markov-chains.md) |
| 17 | ✅ [Mouvement brownien et grandeurs moleculaires](https://doi.org/10.1051/radium:01909006012035300) — Perrin | 1909 | research | paper | [Brownian motion (Wiener process)](brownian-motion.md) |
| 18 | ✅ [Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz](https://doi.org/10.1007/BF01458701) — Pólya | 1921 | research | paper | [Random walk](random-walk.md) |
| 19 | ⚠️ [Differential-Space](https://doi.org/10.1002/sapm192321131) — Wiener | 1923 | research | paper | [Brownian motion (Wiener process)](brownian-motion.md) |
| 20 | ✅ [On the Theory of the Brownian Motion](https://doi.org/10.1103/PhysRev.36.823) — Uhlenbeck and Ornstein | 1930 | research | paper | [Stochastic differential equations](stochastic-differential-equations.md) |
| 21 | ✅ [Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung](https://doi.org/10.1007/BF01457949) — Kolmogorov | 1931 | research | paper | [Stochastic processes](stochastic-processes.md) |
| 22 | ✅ [Stochastic integral](https://doi.org/10.3792/pia/1195572786) — Itô | 1944 | research | paper | [Itô calculus (stochastic integration)](ito-calculus.md), [Stochastic differential equations](stochastic-differential-equations.md) |
| 23 | ✅ [Equation of State Calculations by Fast Computing Machines](https://doi.org/10.1063/1.1699114) — Metropolis et al. | 1953 | research | paper | [Markov chain Monte Carlo (MCMC)](markov-chain-monte-carlo.md) |
| 24 | ✅ Stochastic Processes — Doob | 1953 | research | textbook | [Stochastic processes](stochastic-processes.md) |
| 25 | ✅ [Percolation processes: I. Crystals and mazes](https://doi.org/10.1017/S0305004100032680) — Broadbent and Hammersley | 1957 | research | paper | [Percolation](percolation.md) |
| 26 | ✅ [Stochastic climate models Part I. Theory](https://doi.org/10.1111/j.2153-3490.1976.tb00696.x) — Hasselmann | 1976 | research | paper | [Physical climate modelling](climate-modelling.md) |
| 27 | ✅ [Scaling limits of loop-erased random walks and uniform spanning trees](https://doi.org/10.1007/BF02803524) — Schramm | 2000 | research | paper | [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md) |
| 28 | ✅ [Critical percolation in the plane: conformal invariance, Cardy's formula, scaling limits](https://doi.org/10.1016/S0764-4442%2801%2901991-7) — Smirnov | 2001 | research | paper | [Percolation](percolation.md), [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md) |
| 29 | Conformally Invariant Processes in the Plane — Lawler | 2005 | research | textbook | [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Brownian motion (Wiener process)](brownian-motion.md) | structure | 1905 | ★★★☆☆ | settled | 5 | 12 |
| [Markov chains](markov-chains.md) | structure | 1906 | ★★☆☆☆ | settled | 3 | 7 |
| [Random walk](random-walk.md) | structure | 1921 | ★★☆☆☆ | settled | 3 | 3 |
| [Stochastic processes](stochastic-processes.md) | framework | 1931 | ★★★☆☆ | settled | 3 | 8 |
| [Itô calculus (stochastic integration)](ito-calculus.md) | technique | 1944 | ★★★★☆ | settled | 3 | 6 |
| [Stochastic differential equations](stochastic-differential-equations.md) | framework | 1944 | ★★★★☆ | active-research | 3 | 6 |
| [Markov chain Monte Carlo (MCMC)](markov-chain-monte-carlo.md) | technique | 1953 | ★★★☆☆ | active-research | 3 | 8 |
| [Percolation](percolation.md) | theory | 1957 | ★★★☆☆ | active-research | 4 | 6 |
| [Physical climate modelling](climate-modelling.md) | framework | 1967 | ★★★☆☆ | active-research | 2 | 3 |
| [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md) | theory | 2000 | ★★★★★ | active-research | 3 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
