# First-order (predicate) logic

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Logic and incompleteness](README.md) › First-order (predicate) logic

_Also known as:_ predicate calculus, quantification theory

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★☆☆☆ | 1879 | Frege, Gottlob; Peirce, Charles S.; Hilbert, David; Ackermann, Wilhelm |

**Origin work:** 🔗 [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf) (Frege, 1879)

## What it is

Logic with variables for objects and the quantifiers "for all" and "there exists", invented by Frege (1879). Mathematics, including ZFC and Peano arithmetic, is normally written in it.

## Why it matters in the big picture

First-order logic hits a sweet spot: it is expressive enough for all of mathematics and yet has a complete proof system (Gödel 1930). But it cannot pin down infinite structures uniquely (Löwenheim–Skolem), which is the source of model theory and of non-standard models.

## Builds on

- [Mathematical logic](mathematical-logic.md)
- [Propositional (Boolean) logic](propositional-and-boolean-logic.md)

## Leads to

- [Entscheidungsproblem (decision problem)](../computability-and-type-theory/entscheidungsproblem.md) _(Computability and type theory)_
- [Gödel’s completeness theorem](godel-completeness-theorem.md)
- [Gödel’s incompleteness theorems](godel-incompleteness.md)
- [Logicism](logicism.md)
- [Model theory](model-theory.md)
- [Proof theory](proof-theory.md)
- [Tarski’s definition of truth and undefinability theorem](tarski-undefinability-of-truth.md)
- [Zermelo–Fraenkel set theory with Choice (ZFC)](../set-theory-and-infinity/zfc-axioms.md) _(Set theory and infinity)_

## MUST read/watch

1. 🔗 **Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens**. Frege, Gottlob, 1879. _Louis Nebert, Halle (English in vanheijenoort1967)_. `research · historical-text · origin`. [link](https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf)
   Frege invents modern logic: quantifiers ("for all", "there exists"), variables and a precise proof system. Often called the most important single work in logic since Aristotle.
2. ✅ **A Mathematical Introduction to Logic**. Enderton, Herbert B., 1972. _Academic Press_. `undergrad · textbook · textbook`. [link](https://archive.org/details/mathematicalintr00ende) · ISBN [9780122384509](https://openlibrary.org/isbn/9780122384509)
   The classic undergraduate logic text: propositional and first-order logic, completeness, compactness, and an introduction to incompleteness.

## SHOULD read/watch

1. ✅ **Grundzüge der theoretischen Logik (Principles of Mathematical Logic)**. Hilbert, David; Ackermann, Wilhelm, 1928. _Springer_. `research · book · origin`
   The first modern logic textbook; it isolates first-order logic, asks whether it is complete (answered by Gödel 1930) and poses the Entscheidungsproblem (answered by Church and Turing 1936).
2. ✅ **Über Möglichkeiten im Relativkalkül**. Löwenheim, Leopold, 1915. _Mathematische Annalen 76_. `research · paper · origin`. [DOI 10.1007/bf01458217](https://doi.org/10.1007/bf01458217)
   The first theorem of model theory: if a first-order statement has an infinite model, it has a countable one. Skolem’s refinement leads to the "Skolem paradox" that set theory itself has countable models.
3. ✅ **Sets, Logic, Computation: An Open Introduction to Metalogic**. Zach, Richard; Open Logic Project, 2017. _Open Logic Project (free, CC BY)_. `undergrad · textbook · learning`. [link](https://slc.openlogicproject.org)
   A free, regularly updated undergraduate textbook covering sets, first-order logic, completeness, Turing machines and incompleteness: the whole core of this sub-domain in one open book.
4. ✅ **Gottlob Frege**. Stanford Encyclopedia of Philosophy, 1995. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/frege/)
   Frege’s life and work: the invention of modern logic and the logicist programme.
5. ✅ **Computability and Logic (5th ed.)**. Boolos, George S.; Burgess, John P.; Jeffrey, Richard C., 2007. _Cambridge University Press_. `undergrad · textbook · textbook`. [DOI 10.1017/cbo9780511804076](https://doi.org/10.1017/cbo9780511804076)
   Leads from Turing machines and recursive functions to the completeness and incompleteness theorems in one accessible arc.
6. ✅ **Die Vollständigkeit der Axiome des logischen Funktionenkalküls**. Gödel, Kurt, 1930. _Monatshefte für Mathematik und Physik 37_. `research · paper · origin`. [DOI 10.1007/bf01696781](https://doi.org/10.1007/bf01696781)
   Gödel’s doctoral thesis result: in first-order logic, every statement that is true in all possible interpretations can actually be proved. It shows that the rules of logic themselves are complete.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
