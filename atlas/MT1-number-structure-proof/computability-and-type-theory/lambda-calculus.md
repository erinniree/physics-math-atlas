# Lambda calculus

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Lambda calculus

_Also known as:_ λ-calculus

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★☆☆ | 1936 | Church, Alonzo; Kleene, Stephen C. |

**Origin work:** ✅ [An Unsolvable Problem of Elementary Number Theory](https://doi.org/10.2307/2371045) (Church, 1936)

## What it is

A tiny formal language, invented by Church, in which everything is a function and computation is the repeated substitution of arguments into functions.

## Why it matters in the big picture

It was the first precise definition of computability and turned out to be equivalent to Turing machines. It is the core of functional programming languages and, with types added, of the logics used by proof assistants.

## Builds on

- [Computability theory](computability.md)

## Leads to

- [Church–Turing thesis](church-turing-thesis.md)
- [Curry–Howard correspondence (propositions as types)](curry-howard-correspondence.md)
- [Type theory](type-theory.md)

## MUST read/watch

1. ✅ **An Unsolvable Problem of Elementary Number Theory**. Church, Alonzo, 1936. _American Journal of Mathematics 58_. `research · paper · origin`. [DOI 10.2307/2371045](https://doi.org/10.2307/2371045)
   Church proposes that "effectively calculable" means definable in his lambda calculus, and shows that some problems have no such solution. It is one half of the founding of computability theory (Church’s thesis).
2. **The Lambda Calculus: Its Syntax and Semantics**. Barendregt, Henk P., 1984. _North-Holland_. `research · textbook · textbook`
   The definitive reference on the untyped lambda calculus.

## SHOULD read/watch

1. **Types and Programming Languages**. Pierce, Benjamin C., 2002. _MIT Press_. `grad · textbook · textbook`
   The standard text on type systems for programming languages, from the untyped lambda calculus upward.
2. ✅ **Computability and λ-definability**. Turing, Alan M., 1937. _Journal of Symbolic Logic 2_. `research · paper · origin`. [DOI 10.2307/2268280](https://doi.org/10.2307/2268280)
   Turing proves that his machines and Church’s lambda calculus compute exactly the same functions, strong evidence that both capture the intuitive notion of computation.
3. **Combinatory Logic, Vol. I**. Curry, Haskell B.; Feys, Robert, 1958. _North-Holland_. `research · book · origin`
   Curry’s combinatory logic, where he observed that the types of basic combinators match axioms of logic: the first half of Curry–Howard.
4. **Lambda Calculus - Computerphile**. Hutton, Graham, 2017. _Computerphile (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=eis11j_iGMs)
   Graham Hutton explains Church's lambda calculus, a language with only functions, and how numbers, logic and recursion can be built from it.
5. **Programming with Math | The Lambda Calculus**. Eyesomorphic, 2024. _Eyesomorphic (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=ViPNHMSUcog)
   An animated introduction to lambda terms, beta reduction and Church encodings.
6. ⚠️ **A Tutorial Introduction to the Lambda Calculus**. Rojas, Raúl, 2015. _arXiv_. `intro · lecture-notes · learning`. [link](https://arxiv.org/abs/1503.09060) · [arXiv:1503.09060](https://arxiv.org/abs/1503.09060)
   A ten-page tutorial that teaches lambda notation, reduction, arithmetic and recursion by examples.
7. ⚠️ **Software Foundations**. Pierce, Benjamin C., 2024. _University of Pennsylvania (free online)_. `undergrad · course · learning`. [link](https://softwarefoundations.cis.upenn.edu/)
   A free series of interactive books, run inside the Coq/Rocq proof assistant, teaching logic, typed lambda calculus and machine-checked proof from scratch.
8. **Type Theory and Formal Proof: An Introduction**. Nederpelt, Rob; Geuvers, Herman, 2014. _Cambridge University Press_. `undergrad · textbook · textbook`
   A gentle textbook building up from the simply typed lambda calculus to the calculus of constructions behind modern proof assistants.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
