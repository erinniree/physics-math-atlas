# The PCP theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › The PCP theorem

_Also known as:_ probabilistically checkable proofs, PCP(log n, 1) = NP

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★★ | 1992 | Arora, Sanjeev; Safra, Shmuel; Lund, Carsten; Motwani, Rajeev; Sudan, Madhu; Szegedy, Mario; Dinur, Irit |

**Origin work:** ✅ [Proof verification and the hardness of approximation problems](https://doi.org/10.1145/278298.278306) (Arora et al., 1998)

## What it is

Every mathematical proof can be rewritten in a special robust format so that a checker who reads only a handful of randomly chosen bits will catch any error with high probability. Equivalently, for many optimisation problems even finding an approximate answer is NP-hard.

## Why it matters in the big picture

Proved in 1992 by Arora, Lund, Motwani, Sudan, Szegedy and Arora-Safra after work on interactive proofs, it is one of the deepest results of theoretical computer science (Gödel Prize 2001). It founded the theory of hardness of approximation, and Dinur's 2005 combinatorial proof via expanders made it teachable.

## Builds on

- [Approximation algorithms and hardness of approximation](approximation-algorithms.md)
- [Error-correcting codes](../cryptography-and-coding/error-correcting-codes.md) _(Cryptography and error-correcting codes)_
- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md)
- [NP-completeness and reductions](np-completeness.md)
- [The P versus NP problem](p-vs-np.md)

## Leads to

- [Approximation algorithms and hardness of approximation](approximation-algorithms.md)

## MUST read/watch

1. ✅ **Proof verification and the hardness of approximation problems**. Arora, Sanjeev; Lund, Carsten; Motwani, Rajeev et al., 1998. _Journal of the ACM_. `research · paper · origin`. [DOI 10.1145/278298.278306](https://doi.org/10.1145/278298.278306)
   Completes the PCP theorem: every proof can be rewritten so a checker reading only a few random bits catches any error. As a consequence many optimisation problems cannot even be approximately solved fast unless P equals NP; Gödel Prize 2001.
2. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.

## SHOULD read/watch

1. ✅ **Probabilistic checking of proofs: a new characterization of NP**. Arora, Sanjeev; Safra, Shmuel, 1998. _Journal of the ACM_. `research · paper · origin`. [DOI 10.1145/273865.273901](https://doi.org/10.1145/273865.273901)
   The companion paper that first characterised NP through randomly spot-checkable proofs, a key step toward the full PCP theorem. Shared the 2001 Gödel Prize.
2. ✅ **The PCP theorem by gap amplification**. Dinur, Irit, 2007. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/1236457.1236459](https://doi.org/10.1145/1236457.1236459)
   A much simpler, combinatorial proof of the PCP theorem using expander graphs to amplify errors step by step. Gödel Prize 2019.
3. ✅ **Some optimal inapproximability results**. Håstad, Johan, 2001. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/502090.502098](https://doi.org/10.1145/502090.502098)
   Uses the PCP theorem to prove exactly how well problems like MAX-3SAT can be approximated: a random guess is essentially the best possible. Gödel Prize 2011.
4. 🔒 **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
5. ✅ **The PCP theorem - Irit Dinur**. Dinur, Irit, 2019. _Institute for Advanced Study (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=eIEWMuxt2c8)
   The author of the combinatorial proof of the PCP theorem explains it: any proof can be rewritten so that checking a few random bits suffices, which is why many problems are hard even to approximate.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
