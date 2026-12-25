# Szemerédi's theorem and the regularity lemma

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Szemerédi's theorem and the regularity lemma

_Also known as:_ Szemerédi regularity lemma, density Hales-Jewett

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★☆ | 1975 | Szemerédi, Endre; Furstenberg, Hillel; Gowers, Timothy; Green, Ben; Tao, Terence |

**Origin work:** ✅ [On sets of integers containing no k elements in arithmetic progression](https://doi.org/10.4064/aa-27-1-199-245) (Szemerédi, 1975)

## What it is

Any set of whole numbers that takes up a fixed positive fraction of all numbers contains evenly spaced runs (arithmetic progressions) of every length. Its proof introduced the regularity lemma: every large network can be cut into a bounded number of pieces that behave almost like random networks.

## Why it matters in the big picture

Conjectured by Erdős and Turán in 1936 and proved by Szemerédi in 1975, it has since been reproved with ergodic theory (Furstenberg), Fourier analysis (Gowers) and hypergraph methods, each proof founding a new field. Green and Tao used it to show the primes contain progressions of every length, a key reason for the Abel Prize 2012 and the Fields Medals of Gowers and Tao.

## Builds on

- [Extremal combinatorics](extremal-combinatorics.md)
- [Ramsey theory](ramsey-theory.md)

## Leads to

- [Additive combinatorics](additive-combinatorics.md)
- [Dynamical systems](../../MT3-change-continuity/dynamical-systems-and-chaos/dynamical-systems.md) _(Dynamical systems and chaos, Change and continuity)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_

## MUST read/watch

1. ✅ **On sets of integers containing no k elements in arithmetic progression**. Szemerédi, Endre, 1975. _Acta Arithmetica_. `research · paper · origin`. [DOI 10.4064/aa-27-1-199-245](https://doi.org/10.4064/aa-27-1-199-245)
   Proves that any set of whole numbers taking up a positive fraction of all numbers contains evenly spaced patterns of every length. Its proof introduced the regularity lemma, a key tool that says every large network looks roughly random in pieces; cited in Szemerédi's 2012 Abel Prize.
2. ✅ **The primes contain arbitrarily long arithmetic progressions**. Green, Ben; Tao, Terence, 2008. _Annals of Mathematics 167_. `research · paper · milestone`. [DOI 10.4007/annals.2008.167.481](https://doi.org/10.4007/annals.2008.167.481) · [arXiv:math/0404188](https://arxiv.org/abs/math/0404188)
   Shows that for any length you choose there are evenly spaced runs of primes of that length (like 3, 5, 7). It fused combinatorics (Szemeredi's theorem) with prime-counting and was cited in Tao's 2006 Fields Medal.
3. ✅ **Additive Combinatorics**. Tao, Terence; Vu, Van H., 2006. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511755149](https://doi.org/10.1017/cbo9780511755149)
   The standard graduate text on additive combinatorics, covering sum-sets, Fourier methods, the regularity lemma and Szemerédi's theorem.

## SHOULD read/watch

1. ✅ **Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions**. Furstenberg, Hillel, 1977. _Journal d'Analyse Mathématique 31_. `research · paper · origin`. [DOI 10.1007/bf02813304](https://doi.org/10.1007/bf02813304)
   Furstenberg reproved Szemerédi's theorem (dense sets of whole numbers contain long evenly spaced runs) with a multiple recurrence theorem from ergodic theory, opening ergodic Ramsey theory; cited in his 2020 Abel Prize.
2. ✅ **A new proof of Szemerédi's theorem**. Gowers, W. T., 2001. _Geometric and Functional Analysis_. `research · paper · milestone`. [DOI 10.1007/s00039-001-0332-9](https://doi.org/10.1007/s00039-001-0332-9)
   A new proof of Szemerédi's theorem through Fourier analysis and "Gowers norms", giving the first reasonable numerical bounds. It created higher-order Fourier analysis (cited in Gowers's 1998 Fields Medal).
3. ✅ **Strong Bounds for 3-Progressions**. Kelley, Zander; Meka, Raghu, 2023. _arXiv; IEEE FOCS 2023_. `research · paper · milestone`. [link](https://arxiv.org/abs/2302.05537) · [arXiv:2302.05537](https://arxiv.org/abs/2302.05537)
   A huge improvement on how dense a set of numbers can be with no three evenly spaced members, coming close to the known constructions. Notable for being found by computer scientists using ideas from complexity theory.
4. **Structure and Randomness: Pages from Year One of a Mathematical Blog**. Tao, Terence, 2008. _American Mathematical Society_. `grad · textbook · learning`
   Expository essays from Tao's blog on the dichotomy between structure and randomness behind Szemerédi's theorem, the Green-Tao theorem, ergodic methods and compressed sensing.
5. **The Green-Tao theorem and a relative Szemeredi theorem - Yufei Zhao**. Zhao, Yufei, 2015. _YouTube (Graduate Mathematics channel)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=KgcDTcAwLJA)
   A talk by one of the people who simplified the proof, explaining how Szemerédi's theorem is transferred to the sparse set of primes to give arbitrarily long arithmetic progressions of primes.
6. ⚠️ **18.217 Graph Theory and Additive Combinatorics (Fall 2019)**. Zhao, Yufei, 2019. _MIT OpenCourseWare_. `grad · course · learning`
   A complete free course with video lectures and notes: the regularity lemma, Roth's and Szemerédi's theorems, the Green-Tao theorem, Freiman's theorem, the polynomial-method solution of the cap set problem, and links to ergodic proofs.
7. **6. Szemerédi's graph regularity lemma I: statement and proof**. Zhao, Yufei, 2020. _MIT OpenCourseWare (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=vcsxCFSLyP8)
   The lecture that states and proves Szemerédi's regularity lemma, the tool that splits any large graph into a bounded number of random-looking pieces.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
