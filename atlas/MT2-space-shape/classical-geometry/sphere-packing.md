# Sphere packing and the Kepler conjecture

[Atlas index](../../README.md) › [Space and shape](../README.md) › [Classical geometry](README.md) › Sphere packing and the Kepler conjecture

_Also known as:_ Kepler conjecture, densest packing, E8 and Leech lattice packings

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | active-research | ★★★☆☆ | 1611 | Kepler, Johannes; Hales, Thomas; Viazovska, Maryna; Cohn, Henry |

**Origin work:** ✅ [A proof of the Kepler conjecture](https://doi.org/10.4007/annals.2005.162.1065) (Hales, 2005)

## What it is

The question of how to arrange equal balls, without overlap, to fill the largest possible fraction of space. Kepler (1611) guessed the greengrocer's orange stacking is best in three dimensions; Hales proved it in 1998-2005, and Viazovska solved dimensions 8 and 24 in 2016.

## Why it matters in the big picture

A simple-to-state problem that connects geometry with number theory, error-correcting codes and signal transmission. Its solutions show two modern trends: proof by huge computer case-checking verified by proof assistants (Kepler) and proof by a single deep idea from modular forms (Viazovska, Fields Medal 2022). Almost all other dimensions remain open.

## Builds on

- [Euclidean geometry](euclidean-geometry.md)
- [Fourier analysis (series and transform)](../../MT3-change-continuity/fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis, Change and continuity)_

## Leads to

- [Information theory](../../MT4-chance-information-computation/information-theory/information-theory.md) _(Information theory, Chance, information and computation)_

## MUST read/watch

1. ✅ **A proof of the Kepler conjecture**. Hales, Thomas C., 2005. _Annals of Mathematics 162_. `research · paper · milestone`. [DOI 10.4007/annals.2005.162.1065](https://doi.org/10.4007/annals.2005.162.1065)
   Proved Kepler's 1611 claim that the greengrocer's stacking of oranges is the densest packing of balls in 3D space, using massive computer case-checking. Doubts about verifying it led to a full computer-checked formal proof (Flyspeck, 2017).
2. ✅ **The sphere packing problem in dimension 8**. Viazovska, Maryna, 2017. _Annals of Mathematics 185_. `research · paper · origin`. [link](https://arxiv.org/abs/1603.04246) · [DOI 10.4007/annals.2017.185.3.7](https://doi.org/10.4007/annals.2017.185.3.7) · [arXiv:1603.04246](https://arxiv.org/abs/1603.04246)
   Viazovska proved that the E8 lattice arrangement is the densest way to pack equal balls in 8 dimensions, using a cleverly built 'magic' modular function. A short, surprising proof of a centuries-old type of problem; Fields Medal 2022.
3. 🔒 **Sphere Packings, Lattices and Groups**. Conway, John H.; Sloane, Neil J. A., 1988. _Springer, Grundlehren der mathematischen Wissenschaften 290 (3rd ed. 1999)_. `grad · book · survey`. [link](https://zbmath.org/192896) · ISBN [9780387966175](https://openlibrary.org/isbn/9780387966175)
   The encyclopedic reference on packing spheres, lattices (E8, Leech), error-correcting codes and the finite groups that act on them. The book that framed the problems Viazovska and others later solved.

## SHOULD read/watch

1. ✅ **The sphere packing problem in dimension 24**. Cohn, Henry; Kumar, Abhinav; Miller, Stephen D. et al., 2017. _Annals of Mathematics 185_. `research · paper · milestone`. [link](https://arxiv.org/abs/1603.06518) · [DOI 10.4007/annals.2017.185.3.8](https://doi.org/10.4007/annals.2017.185.3.8) · [arXiv:1603.06518](https://arxiv.org/abs/1603.06518)
   A week after Viazovska's dimension-8 result, her method was extended to prove the Leech lattice is the densest packing in 24 dimensions. Dimensions 8 and 24 are now, with 1, 2 and 3, the only ones where the answer is known.
2. ✅ **A formal proof of the Kepler conjecture**. Hales, Thomas; Adams, Mark; Bauer, Gertrud, 2017. _Forum of Mathematics, Pi 5_. `research · paper · milestone`. [link](https://arxiv.org/abs/1501.02155) · [DOI 10.1017/fmp.2017.1](https://doi.org/10.1017/fmp.2017.1) · [arXiv:1501.02155](https://arxiv.org/abs/1501.02155)
   The Flyspeck project: the whole Kepler conjecture proof re-checked line by line by computer proof assistants (HOL Light, Isabelle). A milestone for machine-verified mathematics, answering referees who could not fully check the 1998 proof.
3. ⚠️ **In Computers We Trust?**. Natalie Wolchover, 2013. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/in-computers-we-trust-20130222/)
   A popular essay on proofs that rely on computers, from the four colour theorem to Hales' proof of the Kepler conjecture, and on how mathematicians come to trust them.

---

_Filed by: m04-geometry-topology._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
