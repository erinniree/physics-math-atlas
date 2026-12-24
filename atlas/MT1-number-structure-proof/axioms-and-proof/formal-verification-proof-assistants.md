# Formalised mathematics and proof assistants

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Axioms and proof](README.md) › Formalised mathematics and proof assistants

_Also known as:_ interactive theorem proving, Lean, Coq/Rocq, mathlib, formal proof

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★☆☆ | 1968 | de Bruijn, Nicolaas G.; Gonthier, Georges; Hales, Thomas C.; de Moura, Leonardo; Buzzard, Kevin; Voevodsky, Vladimir |

**Origin work:** ✅ [The Mathematical Language AUTOMATH, its Usage, and Some of its Extensions](https://doi.org/10.1007/BFb0060623) (de Bruijn, 1970)

## What it is

A proof assistant is a computer program in which mathematics is written in a fully precise language so that every step of every proof is checked by machine. Lean, Coq/Rocq, Isabelle and HOL Light are the main systems; mathlib is Lean’s shared library.

## Why it matters in the big picture

It turns the 1900s dream of fully formal proof (Frege, Hilbert, Principia) into everyday practice. Milestones include the Four Colour Theorem, the Kepler conjecture, the Odd Order Theorem and Scholze’s Liquid Tensor Experiment; by the mid-2020s large projects (such as Fermat’s Last Theorem in Lean) and AI systems that write checkable proofs are reshaping how mathematics is done.

## Builds on

- [Computer-assisted proof](computer-assisted-proof.md)
- [Curry–Howard correspondence (propositions as types)](../computability-and-type-theory/curry-howard-correspondence.md) _(Computability and type theory)_
- [Homotopy type theory and univalent foundations](../computability-and-type-theory/homotopy-type-theory.md) _(Computability and type theory)_
- [Mathematical proof](proof.md)
- [Type theory](../computability-and-type-theory/type-theory.md) _(Computability and type theory)_

## Leads to

_Nothing listed yet._

## MUST read/watch

1. ✅ **The Lean Mathematical Library**. The mathlib Community, 2020. _Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020)_. `research · paper · milestone`. [DOI 10.1145/3372885.3373824](https://doi.org/10.1145/3372885.3373824) · [arXiv:1910.09336](https://arxiv.org/abs/1910.09336)
   Describes mathlib, the large community-built library of formalised mathematics for the Lean prover, organised like a unified textbook that a computer checks. It is the backbone of the 2020s formalisation movement.
2. ✅ **A formal proof of the Kepler conjecture**. Hales, Thomas; Adams, Mark; Bauer, Gertrud, 2017. _Forum of Mathematics, Pi 5_. `research · paper · milestone`. [link](https://arxiv.org/abs/1501.02155) · [DOI 10.1017/fmp.2017.1](https://doi.org/10.1017/fmp.2017.1) · [arXiv:1501.02155](https://arxiv.org/abs/1501.02155)
   The Flyspeck project: the whole Kepler conjecture proof re-checked line by line by computer proof assistants (HOL Light, Isabelle). A milestone for machine-verified mathematics, answering referees who could not fully check the 1998 proof.
3. 🔒 **Formal Proof—The Four-Color Theorem**. Gonthier, Georges, 2008. _Notices of the American Mathematical Society 55(11)_. `undergrad · paper · milestone`. [link](https://www.ams.org/notices/200811/tx081101382p.pdf)
   Describes the complete machine-checked proof of the four-colour theorem in the Coq proof assistant (2005), removing doubts about the computer-aided proof and foreshadowing today's formalised mathematics.
4. 🔗 **Natural Number Game**. Buzzard, Kevin; Pedramfar, Mohammad, 2020. _Imperial College London / Lean community (browser game)_. `intro · course · learning`. [link](https://adam.math.hhu.de/#/g/leanprover-community/NNG4)
   A browser game in which you prove facts about whole numbers, starting from Peano’s axioms, in the Lean proof assistant. The most popular first contact with formal proof.

## SHOULD read/watch

1. ✅ **The Mathematical Language AUTOMATH, its Usage, and Some of its Extensions**. de Bruijn, Nicolaas G., 1970. _Symposium on Automatic Demonstration (Lecture Notes in Mathematics 125)_. `research · paper · origin`. [DOI 10.1007/bfb0060623](https://doi.org/10.1007/bfb0060623)
   De Bruijn’s AUTOMATH, the first computer language for writing and checking mathematical proofs, already using the idea that proofs are typed objects. Grandparent of all proof assistants.
2. ✅ **The Lean Theorem Prover (System Description)**. de Moura, Leonardo; Kong, Soonho; Avigad, Jeremy et al., 2015. _Automated Deduction – CADE-25, LNCS 9195_. `research · paper · origin`. [DOI 10.1007/978-3-319-21401-6_26](https://doi.org/10.1007/978-3-319-21401-6_26)
   Introduces Lean, a proof assistant based on dependent type theory designed to be fast and usable by mathematicians. Lean became the main platform of the formalisation boom.
3. ✅ **The Lean 4 Theorem Prover and Programming Language**. de Moura, Leonardo; Ullrich, Sebastian, 2021. _Automated Deduction – CADE-28, LNCS 12699_. `research · paper · milestone`. [DOI 10.1007/978-3-030-79876-5_37](https://doi.org/10.1007/978-3-030-79876-5_37)
   Lean 4 is both a proof assistant and an efficient programming language, so the tools that check proofs are written in the same language as the proofs. The version used by mathlib and most 2020s projects.
4. ✅ **A Machine-Checked Proof of the Odd Order Theorem**. Gonthier, Georges; Asperti, Andrea; Avigad, Jeremy, 2013. _Interactive Theorem Proving (ITP 2013), LNCS 7998_. `research · paper · milestone`. [link](https://inria.hal.science/hal-00816699v1/file/main.pdf) · [DOI 10.1007/978-3-642-39634-2_14](https://doi.org/10.1007/978-3-642-39634-2_14)
   A six-year team effort checks in Coq the 255-page Feit–Thompson theorem, a cornerstone of the classification of finite groups. It proved that long, deep, purely human proofs can be formalised.
5. ✅ **Liquid Tensor Experiment**. Scholze, Peter, 2022. _Experimental Mathematics 31_. `research · paper · milestone`. [DOI 10.1080/10586458.2021.1926016](https://doi.org/10.1080/10586458.2021.1926016)
   Scholze challenged the Lean community to check a hard theorem of his own he was unsure about; they did it in about a year. A turning point in how research mathematicians view proof assistants.
6. 🔗 **Formal Proof—Theory and Practice**. Harrison, John, 2008. _Notices of the American Mathematical Society 55(11)_. `undergrad · paper · survey`. [link](https://www.cl.cam.ac.uk/~jrh13/papers/notices.pdf)
   A friendly survey of how proof assistants work and what they had achieved by 2008, from the same special issue as Gonthier and Hales.
7. ⚠️ **The Rise of Formalism in Mathematics (ICM 2022 lecture)**. Buzzard, Kevin, 2022. _International Congress of Mathematicians 2022 (YouTube)_. `undergrad · video · learning`
   Buzzard’s plenary-style lecture on why mathematicians should formalise their work in Lean and what mathlib can already do.
8. ✅ **Solving Olympiad Geometry without Human Demonstrations**. Trinh, Trieu H.; Wu, Yuhuai; Le, Quoc V. et al., 2024. _Nature 625_. `research · paper · milestone`. [DOI 10.1038/s41586-023-06747-5](https://doi.org/10.1038/s41586-023-06747-5)
   AlphaGeometry combines a language model with a symbolic deduction engine to solve olympiad geometry problems at near gold-medal level, with checkable proofs. A sign of the 2020s merger of AI and formal proof.
9. ✅ **On a Conjecture of Marton**. Gowers, W. T.; Green, Ben; Manners, Freddie et al., 2025. _Annals of Mathematics 201_. `research · paper · milestone`. [DOI 10.4007/annals.2025.201.2.5](https://doi.org/10.4007/annals.2025.201.2.5) · [arXiv:2311.05762](https://arxiv.org/abs/2311.05762)
   Proves the polynomial Freiman–Ruzsa conjecture in additive combinatorics; the proof was fully formalised in Lean within about three weeks of the 2023 preprint, a showcase of fast collaborative formalisation.
10. ✅ **Mathematicians welcome computer-assisted proof in ‘grand unification’ theory**. Castelvecchi, Davide, 2021. _Nature (news)_. `popular · paper · learning`. [DOI 10.1038/d41586-021-01627-2](https://doi.org/10.1038/d41586-021-01627-2)
   Nature news story on the Liquid Tensor Experiment, explaining for general readers why a Fields medallist turned to a proof assistant.
11. ✅ **Mathematics in Lean**. Avigad, Jeremy; Buzzard, Kevin; Lewis, Robert Y. et al., 2020. _Lean community (free online, Lean 4 / mathlib)_. `undergrad · textbook · learning`. [link](https://leanprover-community.github.io/mathematics_in_lean/)
   The standard free tutorial for doing real undergraduate mathematics (logic, sets, algebra, analysis) in Lean 4 with mathlib, with exercises for each section.
12. ✅ **Fermat’s Last Theorem formalisation project (FLT in Lean)**. Buzzard, Kevin, 2024. _Imperial College London (EPSRC EP/Y022904/1), GitHub_. `research · software · milestone`. [link](https://imperialcollegelondon.github.io/FLT)
   A multi-year project, begun officially in October 2024, to formalise a modern proof of Fermat’s Last Theorem in Lean, planned with Richard Taylor; a test of whether frontier number theory can be machine-checked.
13. ✅ **The Four Colour Theorem: Engineering of a Formal Proof**. Gonthier, Georges, 2008. _Computer Mathematics (ASCM 2007), LNCS 5081_. `research · paper · milestone`. [DOI 10.1007/978-3-540-87827-8_28](https://doi.org/10.1007/978-3-540-87827-8_28)
   Technical account of how the Four Colour Theorem was fully formalised in Coq.
14. ✅ **An Experimental Library of Formalized Mathematics Based on the Univalent Foundations**. Voevodsky, Vladimir, 2015. _Mathematical Structures in Computer Science 25_. `research · paper · origin`. [DOI 10.1017/s0960129514000577](https://doi.org/10.1017/s0960129514000577)
   Voevodsky, a Fields medallist who found errors in his own published work, describes his Coq library built on univalent foundations, his proposal for how mathematics should be done and checked.
15. ✅ **Determination of the Fifth Busy Beaver Value**. bbchallenge Collaboration; Zimmermann, Théo, 2025. _arXiv preprint_. `research · paper · milestone`. [link](https://arxiv.org/abs/2509.12337) · [arXiv:2509.12337](https://arxiv.org/abs/2509.12337)
   An online collaboration of mostly amateur researchers proves that the 5-state Busy Beaver number is 47,176,870, checking all 181 million candidate machines with a proof verified in Coq/Rocq. Announced July 2024.

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
