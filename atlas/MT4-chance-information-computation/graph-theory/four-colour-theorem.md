# The four-colour theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › The four-colour theorem

_Also known as:_ four color map theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1976 | Guthrie, Francis; Kempe, Alfred; Heawood, Percy; Appel, Kenneth; Haken, Wolfgang |

**Origin work:** ✅ [Every planar map is four colorable. Part I: Discharging](https://doi.org/10.1215/ijm/1256049011) (Appel and Haken, 1977)

## What it is

Any map drawn on a flat sheet can be coloured with only four colours so that neighbouring countries always get different colours. In graph language: every planar graph has chromatic number at most four.

## Why it matters in the big picture

Posed by Francis Guthrie in 1852, it attracted a famous false proof (Kempe 1879) and was finally proved by Appel and Haken in 1976 with massive computer checking, the first major theorem whose proof no human could verify by hand. Simplified in 1997 and formally verified by computer in 2005, it reshaped debates about the nature of proof and inspired graph colouring theory.

## Builds on

- [Graph theory and the Königsberg bridges](graph-theory.md)
- [Mathematical proof](../../MT1-number-structure-proof/axioms-and-proof/proof.md) _(Axioms and proof, Number, structure and proof)_

## Leads to

- [Graph minors theorem (Robertson-Seymour)](graph-minors.md)
- [Mathematical proof](../../MT1-number-structure-proof/axioms-and-proof/proof.md) _(Axioms and proof, Number, structure and proof)_

## MUST read/watch

1. ✅ **Every planar map is four colorable. Part I: Discharging**. Appel, Kenneth; Haken, Wolfgang, 1977. _Illinois Journal of Mathematics_. `research · paper · origin`. [DOI 10.1215/ijm/1256049011](https://doi.org/10.1215/ijm/1256049011)
   The first proof that four colours suffice to colour any map so neighbours differ, relying on a computer to check almost 2,000 configurations. It was the first major theorem proved with essential computer help, sparking debate about what counts as a proof.
2. **Four Colors Suffice: How the Map Problem Was Solved**. Wilson, Robin, 2002. _Princeton University Press_. `popular · popular-book · learning`
   The popular history of the four-colour problem up to Appel and Haken's 1976 computer-assisted proof and the debate it caused about what counts as a proof.

## SHOULD read/watch

1. ✅ **On the Geographical Problem of the Four Colours**. Kempe, Alfred B., 1879. _American Journal of Mathematics_. `research · historical-text · critique`. [DOI 10.2307/2369235](https://doi.org/10.2307/2369235)
   A celebrated false proof of the four-colour theorem that stood for 11 years until Heawood found the gap in 1890. Its "Kempe chain" idea survived and is used in the real proof.
2. ✅ **The Four-Colour Theorem**. Robertson, Neil; Sanders, Daniel; Seymour, Paul et al., 1997. _Journal of Combinatorial Theory, Series B_. `research · paper · milestone`. [DOI 10.1006/jctb.1997.1750](https://doi.org/10.1006/jctb.1997.1750)
   A simpler, more checkable computer-assisted proof of the four-colour theorem, later fully machine-verified by Gonthier in Coq (2005). It settled lingering doubts about the original proof.
3. 🔒 **Formal Proof—The Four-Color Theorem**. Gonthier, Georges, 2008. _Notices of the American Mathematical Society 55(11)_. `undergrad · paper · milestone`. [link](https://www.ams.org/notices/200811/tx081101382p.pdf)
   Describes the complete machine-checked proof of the four-colour theorem in the Coq proof assistant (2005), removing doubts about the computer-aided proof and foreshadowing today's formalised mathematics.
4. ✅ **Graph Theory (5th ed.)**. Diestel, Reinhard, 2017. _Springer (Graduate Texts in Mathematics 173; free electronic edition)_. `grad · textbook · textbook`. [link](https://diestel-graph-theory.com/)
   The standard graduate graph theory text, including the only textbook account of the graph minor theory; a free online edition is available (first edition 1997).
5. **Graph Theory 1736-1936**. Biggs, Norman L.; Lloyd, E. Keith; Wilson, Robin J., 1976. _Oxford University Press_. `undergrad · book · survey`
   The history of graph theory told through translated original sources, from Euler to König; the source for many origin stories in this map.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
