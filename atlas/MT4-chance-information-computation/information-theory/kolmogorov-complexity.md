# Kolmogorov complexity (algorithmic information)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Kolmogorov complexity (algorithmic information)

_Also known as:_ algorithmic information theory, Solomonoff induction, Martin-Löf randomness, Chaitin's Omega

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 1965 | Kolmogorov, Andrey N.; Solomonoff, Ray J.; Chaitin, Gregory J.; Martin-Löf, Per |

**Origin work:** ✅ [Three approaches to the quantitative definition of information](https://doi.org/10.1080/00207166808803030) (Kolmogorov, 1968)

## What it is

The information in a single object is the length of the shortest computer program that prints it. A string is random if it cannot be compressed. Solomonoff, Kolmogorov and Chaitin found the idea independently in the 1960s.

## Why it matters in the big picture

It gives the first rigorous definition of randomness for individual sequences, links information theory to computability and Gödel's incompleteness, and inspires ideas about learning (Occam's razor, minimum description length).

## Builds on

- [Computability theory](../../MT1-number-structure-proof/computability-and-type-theory/computability.md) _(Computability and type theory, Number, structure and proof)_
- [Shannon entropy (information content)](shannon-entropy.md)
- [Source coding theorem and data compression](source-coding-theorem.md)

## Leads to

- [Computational complexity theory](../algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity)_
- [Gödel’s incompleteness theorems](../../MT1-number-structure-proof/logic-and-incompleteness/godel-incompleteness.md) _(Logic and incompleteness, Number, structure and proof)_

## MUST read/watch

1. ✅ **Three approaches to the quantitative definition of information**. Kolmogorov, Andrey N., 1968. _International Journal of Computer Mathematics_. `research · paper · origin`. [DOI 10.1080/00207166808803030](https://doi.org/10.1080/00207166808803030)
   English version of Kolmogorov's 1965 paper: alongside the combinatorial and probabilistic (Shannon) views, defines the information in a single object as the length of the shortest program that produces it (algorithmic or Kolmogorov complexity).
2. **An Introduction to Kolmogorov Complexity and Its Applications (3rd edition)**. Li, Ming; Vitányi, Paul, 2008. _Springer_. `grad · textbook · textbook`
   The standard reference on algorithmic information theory: complexity of individual objects, algorithmic randomness, and the incompressibility method.

## SHOULD read/watch

1. ✅ **A formal theory of inductive inference. Part I**. Solomonoff, Ray J., 1964. _Information and Control_. `research · paper · origin`. [link](https://doi.org/10.1016/S0019-9958%2864%2990223-2) · [DOI 10.1016/s0019-9958(64)90223-2](https://doi.org/10.1016/s0019-9958%2864%2990223-2)
   Solomonoff defines a universal prior over predictions based on program length, the first version of algorithmic information and a theory of ideal learning.
2. ✅ **On the Length of Programs for Computing Finite Binary Sequences**. Chaitin, Gregory J., 1966. _Journal of the ACM_. `research · paper · origin`. [DOI 10.1145/321356.321363](https://doi.org/10.1145/321356.321363)
   Independent discovery of program-size complexity; Chaitin later used it to show incompleteness is everywhere (most true statements about randomness cannot be proved).
3. ✅ **The definition of random sequences**. Martin-Löf, Per, 1966. _Information and Control_. `research · paper · origin`. [link](https://doi.org/10.1016/S0019-9958%2866%2980018-9) · [DOI 10.1016/s0019-9958(66)80018-9](https://doi.org/10.1016/s0019-9958%2866%2980018-9)
   Gives the first satisfactory definition of an individual random sequence (one that passes every effective statistical test), solving a problem von Mises had raised.
4. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.
5. **The Information: A History, a Theory, a Flood**. Gleick, James, 2011. _Pantheon Books_. `popular · popular-book · learning`. ISBN [9780375423727](https://openlibrary.org/isbn/9780375423727)
   A prize-winning popular history of information, from talking drums and Babbage to Shannon, Kolmogorov complexity, genes and quantum information; the best big-picture read on the subject.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
