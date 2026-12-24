# Percolation

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Percolation

_Also known as:_ bond percolation, critical probability, percolation threshold

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★☆☆ | 1957 | Broadbent, Simon R.; Hammersley, John M.; Kesten, Harry; Smirnov, Stanislav; Duminil-Copin, Hugo; Broadbent, Simon; Hammersley, John |

**Origin work:** ✅ [Percolation processes: I. Crystals and mazes](https://doi.org/10.1017/S0305004100032680) (Broadbent and Hammersley, 1957)

## What it is

Randomly keep or remove each link of a grid with some probability and ask whether a connected path crosses the whole grid. There is a sharp threshold: below it only small clusters exist, above it a giant cluster appears.

## Why it matters in the big picture

The simplest geometric phase transition, with critical exponents and universality like magnets. It models porous rocks, epidemics, forest fires and network robustness, and is an area where mathematicians proved deep results (Smirnov, Duminil-Copin Fields Medals).

## Builds on

- [Graph theory and the Königsberg bridges](../graph-theory/graph-theory.md) _(Graph theory)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Random walk](random-walk.md)

## Leads to

- [Phase transitions](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/phase-transitions.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_
- [Renormalization group](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/renormalization-group.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_
- [Scale-free networks and preferential attachment](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/scale-free-networks.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md)
- [Universality and universality classes](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/universality.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **Percolation processes: I. Crystals and mazes**. Broadbent, Simon R.; Hammersley, John M., 1957. _Mathematical Proceedings of the Cambridge Philosophical Society_. `research · paper · origin`. [DOI 10.1017/s0305004100032680](https://doi.org/10.1017/s0305004100032680)
   Introduces percolation theory: randomly open or close the links of a lattice and ask when a giant connected path appears. The simplest model of a phase transition.
2. **Percolation (2nd edition)**. Grimmett, Geoffrey, 1999. _Springer (Grundlehren 321)_. `grad · textbook · textbook`
   The standard monograph on percolation: critical probability, cluster sizes, uniqueness of the infinite cluster and the two-dimensional theory.
3. ✅ **Critical percolation in the plane: conformal invariance, Cardy's formula, scaling limits**. Smirnov, Stanislav, 2001. _Comptes Rendus de l'Académie des Sciences, Série I_. `research · paper · milestone`. [link](https://doi.org/10.1016/S0764-4442%2801%2901991-7) · [DOI 10.1016/s0764-4442(01)01991-7](https://doi.org/10.1016/s0764-4442%2801%2901991-7)
   Proves that critical percolation on the triangular lattice is conformally invariant in the scaling limit (Cardy's formula), confirming physicists' predictions; part of the work cited for Smirnov's 2010 Fields Medal.
4. **Scaling and Renormalization in Statistical Physics**. Cardy, John, 1996. _Cambridge University Press_. `grad · textbook · textbook`
   Compact, elegant graduate introduction to the renormalization group in real space, with conformal invariance and percolation.

## SHOULD read/watch

1. ✅ **The critical probability of bond percolation on the square lattice equals 1/2**. Kesten, Harry, 1980. _Communications in Mathematical Physics_. `research · paper · milestone`. [DOI 10.1007/bf01197577](https://doi.org/10.1007/bf01197577)
   Proves the long-conjectured critical threshold 1/2 for bond percolation on the square grid, the first major rigorous result of the field.
2. 🔗 **Fields Medal 2022 citation: Hugo Duminil-Copin**. International Mathematical Union, 2022. _IMU_. `intro · encyclopedia · survey`. [link](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/IMU_Fields22_Duminil-Copin_citation.pdf)
   Prize citation for solving longstanding problems in the probabilistic theory of phase transitions, especially in dimensions three and four (continuity of the 3D transition, sharpness, FK percolation).
3. ✅ **The work of Hugo Duminil-Copin**. Grimmett, Geoffrey, 2022. _arXiv (ICM 2022 laudatio)_. `research · survey · survey`. [link](https://arxiv.org/abs/2207.02022) · [arXiv:2207.02022](https://arxiv.org/abs/2207.02022)
   Expert overview of Duminil-Copin's results on percolation and the Ising model and how they extend classical techniques to dependent models.
4. **Networks: An Introduction**. Newman, M. E. J., 2010. _Oxford University Press_. `grad · textbook · textbook`
   Standard graduate textbook of network science: measures, models, and processes such as percolation and epidemics on networks.
5. ✅ **Statistical Mechanics: Entropy, Order Parameters, and Complexity**. Sethna, James P., 2006. _Oxford University Press (2nd ed. 2021); free PDF from author_. `undergrad · textbook · textbook`. [link](https://sethna.lassp.cornell.edu/statistical_mechanics_entropy_order_parameters_and_complexity) · ISBN [9780198566762](https://openlibrary.org/isbn/9780198566762)
   Modern, broad and free: entropy as information, order parameters, critical phenomena and applications from biology to computer science.
6. ✅ **Conformal invariance in random cluster models. I. Holomorphic fermions in the Ising model**. Smirnov, Stanislav, 2010. _Annals of Mathematics 172, 1441_. `research · paper · milestone`. [DOI 10.4007/annals.2010.172.1441](https://doi.org/10.4007/annals.2010.172.1441)
   Proves that the critical 2D Ising model has conformal (angle-preserving) symmetry in the scaling limit; part of Smirnov's 2010 Fields Medal.

---

_Filed by: m07-probability-statistics-information, p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
