# Numerical weather prediction

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Numerical weather prediction

_Also known as:_ weather forecasting by computer, climate modelling

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| discovery | active-research | ★★★☆☆ | 1950 | Richardson, Lewis Fry; Charney, Jule G.; von Neumann, John; Lorenz, Edward N. |

**Origin work:** ✅ Numerical Integration of the Barotropic Vorticity Equation (Charney et al., 1950)

## What it is

Forecasting the weather by solving the physical equations of the atmosphere on a computer grid, starting from current observations. Richardson imagined it in 1922; Charney and von Neumann first did it in 1950 on ENIAC.

## Why it matters in the big picture

It was the first great application of scientific computing and showed the power and limits of simulation: Lorenz's discovery of chaos came from it and explains why forecasts fail beyond about two weeks. Modern ensemble and AI forecasting both build on it.

## Builds on

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md)
- [Deterministic chaos and the butterfly effect](../dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos)_
- [Finite differences, the CFL condition and stability of PDE schemes](../numerical-and-scientific-computing/finite-difference-methods.md) _(Numerical analysis and scientific computing)_
- [Fluid dynamics](../../MT5-motion-fields-forces/continuum-and-fluid-mechanics/fluid-dynamics.md) _(Fluids and continuous materials, Motion, fields and forces (classical physics))_
- [Kalman filter](kalman-filter.md)
- [Scientific computing and computer simulation](../numerical-and-scientific-computing/scientific-computing.md) _(Numerical analysis and scientific computing)_

## Leads to

- [Deterministic chaos and the butterfly effect](../dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos)_

## MUST read/watch

1. ✅ **Numerical Integration of the Barotropic Vorticity Equation**. Charney, Jule G.; Fjørtoft, Ragnar; von Neumann, John, 1950. _Tellus 2_. `research · paper · milestone`
   The first successful computer weather forecast, made on ENIAC, which launched numerical weather prediction and computational science.
2. ✅ **Weather Prediction by Numerical Process**. Richardson, Lewis Fry, 1922. _Cambridge University Press_. `research · historical-text · origin`
   Richardson's visionary plan to forecast weather by solving the equations of the atmosphere on a grid, with a hand-computed (and failed) trial forecast and his dream of a 'forecast factory' of human computers.

## SHOULD read/watch

1. ✅ **Deterministic Nonperiodic Flow**. Lorenz, Edward N., 1963. _Journal of the Atmospheric Sciences 20(2)_. `research · paper · origin`. [link](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:DNF%3E2.0.CO;2) · [DOI 10.1175/1520-0469(1963)020&lt;0130:dnf&gt;2.0.co;2](https://doi.org/10.1175/1520-0469%281963%29020%3C0130:dnf%3E2.0.co;2)
   Lorenz showed that three simple equations modelling convection have solutions that never repeat and are exquisitely sensitive to initial conditions (the butterfly effect), proving that determinism does not imply predictability and introducing the first strange attractor.
2. ✅ **A New Approach to Linear Filtering and Prediction Problems**. Kalman, Rudolf E., 1960. _Journal of Basic Engineering 82_. `research · paper · origin`. [DOI 10.1115/1.3662552](https://doi.org/10.1115/1.3662552)
   The Kalman filter: a recursive recipe that combines a model's prediction with noisy measurements to give the best estimate of a system's state, used in Apollo navigation, GPS, phones and weather data assimilation.
3. **The Emergence of Numerical Weather Prediction: Richardson's Dream**. Lynch, Peter, 2006. _Cambridge University Press_. `undergrad · textbook · learning`
   Reconstructs Richardson's 1922 hand-computed forecast, explains why it failed (unbalanced initial data and the CFL limit) and how the first computer forecasts of 1950 succeeded.
4. **The Weather Machine: A Journey Inside the Forecast**. Blum, Andrew, 2019. _Ecco_. `popular · popular-book · learning`
   A popular account of the global system of observations, supercomputer models and data assimilation behind modern weather forecasts.
5. **How are weather forecasts made?**. EUMETSAT, 2016. _EUMETSAT (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=fdErsR8_NaU)
   A short explainer on how observations feed numerical models of the atmosphere to produce forecasts.
6. **A Vast Machine: Computer Models, Climate Data, and the Politics of Global Warming**. Edwards, Paul N., 2010. _MIT Press_. `popular · popular-book · learning`
   A history of how weather and climate models and the global data networks behind them were built, and how model and data depend on each other.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
