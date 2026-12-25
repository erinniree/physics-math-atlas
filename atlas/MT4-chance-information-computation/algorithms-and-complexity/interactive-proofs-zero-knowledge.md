# Interactive proofs and zero-knowledge

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Interactive proofs and zero-knowledge

_Also known as:_ IP = PSPACE, zero-knowledge proof, MIP* = RE

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★★☆ | 1985 | Goldwasser, Shafi; Micali, Silvio; Rackoff, Charles; Babai, László; Shamir, Adi |

**Origin work:** ✅ [The Knowledge Complexity of Interactive Proof Systems](https://doi.org/10.1137/0218012) (Goldwasser et al., 1989)

## What it is

In an interactive proof a powerful prover convinces a sceptical, coin-flipping verifier through a conversation rather than a written proof. In a zero-knowledge proof the verifier becomes convinced the statement is true yet learns nothing else.

## Why it matters in the big picture

Introduced by Goldwasser, Micali and Rackoff (1985) and by Babai, interaction plus randomness turned out to be startlingly powerful: IP = PSPACE (1990) and, with entangled provers, MIP* = RE (2020), which also settled Connes's embedding problem in operator algebras. Zero-knowledge proofs now secure blockchain and privacy protocols.

## Builds on

- [Computational complexity theory](computational-complexity.md)
- [NP-completeness and reductions](np-completeness.md)
- [Public-key cryptography (Diffie-Hellman, RSA)](../cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes)_
- [Randomized algorithms and derandomization](randomness-and-derandomization.md)

## Leads to

- [Public-key cryptography (Diffie-Hellman, RSA)](../cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes)_
- [Quantum entanglement](../../MT7-quantum-world/interpretations-and-foundations/quantum-entanglement.md) _(What quantum mechanics means, The quantum world)_
- [The PCP theorem](pcp-theorem.md)

## MUST read/watch

1. ✅ **The Knowledge Complexity of Interactive Proof Systems**. Goldwasser, Shafi; Micali, Silvio; Rackoff, Charles, 1989. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/0218012](https://doi.org/10.1137/0218012)
   Introduces interactive proofs and zero-knowledge proofs, where one can convince another that a statement is true without revealing why. These ideas led to the PCP theorem and to modern cryptographic protocols; Turing Award 2012.
2. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.

## SHOULD read/watch

1. ✅ **IP = PSPACE**. Shamir, Adi, 1992. _Journal of the ACM_. `research · paper · milestone`. [DOI 10.1145/146585.146609](https://doi.org/10.1145/146585.146609)
   Shows that interactive proofs with a random verifier can certify exactly the problems solvable with a reasonable amount of memory, a surprising power of interaction plus randomness.
2. ✅ **MIP* = RE**. Ji, Zhengfeng; Natarajan, Anand; Vidick, Thomas et al., 2020. _arXiv_. `research · paper · milestone`. [link](https://arxiv.org/abs/2001.04383) · [arXiv:2001.04383](https://arxiv.org/abs/2001.04383)
   Shows that verifiers interrogating two quantum-entangled provers can check answers to any problem a computer can recognise, even the halting problem. As a corollary it refutes Connes's embedding conjecture, a major problem in operator algebras.
3. **Foundations of Cryptography (2 vols)**. Goldreich, Oded, 2001. _Cambridge University Press_. `research · textbook · textbook`
   The definitive theoretical treatment of pseudorandomness, zero knowledge and secure protocols.
4. **Trading group theory for randomness**. Babai, László, 1985. _Proceedings of the 17th ACM STOC_. `research · paper · origin`
   Introduces Arthur-Merlin games, an independent version of interactive proofs; shared the first Gödel Prize (1993) with Goldwasser-Micali-Rackoff.
5. 🔒 **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
6. ✅ **How Do You Prove a Secret?**. Sheon Han, 2022. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/how-to-prove-you-know-a-secret-without-giving-it-away-20221011/)
   A popular explainer of zero-knowledge proofs, convincing someone a statement is true while revealing nothing else, using graph colouring as the example.
7. **Computer Scientist Explains One Concept in 5 Levels of Difficulty | WIRED**. WIRED, 2022. _WIRED (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=fOGdb1CTu5c)
   A computer scientist explains zero-knowledge proofs at five levels, from a child to an expert.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
