# Stability of the solar system

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › [Celestial mechanics](README.md) › Stability of the solar system

_Also known as:_ solar system chaos, Laplace-Lagrange stability, Lyapunov time of the planets

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | active-research | ★★★★☆ | 1773 | Laplace, Pierre-Simon; Lagrange, Joseph-Louis; Poincaré, Henri; Laskar, Jacques; Wisdom, Jack |

**Origin work:** 🔗 [Traité de mécanique céleste (5 vols.)](https://lillonum.univ-lille.fr/s/lillonum/ark:/72505/bi6SV8) (Laplace, 1799)

## What it is

Will the planets keep their orbits forever, or can one be thrown out or collide? Laplace and Lagrange believed they had proved stability to first approximation; Poincaré showed the problem is far subtler; computer studies by Sussman and Wisdom (1988) and Laskar (1989) found the planets' motion is chaotic, with predictions losing accuracy after tens of millions of years.

## Why it matters in the big picture

It is the oldest open question of mechanics and the reason for many of its methods. The modern answer, chaotic but practically stable over the Sun's lifetime with a small chance of Mercury going unstable, also lets geologists date ancient climate cycles.

## Builds on

- [KAM theorem (Kolmogorov-Arnold-Moser)](kam-theorem.md)
- [Long-term numerical integration of the planets](computational-celestial-mechanics.md)
- [Orbital resonances and Kirkwood gaps](orbital-resonances.md)
- [Perturbation theory in celestial mechanics](celestial-perturbation-theory.md)
- [The three-body problem](../../MT3-change-continuity/dynamical-systems-and-chaos/three-body-problem.md) _(Dynamical systems and chaos, Change and continuity)_

## Leads to

- [Deterministic chaos and the butterfly effect](../../MT3-change-continuity/dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos, Change and continuity)_

## MUST read/watch

1. ✅ **A numerical experiment on the chaotic behaviour of the Solar System**. Laskar, Jacques, 1989. _Nature 338(6212), 237-238_. `research · paper · milestone`. [link](https://ui.adsabs.harvard.edu/abs/1989Natur.338..237L/abstract) · [DOI 10.1038/338237a0](https://doi.org/10.1038/338237a0)
   A 200-million-year computation of all the planets with averaged equations showed the solar system is chaotic: the inner planets' orbits, Earth's included, cannot be predicted beyond a few tens of millions of years.
2. 🔒 **Sur le problème des trois corps et les équations de la dynamique**. Poincaré, Henri, 1890. _Acta Mathematica 13, 1-270_. `research · paper · origin`. [link](https://zbmath.org/?q=an:22.0907.01)
   Poincaré's prize memoir on the three-body problem: in correcting an error he found that orbits near certain points tangle in an infinitely complicated way (homoclinic tangles), the first glimpse of chaos, and he invented the geometric, qualitative way of studying differential equations.

## SHOULD read/watch

1. ✅ **Numerical Evidence That the Motion of Pluto Is Chaotic**. Sussman, Gerald Jay; Wisdom, Jack, 1988. _Science 241(4864), 433-437_. `research · paper · milestone`. [DOI 10.1126/science.241.4864.433](https://doi.org/10.1126/science.241.4864.433)
   A specially built computer (the Digital Orrery) integrated the outer planets for 845 million years and found Pluto's orbit chaotic, the first strong evidence that the solar system is not clockwork.
2. ✅ **Existence of collisional trajectories of Mercury, Mars and Venus with the Earth**. Laskar, Jacques; Gastineau, Mickaël, 2009. _Nature 459, 817-819_. `research · paper · milestone`. [DOI 10.1038/nature08096](https://doi.org/10.1038/nature08096)
   2501 simulations of the full solar system over five billion years: in about one percent Mercury's orbit becomes unstable and it may collide with Venus or the Sun or even disturb Earth; the modern quantitative answer to Laplace's stability question.
3. ✅ **Small denominators and problems of stability of motion in classical and celestial mechanics**. Arnold, Vladimir I., 1963. _Russian Mathematical Surveys 18(6), 85-191_. `research · paper · origin`. [DOI 10.1070/rm1963v018n06abeh001143](https://doi.org/10.1070/rm1963v018n06abeh001143)
   Arnold's long paper proving Kolmogorov's claim for planetary-type systems: most orderly orbits survive small disturbances, giving the first rigorous partial answer to whether the solar system is stable.
4. ✅ **Celestial Encounters: The Origins of Chaos and Stability**. Diacu, Florin; Holmes, Philip, 1996. _Princeton University Press_. `popular · popular-book · learning`. [DOI 10.1515/9780691221830](https://doi.org/10.1515/9780691221830)
   A readable history of the n-body problem from Newton through Poincaré's prize memoir and KAM to modern chaos, written for non-specialists by two researchers in the field.
5. **Newton's Clock: Chaos in the Solar System**. Peterson, Ivars, 1993. _W. H. Freeman_. `popular · popular-book · learning`
   A science journalist's history of the stability question from Newton to the computer discovery of chaos in the planets' motion.
6. 🔗 **Chaos: Making a New Science**. Gleick, James, 1987. _Viking_. `popular · popular-book · learning`. [link](https://archive.org/details/ChaosMakingaNewScienceGleick1988)
   The bestseller that introduced the public to chaos: Lorenz's butterfly, strange attractors, turbulence and the end of the clockwork picture of Newtonian determinism.
7. 🔗 **Traité de mécanique céleste (5 vols.)**. Laplace, Pierre-Simon, 1799. _Duprat, Paris, 1799-1825; English transl. by Nathaniel Bowditch, Boston 1829-1839_. `research · historical-text · origin`. [link](https://lillonum.univ-lille.fr/s/lillonum/ark:/72505/bi6SV8)
   Laplace's monumental synthesis of eighteenth-century celestial mechanics, applying perturbation theory to planets, moons, tides and the shape of the Earth, and arguing that the solar system is stable; the high point of the clockwork universe.
8. ✅ **Solar System Dynamics**. Murray, Carl D.; Dermott, Stanley F., 1999. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9781139174817](https://doi.org/10.1017/cbo9781139174817)
   The standard modern textbook of celestial mechanics: two-body orbits, the restricted three-body problem and Lagrange points, perturbation theory, resonances, tides, rings and chaos.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **From Le Verrier's first works to the discovery of Neptune**. Laskar, Jacques, 2017. _Comptes Rendus Physique 18_. `undergrad · paper · survey`. [link](https://comptes-rendus.academie-sciences.fr/physique/item/10.1016/j.crhy.2017.10.011.pdf) · [DOI 10.1016/j.crhy.2017.10.011](https://doi.org/10.1016/j.crhy.2017.10.011)
- ⚠️ **Structure and Interpretation of Classical Mechanics**. Sussman, Gerald Jay; Wisdom, Jack, 2001. _MIT Press (free online)_. `grad · textbook · learning`. [link](https://openlibrary.org/works/OL16797774W) · ISBN [9780262194556](https://openlibrary.org/isbn/9780262194556)

</details>

---

_Filed by: p01-classical-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
