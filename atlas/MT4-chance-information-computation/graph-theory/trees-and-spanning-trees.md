# Trees, Cayley's formula and the matrix-tree theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Trees, Cayley's formula and the matrix-tree theorem

_Also known as:_ spanning trees, Kirchhoff matrix-tree theorem, Cayley formula

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1847 | Kirchhoff, Gustav; Cayley, Arthur; Prüfer, Heinz |

**Origin work:** ✅ [Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird](https://doi.org/10.1002/andp.18471481202) (Kirchhoff, 1847)

## What it is

A tree is a connected network with no loops; a spanning tree of a network is a tree that reaches every vertex. Cayley's formula says there are n to the power (n minus 2) different trees on n labelled points, and Kirchhoff's theorem counts spanning trees with a determinant.

## Why it matters in the big picture

Trees arose from electrical circuits (Kirchhoff, 1847) and from counting chemical molecules (Cayley, 1857 to 1889). They are the backbone of countless algorithms, from cheapest network design to data structures and search, and the matrix-tree theorem is a first link between graphs and linear algebra.

## Builds on

- [Graph theory and the Königsberg bridges](graph-theory.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_
- [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md)

## MUST read/watch

1. ✅ **Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird**. Kirchhoff, Gustav, 1847. _Annalen der Physik_. `research · historical-text · origin`. [DOI 10.1002/andp.18471481202](https://doi.org/10.1002/andp.18471481202)
   While solving electrical circuits, Kirchhoff showed the number of "spanning trees" of a network can be computed from a determinant (the matrix-tree theorem). An early bridge between graphs, linear algebra and physics.
2. 🔗 **A theorem on trees**. Cayley, Arthur, 1889. _Quarterly Journal of Pure and Applied Mathematics_. `undergrad · historical-text · origin`. [link](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/)
   States that there are n to the power n minus 2 labelled trees on n points (Cayley's formula), following his 1857 work on counting chemical molecules as trees.
3. ✅ **Proofs from THE BOOK**. Aigner, Martin; Ziegler, Günter M., 1998. _Springer_. `undergrad · book · learning`. [DOI 10.1007/978-3-662-57265-8](https://doi.org/10.1007/978-3-662-57265-8)
   A collection of the most elegant proofs in mathematics, in Erdős's spirit of proofs from "God's book"; heavy on combinatorics and graph theory and accessible to undergraduates.

## SHOULD read/watch

1. **Graph Theory 1736-1936**. Biggs, Norman L.; Lloyd, E. Keith; Wilson, Robin J., 1976. _Oxford University Press_. `undergrad · book · survey`
   The history of graph theory told through translated original sources, from Euler to König; the source for many origin stories in this map.
2. ✅ **Graph Theory (5th ed.)**. Diestel, Reinhard, 2017. _Springer (Graduate Texts in Mathematics 173; free electronic edition)_. `grad · textbook · textbook`. [link](https://diestel-graph-theory.com/)
   The standard graduate graph theory text, including the only textbook account of the graph minor theory; a free online edition is available (first edition 1997).

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
