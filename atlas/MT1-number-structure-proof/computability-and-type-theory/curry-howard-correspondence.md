# Curry–Howard correspondence (propositions as types)

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Curry–Howard correspondence (propositions as types)

_Also known as:_ proofs as programs, Curry–Howard isomorphism

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★☆ | 1969 | Curry, Haskell B.; Howard, William A.; de Bruijn, Nicolaas G. |

**Origin work:** [The Formulae-as-Types Notion of Construction](https://openlibrary.org/isbn/9780123490506) (Howard, 1980)

## What it is

A precise dictionary between logic and programming: a proposition is a type, a proof of it is a program of that type, and simplifying a proof is running the program.

## Why it matters in the big picture

It unified logic and computer science and is the principle that makes proof assistants work: checking a proof is checking that a program has the right type. It also explains why constructive (intuitionistic) logic is the natural logic of computation.

## Builds on

- [Intuitionism and constructive mathematics](../logic-and-incompleteness/intuitionism-and-constructivism.md) _(Logic and incompleteness)_
- [Lambda calculus](lambda-calculus.md)
- [Proof theory](../logic-and-incompleteness/proof-theory.md) _(Logic and incompleteness)_
- [Type theory](type-theory.md)

## Leads to

- [Formalised mathematics and proof assistants](../axioms-and-proof/formal-verification-proof-assistants.md) _(Axioms and proof)_
- [Type theory](type-theory.md)

## MUST read/watch

1. ✅ **Propositions as Types**. Wadler, Philip, 2015. _Communications of the ACM 58_. `undergrad · paper · survey`. [link](https://www.pure.ed.ac.uk/ws/files/20001186/propositions_as_types.pdf) · [DOI 10.1145/2699407](https://doi.org/10.1145/2699407)
   A lively, readable account of the Curry–Howard correspondence: every proof is a program and every proposition a type. The best first introduction to why logic and programming are the same subject.
2. **The Formulae-as-Types Notion of Construction**. Howard, William A., 1980. _To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism (Academic Press); circulated 1969_. `research · paper · origin`. ISBN [9780123490506](https://openlibrary.org/isbn/9780123490506)
   Howard’s note making exact the correspondence between proofs in logic and typed programs, which Curry had noticed for combinators. The "Curry–Howard isomorphism".

## SHOULD read/watch

1. **Combinatory Logic, Vol. I**. Curry, Haskell B.; Feys, Robert, 1958. _North-Holland_. `research · book · origin`
   Curry’s combinatory logic, where he observed that the types of basic combinators match axioms of logic: the first half of Curry–Howard.
2. **Proofs and Types**. Girard, Jean-Yves; Lafont, Yves; Taylor, Paul, 1989. _Cambridge University Press_. `grad · textbook · textbook`
   Short graduate text on natural deduction, normalisation, System F and the proofs-as-programs view; freely available from Paul Taylor.
3. ✅ **The Calculus of Constructions**. Coquand, Thierry; Huet, Gérard, 1988. _Information and Computation 76_. `research · paper · origin`. [link](https://doi.org/10.1016/0890-5401%2888%2990005-3) · [DOI 10.1016/0890-5401(88)90005-3](https://doi.org/10.1016/0890-5401%2888%2990005-3)
   A powerful type theory in which proofs and programs are the same objects. It is the logical core of the Coq (now Rocq) proof assistant and, via its extensions, of Lean.
4. ✅ **Zur Deutung der intuitionistischen Logik**. Kolmogorov, Andrey N., 1932. _Mathematische Zeitschrift 35_. `research · paper · origin`. [DOI 10.1007/bf01186549](https://doi.org/10.1007/bf01186549)
   Kolmogorov reads intuitionistic logic as a logic of problems and solutions, one root of the BHK interpretation and of the later idea that proofs are programs.
5. ⚠️ **Category Theory for Programmers (lecture series and book)**. Milewski, Bartosz, 2019. _YouTube / Blurb_. `intro · video · learning`
   A popular lecture series and book explaining categories through programming (types as objects, functions as arrows).
6. ✅ **The Mathematical Language AUTOMATH, its Usage, and Some of its Extensions**. de Bruijn, Nicolaas G., 1970. _Symposium on Automatic Demonstration (Lecture Notes in Mathematics 125)_. `research · paper · origin`. [DOI 10.1007/bfb0060623](https://doi.org/10.1007/bfb0060623)
   De Bruijn’s AUTOMATH, the first computer language for writing and checking mathematical proofs, already using the idea that proofs are typed objects. Grandparent of all proof assistants.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
