# Busy Beaver function

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Busy Beaver function

_Also known as:_ BB(n), Radó’s sigma function

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | active-research | ★★★☆☆ | 1962 | Radó, Tibor |

**Origin work:** [On Non-Computable Functions](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x) (Radó, 1962)

## What it is

BB(n) is the largest number of steps a halting Turing machine with n states can take. It grows faster than any computable function, so only its first few values can ever be known.

## Why it matters in the big picture

A concrete face of undecidability: BB(5) = 47,176,870 was proved in 2024 by an online collaboration with a Coq-checked proof, while values beyond are tied to open problems and to statements independent of ZFC.

## Builds on

- [Halting problem and undecidability](halting-problem.md)
- [Turing machine and universal machine](turing-machine.md)

## Leads to

_Nothing listed yet._

## MUST read/watch

1. **On Non-Computable Functions**. Radó, Tibor, 1962. _Bell System Technical Journal 41_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1962.tb00480.x](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x)
   Radó defines the Busy Beaver game: the longest a small Turing machine can run before stopping. The function grows faster than anything computable, a vivid face of the halting problem.
2. **Determination of the Fifth Busy Beaver Value**. bbchallenge Collaboration; Zimmermann, Théo, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2509.12337) · [arXiv:2509.12337](https://arxiv.org/abs/2509.12337)
   An online collaboration of mostly amateur researchers proves that the 5-state Busy Beaver number is 47,176,870, checking all 181 million candidate machines with a proof verified in Coq/Rocq. Announced July 2024.

## SHOULD read/watch

_None listed yet._

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
