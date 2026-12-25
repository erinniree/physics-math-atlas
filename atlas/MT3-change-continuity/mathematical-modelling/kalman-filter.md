# Kalman filter

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Kalman filter

_Also known as:_ linear quadratic estimation, state estimation, data assimilation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1960 | Kalman, Rudolf E. |

**Origin work:** ✅ [A New Approach to Linear Filtering and Prediction Problems](https://doi.org/10.1115/1.3662552) (Kalman, 1960)

## What it is

A step-by-step recipe that blends what a model predicts with what noisy sensors measure, weighting each by how reliable it is, to give the best current estimate of a system's state. It updates as each new measurement arrives.

## Why it matters in the big picture

Kalman's 1960 filter guided Apollo to the Moon and now runs in GPS, phones, aircraft and economic forecasting; its descendants assimilate observations into weather models. It joined probability, linear algebra and control into one practical tool.

## Builds on

- [Feedback and optimal control theory](feedback-control.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](../../MT4-chance-information-computation/measure-theoretic-probability/probability-theory.md) _(Modern probability theory, Chance, information and computation)_

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md)
- [Numerical weather prediction](numerical-weather-prediction.md)

## MUST read/watch

1. ✅ **A New Approach to Linear Filtering and Prediction Problems**. Kalman, Rudolf E., 1960. _Journal of Basic Engineering 82_. `research · paper · origin`. [DOI 10.1115/1.3662552](https://doi.org/10.1115/1.3662552)
   The Kalman filter: a recursive recipe that combines a model's prediction with noisy measurements to give the best estimate of a system's state, used in Apollo navigation, GPS, phones and weather data assimilation.
2. ✅ **Feedback Systems: An Introduction for Scientists and Engineers**. Åström, Karl J.; Murray, Richard M., 2008. _Princeton University Press (free online edition)_. `undergrad · textbook · textbook`
   A modern, freely available introduction to feedback and control for scientists, from cruise control to biology, covering stability, frequency response and state estimation.

## SHOULD read/watch

1. ✅ **Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control**. Brunton, Steven L.; Kutz, J. Nathan, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108380690](https://doi.org/10.1017/9781108380690)
   A textbook with free lecture videos on SVD, randomized linear algebra, compressed sensing, dynamic mode decomposition and SINDy, the toolbox for learning dynamics from data.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
