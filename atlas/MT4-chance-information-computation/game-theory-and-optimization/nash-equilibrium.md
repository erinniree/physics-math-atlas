# Nash equilibrium

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Nash equilibrium

_Also known as:_ non-cooperative equilibrium, Nash existence theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1950 | Nash, John F.; Selten, Reinhard; Harsanyi, John |

**Origin work:** ✅ [Equilibrium points in n-person games](https://doi.org/10.1073/pnas.36.1.48) (Nash, 1950)

## What it is

A Nash equilibrium is a choice of strategies, one per player, such that no player can do better by changing only their own choice. Nash proved that every finite game has at least one, if randomised strategies are allowed.

## Why it matters in the big picture

Nash's 1950 papers extended von Neumann's zero-sum theory to any number of players with any interests, making equilibrium the central concept of economics, evolutionary biology and political science (Nobel Memorial Prize 1994). The proof uses a fixed-point theorem from topology, and in 2006 Daskalakis, Goldberg and Papadimitriou showed computing equilibria is probably intractable.

## Builds on

- [Topology](../../MT2-space-shape/algebraic-topology/topology.md) _(Topology and algebraic topology, Space and shape)_
- [Von Neumann's minimax theorem and zero-sum games](minimax-theorem.md)

## Leads to

- [Algorithmic game theory](algorithmic-game-theory.md)
- [Stable matching (Gale-Shapley)](stable-matching.md)

## MUST read/watch

1. ✅ **Equilibrium points in n-person games**. Nash, John F., 1950. _Proceedings of the National Academy of Sciences_. `research · paper · origin`. [DOI 10.1073/pnas.36.1.48](https://doi.org/10.1073/pnas.36.1.48)
   A one-page proof that every finite game has a stable point where no player gains by changing strategy alone. The Nash equilibrium became the central idea of economics and game theory; Nobel Memorial Prize 1994.
2. ✅ **A Course in Game Theory**. Osborne, Martin J.; Rubinstein, Ariel, 1994. _MIT Press (free download)_. `grad · textbook · textbook`. [link](https://arielrubinstein.tau.ac.il/books.html)
   A rigorous, compact graduate introduction to game theory, freely available from the authors.

## SHOULD read/watch

1. ✅ **Non-Cooperative Games**. Nash, John F., 1951. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1969529](https://doi.org/10.2307/1969529)
   The full version of Nash's thesis, proving equilibrium existence with Brouwer's fixed-point theorem and separating non-cooperative from cooperative game theory.
2. **A Beautiful Mind**. Nasar, Sylvia, 1998. _Simon and Schuster_. `popular · popular-book · learning`
   Biography of John Nash: his equilibrium idea, illness and recovery and the Nobel Prize.
3. ✅ **The Complexity of Computing a Nash Equilibrium**. Daskalakis, Constantinos; Goldberg, Paul W.; Papadimitriou, Christos H., 2009. _SIAM Journal on Computing_. `research · paper · milestone`. [DOI 10.1137/070699652](https://doi.org/10.1137/070699652)
   Shows that finding a Nash equilibrium is PPAD-complete, so probably no fast algorithm exists: if computers cannot find equilibria, markets may not either. Kalai Prize 2008.
4. **Theory of Games and Economic Behavior**. von Neumann, John; Morgenstern, Oskar, 1944. _Princeton University Press_. `research · book · origin`
   The book that created game theory as a field and applied it to economics, including expected-utility theory.
5. 🔗 **Algorithmic Game Theory**. Nisan, Noam; Roughgarden, Tim; Tardos, Éva et al., 2007. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://www.cs.cmu.edu/~sandholm/cs15-892F13/algorithmic-game-theory.pdf)
   The founding textbook of algorithmic game theory: equilibria computation, mechanism design, price of anarchy.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
