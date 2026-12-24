# Algorithmic game theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Algorithmic game theory

_Also known as:_ price of anarchy, PPAD, mechanism design, complexity of equilibria

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 2002 | Papadimitriou, Christos; Koutsoupias, Elias; Roughgarden, Tim; Tardos, Éva; Nisan, Noam; Daskalakis, Constantinos |

**Origin work:** ✅ [How bad is selfish routing?](https://doi.org/10.1145/506147.506153) (Roughgarden and Tardos, 2002)

## What it is

Algorithmic game theory studies strategic behaviour where computation matters: how hard it is to find equilibria, how badly selfish users degrade a shared system, and how to design auctions and markets with good incentives.

## Why it matters in the big picture

It grew around 2000 as the internet created huge games among users, advertisers and routers. Key results include the price of anarchy for selfish routing (Roughgarden-Tardos 2002) and the PPAD-completeness of Nash equilibria (2006), and its auction designs run online advertising and spectrum auctions.

## Builds on

- [Computational complexity theory](../algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity)_
- [Nash equilibrium](nash-equilibrium.md)
- [Stable matching (Gale-Shapley)](stable-matching.md)

## Leads to

_Nothing listed yet._

## MUST read/watch

1. 🔗 **Algorithmic Game Theory**. Nisan, Noam; Roughgarden, Tim; Tardos, Éva et al., 2007. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://www.cs.cmu.edu/~sandholm/cs15-892F13/algorithmic-game-theory.pdf)
   The founding textbook of algorithmic game theory: equilibria computation, mechanism design, price of anarchy.
2. ✅ **The Complexity of Computing a Nash Equilibrium**. Daskalakis, Constantinos; Goldberg, Paul W.; Papadimitriou, Christos H., 2009. _SIAM Journal on Computing_. `research · paper · milestone`. [DOI 10.1137/070699652](https://doi.org/10.1137/070699652)
   Shows that finding a Nash equilibrium is PPAD-complete, so probably no fast algorithm exists: if computers cannot find equilibria, markets may not either. Kalai Prize 2008.

## SHOULD read/watch

1. ✅ **How bad is selfish routing?**. Roughgarden, Tim; Tardos, Éva, 2002. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/506147.506153](https://doi.org/10.1145/506147.506153)
   Measures the "price of anarchy": how much worse traffic gets when every driver picks their own fastest route rather than following a planner (at most 4/3 for linear delays). Gödel Prize 2012.
2. ✅ **Twenty Lectures on Algorithmic Game Theory**. Roughgarden, Tim, 2016. _Cambridge University Press_. `undergrad · textbook · learning`. [link](https://timroughgarden.org/books.html)
   A short course turning Roughgarden's Stanford lectures (with free videos) into an approachable introduction.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
