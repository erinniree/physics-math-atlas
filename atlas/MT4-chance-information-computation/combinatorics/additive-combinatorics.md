# Additive combinatorics

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Additive combinatorics

_Also known as:_ arithmetic combinatorics, higher-order Fourier analysis, Green-Tao theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 2001 | Gowers, Timothy; Green, Ben; Tao, Terence; Bourgain, Jean; Freiman, Gregory |

**Origin work:** ✅ [A new proof of Szemerédi's theorem](https://doi.org/10.1007/s00039-001-0332-9) (Gowers, 2001)

## What it is

Additive combinatorics studies which patterns (sums, evenly spaced runs) must appear in sets of numbers, using a blend of counting, Fourier analysis and probability. A central theme is the split between "structured" sets and "random-looking" sets.

## Why it matters in the big picture

Emerging from Szemerédi's theorem, Gowers's Fourier-analytic proof and the Green-Tao theorem on primes, it became one of the most active areas of 21st-century mathematics and earned several Fields Medals. Its methods now flow into number theory, computer science (property testing, pseudorandomness) and ergodic theory.

## Builds on

- [Fourier analysis (series and transform)](../../MT3-change-continuity/fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis, Change and continuity)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_
- [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md)

## Leads to

- [Randomized algorithms and derandomization](../algorithms-and-complexity/randomness-and-derandomization.md) _(Algorithms and computational complexity)_
- [The cap set problem and the polynomial method](cap-set-problem.md)

## MUST read/watch

1. ✅ **Additive Combinatorics**. Tao, Terence; Vu, Van H., 2006. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511755149](https://doi.org/10.1017/cbo9780511755149)
   The standard graduate text on additive combinatorics, covering sum-sets, Fourier methods, the regularity lemma and Szemerédi's theorem.
2. ✅ **The primes contain arbitrarily long arithmetic progressions**. Green, Ben; Tao, Terence, 2008. _Annals of Mathematics 167_. `research · paper · milestone`. [DOI 10.4007/annals.2008.167.481](https://doi.org/10.4007/annals.2008.167.481) · [arXiv:math/0404188](https://arxiv.org/abs/math/0404188)
   Shows that for any length you choose there are evenly spaced runs of primes of that length (like 3, 5, 7). It fused combinatorics (Szemeredi's theorem) with prime-counting and was cited in Tao's 2006 Fields Medal.

## SHOULD read/watch

1. ✅ **A new proof of Szemerédi's theorem**. Gowers, W. T., 2001. _Geometric and Functional Analysis_. `research · paper · milestone`. [DOI 10.1007/s00039-001-0332-9](https://doi.org/10.1007/s00039-001-0332-9)
   A new proof of Szemerédi's theorem through Fourier analysis and "Gowers norms", giving the first reasonable numerical bounds. It created higher-order Fourier analysis (cited in Gowers's 1998 Fields Medal).
2. ✅ **Strong Bounds for 3-Progressions**. Kelley, Zander; Meka, Raghu, 2023. _arXiv; IEEE FOCS 2023_. `research · paper · milestone`. [link](https://arxiv.org/abs/2302.05537) · [arXiv:2302.05537](https://arxiv.org/abs/2302.05537)
   A huge improvement on how dense a set of numbers can be with no three evenly spaced members, coming close to the known constructions. Notable for being found by computer scientists using ideas from complexity theory.
3. ✅ **On large subsets of F_q^n with no three-term arithmetic progression**. Ellenberg, Jordan S.; Gijswijt, Dion, 2017. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2017.185.1.8](https://doi.org/10.4007/annals.2017.185.1.8) · [arXiv:1605.09223](https://arxiv.org/abs/1605.09223)
   Solves the cap set problem (the most cards in the game SET with no "set") with a short polynomial argument, showing such collections are exponentially small. A showcase of the polynomial method.
4. ✅ **Topics in Combinatorics lecture 14.5 --- An exponentially small upper bound for the cap-set problem**. Gowers, Timothy, 2020. _Timothy Gowers (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=beXbL3dcPF8)
   A Fields medallist presents the short polynomial-method proof that sets with no three points on a line are exponentially small, the 2016 solution of the cap set problem.
5. **Structure and Randomness: Pages from Year One of a Mathematical Blog**. Tao, Terence, 2008. _American Mathematical Society_. `grad · textbook · learning`
   Expository essays from Tao's blog on the dichotomy between structure and randomness behind Szemerédi's theorem, the Green-Tao theorem, ergodic methods and compressed sensing.
6. ⚠️ **18.217 Graph Theory and Additive Combinatorics (Fall 2019)**. Zhao, Yufei, 2019. _MIT OpenCourseWare_. `grad · course · learning`
   A complete free course with video lectures and notes: the regularity lemma, Roth's and Szemerédi's theorems, the Green-Tao theorem, Freiman's theorem, the polynomial-method solution of the cap set problem, and links to ergodic proofs.
7. **6. Szemerédi's graph regularity lemma I: statement and proof**. Zhao, Yufei, 2020. _MIT OpenCourseWare (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=vcsxCFSLyP8)
   The lecture that states and proves Szemerédi's regularity lemma, the tool that splits any large graph into a bounded number of random-looking pieces.
8. ✅ **On sets of integers containing no k elements in arithmetic progression**. Szemerédi, Endre, 1975. _Acta Arithmetica_. `research · paper · origin`. [DOI 10.4064/aa-27-1-199-245](https://doi.org/10.4064/aa-27-1-199-245)
   Proves that any set of whole numbers taking up a positive fraction of all numbers contains evenly spaced patterns of every length. Its proof introduced the regularity lemma, a key tool that says every large network looks roughly random in pieces; cited in Szemerédi's 2012 Abel Prize.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
