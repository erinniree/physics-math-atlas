# Thresholds and the Kahn-Kalai conjecture

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Thresholds and the Kahn-Kalai conjecture

_Also known as:_ expectation threshold, sharp thresholds, Park-Pham theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★★ | 2022 | Kahn, Jeff; Kalai, Gil; Park, Jinyoung; Pham, Huy Tuan |

**Origin work:** ✅ [A proof of the Kahn-Kalai conjecture](https://doi.org/10.1090/jams/1028) (Park and Pham, 2024)

## What it is

Many properties of random structures switch on suddenly as density increases, at a "threshold". The Kahn-Kalai conjecture (proved by Park and Pham in 2022) says the true threshold is always within a logarithmic factor of a simple estimate based on counting expected copies.

## Why it matters in the big picture

This explains in one stroke dozens of hard-won threshold results, such as when a random graph first contains a perfect matching or a Hamilton cycle. Its proof drew on the 2019 sunflower breakthrough, showing how quickly ideas now move between combinatorial problems.

## Builds on

- [Random graphs (Erdős-Rényi)](random-graphs.md)
- [The probabilistic method](../combinatorics/probabilistic-method.md) _(Combinatorics)_

## Leads to

- [Phase transitions](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/phase-transitions.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **A proof of the Kahn-Kalai conjecture**. Park, Jinyoung; Pham, Huy Tuan, 2024. _Journal of the American Mathematical Society_. `research · paper · milestone`. [DOI 10.1090/jams/1028](https://doi.org/10.1090/jams/1028) · [arXiv:2203.17207](https://arxiv.org/abs/2203.17207)
   Proves that the point where a random network suddenly acquires a property is always close to a simple "expectation" prediction. It explains sharp tipping points in random structures in general.

## SHOULD read/watch

1. ✅ **Thresholds and Expectation Thresholds**. Kahn, Jeff; Kalai, Gil, 2007. _Combinatorics, Probability and Computing_. `research · paper · origin`. [DOI 10.1017/s0963548307008474](https://doi.org/10.1017/s0963548307008474)
   States the Kahn-Kalai conjecture: the point where a random structure gains a property is close to a simple estimate from expected counts. Proved in 2022 by Park and Pham.
2. ✅ **Improved bounds for the sunflower lemma**. Alweiss, Ryan; Lovett, Shachar; Wu, Kewen et al., 2021. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2021.194.3.5](https://doi.org/10.4007/annals.2021.194.3.5) · [arXiv:1908.08483](https://arxiv.org/abs/1908.08483)
   Gives the first big improvement since 1960 on the Erdős-Rado sunflower lemma about finding families of sets that overlap in a common core. Its ideas fed directly into the Kahn-Kalai proof.
3. **Random Graphs (2nd ed.)**. Bollobás, Béla, 2001. _Cambridge University Press_. `grad · textbook · textbook`
   The standard monograph on random graph theory (first edition 1985), covering thresholds, the giant component and colouring.
4. ✅ **Elegant Six-Page Proof Reveals the Emergence of Random Structure**. Jordana Cepelewicz, 2022. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/elegant-six-page-proof-reveals-the-emergence-of-random-structure-20220425/)
   The popular account of Park and Pham's proof of the Kahn-Kalai conjecture, explaining thresholds, the point at which structures suddenly appear in random graphs.
5. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.
6. ✅ **Graph Theory (5th ed.)**. Diestel, Reinhard, 2017. _Springer (Graduate Texts in Mathematics 173; free electronic edition)_. `grad · textbook · textbook`. [link](https://diestel-graph-theory.com/)
   The standard graduate graph theory text, including the only textbook account of the graph minor theory; a free online edition is available (first edition 1997).

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
