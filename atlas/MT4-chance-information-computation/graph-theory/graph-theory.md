# Graph theory and the Königsberg bridges

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Graph theory and the Königsberg bridges

_Also known as:_ networks, Eulerian paths, Euler formula V-E+F=2

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★☆☆☆☆ | 1736 | Euler, Leonhard; Kirchhoff, Gustav; Cayley, Arthur; Sylvester, James Joseph; König, Dénes |

**Origin work:** ✅ [Solutio problematis ad geometriam situs pertinentis](https://scholarlycommons.pacific.edu/euler-works/53/) (Euler, 1736)

## What it is

A graph is a set of dots (vertices) joined by lines (edges); graph theory studies the properties of such networks. Euler founded it in 1736 by proving no walk can cross each of Königsberg's seven bridges exactly once, because too many land masses touch an odd number of bridges.

## Why it matters in the big picture

Euler's argument ignored distances and shapes and kept only who-connects-to-whom, an early step toward topology. Graphs now model molecules, circuits, the internet, social ties and the structure of algorithms, making graph theory the common language of discrete mathematics and computer science.

## Builds on

- [Mathematical proof](../../MT1-number-structure-proof/axioms-and-proof/proof.md) _(Axioms and proof, Number, structure and proof)_
- [Perron-Frobenius theorem](../../MT1-number-structure-proof/linear-algebra/perron-frobenius-theorem.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Capacity-approaching codes: LDPC, turbo and polar codes](../cryptography-and-coding/shannon-capacity-achieving-codes.md) _(Cryptography and error-correcting codes)_
- [Causal inference](../statistics-and-inference/causal-inference.md) _(Statistics and inference)_
- [Complex networks: small worlds and scale-free graphs](complex-networks.md)
- [Expander graphs](expander-graphs.md)
- [Extremal combinatorics](../combinatorics/extremal-combinatorics.md) _(Combinatorics)_
- [Graph minors theorem (Robertson-Seymour)](graph-minors.md)
- [Hodge theory beyond geometry (log-concavity and matroids)](../../MT2-space-shape/hodge-theory-and-moduli/hodge-theory-of-matroids.md) _(Hodge theory, moduli and classification, Space and shape)_
- [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md)
- [Network models (small worlds and scale-free networks)](../../MT3-change-continuity/mathematical-modelling/network-models.md) _(Mathematical modelling, Change and continuity)_
- [Percolation](../stochastic-processes/percolation.md) _(Random processes)_
- [Ramsey theory](../combinatorics/ramsey-theory.md) _(Combinatorics)_
- [Random graphs (Erdős-Rényi)](random-graphs.md)
- [Scale-free networks and preferential attachment](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/scale-free-networks.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Small-world networks](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/small-world-networks.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [The four-colour theorem](four-colour-theorem.md)
- [The sensitivity conjecture](../algorithms-and-complexity/sensitivity-conjecture.md) _(Algorithms and computational complexity)_
- [Topology](../../MT2-space-shape/algebraic-topology/topology.md) _(Topology and algebraic topology, Space and shape)_
- [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md)

## MUST read/watch

1. ✅ **Solutio problematis ad geometriam situs pertinentis**. Euler, Leonhard, 1736. _Commentarii academiae scientiarum Petropolitanae (Euler Archive E53)_. `intro · historical-text · origin`. [link](https://scholarlycommons.pacific.edu/euler-works/53/)
   Euler's solution of the Königsberg bridges puzzle: a walk crossing every bridge once exists only if at most two land masses touch an odd number of bridges. Regarded as the first paper of graph theory and an early piece of topology.
2. ✅ **Graph Theory (5th ed.)**. Diestel, Reinhard, 2017. _Springer (Graduate Texts in Mathematics 173; free electronic edition)_. `grad · textbook · textbook`. [link](https://diestel-graph-theory.com/)
   The standard graduate graph theory text, including the only textbook account of the graph minor theory; a free online edition is available (first edition 1997).
3. **Graph Theory**. Bondy, J. A.; Murty, U. S. R., 2008. _Springer (Graduate Texts in Mathematics 244)_. `undergrad · textbook · textbook`
   A rich, well-illustrated text on graphs and their applications; its 1976 predecessor Graph Theory with Applications taught a generation.

## SHOULD read/watch

1. **Graph Theory 1736-1936**. Biggs, Norman L.; Lloyd, E. Keith; Wilson, Robin J., 1976. _Oxford University Press_. `undergrad · book · survey`
   The history of graph theory told through translated original sources, from Euler to König; the source for many origin stories in this map.
2. ✅ **Chemistry and Algebra**. Sylvester, James Joseph, 1878. _Nature_. `research · historical-text · origin`. [DOI 10.1038/017284a0](https://doi.org/10.1038/017284a0)
   The short note where Sylvester introduced the word "graph" for a diagram of points and links, borrowing chemists' molecule drawings.
3. **Introduction to Graph Theory (2nd ed.)**. West, Douglas B., 2001. _Prentice Hall_. `undergrad · textbook · textbook`
   The standard US undergraduate graph theory course text, full of exercises.
4. **Introduction to Graph Theory (Dover edition of Dots and Lines)**. Trudeau, Richard J., 1993. _Dover_. `popular · popular-book · learning`
   A gentle, cheap introduction to graphs that assumes almost no background, ideal for a curious adult.
5. ✅ **Graph Isomorphism in Quasipolynomial Time**. Babai, László, 2016. _arXiv; ACM STOC 2016_. `research · paper · milestone`. [link](https://arxiv.org/abs/1512.03547) · [arXiv:1512.03547](https://arxiv.org/abs/1512.03547)
   Shows that deciding whether two networks are the same up to relabelling can be done in "quasi-polynomial" time, a dramatic advance on a problem that sits mysteriously between P and NP-complete.
6. **Invitation to Discrete Mathematics**. Matoušek, Jiří; Nešetřil, Jaroslav, 1998. _Oxford University Press_. `undergrad · textbook · learning`
   A warm, careful first course in discrete mathematics, from counting to graphs, with many pictures and exercises.
7. ✅ **Mathematics for Computer Science (MIT 6.042J, free textbook and lectures)**. Lehman, Eric; Leighton, F. Thomson; Meyer, Albert R., 2017. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)
   MIT's free introductory course and 1,000-page textbook on proofs, counting, graphs and discrete probability; an ideal first contact for a self-learner.
8. ✅ **A note on two problems in connexion with graphs**. Dijkstra, Edsger W., 1959. _Numerische Mathematik_. `research · paper · origin`. [DOI 10.1007/bf01386390](https://doi.org/10.1007/bf01386390)
   Introduces Dijkstra's shortest-path algorithm, the method behind route planning in maps and networks. A textbook example of a greedy algorithm.
9. 🔗 **On the evolution of random graphs**. Erdős, Paul; Rényi, Alfréd, 1960. _Publications of the Mathematical Institute of the Hungarian Academy of Sciences_. `research · paper · origin`. [link](https://static.renyi.hu/~p_erdos/1960-10.pdf)
   Shows that as random links are added, a network passes through sudden transitions, most famously the abrupt birth of a giant connected component. The founding paper of random graph theory.
10. ✅ **6.042J Mathematics for Computer Science (Fall 2010)**. Leighton, Tom; Dijk, Marten van, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/)
   An introduction to proofs, counting, number theory, graphs and discrete probability, with a free textbook. A friendly route into proof-based mathematics for people coming from computing.

<details><summary>Also worth a look (COULD)</summary>

- 🔗 **Stand-up Maths (YouTube channel)**. Parker, Matt, 2011. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/@standupmaths)
- ✅ **Kneser's conjecture, chromatic number, and homotopy**. Lovász, László, 1978. _Journal of Combinatorial Theory, Series A_. `research · paper · milestone`. [link](https://doi.org/10.1016/0097-3165%2878%2990022-5) · [DOI 10.1016/0097-3165(78)90022-5](https://doi.org/10.1016/0097-3165%2878%2990022-5)
- ✅ **On the Shannon capacity of a graph**. Lovász, László, 1979. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.1979.1055985](https://doi.org/10.1109/tit.1979.1055985)

</details>

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
