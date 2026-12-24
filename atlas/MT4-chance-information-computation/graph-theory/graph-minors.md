# Graph minors theorem (Robertson-Seymour)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Graph minors theorem (Robertson-Seymour)

_Also known as:_ Wagner conjecture, well-quasi-ordering of graphs

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★☆ | 2004 | Robertson, Neil; Seymour, Paul; Wagner, Klaus; Kuratowski, Kazimierz |

**Origin work:** ✅ [Graph Minors. XX. Wagner's conjecture](https://doi.org/10.1016/j.jctb.2004.08.001) (Robertson and Seymour, 2004)

## What it is

A minor of a graph is what you get by deleting and squeezing together edges. The Robertson-Seymour theorem says any property preserved under taking minors (like being drawable on a doughnut) is characterised by a finite list of forbidden minors.

## Why it matters in the big picture

Proved across 20 papers from 1983 to 2004, it generalises Kuratowski's 1930 description of planar graphs and is among the deepest results in combinatorics. It also implies, surprisingly, that every such property can be tested in polynomial time, though the algorithm is often unknown.

## Builds on

- [Graph theory and the Königsberg bridges](graph-theory.md)
- [The four-colour theorem](four-colour-theorem.md)

## Leads to

- [Algorithms and their analysis](../algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity)_

## MUST read/watch

1. ✅ **Graph Minors. XX. Wagner's conjecture**. Robertson, Neil; Seymour, Paul D., 2004. _Journal of Combinatorial Theory, Series B_. `research · paper · milestone`. [DOI 10.1016/j.jctb.2004.08.001](https://doi.org/10.1016/j.jctb.2004.08.001)
   Completes the 20-paper, 500-page proof that in any infinite list of graphs one is contained in another as a minor. One of the deepest results in graph theory; it implies that every minor-closed property is testable in polynomial time.
2. ✅ **Graph Theory (5th ed.)**. Diestel, Reinhard, 2017. _Springer (Graduate Texts in Mathematics 173; free electronic edition)_. `grad · textbook · textbook`. [link](https://diestel-graph-theory.com/)
   The standard graduate graph theory text, including the only textbook account of the graph minor theory; a free online edition is available (first edition 1997).

## SHOULD read/watch

1. ✅ **Graph minor theory**. Lovász, László, 2006. _Bulletin of the American Mathematical Society_. `grad · survey · survey`. [DOI 10.1090/s0273-0979-05-01088-8](https://doi.org/10.1090/s0273-0979-05-01088-8)
   An expository survey of the Robertson-Seymour theory by a leading combinatorialist, the best entry point before the original papers.
2. **What is...the Robertson-Seymour theorem?**. VisualMath, 2021. _VisualMath (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=c8GPJy_WIDA)
   A short explanation of the graph minor theorem: in any infinite list of graphs one is a minor of another, so every minor-closed property is described by finitely many forbidden minors.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
