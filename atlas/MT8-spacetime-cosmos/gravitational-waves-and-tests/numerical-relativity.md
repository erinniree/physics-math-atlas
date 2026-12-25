# Numerical relativity and binary black-hole simulations

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › [Gravitational waves and tests of gravity](README.md) › Numerical relativity and binary black-hole simulations

_Also known as:_ moving punctures, 2005 breakthrough, waveform modelling

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 2005 | Pretorius, Frans; Campanelli, Manuela; Baker, John G.; Arnowitt, Richard |

**Origin work:** ✅ [Evolution of Binary Black-Hole Spacetimes](https://doi.org/10.1103/PhysRevLett.95.121101) (Pretorius, 2005)

## What it is

Solving Einstein's equations on supercomputers to follow situations no pen-and-paper method can, above all two black holes spiralling together and merging. After forty years of failures, Pretorius succeeded in 2005.

## Why it matters in the big picture

These simulations produce the predicted wave shapes ('templates') that LIGO compares its data against; without them GW150914 could not have been identified as a black-hole merger. They also study neutron-star collisions and supernova collapse.

## Builds on

- [Initial-value problem and 3+1 (ADM) formulation of GR](../general-relativity-topic/gr-initial-value-problem.md) _(General relativity)_
- [Kerr solution (spinning black holes)](../black-holes-topic/kerr-solution.md) _(Black holes)_
- [Numerical analysis](../../MT3-change-continuity/numerical-and-scientific-computing/numerical-analysis.md) _(Numerical analysis and scientific computing, Change and continuity)_
- [Partial differential equations (PDE)](../../MT3-change-continuity/functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations, Change and continuity)_

## Leads to

- [First direct detection of gravitational waves (LIGO, GW150914)](gw150914-ligo-detection.md)

## MUST read/watch

1. ✅ **Evolution of Binary Black-Hole Spacetimes**. Pretorius, Frans, 2005. _Physical Review Letters 95, 121101_. `research · paper · origin`. [DOI 10.1103/physrevlett.95.121101](https://doi.org/10.1103/physrevlett.95.121101) · [arXiv:gr-qc/0507014](https://arxiv.org/abs/gr-qc/0507014)
   The breakthrough simulation: for the first time a computer followed two black holes through orbit, merger and ringdown, solving a problem that had resisted decades of effort.
2. ✅ **Numerical Relativity: Solving Einstein's Equations on the Computer**. Baumgarte, Thomas W.; Shapiro, Stuart L., 2010. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9781139193344](https://doi.org/10.1017/cbo9781139193344)
   Standard graduate textbook on solving Einstein's equations by computer, from formalism to binary mergers.

## SHOULD read/watch

1. ✅ **Accurate Evolutions of Orbiting Black-Hole Binaries without Excision**. Campanelli, M.; Lousto, C. O.; Marronetti, P. et al., 2006. _Physical Review Letters 96, 111101_. `research · paper · milestone`. [DOI 10.1103/physrevlett.96.111101](https://doi.org/10.1103/physrevlett.96.111101) · [arXiv:gr-qc/0511048](https://arxiv.org/abs/gr-qc/0511048)
   The 'moving punctures' method, found independently with Baker et al., made black-hole merger simulations easy enough for many groups.
2. ✅ **Gravitational-Wave Extraction from an Inspiraling Configuration of Merging Black Holes**. Baker, John G.; Centrella, Joan; Choi, Dae-Il et al., 2006. _Physical Review Letters 96, 111102_. `research · paper · milestone`. [DOI 10.1103/physrevlett.96.111102](https://doi.org/10.1103/physrevlett.96.111102) · [arXiv:gr-qc/0511103](https://arxiv.org/abs/gr-qc/0511103)
   Independent discovery of the moving-puncture method and the first accurate merger waveforms.
3. ✅ **The Dynamics of General Relativity (republication of the 1962 ADM article)**. Arnowitt, R.; Deser, S.; Misner, C. W., 2008. _General Relativity and Gravitation 40, 1997-2027 (original 1962)_. `research · paper · origin`. [DOI 10.1007/s10714-008-0661-1](https://doi.org/10.1007/s10714-008-0661-1) · [arXiv:gr-qc/0405109](https://arxiv.org/abs/gr-qc/0405109)
   The ADM formalism splits spacetime into space evolving in time and defines total energy of a gravitating system; foundation of numerical relativity and canonical quantum gravity.
4. ✅ **3+1 Formalism and Bases of Numerical Relativity**. Gourgoulhon, Éric, 2007. _arXiv lecture notes_. `grad · lecture-notes · learning`. [link](https://arxiv.org/abs/gr-qc/0703035) · [arXiv:gr-qc/0703035](https://arxiv.org/abs/gr-qc/0703035)
   Free, detailed lecture notes on splitting spacetime into space plus time, the starting point of every numerical-relativity code.
5. ✅ **Introduction to 3+1 Numerical Relativity**. Alcubierre, Miguel, 2008. _Oxford University Press_. `grad · textbook · textbook`. [DOI 10.1093/acprof:oso/9780199205677.001.0001](https://doi.org/10.1093/acprof:oso/9780199205677.001.0001)
   Graduate textbook on the 3+1 methods behind numerical relativity.
6. ✅ **Effective one-body approach to general relativistic two-body dynamics**. Buonanno, A.; Damour, T., 1999. _Physical Review D 59, 084006_. `research · paper · origin`. [DOI 10.1103/physrevd.59.084006](https://doi.org/10.1103/physrevd.59.084006) · [arXiv:gr-qc/9811091](https://arxiv.org/abs/gr-qc/9811091)
   A clever approximation that maps two orbiting black holes onto one effective body, giving accurate waveform templates used to find LIGO signals.
7. ✅ **The Nobel Prize in Physics 2017 - Popular Science Background: Cosmic chirps**. Royal Swedish Academy of Sciences, 2017. _NobelPrize.org_. `popular · survey · learning`. [link](https://www.nobelprize.org/prizes/physics/2017/popular-information/)
   Explains LIGO's first detection of merging black holes, the decades of work behind it, and the computed waveforms used to recognise signals.
8. ✅ **Computational Methods for Numerical Relativity, Part 2 - Frans Pretorius**. Pretorius, Frans, 2017. _YouTube (Institute for Advanced Study)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=wOXXUJfHHpg)
   Lecture by the first person to simulate a full binary black-hole merger (2005) on splitting spacetime into space plus time and evolving it on computers.
9. **The Perfect Theory: A Century of Geniuses and the Battle over General Relativity**. Ferreira, Pedro G., 2014. _Houghton Mifflin Harcourt_. `popular · popular-book · learning`
   A lively history of general relativity from Einstein and Hilbert to Kerr, binary pulsars, numerical relativity and gravitational-wave hunting.
10. ✅ **Numerical Relativity: Starting from Scratch**. Baumgarte, Thomas W.; Shapiro, Stuart L., 2021. _Cambridge University Press_. `undergrad · textbook · textbook`
   Undergraduate-level textbook introducing the 3+1 split of spacetime, initial data and evolving black holes on a computer.
11. **Harald Pfeiffer - Numerical relativity: Exploring new capabilities with binary black holes**. Pfeiffer, Harald, 2021. _YouTube (IPAM)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=LqQOcLHvL0Y)
   Lecture on how supercomputer solutions of Einstein's equations model black-hole mergers and supply LIGO waveforms.

---

_Filed by: p04-relativity-gravitation._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
