# Von Neumann's minimax theorem and zero-sum games

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Von Neumann's minimax theorem and zero-sum games

_Also known as:_ zero-sum games, mixed strategies, theory of games

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1928 | von Neumann, John; Borel, Émile; Morgenstern, Oskar |

**Origin work:** ✅ [Zur Theorie der Gesellschaftsspiele](https://doi.org/10.1007/BF01448847) (von Neumann, 1928)

## What it is

In a two-player game where one player's gain is the other's loss, each player has a best randomised strategy, and both strategies guarantee the same value of the game. Bluffing at random, as in poker, is not a trick but mathematically optimal.

## Why it matters in the big picture

Von Neumann's 1928 proof founded game theory, and his 1944 book with Morgenstern applied it to economics. The minimax theorem turned out to be the same idea as duality in linear programming, and it underlies modern machine-learning methods such as boosting and adversarial training.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_

## Leads to

- [Linear programming and duality](linear-programming.md)
- [Nash equilibrium](nash-equilibrium.md)

## MUST read/watch

1. ✅ **Zur Theorie der Gesellschaftsspiele**. von Neumann, John, 1928. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01448847](https://doi.org/10.1007/bf01448847)
   Proves the minimax theorem: in a two-player zero-sum game each side has a best mixed (randomised) strategy guaranteeing a fixed value. The founding paper of mathematical game theory.
2. **Theory of Games and Economic Behavior**. von Neumann, John; Morgenstern, Oskar, 1944. _Princeton University Press_. `research · book · origin`
   The book that created game theory as a field and applied it to economics, including expected-utility theory.

## SHOULD read/watch

1. ✅ **A Course in Game Theory**. Osborne, Martin J.; Rubinstein, Ariel, 1994. _MIT Press (free download)_. `grad · textbook · textbook`. [link](https://arielrubinstein.tau.ac.il/books.html)
   A rigorous, compact graduate introduction to game theory, freely available from the authors.
2. **Linear Programming and Extensions**. Dantzig, George B., 1963. _Princeton University Press_. `grad · textbook · origin`
   Dantzig's own comprehensive account of linear programming and the simplex method, with its history.
3. ✅ **Convex Optimization**. Boyd, Stephen; Vandenberghe, Lieven, 2004. _Cambridge University Press (free PDF)_. `undergrad · textbook · textbook`. [link](https://web.stanford.edu/~boyd/cvxbook/)
   The standard free textbook: convex sets and functions, duality (including minimax and saddle points), least squares, and interior-point methods that solve convex problems efficiently.
4. ✅ **The Minimax Theorem | Lê Nguyên Hoang**. Hoang, Lê Nguyên, 2016. _Wandida, EPFL (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=toP9XPT7Bv4)
   A short lecture on von Neumann's minimax theorem: in a two-player zero-sum game with mixed strategies, each player's best guarantee is the same value.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
