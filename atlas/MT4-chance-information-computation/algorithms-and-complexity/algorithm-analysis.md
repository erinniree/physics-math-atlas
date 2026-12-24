# Algorithms and their analysis

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Algorithms and their analysis

_Also known as:_ Euclid algorithm, big-O notation, analysis of algorithms, divide and conquer

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★☆☆☆ | 300 BCE | Euclid; al-Khwarizmi, Muhammad ibn Musa; Knuth, Donald; Tarjan, Robert; Hopcroft, John |

**Origin work:** ✅ [The Thirteen Books of Euclid's Elements (tr. T. L. Heath)](https://archive.org/details/bub_gb_UhgPAAAAIAAJ) (Euclid and Heath, 300 BCE)

## What it is

An algorithm is a precise step-by-step recipe that solves every instance of a problem; analysing it means counting how many steps it needs as the input grows. Euclid's method for the greatest common divisor (about 300 BCE) is the oldest non-trivial algorithm still in use.

## Why it matters in the big picture

From al-Khwarizmi (whose name gave us "algorithm") to Knuth's The Art of Computer Programming (1968 onward), the study of algorithms became a mathematical science that ranks methods by growth rate rather than by stopwatch. Landmark ideas such as the fast Fourier transform, Dijkstra's shortest paths and fast matrix multiplication run modern technology, and the gap between fast and slow algorithms is what complexity theory tries to explain.

## Builds on

- [Computability theory](../../MT1-number-structure-proof/computability-and-type-theory/computability.md) _(Computability and type theory, Number, structure and proof)_
- [Generating functions and analytic combinatorics](../combinatorics/generating-functions.md) _(Combinatorics)_
- [Graph minors theorem (Robertson-Seymour)](../graph-theory/graph-minors.md) _(Graph theory)_
- [Mathematical proof](../../MT1-number-structure-proof/axioms-and-proof/proof.md) _(Axioms and proof, Number, structure and proof)_
- [Network flows, matchings and the max-flow min-cut theorem](../graph-theory/network-flows-and-matching.md) _(Graph theory)_
- [The simplex method](../game-theory-and-optimization/simplex-method.md) _(Game theory and optimisation)_
- [Trees, Cayley's formula and the matrix-tree theorem](../graph-theory/trees-and-spanning-trees.md) _(Graph theory)_

## Leads to

- [Computational complexity theory](computational-complexity.md)
- [Generating functions and analytic combinatorics](../combinatorics/generating-functions.md) _(Combinatorics)_
- [Network flows, matchings and the max-flow min-cut theorem](../graph-theory/network-flows-and-matching.md) _(Graph theory)_

## MUST read/watch

1. **The Art of Computer Programming (Vols 1-4B)**. Knuth, Donald E., 1968. _Addison-Wesley_. `grad · textbook · textbook`
   Knuth's monumental, ongoing treatise that created the mathematical analysis of algorithms; it won him the 1974 Turing Award.
2. **Introduction to Algorithms (3rd ed.; 4th ed. 2022)**. Cormen, Thomas H.; Leiserson, Charles E.; Rivest, Ronald L. et al., 2009. _MIT Press_. `undergrad · textbook · textbook`
   "CLRS", the most widely used algorithms textbook: sorting, graphs, flows, dynamic programming and NP-completeness (first edition 1990).

## SHOULD read/watch

1. ✅ **The Thirteen Books of Euclid's Elements (tr. T. L. Heath)**. Euclid; Heath, Thomas Little, 300 BCE. _Dover (reprint of Cambridge University Press 1908/1926)_. `undergrad · historical-text · origin`. [link](https://archive.org/details/bub_gb_UhgPAAAAIAAJ) · ISBN [9780486600888](https://openlibrary.org/isbn/9780486600888)
   The most influential mathematics book ever written: starting from a handful of definitions and five postulates, it proves 465 propositions of plane and solid geometry and number theory. It set the template of definition, axiom, theorem and proof that all later mathematics follows.
2. ✅ **A note on two problems in connexion with graphs**. Dijkstra, Edsger W., 1959. _Numerische Mathematik_. `research · paper · origin`. [DOI 10.1007/bf01386390](https://doi.org/10.1007/bf01386390)
   Introduces Dijkstra's shortest-path algorithm, the method behind route planning in maps and networks. A textbook example of a greedy algorithm.
3. ✅ **An Algorithm for the Machine Calculation of Complex Fourier Series**. Cooley, James W.; Tukey, John W., 1965. _Mathematics of Computation_. `research · paper · milestone`. [DOI 10.1090/s0025-5718-1965-0178586-1](https://doi.org/10.1090/s0025-5718-1965-0178586-1)
   The fast Fourier transform, which cuts the work of analysing frequencies from N squared to about N log N steps. A boundary item with numerical analysis; one of the most important algorithms of the 20th century.
4. ✅ **Gaussian elimination is not optimal**. Strassen, Volker, 1969. _Numerische Mathematik 13_. `research · paper · milestone`. [DOI 10.1007/bf02165411](https://doi.org/10.1007/bf02165411)
   Showed that two matrices can be multiplied faster than the obvious method, launching the still-open search for the true cost of matrix multiplication.
5. ✅ **Algorithm Design**. Kleinberg, Jon; Tardos, Éva, 2005. _Pearson Addison-Wesley_. `undergrad · textbook · textbook`. [link](https://www.pearson.com/en-us/subject-catalog/p/algorithm-design/P200000003259)
   An algorithms text that teaches design by stories of real problems, opening with the Gale-Shapley stable matching algorithm.
6. ✅ **Introduction to Algorithms (MIT 6.006, video lectures)**. Demaine, Erik; Ku, Jason; Solomon, Justin, 2020. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
   MIT's free introductory algorithms course with full video lectures and problem sets.
7. ✅ **Algorithms Illuminated (4-book series and video lectures)**. Roughgarden, Tim, 2017. _Soundlikeyourself Publishing_. `intro · book · learning`. [link](https://www.algorithmsilluminated.org/)
   A short, conversational series (from Roughgarden's Stanford/Coursera course) covering algorithm basics to NP-hardness, good for self-study.
8. 🔗 **Analytic Combinatorics**. Flajolet, Philippe; Sedgewick, Robert, 2009. _Cambridge University Press (free PDF)_. `grad · textbook · textbook`. [link](https://algo.inria.fr/flajolet/Publications/book.pdf)
   Teaches the "symbolic method" for turning a description of objects directly into generating functions, then complex analysis for estimating their growth; the bible of the subject.
9. **Concrete Mathematics: A Foundation for Computer Science**. Graham, Ronald L.; Knuth, Donald E.; Patashnik, Oren, 1989. _Addison-Wesley_. `undergrad · textbook · textbook`
   A lively undergraduate course in sums, binomial coefficients, recurrences and generating functions, grown from Knuth's Stanford lectures; the best bridge from school maths to discrete maths.
10. ✅ **Smoothed analysis of algorithms: Why the simplex algorithm usually takes polynomial time**. Spielman, Daniel A.; Teng, Shang-Hua, 2004. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/990308.990310](https://doi.org/10.1145/990308.990310)
   Explains why the simplex method is fast in practice despite bad worst cases: tiny random perturbations of any input make it efficient. Gödel Prize 2008.
11. ✅ **Factoring polynomials with rational coefficients**. Lenstra, Arjen K.; Lenstra, Hendrik W.; Lovász, László, 1982. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01457454](https://doi.org/10.1007/bf01457454)
   The LLL algorithm finds short vectors in lattices, breaking several early cryptosystems and later becoming the basic tool of lattice cryptography.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
