# Ordinary differential equations (ODE)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Functional analysis and partial differential equations](README.md) › Ordinary differential equations (ODE)

_Also known as:_ ODE, existence and uniqueness theorem, Picard-Lindelöf

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★☆☆☆ | 1687 | Newton, Isaac; Euler, Leonhard; Cauchy, Augustin-Louis; Picard, Émile; Lipschitz, Rudolf |

**Origin work:** [Philosophiae Naturalis Principia Mathematica](https://openlibrary.org/works/OL20715916W) (Newton, 1687)

## What it is

Equations linking an unknown function of one variable, usually time, to its derivatives, such as Newton's law that force equals mass times acceleration. Under mild conditions a solution exists and is uniquely fixed by its starting state.

## Why it matters in the big picture

ODEs were born with calculus: Newton, Leibniz, the Bernoullis and Euler solved them to predict planets and pendulums. The existence-and-uniqueness theorem (Cauchy, Lipschitz, Picard) underpins the deterministic world-view of classical physics, and Poincaré's qualitative study of ODEs started dynamical systems and chaos.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Jordan normal form](../../MT1-number-structure-proof/linear-algebra/jordan-normal-form.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Calculus of variations](calculus-of-variations.md)
- [Deterministic chaos and the butterfly effect](../dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos)_
- [Dynamical systems](../dynamical-systems-and-chaos/dynamical-systems.md) _(Dynamical systems and chaos)_
- [Feedback and optimal control theory](../mathematical-modelling/feedback-control.md) _(Mathematical modelling)_
- [Friedmann equations and the FLRW model](../../MT8-spacetime-cosmos/cosmology-topic/friedmann-equations.md) _(Cosmology, Spacetime and the cosmos)_
- [Hodgkin-Huxley model of the nerve impulse](../mathematical-modelling/hodgkin-huxley.md) _(Mathematical modelling)_
- [Langevin equation](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/langevin-equation.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Lotka-Volterra predator-prey model](../mathematical-modelling/lotka-volterra.md) _(Mathematical modelling)_
- [Lyapunov stability and Lyapunov functions](../dynamical-systems-and-chaos/lyapunov-stability.md) _(Dynamical systems and chaos)_
- [Mathematical modelling (how to build and judge models)](../mathematical-modelling/mathematical-modelling-method.md) _(Mathematical modelling)_
- [Newton's laws of motion](../../MT5-motion-fields-forces/birth-of-mechanics/newtonian-mechanics.md) _(The birth of mechanics, Motion, fields and forces (classical physics))_
- [Numerical solution of ODEs (Runge-Kutta, multistep, stiffness)](../numerical-and-scientific-computing/runge-kutta-ode-solvers.md) _(Numerical analysis and scientific computing)_
- [Partial differential equations (PDE)](partial-differential-equations.md)
- [Qualitative theory of differential equations (phase portraits)](../dynamical-systems-and-chaos/phase-space-qualitative-theory.md) _(Dynamical systems and chaos)_
- [SIR epidemic model and the reproduction number](../mathematical-modelling/sir-epidemic-model.md) _(Mathematical modelling)_
- [Stochastic differential equations](../../MT4-chance-information-computation/stochastic-processes/stochastic-differential-equations.md) _(Random processes, Chance, information and computation)_
- [The three-body problem](../dynamical-systems-and-chaos/three-body-problem.md) _(Dynamical systems and chaos)_
- [Vibrations, normal modes and the wave equation](../../MT5-motion-fields-forces/birth-of-mechanics/vibrations-and-waves.md) _(The birth of mechanics, Motion, fields and forces (classical physics))_

## MUST read/watch

1. 🔒 **Ordinary Differential Equations**. Arnold, Vladimir I., 1973. _MIT Press (trans. R. A. Silverman; Russian 1971)_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0296.34001)
   A famously geometric introduction to ODEs: phase spaces, vector fields and flows, existence and uniqueness, linear systems and stability, all with pictures and physical intuition.
2. ✅ **Infinite Powers: How Calculus Reveals the Secrets of the Universe**. Strogatz, Steven, 2019. _Houghton Mifflin Harcourt_. `popular · popular-book · learning`. ISBN [9781328879981](https://openlibrary.org/isbn/9781328879981)
   A lively popular history of calculus from Archimedes to modern applications such as GPS and epidemics, built around the 'infinity principle' of slicing hard problems into infinitely many easy pieces.

## SHOULD read/watch

1. 🔒 **Theory of Ordinary Differential Equations**. Coddington, Earl A.; Levinson, Norman, 1955. _McGraw-Hill_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0064.33002)
   The classic rigorous graduate treatment of ODE theory: existence, uniqueness, dependence on data, linear systems, Sturm-Liouville and asymptotic behaviour.
2. **Philosophiae Naturalis Principia Mathematica**. Newton, Isaac, 1687. _Royal Society, London; English transl. Cohen and Whitman 1999 (University of California Press)_. `undergrad · historical-text · origin`. [link](https://openlibrary.org/works/OL20715916W)
   Newton's masterpiece of mechanics; Book I opens with his 'method of first and last ratios', a geometric theory of limits that underlies all the proofs. It shows calculus-style reasoning applied to motion and gravity, even though Newton dressed it in classical geometry.
3. **Institutiones calculi differentialis**. Euler, Leonhard, 1755. _St Petersburg Academy_. `undergrad · historical-text · milestone`
   Euler's systematic treatment of differential calculus, with a famous chapter on summing series; with his integral-calculus volumes (1768-70) it fixed the shape of calculus for a century.
4. **Nonlinear Dynamics and Chaos**. Strogatz, Steven H., 1994. _Addison-Wesley / Westview_. `undergrad · textbook · textbook`. ISBN [9780201543445](https://openlibrary.org/isbn/9780201543445)
   The best first textbook on the subject: geometric, picture-driven and full of real applications, from fixed points and bifurcations to the Lorenz equations, the logistic map and fractals, needing only calculus.
5. ✅ **Differential Equations (video series)**. Sanderson, Grant, 2019. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDNPOjrT6KVlfJuKtYTftqH6)
   Visual series on differential equations: phase space, the heat equation and Fourier series, and why exponentials of matrices matter.
6. 🔗 **Steve Brunton (YouTube channel: data-driven science, control, Fourier and differential equations)**. Brunton, Steven L., 2012. _University of Washington (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/@Eigensteve)
   Clear lecture series on the singular value decomposition, Fourier transforms, differential equations, control and machine learning for science.
7. ✅ **18.03 Differential Equations (Spring 2010)**. Mattuck, Arthur; Miller, Haynes, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/)
   How to solve the equations that say how things change: oscillators, growth and decay, Laplace and Fourier methods. Almost every law of physics is written as a differential equation, so this course turns laws into predictions.

<details><summary>Also worth a look (COULD)</summary>

- ✅ **Paul's Online Math Notes**. Dawkins, Paul, 2003. _Lamar University_. `intro · lecture-notes · learning`. [link](https://tutorial.math.lamar.edu/)
- 🔗 **Professor Leonard (YouTube channel: full calculus and differential equations lectures)**. Leonard, Professor, 2015. _YouTube_. `intro · video · learning`. [link](https://www.youtube.com/@ProfessorLeonard)

</details>

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
