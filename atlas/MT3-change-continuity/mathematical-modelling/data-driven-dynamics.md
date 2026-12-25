# Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Mathematical modelling](README.md) › Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)

_Also known as:_ time-delay embedding, Takens theorem, dynamic mode decomposition, SINDy, physics-informed neural networks

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1981 | Takens, Floris; Schmid, Peter J.; Brunton, Steven L.; Kutz, J. Nathan; Karniadakis, George E. |

**Origin work:** ✅ [Detecting strange attractors in turbulence](https://doi.org/10.1007/BFb0091924) (Takens, 1981)

## What it is

Methods that learn the dynamics of a system directly from measurements instead of deriving equations from first principles. They range from reconstructing an attractor from one time series (Takens) to discovering governing equations with sparse regression or neural networks.

## Why it matters in the big picture

This is where dynamical systems, numerical linear algebra and machine learning meet, and one of the most active areas of applied mathematics since 2010. It promises models for climate, fluids and biology where first-principles equations are unknown or too costly.

## Builds on

- [Backpropagation and gradient-based learning](backpropagation.md)
- [Compressed sensing and randomized numerical linear algebra](../numerical-and-scientific-computing/compressed-sensing-randomized-numerics.md) _(Numerical analysis and scientific computing)_
- [Dynamical systems](../dynamical-systems-and-chaos/dynamical-systems.md) _(Dynamical systems and chaos)_
- [Eigenvalue and SVD algorithms (QR algorithm)](../numerical-and-scientific-computing/eigenvalue-algorithms.md) _(Numerical analysis and scientific computing)_
- [Kalman filter](kalman-filter.md)
- [Scientific computing and computer simulation](../numerical-and-scientific-computing/scientific-computing.md) _(Numerical analysis and scientific computing)_
- [Strange attractors](../dynamical-systems-and-chaos/strange-attractors.md) _(Dynamical systems and chaos)_
- [Universal approximation theorem](universal-approximation.md)

## Leads to

- [Numerical weather prediction](numerical-weather-prediction.md)

## MUST read/watch

1. ⚠️ **Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control**. Brunton, Steven L.; Kutz, J. Nathan, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108380690](https://doi.org/10.1017/9781108380690)
   A textbook with free lecture videos on SVD, randomized linear algebra, compressed sensing, dynamic mode decomposition and SINDy, the toolbox for learning dynamics from data.
2. ✅ **Detecting strange attractors in turbulence**. Takens, Floris, 1981. _Lecture Notes in Mathematics 898 (Springer)_. `research · paper · origin`. [DOI 10.1007/bfb0091924](https://doi.org/10.1007/bfb0091924)
   Takens' embedding theorem: from a single measured time series one can reconstruct a faithful copy of the hidden attractor using delayed copies of the signal, the basis of nonlinear time-series analysis.

## SHOULD read/watch

1. ⚠️ **Discovering governing equations from data by sparse identification of nonlinear dynamical systems**. Brunton, Steven L.; Proctor, Joshua L.; Kutz, J. Nathan, 2016. _Proceedings of the National Academy of Sciences 113_. `research · paper · milestone`. [DOI 10.1073/pnas.1517384113](https://doi.org/10.1073/pnas.1517384113)
   SINDy: recover the differential equations behind measured data by searching for the simplest (sparsest) combination of candidate terms.
2. ⚠️ **Dynamic mode decomposition of numerical and experimental data**. Schmid, Peter J., 2010. _Journal of Fluid Mechanics 656_. `research · paper · milestone`. [DOI 10.1017/s0022112010001217](https://doi.org/10.1017/s0022112010001217)
   Dynamic mode decomposition extracts the dominant oscillating patterns and growth rates from snapshots of a flow, linking data analysis to Koopman's operator view of dynamics.
3. ⚠️ **Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations**. Raissi, Maziar; Perdikaris, Paris; Karniadakis, George E., 2019. _Journal of Computational Physics 378_. `research · paper · milestone`. [DOI 10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045)
   Train a neural network to satisfy a differential equation and data at once, a widely used (and debated) bridge between machine learning and numerical PDEs.
4. ⚠️ **Neural Ordinary Differential Equations**. Chen, Ricky T. Q.; Rubanova, Yulia; Bettencourt, Jesse et al., 2018. _NeurIPS 2018_. `research · paper · milestone`. [link](https://arxiv.org/abs/1806.07366) · [arXiv:1806.07366](https://arxiv.org/abs/1806.07366)
   Treats a deep network as a continuous dynamical system solved by an ODE solver, uniting numerical ODE methods with deep learning.
5. **Sparse Identification of Nonlinear Dynamics (SINDy): Sparse Machine Learning Models 5 Years Later!**. Brunton, Steve, 2021. _Steve Brunton (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=NxAn0oglMVw)
   The co-inventor explains SINDy, which finds the few terms of a differential equation that explain measured data.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
