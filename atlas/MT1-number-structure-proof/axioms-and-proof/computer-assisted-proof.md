# Computer-assisted proof

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Axioms and proof](README.md) › Computer-assisted proof

_Also known as:_ proof by exhaustion with computers

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1976 | Appel, Kenneth; Haken, Wolfgang; Hales, Thomas C. |

**Origin work:** ✅ [Every planar map is four colorable. Part I: Discharging](https://doi.org/10.1215/ijm/1256049011) (Appel and Haken, 1977)

## What it is

A proof in which part of the argument is a huge calculation or case check done by a computer, too long for any person to verify by hand.

## Why it matters in the big picture

The 1976 Four Colour proof and Hales’s 1998 Kepler proof forced mathematicians to ask whether an uncheckable-by-hand argument counts as proof. The answer that emerged was to have the computer check the whole proof formally, which led to the modern proof-assistant movement.

## Builds on

- [Mathematical proof](proof.md)

## Leads to

- [Formalised mathematics and proof assistants](formal-verification-proof-assistants.md)

## MUST read/watch

1. ✅ **Every planar map is four colorable. Part I: Discharging**. Appel, Kenneth; Haken, Wolfgang, 1977. _Illinois Journal of Mathematics_. `research · paper · origin`. [DOI 10.1215/ijm/1256049011](https://doi.org/10.1215/ijm/1256049011)
   The first proof that four colours suffice to colour any map so neighbours differ, relying on a computer to check almost 2,000 configurations. It was the first major theorem proved with essential computer help, sparking debate about what counts as a proof.
2. **A proof of the Kepler conjecture**. Hales, Thomas C., 2005. _Annals of Mathematics 162_. `research · paper · milestone`. [DOI 10.4007/annals.2005.162.1065](https://doi.org/10.4007/annals.2005.162.1065)
   Proved Kepler's 1611 claim that the greengrocer's stacking of oranges is the densest packing of balls in 3D space, using massive computer case-checking. Doubts about verifying it led to a full computer-checked formal proof (Flyspeck, 2017).

## SHOULD read/watch

1. **Formal Proof—The Four-Color Theorem**. Gonthier, Georges, 2008. _Notices of the American Mathematical Society 55(11)_. `undergrad · paper · milestone`. [link](https://www.ams.org/notices/200811/tx081101382p.pdf)
   Describes the complete machine-checked proof of the four-colour theorem in the Coq proof assistant (2005), removing doubts about the computer-aided proof and foreshadowing today's formalised mathematics.
2. **A formal proof of the Kepler conjecture**. Hales, Thomas; Adams, Mark; Bauer, Gertrud, 2017. _Forum of Mathematics, Pi 5_. `research · paper · milestone`. [link](https://arxiv.org/abs/1501.02155) · [DOI 10.1017/fmp.2017.1](https://doi.org/10.1017/fmp.2017.1) · [arXiv:1501.02155](https://arxiv.org/abs/1501.02155)
   The Flyspeck project: the whole Kepler conjecture proof re-checked line by line by computer proof assistants (HOL Light, Isabelle). A milestone for machine-verified mathematics, answering referees who could not fully check the 1998 proof.
3. **Determination of the Fifth Busy Beaver Value**. bbchallenge Collaboration; Zimmermann, Théo, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2509.12337) · [arXiv:2509.12337](https://arxiv.org/abs/2509.12337)
   An online collaboration of mostly amateur researchers proves that the 5-state Busy Beaver number is 47,176,870, checking all 181 million candidate machines with a proof verified in Coq/Rocq. Announced July 2024.
4. **The Four Colour Theorem: Engineering of a Formal Proof**. Gonthier, Georges, 2008. _Computer Mathematics (ASCM 2007), LNCS 5081_. `research · paper · milestone`. [DOI 10.1007/978-3-540-87827-8_28](https://doi.org/10.1007/978-3-540-87827-8_28)
   Technical account of how the Four Colour Theorem was fully formalised in Coq.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
