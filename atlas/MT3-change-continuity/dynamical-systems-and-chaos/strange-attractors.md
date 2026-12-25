# Strange attractors

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Dynamical systems and chaos](README.md) › Strange attractors

_Also known as:_ chaotic attractor, Lorenz attractor, Hénon attractor

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | active-research | ★★★☆☆ | 1971 | Ruelle, David; Takens, Floris; Lorenz, Edward N.; Hénon, Michel; Tucker, Warwick |

**Origin work:** ✅ [On the nature of turbulence](https://doi.org/10.1007/BF01646553) (Ruelle and Takens, 1971)

## What it is

The shape in state space that a chaotic system settles onto: trajectories are drawn to it but wander over it forever without repeating. It is made by endless stretching and folding, so it has fractal fine structure.

## Why it matters in the big picture

Strange attractors gave chaos a geometric shape and a theory of turbulence (Ruelle-Takens). Proving that the Lorenz attractor really exists took until 1999-2002 and a computer-assisted proof, a landmark for rigorous computation.

## Builds on

- [Deterministic chaos and the butterfly effect](chaos.md)
- [Fractals and fractal dimension](fractals.md)

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](../mathematical-modelling/data-driven-dynamics.md) _(Mathematical modelling)_
- [Fluid dynamics](../../MT5-motion-fields-forces/continuum-and-fluid-mechanics/fluid-dynamics.md) _(Fluids and continuous materials, Motion, fields and forces (classical physics))_

## MUST read/watch

1. ✅ **On the nature of turbulence**. Ruelle, David; Takens, Floris, 1971. _Communications in Mathematical Physics 20_. `research · paper · origin`. [DOI 10.1007/bf01646553](https://doi.org/10.1007/bf01646553)
   Ruelle and Takens coined 'strange attractor' and argued that turbulence begins not by piling up ever more frequencies (Landau's picture) but by a quick transition to chaotic motion on a strange attractor.
2. ✅ **Deterministic Nonperiodic Flow**. Lorenz, Edward N., 1963. _Journal of the Atmospheric Sciences 20(2)_. `research · paper · origin`. [link](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:DNF%3E2.0.CO;2) · [DOI 10.1175/1520-0469(1963)020&lt;0130:dnf&gt;2.0.co;2](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:dnf%3E2.0.co;2)
   Lorenz showed that three simple equations modelling convection have solutions that never repeat and are exquisitely sensitive to initial conditions (the butterfly effect), proving that determinism does not imply predictability and introducing the first strange attractor.
3. **Nonlinear Dynamics and Chaos**. Strogatz, Steven H., 1994. _Addison-Wesley / Westview_. `undergrad · textbook · textbook`. ISBN [9780201543445](https://openlibrary.org/isbn/9780201543445)
   The best first textbook on the subject: geometric, picture-driven and full of real applications, from fixed points and bifurcations to the Lorenz equations, the logistic map and fractals, needing only calculus.

## SHOULD read/watch

1. ✅ **A two-dimensional mapping with a strange attractor**. Hénon, Michel, 1976. _Communications in Mathematical Physics 50_. `research · paper · milestone`. [DOI 10.1007/bf01608556](https://doi.org/10.1007/bf01608556)
   Hénon reduced the Lorenz flow to a simple map of the plane whose attractor has a visible fractal, stretched-and-folded structure; it became the standard laboratory example of a strange attractor.
2. ✅ **A rigorous ODE solver and Smale's 14th problem**. Tucker, Warwick, 2002. _Foundations of Computational Mathematics 2_. `research · paper · milestone`. [DOI 10.1007/s002080010018](https://doi.org/10.1007/s002080010018)
   Tucker used a computer-assisted proof with guaranteed error bounds to show that the Lorenz attractor really exists as a robust strange attractor, solving one of Smale's problems for the 21st century and showing computers can prove theorems about chaos.
3. ✅ **Measuring the strangeness of strange attractors**. Grassberger, Peter; Procaccia, Itamar, 1983. _Physica D 9_. `research · paper · milestone`. [link](https://doi.org/10.1016/0167-2789%2883%2990298-1) · [DOI 10.1016/0167-2789(83)90298-1](https://doi.org/10.1016/0167-2789%2883%2990298-1)
   Introduced the correlation dimension, a simple way to estimate the fractal dimension of an attractor from measured data, widely used to look for chaos in experiments.
4. ✅ **Chaos in Dynamical Systems**. Ott, Edward, 1993. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511803260](https://doi.org/10.1017/cbo9780511803260)
   The physicist's graduate text on chaos: fractal dimensions of attractors, Lyapunov exponents, transient chaos, Hamiltonian chaos and the control of chaos.
5. ✅ **Mathematical problems for the next century**. Smale, Steve, 1998. _The Mathematical Intelligencer 20(2)_. `undergrad · paper · origin`. [DOI 10.1007/bf03025291](https://doi.org/10.1007/bf03025291)
   At Arnold's invitation Smale proposed 18 problems for the 21st century in the spirit of Hilbert, including the Riemann hypothesis, the Poincare conjecture, P versus NP and limits of intelligence; problem 14 (the Lorenz attractor) was solved by Tucker in 2002.
6. 🔗 **Chaos: Making a New Science**. Gleick, James, 1987. _Viking_. `popular · popular-book · learning`. [link](https://archive.org/details/ChaosMakingaNewScienceGleick1988)
   The bestseller that introduced the public to chaos: Lorenz's butterfly, strange attractors, turbulence and the end of the clockwork picture of Newtonian determinism.
7. **Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields**. Guckenheimer, John; Holmes, Philip, 1983. _Springer (Applied Mathematical Sciences 42)_. `grad · textbook · textbook`
   The graduate classic that brought Smale-school geometric dynamics to engineers and physicists: centre manifolds, normal forms, bifurcations, horseshoes and the Lorenz system.
8. ✅ **Detecting strange attractors in turbulence**. Takens, Floris, 1981. _Lecture Notes in Mathematics 898 (Springer)_. `research · paper · origin`. [DOI 10.1007/bfb0091924](https://doi.org/10.1007/bfb0091924)
   Takens' embedding theorem: from a single measured time series one can reconstruct a faithful copy of the hidden attractor using delayed copies of the signal, the basis of nonlinear time-series analysis.
9. ⚠️ **Does God Play Dice? The Mathematics of Chaos**. Stewart, Ian, 1989. _Blackwell_. `popular · popular-book · learning`. [link](https://archive.org/details/doesgodplaydicem0000stew) · ISBN [9780631168478](https://openlibrary.org/isbn/9780631168478)
   A mathematician's popular explanation of chaos theory, more about the mathematics than Gleick's book: phase space, attractors, period doubling and what chaos means for prediction.
10. ✅ **Chaos: A Mathematical Adventure**. Ghys, Étienne; Leys, Jos; Alvarez, Aurélien, 2013. _chaos-math.org (free film, 9 chapters)_. `popular · video · learning`. [link](https://www.chaos-math.org/en.html)
   A free animated film by a leading dynamicist walking from Newton through Poincaré, Smale and Lorenz to statistical views of chaos; beautiful and accurate.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
