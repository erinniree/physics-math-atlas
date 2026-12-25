# Interior-point methods and polynomial-time optimisation

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Interior-point methods and polynomial-time optimisation

_Also known as:_ ellipsoid method, Karmarkar algorithm, barrier methods

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1984 | Khachiyan, Leonid; Karmarkar, Narendra; Nesterov, Yurii; Nemirovski, Arkadi |

**Origin work:** ✅ [A new polynomial-time algorithm for linear programming](https://doi.org/10.1007/BF02579150) (Karmarkar, 1984)

## What it is

Interior-point methods solve optimisation problems by travelling through the inside of the allowed region along a smooth path, instead of along its edges. They are provably fast (polynomial time) and also fast in practice.

## Why it matters in the big picture

Khachiyan's ellipsoid method (1979) first showed linear programming is in P but was slow in practice; Karmarkar's 1984 algorithm was both theoretically and practically fast and made front-page news. Nesterov and Nemirovski extended the method to convex optimisation, and its descendants gave the 2022 almost-linear-time max-flow algorithm.

## Builds on

- [Calculus (differential and integral)](../../MT3-change-continuity/calculus-and-its-founding/calculus.md) _(The invention of calculus, Change and continuity)_
- [Linear programming and duality](linear-programming.md)
- [The simplex method](simplex-method.md)

## Leads to

- [Convex optimisation](convex-optimization.md)

## MUST read/watch

1. ✅ **A new polynomial-time algorithm for linear programming**. Karmarkar, Narendra, 1984. _Combinatorica_. `research · paper · milestone`. [DOI 10.1007/bf02579150](https://doi.org/10.1007/bf02579150)
   Introduces an interior-point method that cuts through the inside of the feasible region rather than walking its edges, and is both provably fast and fast in practice. It launched the interior-point revolution in optimisation.
2. ✅ **Convex Optimization**. Boyd, Stephen; Vandenberghe, Lieven, 2004. _Cambridge University Press (free PDF)_. `undergrad · textbook · textbook`. [link](https://web.stanford.edu/~boyd/cvxbook/)
   The standard free textbook: convex sets and functions, duality (including minimax and saddle points), least squares, and interior-point methods that solve convex problems efficiently.

## SHOULD read/watch

1. **A polynomial algorithm in linear programming**. Khachiyan, Leonid G., 1979. _Doklady Akademii Nauk SSSR_. `research · paper · milestone`
   The ellipsoid method, which proved for the first time that linear programs can be solved in polynomial time. Slow in practice, but theoretically decisive, and a tool for combinatorial optimisation (Grötschel-Lovász-Schrijver).
2. ✅ **Maximum Flow and Minimum-Cost Flow in Almost-Linear Time**. Chen, Li; Kyng, Rasmus; Liu, Yang P. et al., 2022. _IEEE FOCS 2022_. `research · paper · milestone`. [DOI 10.1109/focs54457.2022.00064](https://doi.org/10.1109/focs54457.2022.00064) · [arXiv:2203.00671](https://arxiv.org/abs/2203.00671)
   Solves the max-flow problem in essentially the time it takes to read the network, a goal pursued since 1956, by combining interior-point optimisation with new graph data structures. FOCS 2022 best paper.
3. ✅ **Stanford EE364A Convex Optimization I Stephen Boyd I 2023 I Lecture 1**. Boyd, Stephen, 2024. _Stanford Online (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=kV1ru-Inzl4)
   First lecture of Stanford's convex optimization course, which comes with a full free video series.
4. **The Karush–Kuhn–Tucker (KKT) Conditions and the Interior Point Method for Convex Optimization**. Visually Explained, 2021. _Visually Explained (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=uh1Dk68cfWs)
   An animated explanation of optimality conditions and how interior-point methods follow a central path through the feasible region.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
