# Homotopy type theory and univalent foundations

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Homotopy type theory and univalent foundations

_Also known as:_ HoTT, univalence axiom, univalent foundations

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★★ | 2006 | Voevodsky, Vladimir; Awodey, Steve; Warren, Michael A.; Hofmann, Martin; Streicher, Thomas; Coquand, Thierry |

**Origin work:** ✅ [Homotopy Theoretic Models of Identity Types](https://doi.org/10.1017/S0305004108001783) (Awodey and Warren, 2009)

## What it is

A new foundation in which types are viewed as spaces and proofs of equality as paths between points. Voevodsky’s univalence axiom says that equivalent structures are equal, matching how mathematicians actually treat isomorphic objects.

## Why it matters in the big picture

It links logic, homotopy theory (the study of shapes up to deformation) and computer proof, offering a foundation designed for machine-checked mathematics. Cubical type theory made univalence computable; the area is active research.

## Builds on

- [Algebraic topology](../../MT2-space-shape/algebraic-topology/algebraic-topology.md) _(Topology and algebraic topology, Space and shape)_
- [Category theory](../category-theory-foundations/category-theory.md) _(Category theory)_
- [Topos theory](../category-theory-foundations/topos-theory.md) _(Category theory)_
- [Type theory](type-theory.md)

## Leads to

- [Formalised mathematics and proof assistants](../axioms-and-proof/formal-verification-proof-assistants.md) _(Axioms and proof)_

## MUST read/watch

1. ✅ **Homotopy Type Theory: Univalent Foundations of Mathematics**. The Univalent Foundations Program, 2013. _Institute for Advanced Study (free online)_. `grad · textbook · origin`. [link](https://homotopytypetheory.org/book/) · [arXiv:1308.0729](https://arxiv.org/abs/1308.0729)
   The collectively written "HoTT book" that launched homotopy type theory: a foundation where types are spaces, equalities are paths, and isomorphic structures can be treated as identical (univalence). Written to be readable without a logic background.
2. ✅ **An Experimental Library of Formalized Mathematics Based on the Univalent Foundations**. Voevodsky, Vladimir, 2015. _Mathematical Structures in Computer Science 25_. `research · paper · origin`. [DOI 10.1017/s0960129514000577](https://doi.org/10.1017/s0960129514000577)
   Voevodsky, a Fields medallist who found errors in his own published work, describes his Coq library built on univalent foundations, his proposal for how mathematics should be done and checked.

## SHOULD read/watch

1. ✅ **Homotopy Theoretic Models of Identity Types**. Awodey, Steve; Warren, Michael A., 2009. _Mathematical Proceedings of the Cambridge Philosophical Society 146_. `research · paper · origin`. [DOI 10.1017/s0305004108001783](https://doi.org/10.1017/s0305004108001783) · [arXiv:0709.0248](https://arxiv.org/abs/0709.0248)
   Shows that equality proofs in Martin-Löf type theory behave like paths in a space, one of the two founding observations of homotopy type theory.
2. ✅ **The Groupoid Interpretation of Type Theory**. Hofmann, Martin; Streicher, Thomas, 1998. _Twenty-Five Years of Constructive Type Theory (Oxford University Press)_. `research · paper · origin`. [DOI 10.1093/oso/9780198501275.003.0008](https://doi.org/10.1093/oso/9780198501275.003.0008)
   Shows that two proofs of the same equality need not be equal, by modelling types as groupoids. A direct precursor of homotopy type theory.
3. ✅ **Cubical Type Theory: A Constructive Interpretation of the Univalence Axiom**. Cohen, Cyril; Coquand, Thierry; Huber, Simon et al., 2018. _21st International Conference on Types for Proofs and Programs (TYPES 2015), LIPIcs 69_. `research · paper · milestone`. [DOI 10.4230/lipics.types.2015.5](https://doi.org/10.4230/lipics.types.2015.5)
   Gives a version of type theory in which the univalence axiom is no longer an assumption but something a computer can actually compute with, making homotopy type theory fully constructive.
4. ✅ **Higher Topos Theory (Annals of Mathematics Studies 170)**. Lurie, Jacob, 2009. _Princeton University Press_. `research · book · origin`. [link](https://math.mit.edu/~lurie/papers/higher.pdf) · [DOI 10.1515/9781400830558](https://doi.org/10.1515/9781400830558) · [arXiv:math/0608040](https://arxiv.org/abs/math/0608040) · ISBN [9780691140490](https://openlibrary.org/isbn/9780691140490)
   Lurie's foundations of infinity-categories, now a working language of homotopy theory and algebraic geometry (Breakthrough 2015).
5. ⚠️ **Will Computers Redefine the Roots of Math?**. Kevin Hartnett, 2015. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/will-computers-redefine-the-roots-of-math-20150519/)
   A popular account of Voevodsky's univalent foundations and the hope that proof assistants can check all of mathematics.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
