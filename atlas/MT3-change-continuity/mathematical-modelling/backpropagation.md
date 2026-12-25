# Backpropagation and gradient-based learning

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Backpropagation and gradient-based learning

_Also known as:_ reverse-mode automatic differentiation, stochastic gradient descent, backprop

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★☆☆ | 1986 | Linnainmaa, Seppo; Rumelhart, David E.; Hinton, Geoffrey E.; Williams, Ronald J.; Robbins, Herbert |

**Origin work:** ✅ [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0) (Rumelhart et al., 1986)

## What it is

A way to compute, efficiently and exactly, how a network's error changes with every one of its millions of adjustable weights, by applying the chain rule backwards from output to input. Small steps downhill along this gradient (gradient descent) train the network.

## Why it matters in the big picture

Backpropagation is reverse-mode automatic differentiation from numerical analysis combined with Robbins-Monro stochastic approximation; together they power all of modern deep learning. It is a clear example of applied mathematics becoming a technology that changes the world.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md)
- [Universal approximation theorem](universal-approximation.md)

_Also linked, but not yet in the atlas:_ `optimization`

## MUST read/watch

1. ✅ **Learning representations by back-propagating errors**. Rumelhart, David E.; Hinton, Geoffrey E.; Williams, Ronald J., 1986. _Nature 323_. `research · paper · origin`. [DOI 10.1038/323533a0](https://doi.org/10.1038/323533a0)
   Showed that computing gradients by the chain rule backwards through a layered network lets it learn useful internal features; the training method of modern deep learning (Hinton: Turing Award 2018, Nobel Physics 2024).
2. ✅ **Neural Networks (video series)**. Sanderson, Grant, 2017. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)
   How neural networks learn by gradient descent and backpropagation, and how transformers work, using calculus and linear algebra.

## SHOULD read/watch

1. ⚠️ **Taylor expansion of the accumulated rounding error**. Linnainmaa, Seppo, 1976. _BIT Numerical Mathematics 16_. `research · paper · origin`. [DOI 10.1007/bf01931367](https://doi.org/10.1007/bf01931367)
   Gave reverse-mode automatic differentiation, the general algorithm behind backpropagation, while studying how rounding errors accumulate in numerical programs: a direct link from numerical analysis to machine learning.
2. ⚠️ **A Stochastic Approximation Method**. Robbins, Herbert; Monro, Sutton, 1951. _The Annals of Mathematical Statistics 22_. `research · paper · origin`. [DOI 10.1214/aoms/1177729586](https://doi.org/10.1214/aoms/1177729586)
   The origin of stochastic gradient descent: find the root of a function you can only measure noisily by taking small steps with shrinking sizes; how every neural network is trained.
3. ⚠️ **Evaluating Derivatives: Principles and Techniques of Algorithmic Differentiation**. Griewank, Andreas; Walther, Andrea, 2008. _SIAM (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898717761](https://doi.org/10.1137/1.9780898717761)
   The standard reference on automatic differentiation, the exact computer computation of derivatives that underlies backpropagation and modern optimisation.
4. ⚠️ **Deep Learning**. Goodfellow, Ian; Bengio, Yoshua; Courville, Aaron, 2016. _MIT Press (free online at deeplearningbook.org)_. `grad · textbook · textbook`. [link](https://www.deeplearningbook.org/)
   The standard textbook on the mathematics of deep learning: linear algebra, probability, numerical computation, backpropagation and optimisation.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **Neural Ordinary Differential Equations**. Chen, Ricky T. Q.; Rubanova, Yulia; Bettencourt, Jesse et al., 2018. _NeurIPS 2018_. `research · paper · milestone`. [link](https://arxiv.org/abs/1806.07366) · [arXiv:1806.07366](https://arxiv.org/abs/1806.07366)

</details>

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
