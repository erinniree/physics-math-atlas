# Expander graphs

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Expander graphs

_Also known as:_ expanders, Ramanujan graphs, spectral gap

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | active-research | ★★★★☆ | 1973 | Pinsker, Mark; Margulis, Grigory; Lubotzky, Alexander; Sarnak, Peter; Wigderson, Avi |

**Origin work:** ✅ [Expander graphs and their applications](https://doi.org/10.1090/S0273-0979-06-01126-8) (Hoory et al., 2006)

## What it is

An expander is a network with few links per node that is nevertheless extremely well connected: every group of nodes has many links leaving it. Equivalently, a random walk on it mixes very fast, which shows up as a gap between the top two eigenvalues of its matrix.

## Why it matters in the big picture

Random graphs are expanders (Pinsker, 1973) but explicit ones needed deep mathematics, including Ramanujan's conjecture (Lubotzky-Phillips-Sarnak, Margulis 1988). Expanders became a Swiss-army knife of computer science: error-correcting codes, derandomisation, Reingold's memory-efficient maze search (2005) and Dinur's proof of the PCP theorem.

## Builds on

- [Error-correcting codes](../cryptography-and-coding/error-correcting-codes.md) _(Cryptography and error-correcting codes)_
- [Graph theory and the Königsberg bridges](graph-theory.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Random graphs (Erdős-Rényi)](random-graphs.md)
- [Randomized algorithms and derandomization](../algorithms-and-complexity/randomness-and-derandomization.md) _(Algorithms and computational complexity)_
- [The probabilistic method](../combinatorics/probabilistic-method.md) _(Combinatorics)_

## Leads to

- [Error-correcting codes](../cryptography-and-coding/error-correcting-codes.md) _(Cryptography and error-correcting codes)_
- [Randomized algorithms and derandomization](../algorithms-and-complexity/randomness-and-derandomization.md) _(Algorithms and computational complexity)_
- [The PCP theorem](../algorithms-and-complexity/pcp-theorem.md) _(Algorithms and computational complexity)_

## MUST read/watch

1. ✅ **Expander graphs and their applications**. Hoory, Shlomo; Linial, Nathan; Wigderson, Avi, 2006. _Bulletin of the American Mathematical Society_. `grad · survey · survey`. [DOI 10.1090/s0273-0979-06-01126-8](https://doi.org/10.1090/s0273-0979-06-01126-8)
   The standard survey on expanders: sparse networks that are nevertheless extremely well connected, used in error-correcting codes, derandomisation and the PCP theorem.

## SHOULD read/watch

1. ✅ **Ramanujan graphs**. Lubotzky, Alexander; Phillips, Ralph; Sarnak, Peter, 1988. _Combinatorica_. `research · paper · milestone`. [DOI 10.1007/bf02126799](https://doi.org/10.1007/bf02126799)
   Builds optimal expander graphs using deep number theory (Ramanujan's conjecture). A striking link between pure number theory and network design.
2. ✅ **The PCP theorem by gap amplification**. Dinur, Irit, 2007. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/1236457.1236459](https://doi.org/10.1145/1236457.1236459)
   A much simpler, combinatorial proof of the PCP theorem using expander graphs to amplify errors step by step. Gödel Prize 2019.
3. 🔒 **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
4. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.
5. ✅ **The PCP theorem - Irit Dinur**. Dinur, Irit, 2019. _Institute for Advanced Study (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=eIEWMuxt2c8)
   The author of the combinatorial proof of the PCP theorem explains it: any proof can be rewritten so that checking a few random bits suffices, which is why many problems are hard even to approximate.
6. ✅ **Expander Graphs Overview || @ CMU || Lecture 16a of CS Theory Toolkit**. O'Donnell, Ryan, 2020. _Ryan O'Donnell (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=4mVRXBqOJIo)
   A lecture introducing expander graphs, sparse yet highly connected networks, their spectral definition and their uses in derandomization and error correction.
7. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
