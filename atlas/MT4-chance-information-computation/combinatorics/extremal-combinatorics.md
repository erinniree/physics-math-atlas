# Extremal combinatorics

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Extremal combinatorics

_Also known as:_ extremal set theory, Turán theorem, Sperner theorem, sunflower lemma, Erdős-Ko-Rado

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★☆☆ | 1928 | Sperner, Emanuel; Turán, Pál; Erdős, Paul; Lovász, László |

**Origin work:** ✅ [Ein Satz über Untermengen einer endlichen Menge](https://doi.org/10.1007/BF01171114) (Sperner, 1928)

## What it is

Extremal combinatorics asks how large or small a structure can be before it is forced to contain some pattern, for example how many links a network can have with no triangle. Typical answers are sharp numbers together with the structures that achieve them.

## Why it matters in the big picture

Turán's theorem (1941), Sperner's theorem (1928) and Erdős's many problems built this field into a core of modern combinatorics. Its questions often look like puzzles but their solutions brought in algebra, topology and analysis, and recent breakthroughs on the sunflower lemma (2019) and cap sets (2016) came from new methods.

## Builds on

- [Binomial coefficients and Pascal's triangle](binomial-coefficients-pascal-triangle.md)
- [Graph theory and the Königsberg bridges](../graph-theory/graph-theory.md) _(Graph theory)_
- [Ramsey theory](ramsey-theory.md)
- [The cap set problem and the polynomial method](cap-set-problem.md)

## Leads to

- [Ramsey theory](ramsey-theory.md)
- [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md)
- [The cap set problem and the polynomial method](cap-set-problem.md)

## MUST read/watch

1. **Extremal Combinatorics: With Applications in Computer Science (2nd ed.)**. Jukna, Stasys, 2011. _Springer_. `grad · textbook · textbook`
   A compact tour of extremal combinatorics methods (counting, linear algebra, probability) and their uses in complexity theory.
2. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.

## SHOULD read/watch

1. ✅ **Ein Satz über Untermengen einer endlichen Menge**. Sperner, Emanuel, 1928. _Mathematische Zeitschrift_. `research · paper · origin`. [DOI 10.1007/bf01171114](https://doi.org/10.1007/bf01171114)
   Sperner's theorem: the largest family of subsets where none contains another is the middle layer. A founding result of extremal set theory.
2. ✅ **Improved bounds for the sunflower lemma**. Alweiss, Ryan; Lovett, Shachar; Wu, Kewen et al., 2021. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2021.194.3.5](https://doi.org/10.4007/annals.2021.194.3.5) · [arXiv:1908.08483](https://arxiv.org/abs/1908.08483)
   Gives the first big improvement since 1960 on the Erdős-Rado sunflower lemma about finding families of sets that overlap in a common core. Its ideas fed directly into the Kahn-Kalai proof.
3. ✅ **Kneser's conjecture, chromatic number, and homotopy**. Lovász, László, 1978. _Journal of Combinatorial Theory, Series A_. `research · paper · milestone`. [link](https://doi.org/10.1016/0097-3165%2878%2990022-5) · [DOI 10.1016/0097-3165(78)90022-5](https://doi.org/10.1016/0097-3165%2878%2990022-5)
   Uses algebraic topology (the Borsuk-Ulam theorem) to solve a graph colouring problem, founding topological combinatorics.
4. ✅ **On the Shannon capacity of a graph**. Lovász, László, 1979. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.1979.1055985](https://doi.org/10.1109/tit.1979.1055985)
   Introduces the Lovász theta function to compute how many error-free messages a confusable channel can carry; a forerunner of semidefinite programming in combinatorics (Lovász Abel Prize 2021).
5. ✅ **Erdős Problems database**. Bloom, Thomas, 2023. _erdosproblems.com_. `research · problem-list · survey`. [link](https://www.erdosproblems.com/)
   A searchable catalogue of the hundreds of problems Paul Erdős posed, with their status; many are being solved in 2023 to 2026, some with computer and AI assistance.
6. ✅ **The existence of designs**. Keevash, Peter, 2014. _arXiv_. `research · paper · milestone`. [link](https://arxiv.org/abs/1401.3665) · [arXiv:1401.3665](https://arxiv.org/abs/1401.3665)
   Proves that combinatorial designs (perfectly balanced arrangements, like Kirkman's 1850 schoolgirl problem in general) exist whenever simple divisibility conditions hold, solving a 19th-century question.
7. ✅ **Proofs from THE BOOK**. Aigner, Martin; Ziegler, Günter M., 1998. _Springer_. `undergrad · book · learning`. [DOI 10.1007/978-3-662-57265-8](https://doi.org/10.1007/978-3-662-57265-8)
   A collection of the most elegant proofs in mathematics, in Erdős's spirit of proofs from "God's book"; heavy on combinatorics and graph theory and accessible to undergraduates.
8. **A Course in Combinatorics**. van Lint, J. H.; Wilson, R. M., 1992. _Cambridge University Press_. `undergrad · textbook · textbook`
   A broad, rigorous one-volume survey of combinatorics, from graphs and designs to codes and partitions.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
