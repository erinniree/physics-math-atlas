# Universal approximation theorem

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Universal approximation theorem

_Also known as:_ neural networks as function approximators

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | active-research | ★★★★☆ | 1989 | Cybenko, George; Hornik, Kurt; Stinchcombe, Maxwell; White, Halbert |

**Origin work:** ✅ [Approximation by superpositions of a sigmoidal function](https://doi.org/10.1007/BF02551274) (Cybenko, 1989)

## What it is

A neural network with a single hidden layer of enough simple units can approximate any continuous function as closely as you like. It says networks are flexible enough, though not how to find the weights or how many units are needed.

## Why it matters in the big picture

Proved in 1989, it gave the theoretical licence for using neural networks as general-purpose models and links them to classical approximation theory. Why deep networks generalise so well in practice remains an open research question.

## Builds on

- [Approximation theory and spectral methods](../numerical-and-scientific-computing/spectral-methods-approximation.md) _(Numerical analysis and scientific computing)_
- [Backpropagation and gradient-based learning](backpropagation.md)
- [Functional analysis](../functional-analysis-and-pde/functional-analysis.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md)

## MUST read/watch

1. ✅ **Approximation by superpositions of a sigmoidal function**. Cybenko, George, 1989. _Mathematics of Control, Signals, and Systems 2_. `research · paper · origin`. [DOI 10.1007/bf02551274](https://doi.org/10.1007/bf02551274)
   The universal approximation theorem: a neural network with one hidden layer of enough units can approximate any continuous function as closely as wanted.
2. ⚠️ **Deep Learning**. Goodfellow, Ian; Bengio, Yoshua; Courville, Aaron, 2016. _MIT Press (free online at deeplearningbook.org)_. `grad · textbook · textbook`. [link](https://www.deeplearningbook.org/)
   The standard textbook on the mathematics of deep learning: linear algebra, probability, numerical computation, backpropagation and optimisation.

## SHOULD read/watch

1. ⚠️ **Multilayer feedforward networks are universal approximators**. Hornik, Kurt; Stinchcombe, Maxwell; White, Halbert, 1989. _Neural Networks 2_. `research · paper · origin`. [link](https://doi.org/10.1016/0893-6080%2889%2990020-8) · [DOI 10.1016/0893-6080(89)90020-8](https://doi.org/10.1016/0893-6080%2889%2990020-8)
   Proved universal approximation for general activation functions, independently of Cybenko.
2. ✅ **Neural Networks (video series)**. Sanderson, Grant, 2017. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)
   How neural networks learn by gradient descent and backpropagation, and how transformers work, using calculus and linear algebra.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations**. Raissi, Maziar; Perdikaris, Paris; Karniadakis, George E., 2019. _Journal of Computational Physics 378_. `research · paper · milestone`. [DOI 10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045)

</details>

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
