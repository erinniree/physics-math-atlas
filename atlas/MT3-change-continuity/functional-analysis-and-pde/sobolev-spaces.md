# Sobolev spaces and weak solutions

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Functional analysis and partial differential equations](README.md) › Sobolev spaces and weak solutions

_Also known as:_ weak derivatives, Sobolev embedding, energy methods

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★★☆ | 1938 | Sobolev, Sergei; Leray, Jean; Friedrichs, Kurt |

**Origin work:** ⚠️ [Sur un théorème d'analyse fonctionnelle](https://zbmath.org/?q=an%3A0022.14803) (Sobolev, 1938)

## What it is

Spaces of functions measured by the size of both the function and its derivatives, where derivatives are understood in an averaged ('weak') sense. A weak solution of a PDE satisfies the equation on average against test functions rather than point by point.

## Why it matters in the big picture

Introduced by Sobolev in the 1930s, they split solving a PDE into two steps: first find a weak solution with functional-analysis tools, then prove it is actually smooth (regularity). This two-step method is the core of the modern theory of PDE and of the finite-element method in engineering.

## Builds on

- [Banach spaces and the big theorems of functional analysis](banach-spaces.md)
- [Dirichlet principle](dirichlet-principle.md)
- [Distributions (generalized functions)](distributions.md)
- [Functional analysis](functional-analysis.md)
- [Lp spaces and the Riesz-Fischer theorem](../measure-and-integration/lp-spaces.md) _(Measure and integration)_
- [Partial differential equations (PDE)](partial-differential-equations.md)

## Leads to

- [Elliptic regularity and the De Giorgi-Nash-Moser theorem](elliptic-regularity.md)
- [Navier-Stokes existence and smoothness problem](navier-stokes-existence-problem.md)
- [Numerical analysis](../numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing)_

## MUST read/watch

1. 🔒 **Partial Differential Equations**. Evans, Lawrence C., 1998. _American Mathematical Society (Graduate Studies in Mathematics 19; 2nd ed. 2010)_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0902.35002) · ISBN [9780821807729](https://openlibrary.org/isbn/9780821807729)
   The standard graduate PDE text: explicit formulas for the classic equations, then Sobolev spaces, weak solutions and regularity, nonlinear methods and the calculus of variations.
2. ⚠️ **Functional Analysis, Sobolev Spaces and Partial Differential Equations**. Brezis, Haim, 2011. _Springer (Universitext); French original 1983_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1220.46002) · ISBN [9780387709130](https://openlibrary.org/isbn/9780387709130)
   The model graduate course linking abstract functional analysis to PDE: Hahn-Banach, weak topologies, Lp, Sobolev spaces and the variational solution of elliptic and evolution equations.

## SHOULD read/watch

1. ⚠️ **Sur un théorème d'analyse fonctionnelle**. Sobolev, Sergei L., 1938. _Matematicheskii Sbornik (Recueil Mathématique), n. Ser. 4, 471-497_. `research · paper · origin`. [link](https://zbmath.org/?q=an%3A0022.14803)
   Proves the Sobolev embedding inequalities: control of a function's derivatives on average gives control of the function itself. These inequalities are the backbone of the theory of weak solutions.
2. 🔒 **Elliptic Partial Differential Equations of Second Order**. Gilbarg, David; Trudinger, Neil S., 1977. _Springer (Grundlehren der mathematischen Wissenschaften 224)_. `research · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0361.35003)
   The standard research reference on elliptic regularity: Schauder estimates, Sobolev-space methods and the De Giorgi-Nash-Moser theory for equations with rough coefficients.
3. ⚠️ **Analysis**. Lieb, Elliott H.; Loss, Michael, 1997. _American Mathematical Society (Graduate Studies in Mathematics 14)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3290089W) · ISBN [9780821827833](https://openlibrary.org/isbn/9780821827833)
   A physicist-friendly graduate analysis text focused on sharp inequalities, Lp and Sobolev spaces, rearrangements and their use in quantum mechanics.
4. **A Guide to Distribution Theory and Fourier Transforms**. Strichartz, Robert S., 2003. _World Scientific (reprint of 1994 CRC ed.)_. `undergrad · textbook · textbook`
   A friendly undergraduate guide to generalized functions like the Dirac delta, their Fourier transforms and uses in solving PDEs, with a first look at Sobolev spaces and singularities.
5. **An Introduction to Sobolev Spaces**. COMPASS Seminar Talks, 2024. _YouTube_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=qQ_G_MaxR8M)
   A student seminar introduction to weak derivatives and Sobolev spaces and why they are the right setting for solving PDEs.
6. ✅ **Sur le mouvement d'un liquide visqueux emplissant l'espace**. Leray, Jean, 1934. _Acta Mathematica 63, 193-248_. `research · paper · origin`. [DOI 10.1007/bf02547354](https://doi.org/10.1007/bf02547354)
   Leray proves that the 3D Navier-Stokes equations have 'turbulent' (weak) solutions for all time, introducing weak solutions and energy methods to PDE, and asks whether smooth solutions can blow up; English translation on arXiv (1604.02484).
7. **Singular Integrals and Differentiability Properties of Functions**. Stein, Elias M., 1970. _Princeton University Press (Princeton Mathematical Series 30)_. `research · textbook · survey`. [link](https://openlibrary.org/works/OL2273043W) · ISBN [9780691080796](https://openlibrary.org/isbn/9780691080796)
   The book that made Calderón-Zygmund theory accessible and showed its power for questions about smoothness of functions; it trained a generation of harmonic analysts.
8. ⚠️ **Functional Analysis: Introduction to Further Topics in Analysis (Princeton Lectures in Analysis IV)**. Stein, Elias M.; Shakarchi, Rami, 2011. _Princeton University Press_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1235.46001) · ISBN [9780691113876](https://openlibrary.org/isbn/9780691113876)
   Lp spaces, distributions, Baire category, oscillatory integrals and an introduction to probability, all framed by applications in Fourier analysis and PDE.

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
