# Feedback and optimal control theory

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Feedback and optimal control theory

_Also known as:_ control theory, stability of feedback systems, optimal control, dynamic programming

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★★★☆☆ | 1868 | Maxwell, James Clerk; Nyquist, Harry; Wiener, Norbert; Pontryagin, Lev S.; Bellman, Richard |

**Origin work:** ⚠️ [On Governors](https://doi.org/10.1098/rspl.1867.0055) (Maxwell, 1868)

## What it is

The mathematics of steering a system, from a thermostat to a rocket, by measuring what it does and correcting it. It asks when feedback keeps a system stable and how to choose the best control.

## Why it matters in the big picture

Starting from Maxwell's governors and Nyquist's amplifiers, control theory underpins autopilots, robotics, industrial processes and biology's own regulation. Pontryagin and Bellman's optimal control ideas lead directly to modern reinforcement learning.

## Builds on

- [Lyapunov stability and Lyapunov functions](../dynamical-systems-and-chaos/lyapunov-stability.md) _(Dynamical systems and chaos)_
- [Ordinary differential equations (ODE)](../functional-analysis-and-pde/ordinary-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Kalman filter](kalman-filter.md)

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. **Feedback Systems: An Introduction for Scientists and Engineers**. Åström, Karl J.; Murray, Richard M., 2008. _Princeton University Press (free online edition)_. `undergrad · textbook · textbook`
   A modern, freely available introduction to feedback and control for scientists, from cruise control to biology, covering stability, frequency response and state estimation.
2. ⚠️ **On Governors**. Maxwell, James Clerk, 1868. _Proceedings of the Royal Society of London 16_. `research · paper · origin`. [DOI 10.1098/rspl.1867.0055](https://doi.org/10.1098/rspl.1867.0055)
   Maxwell analysed the steam-engine governor mathematically and found the conditions for it to be stable rather than oscillate, the first paper of control theory.

## SHOULD read/watch

1. ⚠️ **Regeneration Theory**. Nyquist, Harry, 1932. _Bell System Technical Journal 11_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1932.tb02344.x](https://doi.org/10.1002/j.1538-7305.1932.tb02344.x)
   The Nyquist stability criterion: read off from a frequency-response plot whether a feedback amplifier will be stable, a pillar of classical control engineering.
2. **Cybernetics: Or Control and Communication in the Animal and the Machine**. Wiener, Norbert, 1948. _MIT Press / Wiley_. `intro · book · origin`
   Wiener's influential book arguing that feedback and information unify the study of machines, animals and societies; it named cybernetics.
3. **The Mathematical Theory of Optimal Processes**. Pontryagin, Lev S.; Boltyanskii, V. G.; Gamkrelidze, R. V. et al., 1962. _Interscience (Russian original 1961)_. `research · book · origin`
   The maximum principle of optimal control: how to steer a system (a rocket, an economy) to minimise cost, extending the calculus of variations.
4. **Dynamic Programming**. Bellman, Richard, 1957. _Princeton University Press_. `research · book · origin`
   Bellman's principle of optimality: solve a multi-stage decision problem by working backwards, the root of optimal control algorithms and of reinforcement learning.
5. ✅ **Controlling chaos**. Ott, Edward; Grebogi, Celso; Yorke, James A., 1990. _Physical Review Letters 64_. `research · paper · milestone`. [DOI 10.1103/physrevlett.64.1196](https://doi.org/10.1103/physrevlett.64.1196)
   The OGY method: tiny well-timed nudges can stabilise one of the many unstable periodic orbits inside a chaotic attractor, turning chaos's sensitivity into an advantage.
6. ⚠️ **Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control**. Brunton, Steven L.; Kutz, J. Nathan, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108380690](https://doi.org/10.1017/9781108380690)
   A textbook with free lecture videos on SVD, randomized linear algebra, compressed sensing, dynamic mode decomposition and SINDy, the toolbox for learning dynamics from data.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
