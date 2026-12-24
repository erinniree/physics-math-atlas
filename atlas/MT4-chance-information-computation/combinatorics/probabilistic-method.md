# The probabilistic method

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Combinatorics](README.md) › The probabilistic method

_Also known as:_ Erdős probabilistic method, Lovász local lemma

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★☆☆ | 1947 | Erdős, Paul; Lovász, László; Spencer, Joel; Alon, Noga |

**Origin work:** ✅ [Some remarks on the theory of graphs](https://doi.org/10.1090/S0002-9904-1947-08785-1) (Erdős, 1947)

## What it is

To prove that an object with some property exists, choose an object at random and show the chance it has the property is above zero. Nothing is constructed, yet existence is certain.

## Why it matters in the big picture

Erdős's 1947 three-page proof that Ramsey numbers grow exponentially launched this method, which became one of the most powerful tools in combinatorics and computer science. It gave the first good codes, networks and algorithms, and raised the deep question of how to replace randomness with explicit constructions (derandomisation).

## Builds on

- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Ramsey theory](ramsey-theory.md)

## Leads to

- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Random graphs (Erdős-Rényi)](../graph-theory/random-graphs.md) _(Graph theory)_
- [Randomized algorithms and derandomization](../algorithms-and-complexity/randomness-and-derandomization.md) _(Algorithms and computational complexity)_
- [Thresholds and the Kahn-Kalai conjecture](../graph-theory/threshold-phenomena.md) _(Graph theory)_

## MUST read/watch

1. ✅ **Some remarks on the theory of graphs**. Erdős, Paul, 1947. _Bulletin of the American Mathematical Society_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1947-08785-1](https://doi.org/10.1090/s0002-9904-1947-08785-1)
   Shows that a random colouring of a large network almost surely avoids big one-coloured groups, proving Ramsey numbers grow exponentially without building an example. This birthed the probabilistic method: prove something exists by showing a random choice works.
2. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.

## SHOULD read/watch

1. ✅ **Proofs from THE BOOK**. Aigner, Martin; Ziegler, Günter M., 1998. _Springer_. `undergrad · book · learning`. [DOI 10.1007/978-3-662-57265-8](https://doi.org/10.1007/978-3-662-57265-8)
   A collection of the most elegant proofs in mathematics, in Erdős's spirit of proofs from "God's book"; heavy on combinatorics and graph theory and accessible to undergraduates.
2. **Randomized Algorithms**. Motwani, Rajeev; Raghavan, Prabhakar, 1995. _Cambridge University Press_. `grad · textbook · textbook`
   The standard text on algorithms that use randomness, from primality testing to random walks.
3. **The Man Who Loved Only Numbers: The Story of Paul Erdős**. Hoffman, Paul, 1998. _Hyperion_. `popular · popular-book · learning`
   A lively biography of Erdős and his world of collaborators, problems and prizes, a good human door into combinatorics.
4. ✅ **Mathematics for Computer Science (MIT 6.042J, free textbook and lectures)**. Lehman, Eric; Leighton, F. Thomson; Meyer, Albert R., 2017. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)
   MIT's free introductory course and 1,000-page textbook on proofs, counting, graphs and discrete probability; an ideal first contact for a self-learner.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
