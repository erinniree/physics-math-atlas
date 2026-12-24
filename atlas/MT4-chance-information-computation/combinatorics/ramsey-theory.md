# Ramsey theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › Ramsey theory

_Also known as:_ Ramsey numbers, van der Waerden theorem, Hales-Jewett theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★☆☆ | 1930 | Ramsey, Frank P.; Erdős, Paul; Szekeres, George; van der Waerden, B. L.; Graham, Ronald |

**Origin work:** ✅ [On a Problem of Formal Logic](https://doi.org/10.1112/plms/s2-30.1.264) (Ramsey, 1930)

## What it is

Ramsey theory proves that any large enough structure, however you colour or split it, must contain a perfectly orderly piece. The Ramsey number R(k) is the smallest party size that forces k mutual friends or k mutual strangers.

## Why it matters in the big picture

Ramsey's 1930 logic lemma, Erdős and Szekeres (1935) and van der Waerden (1927) showed that "complete disorder is impossible", a theme that runs through combinatorics, logic and number theory. Pinning down Ramsey numbers is notoriously hard: the 2023 Campos-Griffiths-Morris-Sahasrabudhe exponential improvement was the first big advance on the upper bound since 1935.

## Builds on

- [Extremal combinatorics](extremal-combinatorics.md)
- [Graph theory and the Königsberg bridges](../graph-theory/graph-theory.md) _(Graph theory)_
- [Mathematical logic](../../MT1-number-structure-proof/logic-and-incompleteness/mathematical-logic.md) _(Logic and incompleteness, Number, structure and proof)_

## Leads to

- [Extremal combinatorics](extremal-combinatorics.md)
- [Szemerédi's theorem and the regularity lemma](szemeredi-theorem.md)
- [The probabilistic method](probabilistic-method.md)

## MUST read/watch

1. ✅ **On a Problem of Formal Logic**. Ramsey, Frank P., 1930. _Proceedings of the London Mathematical Society_. `research · paper · origin`. [DOI 10.1112/plms/s2-30.1.264](https://doi.org/10.1112/plms/s2-30.1.264)
   While studying logic, Ramsey proved that any large enough structure must contain an orderly part, a lemma that founded Ramsey theory: "complete disorder is impossible".
2. **Ramsey Theory**. Graham, Ronald L.; Rothschild, Bruce L.; Spencer, Joel H., 1980. _Wiley_. `grad · textbook · textbook`
   The classic monograph on Ramsey theory: Ramsey, van der Waerden, Hales-Jewett and their many relatives.
3. ✅ **An exponential improvement for diagonal Ramsey**. Campos, Marcelo; Griffiths, Simon; Morris, Robert et al., 2023. _arXiv (Annals of Mathematics)_. `research · paper · milestone`. [DOI 10.48550/arxiv.2303.09521](https://doi.org/10.48550/arxiv.2303.09521) · [arXiv:2303.09521](https://arxiv.org/abs/2303.09521)
   Proves that the Ramsey number R(k) is at most (4 minus a small constant) to the k, the first exponential improvement on the 1935 Erdős-Szekeres bound. Hailed as the biggest Ramsey breakthrough in decades.

## SHOULD read/watch

1. ✅ **A combinatorial problem in geometry**. Erdős, Paul; Szekeres, George, 1935. _Compositio Mathematica_. `research · paper · origin`. [link](http://www.numdam.org/item/CM_1935__2__463_0/)
   Proves that any large enough set of points in general position contains a convex polygon of a given size (the "happy ending problem") and gives the bound on Ramsey numbers that stood until 2023. It made Ramsey's lemma a central tool.
2. ✅ **Some remarks on the theory of graphs**. Erdős, Paul, 1947. _Bulletin of the American Mathematical Society_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1947-08785-1](https://doi.org/10.1090/s0002-9904-1947-08785-1)
   Shows that a random colouring of a large network almost surely avoids big one-coloured groups, proving Ramsey numbers grow exponentially without building an example. This birthed the probabilistic method: prove something exists by showing a random choice works.
3. ✅ **Regularity and Positional Games**. Hales, Alfred W.; Jewett, Robert I., 1963. _Transactions of the American Mathematical Society_. `research · paper · milestone`. [DOI 10.1090/s0002-9947-1963-0143712-1](https://doi.org/10.1090/s0002-9947-1963-0143712-1)
   The Hales-Jewett theorem: high-dimensional tic-tac-toe can never end in a draw. A powerful abstract Ramsey theorem that implies van der Waerden's theorem.
4. ✅ **After Nearly a Century, a New Limit for Patterns in Graphs**. Quanta Magazine, 2023. _Quanta Magazine_. `popular · popular-book · learning`. [link](https://www.quantamagazine.org/after-nearly-a-century-a-new-limit-for-patterns-in-graphs-20230502/)
   A plain-language article explaining Ramsey numbers and the 2023 exponential improvement by Campos, Griffiths, Morris and Sahasrabudhe.
5. **The Man Who Loved Only Numbers: The Story of Paul Erdős**. Hoffman, Paul, 1998. _Hyperion_. `popular · popular-book · learning`
   A lively biography of Erdős and his world of collaborators, problems and prizes, a good human door into combinatorics.
6. ✅ **Erdős Problems database**. Bloom, Thomas, 2023. _erdosproblems.com_. `research · problem-list · survey`. [link](https://www.erdosproblems.com/)
   A searchable catalogue of the hundreds of problems Paul Erdős posed, with their status; many are being solved in 2023 to 2026, some with computer and AI assistance.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
