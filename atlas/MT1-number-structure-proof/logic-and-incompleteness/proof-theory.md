# Proof theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Logic and incompleteness](README.md) › Proof theory

_Also known as:_ metamathematics, ordinal analysis, sequent calculus

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 1935 | Gentzen, Gerhard; Hilbert, David |

**Origin work:** ✅ [Untersuchungen über das logische Schließen I](https://doi.org/10.1007/BF01201353) (Gentzen, 1935)

## What it is

The study of proofs as mathematical objects: how they are built, how they can be simplified, and how strong a system is. Gentzen’s natural deduction and sequent calculus are its basic tools.

## Why it matters in the big picture

Born from Hilbert’s programme, it measures exactly how much each theory can prove (ordinal analysis), underlies automated reasoning and type theory, and through Curry–Howard connects directly to programming languages.

## Builds on

- [First-order (predicate) logic](first-order-logic.md)
- [Gödel’s incompleteness theorems](godel-incompleteness.md)
- [Hilbert’s programme](hilberts-program.md)
- [Mathematical logic](mathematical-logic.md)
- [Mathematical proof](../axioms-and-proof/proof.md) _(Axioms and proof)_
- [Peano axioms (Peano arithmetic)](../axioms-and-proof/peano-axioms.md) _(Axioms and proof)_
- [Transfinite ordinal and cardinal numbers](../set-theory-and-infinity/transfinite-ordinals-and-cardinals.md) _(Set theory and infinity)_

## Leads to

- [Curry–Howard correspondence (propositions as types)](../computability-and-type-theory/curry-howard-correspondence.md) _(Computability and type theory)_
- [Natural unprovable statements (Paris–Harrington, Goodstein)](independence-of-natural-statements.md)
- [Type theory](../computability-and-type-theory/type-theory.md) _(Computability and type theory)_

## MUST read/watch

1. ✅ **Untersuchungen über das logische Schließen I**. Gentzen, Gerhard, 1935. _Mathematische Zeitschrift 39_. `research · paper · origin`. [DOI 10.1007/bf01201353](https://doi.org/10.1007/bf01201353)
   Gentzen invents natural deduction and the sequent calculus, ways of writing proofs that mirror how people reason, and proves the cut-elimination theorem. These are the basic tools of proof theory and of automated reasoning.
2. ✅ **Proof Theory**. Stanford Encyclopedia of Philosophy, 2018. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/proof-theory/)
   Gentzen’s methods, cut elimination and ordinal analysis: proofs as mathematical objects.

## SHOULD read/watch

1. ✅ **Die Widerspruchsfreiheit der reinen Zahlentheorie**. Gentzen, Gerhard, 1936. _Mathematische Annalen 112_. `research · paper · origin`. [DOI 10.1007/bf01565428](https://doi.org/10.1007/bf01565428)
   Gentzen proves that ordinary arithmetic is consistent, using a principle (induction up to the ordinal epsilon-zero) that goes beyond arithmetic itself, just as Gödel said must happen. It started ordinal analysis.
2. **Proofs and Types**. Girard, Jean-Yves; Lafont, Yves; Taylor, Paul, 1989. _Cambridge University Press_. `grad · textbook · textbook`
   Short graduate text on natural deduction, normalisation, System F and the proofs-as-programs view; freely available from Paul Taylor.
3. ✅ **Introduction to Metamathematics**. Kleene, Stephen C., 1952. _North-Holland / Van Nostrand_. `grad · textbook · textbook`
   The classic mid-century synthesis of recursion theory and metamathematics that trained a generation of logicians.
4. ✅ **Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes**. Gödel, Kurt, 1958. _Dialectica 12_. `research · paper · origin`. [DOI 10.1111/j.1746-8361.1958.tb01464.x](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x)
   The "Dialectica interpretation": Gödel translates arithmetic into a system of computable functionals, giving a new consistency proof and a tool later used to extract programs and bounds from proofs.
5. ✅ **Beginning Mathematical Logic: A Study Guide**. Smith, Peter, 2024. _Logic Matters (free PDF)_. `intro · lecture-notes · learning`. [link](https://www.logicmatters.net/tyl/)
   A free annotated reading map of the whole of mathematical logic (successor of "Teach Yourself Logic"), saying which book to read first for each topic and why. Ideal for self-learners.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
