# Network flows, matchings and the max-flow min-cut theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Network flows, matchings and the max-flow min-cut theorem

_Also known as:_ Hall marriage theorem, Hungarian method, Edmonds blossom algorithm, max-flow min-cut

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1956 | Hall, Philip; König, Dénes; Kuhn, Harold; Ford, Lester; Fulkerson, Delbert; Edmonds, Jack |

**Origin work:** ✅ [Maximal Flow Through a Network](https://doi.org/10.4153/CJM-1956-045-5) (Ford and Fulkerson, 1956)

## What it is

Flow problems ask how much can be shipped through a network with limited pipe capacities; matching problems ask how to pair up items as well as possible. The max-flow min-cut theorem says the largest flow equals the smallest bottleneck that cuts the source from the target.

## Why it matters in the big picture

Hall (1935), König and Egerváry, then Ford-Fulkerson (1956), Kuhn (1955) and Edmonds (1965) turned these into efficient algorithms that run airline schedules, logistics and image segmentation. They are the model of "duality" in optimisation, and Edmonds's matching paper also gave the definition of an efficient (polynomial-time) algorithm; in 2022 max-flow was solved in almost linear time.

## Builds on

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Graph theory and the Königsberg bridges](graph-theory.md)
- [Linear programming and duality](../game-theory-and-optimization/linear-programming.md) _(Game theory and optimisation)_
- [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md)

## Leads to

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Stable matching (Gale-Shapley)](../game-theory-and-optimization/stable-matching.md) _(Game theory and optimisation)_
- [The P versus NP problem](../algorithms-and-complexity/p-vs-np.md) _(Algorithms and computational complexity)_

## MUST read/watch

1. ✅ **Maximal Flow Through a Network**. Ford, Lester R.; Fulkerson, Delbert R., 1956. _Canadian Journal of Mathematics_. `research · paper · origin`. [DOI 10.4153/cjm-1956-045-5](https://doi.org/10.4153/cjm-1956-045-5)
   Proves the max-flow min-cut theorem: the most stuff you can push through a network equals the capacity of its narrowest bottleneck. A cornerstone of combinatorial optimisation and a model of duality.
2. ✅ **Paths, Trees, and Flowers**. Edmonds, Jack, 1965. _Canadian Journal of Mathematics_. `research · paper · origin`. [DOI 10.4153/cjm-1965-045-4](https://doi.org/10.4153/cjm-1965-045-4)
   Gives a fast algorithm for pairing up vertices in any network and argues that "good" algorithms are those running in polynomial time. This definition of efficiency became the class P.
3. **Combinatorial Optimization: Polyhedra and Efficiency**. Schrijver, Alexander, 2003. _Springer_. `research · textbook · textbook`
   A three-volume encyclopaedia of combinatorial optimisation with careful historical notes on flows, matchings and matroids.

## SHOULD read/watch

1. ✅ **On Representatives of Subsets**. Hall, Philip, 1935. _Journal of the London Mathematical Society_. `research · paper · origin`. [DOI 10.1112/jlms/s1-10.37.26](https://doi.org/10.1112/jlms/s1-10.37.26)
   Hall's marriage theorem: everyone can be matched with an acceptable partner exactly when every group of k people jointly likes at least k partners. A basic tool across combinatorics.
2. ✅ **The Hungarian method for the assignment problem**. Kuhn, Harold W., 1955. _Naval Research Logistics Quarterly_. `research · paper · origin`. [DOI 10.1002/nav.3800020109](https://doi.org/10.1002/nav.3800020109)
   An efficient method to pair workers with jobs at least total cost, built on earlier work of Hungarian mathematicians König and Egerváry. An early example of a polynomial-time combinatorial algorithm.
3. ✅ **Maximum matching and a polyhedron with 0,1-vertices**. Edmonds, Jack, 1965. _Journal of Research of the National Bureau of Standards B_. `research · paper · origin`. [DOI 10.6028/jres.069b.013](https://doi.org/10.6028/jres.069b.013)
   Describes the matching problem as a linear program over a polytope, founding polyhedral combinatorics.
4. ✅ **Maximum Flow and Minimum-Cost Flow in Almost-Linear Time**. Chen, Li; Kyng, Rasmus; Liu, Yang P. et al., 2022. _IEEE FOCS 2022_. `research · paper · milestone`. [DOI 10.1109/focs54457.2022.00064](https://doi.org/10.1109/focs54457.2022.00064) · [arXiv:2203.00671](https://arxiv.org/abs/2203.00671)
   Solves the max-flow problem in essentially the time it takes to read the network, a goal pursued since 1956, by combining interior-point optimisation with new graph data structures. FOCS 2022 best paper.
5. **Introduction to Algorithms (3rd ed.; 4th ed. 2022)**. Cormen, Thomas H.; Leiserson, Charles E.; Rivest, Ronald L. et al., 2009. _MIT Press_. `undergrad · textbook · textbook`
   "CLRS", the most widely used algorithms textbook: sorting, graphs, flows, dynamic programming and NP-completeness (first edition 1990).
6. **Graph Theory**. Bondy, J. A.; Murty, U. S. R., 2008. _Springer (Graduate Texts in Mathematics 244)_. `undergrad · textbook · textbook`
   A rich, well-illustrated text on graphs and their applications; its 1976 predecessor Graph Theory with Applications taught a generation.
7. ✅ **Algorithm Design**. Kleinberg, Jon; Tardos, Éva, 2005. _Pearson Addison-Wesley_. `undergrad · textbook · textbook`. [link](https://www.pearson.com/en-us/subject-catalog/p/algorithm-design/P200000003259)
   An algorithms text that teaches design by stories of real problems, opening with the Gale-Shapley stable matching algorithm.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
