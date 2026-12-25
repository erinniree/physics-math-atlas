# Homology and cohomology

[Atlas index](../../README.md) › [Space and shape](../README.md) › [Topology and algebraic topology](README.md) › Homology and cohomology

_Also known as:_ Betti numbers, singular homology, de Rham cohomology

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1895 | Poincare, Henri; Noether, Emmy; de Rham, Georges; Eilenberg, Samuel; Steenrod, Norman |

**Origin work:** 🔒 [Analysis situs](https://gallica.bnf.fr/ark:/12148/bpt6k4337198/f7.image) (Poincare, 1895)

## What it is

Homology counts the holes of a shape in each dimension (connected pieces, loops, enclosed cavities, and so on) by organising pieces of the shape into algebraic chains. Cohomology is the dual version, measuring the same holes by functions or differential forms, and it can be multiplied, giving even finer information.

## Why it matters in the big picture

From Poincare's Betti numbers, Noether's group viewpoint and the Eilenberg-Steenrod axioms, homology became the workhorse invariant of mathematics. De Rham showed cohomology can be computed with calculus, linking topology to physics (Maxwell's equations, the Aharonov-Bohm effect), and cohomology theories now pervade algebraic geometry and number theory.

## Builds on

- [Algebraic topology](algebraic-topology.md)
- [Euler characteristic and Euler's polyhedron formula](euler-characteristic.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Algebraic geometry](../classical-algebraic-geometry/algebraic-geometry.md) _(Classical algebraic geometry)_
- [Brouwer fixed-point theorem](brouwer-fixed-point-theorem.md)
- [Category theory](../../MT1-number-structure-proof/category-theory-foundations/category-theory.md) _(Category theory, Number, structure and proof)_
- [Characteristic classes](../differential-geometry-and-manifolds/characteristic-classes.md) _(Differential geometry and manifolds)_
- [Homotopy groups and homotopy groups of spheres](homotopy-groups.md)

## MUST read/watch

1. ✅ **Algebraic Topology**. Hatcher, Allen, 2002. _Cambridge University Press (free online edition)_. `grad · textbook · textbook`. [link](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)
   The standard modern textbook of algebraic topology, geometric and picture-rich, covering fundamental group, covering spaces, homology, cohomology and homotopy theory. Legally free online from the author's site, it is where most students first learn the subject.
2. 🔒 **Differential Forms in Algebraic Topology**. Bott, Raoul; Tu, Loring W., 1982. _Springer, Graduate Texts in Mathematics 82_. `grad · textbook · textbook`. [link](https://zbmath.org/3782042)
   Teaches algebraic topology through calculus: de Rham cohomology, Poincare duality, spectral sequences and characteristic classes, all built from differential forms. Loved by physicists and geometers as the friendliest route to the topology they actually use.

## SHOULD read/watch

1. ⚠️ **Foundations of Algebraic Topology**. Eilenberg, Samuel; Steenrod, Norman, 1952. _Princeton Mathematical Series 15, Princeton University Press_. `grad · book · milestone`. [link](https://zbmath.org/3074646)
   Put homology on an axiomatic footing: any theory obeying a short list of axioms gives the same answers on nice spaces. It unified competing homology theories and popularised the language of categories and functors.
2. ✅ **Homologie singuliere des espaces fibres**. Serre, Jean-Pierre, 1951. _Annals of Mathematics 54_. `research · paper · milestone`. [DOI 10.2307/1969485](https://doi.org/10.2307/1969485)
   Serre's thesis used spectral sequences to compute topology of fibre spaces and showed homotopy groups of spheres are mostly finite. It turned the computation of homotopy groups into a systematic science; cited in his 1954 Fields Medal.
3. 🔒 **Analysis situs**. Poincare, Henri, 1895. _Journal de l'Ecole Polytechnique (2) 1, 1-123_. `grad · historical-text · origin`. [link](https://gallica.bnf.fr/ark:/12148/bpt6k4337198/f7.image)
   The founding paper of algebraic topology: Poincare introduced the fundamental group, Betti numbers (early homology) and the duality named after him, to tell higher-dimensional shapes apart with algebra. Its five supplements culminated in 1904 with the question that became the Poincare conjecture.
4. 🔗 **Discrete Differential Geometry: An Applied Introduction (course notes and video lectures, CMU 15-458/858)**. Crane, Keenan, 2025. _Carnegie Mellon University_. `undergrad · lecture-notes · learning`. [link](https://www.cs.cmu.edu/~kmcrane/Projects/DDG/)
   Free notes and a full video lecture course that teach curvature, parallel transport, exterior calculus and de Rham cohomology through computer graphics on triangle meshes. A vivid, hands-on modern route into differential geometry.
5. 🔒 **Geometry, Topology and Physics (2nd edition)**. Nakahara, Mikio, 2003. _Institute of Physics Publishing (1st ed. Adam Hilger 1990)_. `grad · textbook · textbook`. [link](https://zbmath.org/2018408) · ISBN [9780750306065](https://openlibrary.org/isbn/9780750306065)
   The standard physicist's textbook of modern geometry and topology: homotopy, homology, manifolds, bundles, connections, characteristic classes and index theorems, with gauge theory, monopoles and anomalies as examples.
6. ⚠️ **Papers on Topology: Analysis Situs and Its Five Supplements (trans. John Stillwell)**. Poincare, Henri; Stillwell, John, 2010. _American Mathematical Society, History of Mathematics 37_. `grad · book · learning`. [link](https://zbmath.org/5796329) · ISBN [9780821852347](https://openlibrary.org/isbn/9780821852347)
   English translation of Poincare's founding topology papers, including the 1904 fifth supplement that poses the Poincare conjecture, with Stillwell's commentary. The way to read the origin of algebraic topology in the original.

---

_Filed by: m04-geometry-topology._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
