# Random matrix theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Modern probability theory](README.md) › Random matrix theory

_Also known as:_ Wigner semicircle law, Tracy-Widom distribution, GUE/GOE ensembles

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 1955 | Wigner, Eugene Paul; Dyson, Freeman J.; Mehta, Madan Lal; Tracy, Craig A.; Widom, Harold |

**Origin work:** ✅ [Characteristic Vectors of Bordered Matrices With Infinite Dimensions](https://doi.org/10.2307/1970079) (Wigner, 1955)

## What it is

The study of the eigenvalues of large matrices with random entries. Wigner found that they spread out in a semicircle and repel each other, with fluctuations following universal laws such as the Tracy-Widom distribution.

## Why it matters in the big picture

Born to model energy levels of heavy nuclei, it turned out to describe the spacing of zeros of the Riemann zeta function, quantum chaos, growing surfaces, wireless channels and big data. It is a central example of universality in modern probability.

## Builds on

- [Central limit theorem](../classical-probability/central-limit-theorem.md) _(Classical probability)_
- [High-dimensional statistics and statistical learning](../statistics-and-inference/high-dimensional-statistics.md) _(Statistics and inference)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Probability theory on Kolmogorov's axioms](probability-theory.md)

## Leads to

- [Deterministic chaos and the butterfly effect](../../MT3-change-continuity/dynamical-systems-and-chaos/chaos.md) _(Dynamical systems and chaos, Change and continuity)_
- [Nuclear physics (the atomic nucleus)](../../MT7-quantum-world/nuclear-and-radiation/nuclear-physics.md) _(Nuclear physics and radioactivity, The quantum world)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_

## MUST read/watch

1. ✅ **Characteristic Vectors of Bordered Matrices With Infinite Dimensions**. Wigner, Eugene Paul, 1955. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1970079](https://doi.org/10.2307/1970079)
   Wigner models the energy levels of heavy nuclei by eigenvalues of large random matrices and finds the semicircle law. This founded random matrix theory, now central in physics, number theory and data science.
2. **An Introduction to Random Matrices**. Anderson, Greg W.; Guionnet, Alice; Zeitouni, Ofer, 2010. _Cambridge University Press_. `grad · textbook · textbook`
   The standard mathematical textbook on random matrices: semicircle law, Tracy-Widom fluctuations, large deviations and free probability.
3. ✅ **Statistical Theory of the Energy Levels of Complex Systems. I**. Dyson, Freeman J., 1962. _Journal of Mathematical Physics_. `research · paper · milestone`. [DOI 10.1063/1.1703773](https://doi.org/10.1063/1.1703773)
   Dyson classifies random matrix ensembles by symmetry (the threefold way: orthogonal, unitary, symplectic) and introduces the Coulomb gas picture of eigenvalues.

## SHOULD read/watch

1. ✅ **Level-spacing distributions and the Airy kernel**. Tracy, Craig A.; Widom, Harold, 1994. _Communications in Mathematical Physics_. `research · paper · milestone`. [DOI 10.1007/bf02100489](https://doi.org/10.1007/bf02100489)
   Finds the Tracy-Widom distribution for the largest eigenvalue of a random matrix, which later turned up in growth models, traffic, and the longest increasing subsequence: a new universal law of fluctuations.
2. ✅ **On the distribution of the length of the longest increasing subsequence of random permutations**. Baik, Jinho; Deift, Percy A.; Johansson, Kurt, 1999. _Journal of the American Mathematical Society_. `research · paper · milestone`. [DOI 10.1090/s0894-0347-99-00307-0](https://doi.org/10.1090/s0894-0347-99-00307-0)
   Shows that a purely combinatorial question (the longest increasing run in a shuffled deck) obeys the Tracy-Widom law of random matrices, revealing surprising universality.
3. **Random Matrices (3rd edition)**. Mehta, Madan Lal, 2004. _Elsevier/Academic Press_. `research · textbook · textbook`
   The classic physics-oriented treatise on random matrix ensembles and their eigenvalue statistics (first ed. 1967).
4. **Topics in Random Matrix Theory**. Tao, Terence, 2012. _American Mathematical Society (GSM 132)_. `grad · textbook · textbook`
   Tao's lecture notes on random matrices, including universality results he proved with Van Vu; drafts free on his blog.
5. ✅ **Dynamic Scaling of Growing Interfaces**. Kardar, Mehran; Parisi, Giorgio; Zhang, Yi-Cheng, 1986. _Physical Review Letters_. `research · paper · origin`. [DOI 10.1103/physrevlett.56.889](https://doi.org/10.1103/physrevlett.56.889)
   Introduces the KPZ equation for randomly growing surfaces (bacterial colonies, burning paper); its fluctuations turned out to follow the Tracy-Widom law.
6. ✅ **At the Far Ends of a New Universal Law**. Natalie Wolchover, 2014. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/beyond-the-bell-curve-a-new-universal-law-20141015/)
   A popular account of the Tracy-Widom distribution from random matrix theory and why it turns up in many unrelated systems, including the shape of its rare-event tails.
7. ✅ **Introduction to Random Matrices - Theory and Practice**. Livan, Giacomo; Novaes, Marcel; Vivo, Pierpaolo, 2017. _arXiv (Springer Briefs in Mathematical Physics 2018)_. `undergrad · textbook · textbook`. [link](https://arxiv.org/abs/1712.07903) · [arXiv:1712.07903](https://arxiv.org/abs/1712.07903)
   A short, hands-on introduction to random matrices with code: the Wigner semicircle, eigenvalue repulsion and the Gaussian ensembles.
8. **Random Matrices in Unexpected Places: Atomic Nuclei, Chaotic Billiards, Riemann Zeta #SoME2**. ℏistas, 2022. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=Y4mnlIvVJEs)
   A popular video showing how the spacing of eigenvalues of random matrices matches nuclear energy levels, chaotic billiards and the zeros of the Riemann zeta function.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
