# The cap set problem and the polynomial method

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › The cap set problem and the polynomial method

_Also known as:_ polynomial method, SET card game problem, Croot-Lev-Pach method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | settled | ★★★★☆ | 2016 | Ellenberg, Jordan; Gijswijt, Dion; Croot, Ernie; Lev, Vsevolod; Pach, Péter Pál |

**Origin work:** ✅ [On large subsets of F_q^n with no three-term arithmetic progression](https://doi.org/10.4007/annals.2017.185.1.8) (Ellenberg and Gijswijt, 2017)

## What it is

A cap set is a collection of points in a high-dimensional grid (mod 3) with no three on a line, the same as a hand of SET cards containing no "set". The question was whether cap sets must be exponentially smaller than the whole grid.

## Why it matters in the big picture

Answered yes in 2016 by Ellenberg and Gijswijt in three pages, adapting a polynomial trick of Croot, Lev and Pach that had appeared days earlier. Together with Dvir's finite-field Kakeya proof (2008) and Guth-Katz on distinct distances, it showed that simple algebra (polynomials vanishing on a set) can beat decades of heavy analysis.

## Builds on

- [Additive combinatorics](additive-combinatorics.md)
- [Extremal combinatorics](extremal-combinatorics.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Rings and fields](../../MT1-number-structure-proof/rings-fields-modules/rings-and-fields.md) _(Rings, fields and modules, Number, structure and proof)_

## Leads to

- [Extremal combinatorics](extremal-combinatorics.md)

## MUST read/watch

1. ✅ **On large subsets of F_q^n with no three-term arithmetic progression**. Ellenberg, Jordan S.; Gijswijt, Dion, 2017. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2017.185.1.8](https://doi.org/10.4007/annals.2017.185.1.8) · [arXiv:1605.09223](https://arxiv.org/abs/1605.09223)
   Solves the cap set problem (the most cards in the game SET with no "set") with a short polynomial argument, showing such collections are exponentially small. A showcase of the polynomial method.
2. **Polynomial Methods in Combinatorics**. Guth, Larry, 2016. _American Mathematical Society (University Lecture Series)_. `grad · textbook · textbook`
   Explains the polynomial method behind the finite-field Kakeya, joints and distinct-distances breakthroughs.

## SHOULD read/watch

1. ✅ **Progression-free sets in Z_4^n are exponentially small**. Croot, Ernie; Lev, Vsevolod F.; Pach, Péter Pál, 2017. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.4007/annals.2017.185.1.7](https://doi.org/10.4007/annals.2017.185.1.7)
   Introduces the polynomial trick that Ellenberg and Gijswijt adapted days later to crack the cap set problem.
2. ✅ **Topics in Combinatorics lecture 14.5 --- An exponentially small upper bound for the cap-set problem**. Gowers, Timothy, 2020. _Timothy Gowers (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=beXbL3dcPF8)
   A Fields medallist presents the short polynomial-method proof that sets with no three points on a line are exponentially small, the 2016 solution of the cap set problem.
3. ⚠️ **18.217 Graph Theory and Additive Combinatorics (Fall 2019)**. Zhao, Yufei, 2019. _MIT OpenCourseWare_. `grad · course · learning`
   A complete free course with video lectures and notes: the regularity lemma, Roth's and Szemerédi's theorems, the Green-Tao theorem, Freiman's theorem, the polynomial-method solution of the cap set problem, and links to ergodic proofs.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
