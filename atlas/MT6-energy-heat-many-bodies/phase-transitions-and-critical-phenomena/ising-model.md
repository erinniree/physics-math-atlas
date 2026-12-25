# Ising model

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Phase transitions and the renormalisation group](README.md) › Ising model

_Also known as:_ Lenz-Ising model

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1925 | Lenz, Wilhelm; Ising, Ernst; Peierls, Rudolf |

**Origin work:** ✅ [Beitrag zur Theorie des Ferromagnetismus](https://doi.org/10.1007/BF02980577) (Ising, 1925)

## What it is

A grid of tiny magnets (spins) that point up or down and prefer to align with their neighbours. It is the simplest model that shows a phase transition.

## Why it matters in the big picture

Dismissed in 1925 when Ising found no transition in one dimension, it became the central test case of statistical physics after Peierls and Onsager. Its variants model alloys, liquids, neural networks, social behaviour and machine learning.

## Builds on

- [Gibbs ensembles and the partition function](../kinetic-theory-and-statistical-mechanics/gibbs-ensembles.md) _(Statistical mechanics)_

## Leads to

- [Kadanoff block-spin construction](block-spin-scaling.md)
- [Monte Carlo simulation (Metropolis algorithm)](../kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics)_
- [Onsager's exact solution of the 2D Ising model](onsager-exact-solution.md)
- [Renormalization group](renormalization-group.md)
- [Spin glasses](spin-glasses.md)

## MUST read/watch

1. ✅ **Beitrag zur Theorie des Ferromagnetismus**. Ising, Ernst, 1925. _Zeitschrift für Physik_. `research · paper · origin`. [DOI 10.1007/bf02980577](https://doi.org/10.1007/bf02980577)
   Solves the one-dimensional Ising model of up/down spins and finds no transition; the model in 2D and 3D became the fruit fly of statistical physics (boundary with statistical mechanics).
2. ✅ **Lectures on Statistical Field Theory**. Tong, David, 2017. _University of Cambridge, DAMTP (Part III course)_. `grad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/sft.html)
   Graduate-entry notes on phase transitions: Ising and Landau-Ginzburg, critical exponents, scaling, Kadanoff's coarse-graining and Wilson's renormalization group, Mermin-Wagner and a first look at conformal symmetry.
3. **Lectures on Phase Transitions and the Renormalization Group**. Goldenfeld, Nigel, 1992. _Addison-Wesley_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL4289742W) · ISBN [9780201554090](https://openlibrary.org/isbn/9780201554090)
   Beloved, physically intuitive lectures on why phase transitions happen and how the renormalization group explains universality.

## SHOULD read/watch

1. ✅ **On Ising's model of ferromagnetism**. Peierls, R., 1936. _Mathematical Proceedings of the Cambridge Philosophical Society 32, 477_. `research · paper · milestone`. [DOI 10.1017/s0305004100019174](https://doi.org/10.1017/s0305004100019174)
   Peierls's argument proves that in two or more dimensions the Ising model does order at low temperature, overturning the gloom of Ising's 1D result.
2. ✅ **History of the Lenz-Ising Model**. Brush, Stephen G., 1967. _Reviews of Modern Physics 39, 883_. `undergrad · survey · survey`. [DOI 10.1103/revmodphys.39.883](https://doi.org/10.1103/revmodphys.39.883)
   Historian's account of how a dismissed toy model became the central test case for phase transitions.
3. ✅ **Exactly Solved Models in Statistical Mechanics**. Baxter, Rodney, 1982. _Academic Press_. `grad · textbook · textbook`. [link](https://archive.org/details/exactlysolvedmod0000baxt) · ISBN [9780120831807](https://openlibrary.org/isbn/9780120831807)
   Standard reference on exactly solvable lattice models, from Onsager's 2D Ising solution to Bethe ansatz and Yang-Baxter methods (graduate level).
4. ✅ **Conformal invariance in random cluster models. I. Holomorphic fermions in the Ising model**. Smirnov, Stanislav, 2010. _Annals of Mathematics 172, 1441_. `research · paper · milestone`. [DOI 10.4007/annals.2010.172.1441](https://doi.org/10.4007/annals.2010.172.1441)
   Proves that the critical 2D Ising model has conformal (angle-preserving) symmetry in the scaling limit; part of Smirnov's 2010 Fields Medal.
5. ✅ **Lectures on Statistical Physics**. Tong, David, 2012. _University of Cambridge, DAMTP (Part II course)_. `undergrad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/statphys.html)
   Cambridge undergraduate notes: ensembles, quantum gases (with white-dwarf degeneracy pressure), the Ising model, critical points and Landau theory, written with unusual clarity.
6. **How Do Magnets Work? An Introduction to the Ising Model**. ThoughtBucket, 2026. _YouTube (ThoughtBucket)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=BHHoTagq03A)
   Introductory video on the Ising model of magnetism and its phase transition (content inferred from title).
7. **The Renormalisation Group**. Douglas Ashton, 2012. _YouTube (Douglas Ashton)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=MxRddFrEnPc)
   One-minute animation of repeated block-spin coarse-graining of an Ising model at, above and below the critical temperature.
8. ⚠️ **The Nobel Prize in Physics 2024 - Popular science background (machine learning with artificial neural networks)**. Royal Swedish Academy of Sciences, 2024. _NobelPrize.org_. `popular · survey · learning`. [link](https://www.nobelprize.org/prizes/physics/2024/popular-information/)
   Explains Hopfield's associative-memory network built like a spin system and Hinton's Boltzmann machine, the physics roots of modern machine learning.
9. ✅ **Crystal Statistics. I. A Two-Dimensional Model with an Order-Disorder Transition**. Onsager, Lars, 1944. _Physical Review 65, 117_. `research · paper · origin`. [DOI 10.1103/physrev.65.117](https://doi.org/10.1103/physrev.65.117)
   Exact solution of the two-dimensional Ising magnet, proving that a simple model with only neighbour interactions really has a sharp phase transition, with critical behaviour different from the crude mean-field picture.

<details><summary>Also worth a look (COULD)</summary>

- **Ising model | A Bird's Eye View | Solid State Physics**. Pretty Much Physics, 2018. _YouTube (Pretty Much Physics)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=1CCZkHPrhzk)
- **Onsager's Ising Solution, and the Missing ln 2**. Horizonless, 2026. _YouTube (Horizonless)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=nNUepmoIRnw)

</details>

---

_Filed by: p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
