# NP-completeness and reductions

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › NP-completeness and reductions

_Also known as:_ Cook-Levin theorem, Karp's 21 problems, polynomial-time reduction, SAT

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1971 | Cook, Stephen; Levin, Leonid; Karp, Richard; Garey, Michael; Johnson, David |

**Origin work:** ✅ [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) (Cook, 1971)

## What it is

A problem is NP-complete if it is in NP and every NP problem can be translated (reduced) into it efficiently, so it is "as hard as any". The Cook-Levin theorem shows that satisfiability of logical formulas (SAT) is NP-complete.

## Why it matters in the big picture

Cook (1971) and Levin (1973) found the first NP-complete problem, and Karp (1972) showed 21 classic problems, from the travelling salesman to graph colouring, are all equivalent in difficulty. Garey and Johnson's 1979 catalogue made "prove it NP-complete" the standard first step whenever a problem resists fast solution.

## Builds on

- [Computational complexity theory](computational-complexity.md)
- [Mathematical logic](../../MT1-number-structure-proof/logic-and-incompleteness/mathematical-logic.md) _(Logic and incompleteness, Number, structure and proof)_

## Leads to

- [Approximation algorithms and hardness of approximation](approximation-algorithms.md)
- [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md)
- [The P versus NP problem](p-vs-np.md)
- [The PCP theorem](pcp-theorem.md)

## MUST read/watch

1. ✅ **The complexity of theorem-proving procedures**. Cook, Stephen A., 1971. _Proceedings of the 3rd ACM Symposium on Theory of Computing (STOC)_. `research · paper · origin`. [DOI 10.1145/800157.805047](https://doi.org/10.1145/800157.805047)
   Shows that checking whether a logical formula can be made true (SAT) is as hard as every problem whose solutions are easy to check: the first NP-complete problem. It framed the P versus NP question and won Cook the 1982 Turing Award.
2. ✅ **Reducibility among Combinatorial Problems**. Karp, Richard M., 1972. _Complexity of Computer Computations (Plenum)_. `research · paper · origin`. [DOI 10.1007/978-1-4684-2001-2_9](https://doi.org/10.1007/978-1-4684-2001-2_9)
   Shows that 21 everyday problems, such as scheduling, routing and graph colouring, are all NP-complete, so a fast method for one would solve them all. It turned Cook's abstract result into the working language of computer science.
3. **Computers and Intractability: A Guide to the Theory of NP-Completeness**. Garey, Michael R.; Johnson, David S., 1979. _W. H. Freeman_. `grad · textbook · textbook`
   The classic guide to proving problems NP-complete, with a catalogue of about 300 NP-complete problems still used as a reference.

## SHOULD read/watch

1. ✅ **Universal sequential search problems**. Levin, Leonid A., 1973. _Problemy Peredachi Informatsii_. `research · paper · origin`. [link](https://www.mathnet.ru/eng/ppi914)
   Levin's independent discovery, in the Soviet Union, of NP-completeness for search problems, which is why the result is called the Cook-Levin theorem.
2. ✅ **The Complexity of Computing the Permanent**. Valiant, Leslie G., 1979. _Theoretical Computer Science_. `research · paper · origin`. [link](https://doi.org/10.1016/0304-3975%2879%2990044-6) · [DOI 10.1016/0304-3975(79)90044-6](https://doi.org/10.1016/0304-3975%2879%2990044-6)
   Introduces the class #P of counting problems and shows that computing the permanent of a matrix is #P-complete, even though the near-identical determinant is easy. Counting can be much harder than deciding.
3. ✅ **Introduction to the Theory of Computation**. Sipser, Michael, 1996. _PWS Publishing; later Cengage_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontoth00sips) · ISBN [9780534947286](https://openlibrary.org/isbn/9780534947286)
   The most widely used undergraduate text on automata, Turing machines, decidability and complexity, famous for clear proof ideas before each proof.
4. **Introduction to Algorithms (3rd ed.; 4th ed. 2022)**. Cormen, Thomas H.; Leiserson, Charles E.; Rivest, Ronald L. et al., 2009. _MIT Press_. `undergrad · textbook · textbook`
   "CLRS", the most widely used algorithms textbook: sorting, graphs, flows, dynamic programming and NP-completeness (first edition 1990).
5. ✅ **Algorithms Illuminated (4-book series and video lectures)**. Roughgarden, Tim, 2017. _Soundlikeyourself Publishing_. `intro · book · learning`. [link](https://www.algorithmsilluminated.org/)
   A short, conversational series (from Roughgarden's Stanford/Coursera course) covering algorithm basics to NP-hardness, good for self-study.
6. ✅ **Theory of Computation (MIT 18.404J, video lectures by Michael Sipser)**. Sipser, Michael, 2020. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)
   Sipser's own full lecture course on computability and complexity, free with videos.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
