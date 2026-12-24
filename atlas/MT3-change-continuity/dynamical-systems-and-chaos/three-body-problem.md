# The three-body problem

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Dynamical systems and chaos](README.md) › The three-body problem

_Also known as:_ n-body problem, King Oscar prize problem, restricted three-body problem, Lagrange points, choreographies

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | active-research | ★★★☆☆ | 1890 | Poincaré, Henri; Laskar, Jacques; Chenciner, Alain; Montgomery, Richard; Newton, Isaac; Euler, Leonhard; Lagrange, Joseph-Louis; Sundman, Karl F. |

**Origin work:** 🔒 [Sur le problème des trois corps et les équations de la dynamique](https://zbmath.org/?q=an:22.0907.01) (Poincaré, 1890)

## What it is

Predict the motion of three bodies attracting each other by gravity. Two bodies give simple ellipses, but three already give motion that cannot in general be written in closed form; only special solutions (Euler's and Lagrange's 1772 configurations, the figure-eight orbit) are exactly known.

## Why it matters in the big picture

Trying to prove the solar system is stable, Poincaré found in 1890 that three-body orbits can tangle in endlessly complicated ways, the first discovery of chaos. Modern computers confirmed the planets are chaotic over tens of millions of years, and new periodic orbits like the figure-eight are still being found.

## Builds on

- [Geometric (symplectic) numerical integration](../numerical-and-scientific-computing/geometric-integration.md) _(Numerical analysis and scientific computing)_
- [Newton's law of universal gravitation](../../MT5-motion-fields-forces/birth-of-mechanics/universal-gravitation.md) _(The birth of mechanics, Motion, fields and forces (classical physics))_
- [Newton's laws of motion](../../MT5-motion-fields-forces/birth-of-mechanics/newtonian-mechanics.md) _(The birth of mechanics, Motion, fields and forces (classical physics))_
- [Ordinary differential equations (ODE)](../functional-analysis-and-pde/ordinary-differential-equations.md) _(Functional analysis and partial differential equations)_
- [Perturbation theory in celestial mechanics](../../MT5-motion-fields-forces/celestial-mechanics/celestial-perturbation-theory.md) _(Celestial mechanics, Motion, fields and forces (classical physics))_

## Leads to

- [Deterministic chaos and the butterfly effect](chaos.md)
- [Dynamical systems](dynamical-systems.md)
- [KAM theorem (Kolmogorov-Arnold-Moser)](../../MT5-motion-fields-forces/celestial-mechanics/kam-theorem.md) _(Celestial mechanics, Motion, fields and forces (classical physics))_
- [Stability of the solar system](../../MT5-motion-fields-forces/celestial-mechanics/stability-of-solar-system.md) _(Celestial mechanics, Motion, fields and forces (classical physics))_
- [Topology](../../MT2-space-shape/algebraic-topology/topology.md) _(Topology and algebraic topology, Space and shape)_

## MUST read/watch

1. 🔒 **Sur le problème des trois corps et les équations de la dynamique**. Poincaré, Henri, 1890. _Acta Mathematica 13, 1-270_. `research · paper · origin`. [link](https://zbmath.org/?q=an:22.0907.01)
   Poincaré's prize memoir on the three-body problem: in correcting an error he found that orbits near certain points tangle in an infinitely complicated way (homoclinic tangles), the first glimpse of chaos, and he invented the geometric, qualitative way of studying differential equations.
2. **Poincaré and the Three Body Problem**. Barrow-Green, June, 1997. _American Mathematical Society / London Mathematical Society (History of Mathematics 11)_. `undergrad · book · learning`
   The definitive history of King Oscar's prize competition and of the error in Poincaré's memoir whose correction revealed chaos.
3. ✅ **Celestial Encounters: The Origins of Chaos and Stability**. Diacu, Florin; Holmes, Philip, 1996. _Princeton University Press_. `popular · popular-book · learning`. [DOI 10.1515/9780691221830](https://doi.org/10.1515/9780691221830)
   A readable history of the n-body problem from Newton through Poincaré's prize memoir and KAM to modern chaos, written for non-specialists by two researchers in the field.

## SHOULD read/watch

1. ✅ **A numerical experiment on the chaotic behaviour of the Solar System**. Laskar, Jacques, 1989. _Nature 338(6212), 237-238_. `research · paper · milestone`. [link](https://ui.adsabs.harvard.edu/abs/1989Natur.338..237L/abstract) · [DOI 10.1038/338237a0](https://doi.org/10.1038/338237a0)
   A 200-million-year computation of all the planets with averaged equations showed the solar system is chaotic: the inner planets' orbits, Earth's included, cannot be predicted beyond a few tens of millions of years.
2. ✅ **Chaotic Evolution of the Solar System**. Sussman, Gerald Jay; Wisdom, Jack, 1992. _Science 257_. `research · paper · milestone`. [DOI 10.1126/science.257.5066.56](https://doi.org/10.1126/science.257.5066.56)
   A 100-million-year integration on a special-purpose computer confirmed that the whole planetary system is chaotic, using symplectic integrators designed for long-time accuracy.
3. ✅ **A remarkable periodic solution of the three-body problem in the case of equal masses**. Chenciner, Alain; Montgomery, Richard, 2000. _Annals of Mathematics 152(3), 881-901_. `research · paper · milestone`. [link](https://arxiv.org/abs/math/0011268) · [DOI 10.2307/2661357](https://doi.org/10.2307/2661357) · [arXiv:math/0011268](https://arxiv.org/abs/math/0011268)
   Proved the existence of the 'figure-eight' orbit in which three equal masses chase each other along one curve, reviving the search for new periodic solutions with variational methods and computers.
4. **The existence of noncollision singularities in Newtonian systems**. Xia, Zhihong, 1992. _Annals of Mathematics 135_. `research · paper · milestone`
   Xia showed that five point masses under Newton's gravity can fly off to infinity in finite time without colliding, settling the Painlevé conjecture from 1895.
5. ✅ **Les méthodes nouvelles de la mécanique céleste (3 vols.)**. Poincaré, Henri, 1892. _Gauthier-Villars, Paris, 1892-1899; English transl. AIP 1993_. `research · historical-text · origin`. [link](https://archive.org/details/lesmthodesnouv01poin)
   Poincaré's three-volume treatise turning celestial mechanics into qualitative dynamics: periodic orbits, asymptotic solutions, why perturbation series fail to converge, and integral invariants.
6. ✅ **Solar System Dynamics**. Murray, Carl D.; Dermott, Stanley F., 1999. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9781139174817](https://doi.org/10.1017/cbo9781139174817)
   The standard modern textbook of celestial mechanics: two-body orbits, the restricted three-body problem and Lagrange points, perturbation theory, resonances, tides, rings and chaos.
7. ✅ **Deterministic Nonperiodic Flow**. Lorenz, Edward N., 1963. _Journal of the Atmospheric Sciences 20(2)_. `research · paper · origin`. [link](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:DNF%3E2.0.CO;2) · [DOI 10.1175/1520-0469(1963)020&lt;0130:dnf&gt;2.0.co;2](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:dnf%3E2.0.co;2)
   Lorenz showed that three simple equations modelling convection have solutions that never repeat and are exquisitely sensitive to initial conditions (the butterfly effect), proving that determinism does not imply predictability and introducing the first strange attractor.
8. **Les méthodes nouvelles de la mécanique céleste**. Poincaré, Henri, 1892. _Gauthier-Villars, Paris (3 vols 1892-1899)_. `research · historical-text · origin`. [link](https://openlibrary.org/works/OL708904W) · ISBN [9780270867046](https://openlibrary.org/isbn/9780270867046)
   Poincaré's three-volume treatise turning celestial mechanics into a study of shapes of solutions: periodic orbits, invariant integrals, recurrence and the impossibility of simple exact solutions; the founding text of modern dynamical systems.

<details><summary>Also worth a look (COULD)</summary>

- **Newton's Clock: Chaos in the Solar System**. Peterson, Ivars, 1993. _W. H. Freeman_. `popular · popular-book · learning`
- ✅ **Symplectic maps for the n-body problem**. Wisdom, Jack; Holman, Matthew, 1991. _The Astronomical Journal 102_. `research · paper · milestone`. [DOI 10.1086/115978](https://doi.org/10.1086/115978)

</details>

---

_Filed by: m09-dynamics-applied-numerical, p01-classical-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
