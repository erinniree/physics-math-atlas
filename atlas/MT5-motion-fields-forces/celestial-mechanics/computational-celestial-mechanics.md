# Long-term numerical integration of the planets

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › [Celestial mechanics](README.md) › Long-term numerical integration of the planets

_Also known as:_ Digital Orrery, symplectic integrators, numerical n-body simulation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1988 | Sussman, Gerald Jay; Wisdom, Jack; Laskar, Jacques |

**Origin work:** ✅ [Numerical Evidence That the Motion of Pluto Is Chaotic](https://doi.org/10.1126/science.241.4864.433) (Sussman and Wisdom, 1988)

## What it is

Using computers to follow the planets' motion for hundreds of millions or billions of years, with special methods (symplectic integrators) that respect the geometry of Hamiltonian mechanics so errors do not pile up. Sussman and Wisdom's Digital Orrery (1988) and Laskar's averaged equations (1989) were the breakthroughs.

## Why it matters in the big picture

Computation answered what three centuries of analysis could not: the solar system is chaotic. The same methods now model exoplanet systems, galaxy dynamics and the astronomical clock used to date Earth's climate history.

## Builds on

- [Hamiltonian mechanics](../analytical-mechanics/hamiltonian-mechanics.md) _(Analytical mechanics)_
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_
- [Symplectic geometry of mechanics](../analytical-mechanics/symplectic-geometry.md) _(Analytical mechanics)_

## Leads to

- [Deterministic chaos and the butterfly effect](../../MT3-change-continuity/dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos, Change and continuity)_
- [Stability of the solar system](stability-of-solar-system.md)

## MUST read/watch

1. ✅ **A numerical experiment on the chaotic behaviour of the Solar System**. Laskar, Jacques, 1989. _Nature 338(6212), 237-238_. `research · paper · milestone`. [link](https://ui.adsabs.harvard.edu/abs/1989Natur.338..237L/abstract) · [DOI 10.1038/338237a0](https://doi.org/10.1038/338237a0)
   A 200-million-year computation of all the planets with averaged equations showed the solar system is chaotic: the inner planets' orbits, Earth's included, cannot be predicted beyond a few tens of millions of years.
2. ✅ **Numerical Evidence That the Motion of Pluto Is Chaotic**. Sussman, Gerald Jay; Wisdom, Jack, 1988. _Science 241(4864), 433-437_. `research · paper · milestone`. [DOI 10.1126/science.241.4864.433](https://doi.org/10.1126/science.241.4864.433)
   A specially built computer (the Digital Orrery) integrated the outer planets for 845 million years and found Pluto's orbit chaotic, the first strong evidence that the solar system is not clockwork.

## SHOULD read/watch

1. ✅ **Existence of collisional trajectories of Mercury, Mars and Venus with the Earth**. Laskar, Jacques; Gastineau, Mickaël, 2009. _Nature 459, 817-819_. `research · paper · milestone`. [DOI 10.1038/nature08096](https://doi.org/10.1038/nature08096)
   2501 simulations of the full solar system over five billion years: in about one percent Mercury's orbit becomes unstable and it may collide with Venus or the Sun or even disturb Earth; the modern quantitative answer to Laplace's stability question.
2. ⚠️ **Structure and Interpretation of Classical Mechanics**. Sussman, Gerald Jay; Wisdom, Jack, 2001. _MIT Press (free online)_. `grad · textbook · learning`. [link](https://openlibrary.org/works/OL16797774W) · ISBN [9780262194556](https://openlibrary.org/isbn/9780262194556)
   Teaches Lagrangian and Hamiltonian mechanics by writing computer programs that compute them, by a computer scientist and the astronomer who showed Pluto's orbit is chaotic.
3. ✅ **Solar System Dynamics**. Murray, Carl D.; Dermott, Stanley F., 1999. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9781139174817](https://doi.org/10.1017/cbo9781139174817)
   The standard modern textbook of celestial mechanics: two-body orbits, the restricted three-body problem and Lagrange points, perturbation theory, resonances, tides, rings and chaos.
4. **The Stability of The Solar System - Scott Tremaine**. Tremaine, Scott, 2014. _YouTube (Serious Science)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=97Dg2sWXUiM)
   Scott Tremaine explains the history from Laplace's perturbation theory to computer integrations showing the solar system is chaotic but probably stable for billions of years.
5. **Stability and Chaos in the Solar System. From Poincaré to the present**. Institut Henri Poincaré, 2013. _YouTube (Institut Henri Poincaré)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=Ycs0wHku5Cw)
   Lecture tracing celestial perturbation theory from Poincaré to modern numerical studies of solar-system chaos.

---

_Filed by: p01-classical-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
