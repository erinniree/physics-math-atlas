# Busy Beaver function

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Busy Beaver function

_Also known as:_ BB(n), Radó’s sigma function

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | active-research | ★★★☆☆ | 1962 | Radó, Tibor |

**Origin work:** ✅ [On Non-Computable Functions](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x) (Radó, 1962)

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

1. ✅ **On Non-Computable Functions**. Radó, Tibor, 1962. _Bell System Technical Journal 41_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1962.tb00480.x](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x)
   Radó defines the Busy Beaver game: the longest a small Turing machine can run before stopping. The function grows faster than anything computable, a vivid face of the halting problem.
2. ✅ **Determination of the Fifth Busy Beaver Value**. bbchallenge Collaboration; Zimmermann, Théo, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2509.12337) · [arXiv:2509.12337](https://arxiv.org/abs/2509.12337)
   An online collaboration of mostly amateur researchers proves that the 5-state Busy Beaver number is 47,176,870, checking all 181 million candidate machines with a proof verified in Coq/Rocq. Announced July 2024.

## SHOULD read/watch

1. ✅ **Who Can Name the Bigger Number?**. Aaronson, Scott, 1999. _scottaaronson.com (essay)_. `popular · popular-book · learning`. [link](https://www.scottaaronson.com/writings/bignumbers.html)
   A famous essay that starts with Archimedes' Sand Reckoner and climbs through exponentials and Ackermann numbers to the Busy Beaver function, which grows faster than anything a computer can calculate.
2. **Busy Beaver Turing Machines - Computerphile**. Computerphile, 2014. _Computerphile (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=CE8UhcyJS0I)
   Explains the Busy Beaver game: the most steps a halting Turing machine with n states can take, a function that grows faster than any computable function.
3. **Busy Beaver: The Hardest Game in Computer Science**. Quanta Magazine, 2025. _Quanta Magazine (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=rmx3FBPzDuk)
   Quanta's video on the collaborative, computer-verified determination of the fifth Busy Beaver number and what it says about the limits of computation.
4. ⚠️ **With Fifth Busy Beaver, Researchers Approach Computation's Limits**. Brubaker, Ben, 2024. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/amateur-mathematicians-find-fifth-busy-beaver-turing-machine-20240702/)
   How an online team proved BB(5) = 47,176,870 and checked the proof in the Coq proof assistant.
5. ⚠️ **The Busy Beaver Frontier**. Aaronson, Scott, 2020. _SIGACT News (author's PDF)_. `undergrad · survey · learning`. [link](https://www.scottaaronson.com/papers/bb.pdf)
   An accessible survey of what is known and conjectured about the Busy Beaver function and its links to unprovability.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
