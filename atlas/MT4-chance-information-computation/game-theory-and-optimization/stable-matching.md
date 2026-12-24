# Stable matching (Gale-Shapley)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Game theory and optimisation](README.md) › Stable matching (Gale-Shapley)

_Also known as:_ stable marriage problem, deferred acceptance algorithm, market design

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★☆☆☆☆ | 1962 | Gale, David; Shapley, Lloyd; Roth, Alvin |

**Origin work:** ✅ [College Admissions and the Stability of Marriage](https://doi.org/10.2307/2312726) (Gale and Shapley, 1962)

## What it is

A matching between two groups (students and schools, doctors and hospitals) is stable if no pair would both rather be with each other than with their assigned partners. Gale and Shapley showed a simple round-based proposal algorithm always produces a stable matching.

## Why it matters in the big picture

Published in 1962 as a short Monthly article, it became the basis of real systems such as the US medical residency match and school choice in New York and Boston. Shapley and Roth shared the 2012 Nobel Memorial Prize, and the algorithm is a favourite first example in algorithms courses.

## Builds on

- [Nash equilibrium](nash-equilibrium.md)
- [Network flows, matchings and the max-flow min-cut theorem](../graph-theory/network-flows-and-matching.md) _(Graph theory)_

## Leads to

- [Algorithmic game theory](algorithmic-game-theory.md)

## MUST read/watch

1. ✅ **College Admissions and the Stability of Marriage**. Gale, David; Shapley, Lloyd S., 1962. _American Mathematical Monthly_. `undergrad · paper · origin`. [DOI 10.2307/2312726](https://doi.org/10.2307/2312726)
   Shows a simple proposal procedure always finds a stable pairing in which no two people prefer each other to their partners. Basis of school-choice and doctor-matching systems; Shapley Nobel Memorial Prize 2012.
2. ✅ **Algorithm Design**. Kleinberg, Jon; Tardos, Éva, 2005. _Pearson Addison-Wesley_. `undergrad · textbook · textbook`. [link](https://www.pearson.com/en-us/subject-catalog/p/algorithm-design/P200000003259)
   An algorithms text that teaches design by stories of real problems, opening with the Gale-Shapley stable matching algorithm.

## SHOULD read/watch

1. ✅ **The Prize in Economic Sciences 2012 (Roth and Shapley, stable allocations and market design)**. Nobel Prize Outreach, 2012. _NobelPrize.org_. `popular · encyclopedia · learning`. [link](https://www.nobelprize.org/prizes/economic-sciences/2012/summary/)
   The Nobel citation and popular summary explaining how the Gale-Shapley algorithm became practical market design for schools, doctors and kidney exchange.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
