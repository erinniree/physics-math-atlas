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
2. ✅ **A proof of the Kepler conjecture**. Hales, Thomas C., 2005. _Annals of Mathematics 162_. `research · paper · milestone`. [DOI 10.4007/annals.2005.162.1065](https://doi.org/10.4007/annals.2005.162.1065)
   Proved Kepler's 1611 claim that the greengrocer's stacking of oranges is the densest packing of balls in 3D space, using massive computer case-checking. Doubts about verifying it led to a full computer-checked formal proof (Flyspeck, 2017).

## SHOULD read/watch

1. 🔒 **Formal Proof—The Four-Color Theorem**. Gonthier, Georges, 2008. _Notices of the American Mathematical Society 55(11)_. `undergrad · paper · milestone`. [link](https://www.ams.org/notices/200811/tx081101382p.pdf)
   Describes the complete machine-checked proof of the four-colour theorem in the Coq proof assistant (2005), removing doubts about the computer-aided proof and foreshadowing today's formalised mathematics.
2. ✅ **A formal proof of the Kepler conjecture**. Hales, Thomas; Adams, Mark; Bauer, Gertrud, 2017. _Forum of Mathematics, Pi 5_. `research · paper · milestone`. [link](https://arxiv.org/abs/1501.02155) · [DOI 10.1017/fmp.2017.1](https://doi.org/10.1017/fmp.2017.1) · [arXiv:1501.02155](https://arxiv.org/abs/1501.02155)
   The Flyspeck project: the whole Kepler conjecture proof re-checked line by line by computer proof assistants (HOL Light, Isabelle). A milestone for machine-verified mathematics, answering referees who could not fully check the 1998 proof.
3. ✅ **Determination of the Fifth Busy Beaver Value**. bbchallenge Collaboration; Zimmermann, Théo, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2509.12337) · [arXiv:2509.12337](https://arxiv.org/abs/2509.12337)
   An online collaboration of mostly amateur researchers proves that the 5-state Busy Beaver number is 47,176,870, checking all 181 million candidate machines with a proof verified in Coq/Rocq. Announced July 2024.
4. ✅ **The Four Colour Theorem: Engineering of a Formal Proof**. Gonthier, Georges, 2008. _Computer Mathematics (ASCM 2007), LNCS 5081_. `research · paper · milestone`. [DOI 10.1007/978-3-540-87827-8_28](https://doi.org/10.1007/978-3-540-87827-8_28)
   Technical account of how the Four Colour Theorem was fully formalised in Coq.
5. **AI Has Solved One of Math's $1 Million Millennium Prize Problems**. Konstantin Kakaes, 2026. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/ai-has-solved-one-of-maths-1-million-millennium-prize-problems-20260908/)
   A September 2026 news report of a claimed resolution of the Navier-Stokes Millennium problem in the negative (solutions that blow up, found with heavy AI assistance by mathematicians at OpenAI), and of the debate over whether the claim holds. Read it as a report on a contested claim, not a settled result.
6. ⚠️ **With Fifth Busy Beaver, Researchers Approach Computation's Limits**. Brubaker, Ben, 2024. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/amateur-mathematicians-find-fifth-busy-beaver-turing-machine-20240702/)
   How an online team proved BB(5) = 47,176,870 and checked the proof in the Coq proof assistant.
7. ⚠️ **Software Foundations**. Pierce, Benjamin C., 2024. _University of Pennsylvania (free online)_. `undergrad · course · learning`. [link](https://softwarefoundations.cis.upenn.edu/)
   A free series of interactive books, run inside the Coq/Rocq proof assistant, teaching logic, typed lambda calculus and machine-checked proof from scratch.
8. ⚠️ **Will Computers Redefine the Roots of Math?**. Kevin Hartnett, 2015. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/will-computers-redefine-the-roots-of-math-20150519/)
   A popular account of Voevodsky's univalent foundations and the hope that proof assistants can check all of mathematics.
9. ⚠️ **In Computers We Trust?**. Natalie Wolchover, 2013. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/in-computers-we-trust-20130222/)
   A popular essay on proofs that rely on computers, from the four colour theorem to Hales' proof of the Kepler conjecture, and on how mathematicians come to trust them.
10. ⚠️ **Proof Assistant Makes Jump to Big-League Math**. Kevin Hartnett, 2021. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/lean-computer-program-confirms-peter-scholze-proof-20210728/)
   How the Lean proof assistant community checked a hard theorem of Peter Scholze, a milestone for machine-verified research mathematics.
11. **Four Colors Suffice: How the Map Problem Was Solved**. Wilson, Robin, 2002. _Princeton University Press_. `popular · popular-book · learning`
   The popular history of the four-colour problem up to Appel and Haken's 1976 computer-assisted proof and the debate it caused about what counts as a proof.
12. 🔗 **Natural Number Game**. Buzzard, Kevin; Pedramfar, Mohammad, 2020. _Imperial College London / Lean community (browser game)_. `intro · course · learning`. [link](https://adam.math.hhu.de/#/g/leanprover-community/NNG4)
   A browser game in which you prove facts about whole numbers, starting from Peano’s axioms, in the Lean proof assistant. The most popular first contact with formal proof.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **The Four-Color Theorem Gets a Rare New Proof**. Gregory Barber, 2026. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/the-four-color-theorem-gets-a-rare-new-proof-20260910/)
- **Floris van Doorn: Towards a formalized proof of Carleson's theorem**. van Doorn, Floris, 2024. _Hausdorff Center for Mathematics (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=PNaOSAPtvv0)

</details>

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
