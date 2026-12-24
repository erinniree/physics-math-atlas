# SIR epidemic model and the reproduction number

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › SIR epidemic model and the reproduction number

_Also known as:_ Kermack-McKendrick model, compartmental models, R0, herd immunity

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1927 | Kermack, William O.; McKendrick, Anderson G.; Anderson, Roy M.; May, Robert M. |

**Origin work:** [A contribution to the mathematical theory of epidemics](https://doi.org/10.1098/rspa.1927.0118) (Kermack and McKendrick, 1927)

## What it is

Split a population into Susceptible, Infected and Recovered groups and write equations for how people move between them. An epidemic grows only if each infected person infects more than one other on average (R0 greater than 1).

## Why it matters in the big picture

Kermack and McKendrick's 1927 model is the basis of epidemic forecasting and vaccination policy, used heavily during COVID-19. It shows how a threshold, herd immunity, emerges from simple dynamics.

## Builds on

- [Mathematical modelling (how to build and judge models)](mathematical-modelling-method.md)
- [Network models (small worlds and scale-free networks)](network-models.md)
- [Ordinary differential equations (ODE)](../functional-analysis-and-pde/ordinary-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Network models (small worlds and scale-free networks)](network-models.md)

## MUST read/watch

1. **A contribution to the mathematical theory of epidemics**. Kermack, William O.; McKendrick, Anderson G., 1927. _Proceedings of the Royal Society A 115_. `undergrad · paper · origin`. [DOI 10.1098/rspa.1927.0118](https://doi.org/10.1098/rspa.1927.0118)
   The SIR model: a population split into Susceptible, Infected and Recovered, with the threshold result that an epidemic grows only if each case infects more than one other (the basic reproduction number).
2. **Mathematical Biology I: An Introduction**. Murray, James D., 2002. _Springer (3rd ed.; first ed. 1989)_. `grad · textbook · textbook`
   The classic textbook of mathematical biology: population dynamics, epidemics, oscillations, reaction-diffusion and pattern formation from leopard spots to butterfly wings.

## SHOULD read/watch

1. **Infectious Diseases of Humans: Dynamics and Control**. Anderson, Roy M.; May, Robert M., 1991. _Oxford University Press_. `grad · textbook · textbook`
   The standard reference on epidemic models used for public-health decisions: vaccination thresholds, herd immunity and control strategies.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
