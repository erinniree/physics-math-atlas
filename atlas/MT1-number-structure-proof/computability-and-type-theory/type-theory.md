# Type theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Type theory

_Also known as:_ simple type theory, dependent type theory, Martin-Löf type theory

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 1908 | Russell, Bertrand; Church, Alonzo; Martin-Löf, Per; Coquand, Thierry |

**Origin work:** ✅ [Mathematical Logic as Based on the Theory of Types](https://archive.org/download/jstor-2369948/2369948.pdf) (Russell, 1908)

## What it is

A foundation in which every object has a type (number, function from numbers to numbers, proof of a statement...), and expressions only make sense when types match. Dependent type theory lets types depend on values, so statements themselves become types.

## Why it matters in the big picture

Started by Russell to block paradoxes, refined by Church and Martin-Löf, type theory is now an alternative foundation to set theory and the logical engine of the proof assistants Lean, Coq/Rocq and Agda.

## Builds on

- [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md)
- [Intuitionism and constructive mathematics](../logic-and-incompleteness/intuitionism-and-constructivism.md) _(Logic and incompleteness)_
- [Lambda calculus](lambda-calculus.md)
- [Logicism](../logic-and-incompleteness/logicism.md) _(Logic and incompleteness)_
- [Proof theory](../logic-and-incompleteness/proof-theory.md) _(Logic and incompleteness)_
- [Russell’s paradox and the foundational crisis](../set-theory-and-infinity/russells-paradox.md) _(Set theory and infinity)_

## Leads to

- [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md)
- [Formalised mathematics and proof assistants](../axioms-and-proof/formal-verification-proof-assistants.md) _(Axioms and proof)_
- [Homotopy type theory and univalent foundations](homotopy-type-theory.md)

## MUST read/watch

1. ✅ **Mathematical Logic as Based on the Theory of Types**. Russell, Bertrand, 1908. _American Journal of Mathematics 30_. `research · paper · origin`. [link](https://archive.org/download/jstor-2369948/2369948.pdf) · [DOI 10.2307/2369948](https://doi.org/10.2307/2369948)
   Russell’s cure for his own paradox: sort objects into a hierarchy of types so that no set can talk about itself. This is the ancestor of every modern type theory, including those inside today’s proof assistants.
2. ✅ **An Intuitionistic Theory of Types: Predicative Part**. Martin-Löf, Per, 1975. _Logic Colloquium ’73 (Studies in Logic 80, North-Holland)_. `research · paper · origin`. [link](https://doi.org/10.1016/S0049-237X%2808%2971945-1) · [DOI 10.1016/s0049-237x(08)71945-1](https://doi.org/10.1016/s0049-237x%2808%2971945-1)
   Martin-Löf’s dependent type theory: a constructive foundation in which propositions are types and proofs are programs. It is the logical basis of Agda, Coq/Rocq, Lean and homotopy type theory.
3. ✅ **Type Theory**. Stanford Encyclopedia of Philosophy, 2006. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/type-theory/)
   From Russell’s ramified types and Church’s simple types to Martin-Löf’s dependent types.

## SHOULD read/watch

1. ✅ **A Formulation of the Simple Theory of Types**. Church, Alonzo, 1940. _Journal of Symbolic Logic 5_. `research · paper · origin`. [DOI 10.2307/2266170](https://doi.org/10.2307/2266170)
   Church combines Russell’s types with his lambda calculus into "simple type theory", a clean logic that later became the core of the HOL family of proof assistants and of typed programming languages.
2. ✅ **The Calculus of Constructions**. Coquand, Thierry; Huet, Gérard, 1988. _Information and Computation 76_. `research · paper · origin`. [link](https://doi.org/10.1016/0890-5401%2888%2990005-3) · [DOI 10.1016/0890-5401(88)90005-3](https://doi.org/10.1016/0890-5401%2888%2990005-3)
   A powerful type theory in which proofs and programs are the same objects. It is the logical core of the Coq (now Rocq) proof assistant and, via its extensions, of Lean.
3. **Types and Programming Languages**. Pierce, Benjamin C., 2002. _MIT Press_. `grad · textbook · textbook`
   The standard text on type systems for programming languages, from the untyped lambda calculus upward.
4. 🔗 **Principia Mathematica (3 vols., 1910–1913)**. Whitehead, Alfred North; Russell, Bertrand, 1910. _Cambridge University Press; vol. 1 on Project Gutenberg #78050_. `research · historical-text · origin`. [link](https://www.gutenberg.org/ebooks/78050)
   A monumental attempt to derive all of mathematics from pure logic, using ramified type theory to avoid the paradoxes (1+1=2 appears after hundreds of pages). It was the system Gödel showed must be incomplete.
5. ✅ **Homotopy Type Theory: Univalent Foundations of Mathematics**. The Univalent Foundations Program, 2013. _Institute for Advanced Study (free online)_. `grad · textbook · origin`. [link](https://homotopytypetheory.org/book/) · [arXiv:1308.0729](https://arxiv.org/abs/1308.0729)
   The collectively written "HoTT book" that launched homotopy type theory: a foundation where types are spaces, equalities are paths, and isomorphic structures can be treated as identical (univalence). Written to be readable without a logic background.
6. ⚠️ **Software Foundations**. Pierce, Benjamin C., 2024. _University of Pennsylvania (free online)_. `undergrad · course · learning`. [link](https://softwarefoundations.cis.upenn.edu/)
   A free series of interactive books, run inside the Coq/Rocq proof assistant, teaching logic, typed lambda calculus and machine-checked proof from scratch.
7. ⚠️ **Will Computers Redefine the Roots of Math?**. Kevin Hartnett, 2015. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/will-computers-redefine-the-roots-of-math-20150519/)
   A popular account of Voevodsky's univalent foundations and the hope that proof assistants can check all of mathematics.
8. **Type Theory and Formal Proof: An Introduction**. Nederpelt, Rob; Geuvers, Herman, 2014. _Cambridge University Press_. `undergrad · textbook · textbook`
   A gentle textbook building up from the simply typed lambda calculus to the calculus of constructions behind modern proof assistants.
9. 🔗 **Natural Number Game**. Buzzard, Kevin; Pedramfar, Mohammad, 2020. _Imperial College London / Lean community (browser game)_. `intro · course · learning`. [link](https://adam.math.hhu.de/#/g/leanprover-community/NNG4)
   A browser game in which you prove facts about whole numbers, starting from Peano’s axioms, in the Lean proof assistant. The most popular first contact with formal proof.

<details><summary>Also worth a look (COULD)</summary>

- ✅ **Principia Mathematica**. Stanford Encyclopedia of Philosophy, 1996. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/principia-mathematica/)

</details>

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
