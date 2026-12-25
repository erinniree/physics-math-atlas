# Randomized algorithms and derandomization

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Randomized algorithms and derandomization

_Also known as:_ BPP, pseudorandomness, hardness versus randomness, primality testing

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★★☆ | 1977 | Rabin, Michael; Solovay, Robert; Strassen, Volker; Yao, Andrew; Nisan, Noam; Wigderson, Avi; Agrawal, Manindra |

**Origin work:** ✅ [Probabilistic algorithm for testing primality](https://doi.org/10.1016/0022-314X%2880%2990084-0) (Rabin, 1980)

## What it is

Randomized algorithms flip coins to run faster or more simply, accepting a tiny chance of error. Derandomization asks whether coins are ever truly needed, and shows that if hard problems exist, randomness can be simulated by carefully designed deterministic "pseudorandom" sequences.

## Why it matters in the big picture

Randomized primality tests (Solovay-Strassen, Miller-Rabin around 1977) made randomness a practical resource, then the hardness-versus-randomness programme (Yao, Blum-Micali, Nisan-Wigderson, Impagliazzo-Wigderson 1997) suggested P = BPP. The 2002 AKS deterministic primality test confirmed this in a famous case, and Wigderson's 2021 Abel Prize and 2023 Turing Award honoured the theory.

## Builds on

- [Additive combinatorics](../combinatorics/additive-combinatorics.md) _(Combinatorics)_
- [Computational complexity theory](computational-complexity.md)
- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [The probabilistic method](../combinatorics/probabilistic-method.md) _(Combinatorics)_

## Leads to

- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md)
- [Public-key cryptography (Diffie-Hellman, RSA)](../cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes)_

## MUST read/watch

1. **Randomized Algorithms**. Motwani, Rajeev; Raghavan, Prabhakar, 1995. _Cambridge University Press_. `grad · textbook · textbook`
   The standard text on algorithms that use randomness, from primality testing to random walks.
2. ✅ **P = BPP if E requires exponential circuits: derandomizing the XOR lemma**. Impagliazzo, Russell; Wigderson, Avi, 1997. _Proceedings of the 29th ACM STOC_. `research · paper · milestone`. [DOI 10.1145/258533.258590](https://doi.org/10.1145/258533.258590)
   Shows that if some problems are truly hard, then every fast randomized algorithm can be made deterministic. It deepened the "hardness versus randomness" link cited in Wigderson's 2021 Abel and 2023 Turing awards.
3. ✅ **PRIMES is in P**. Agrawal, Manindra; Kayal, Neeraj; Saxena, Nitin, 2004. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2004.160.781](https://doi.org/10.4007/annals.2004.160.781)
   Gives the first fast, deterministic, always-correct test for whether a number is prime, answering an ancient question; Gödel Prize 2006. It showed that a problem thought to need randomness does not.

## SHOULD read/watch

1. ✅ **Probabilistic algorithm for testing primality**. Rabin, Michael O., 1980. _Journal of Number Theory_. `research · paper · origin`. [link](https://doi.org/10.1016/0022-314X%2880%2990084-0) · [DOI 10.1016/0022-314x(80)90084-0](https://doi.org/10.1016/0022-314x%2880%2990084-0)
   The Miller-Rabin test: flip coins to check primality with tiny error probability. It showed randomness as a practical computing resource and is still used to generate RSA keys.
2. ✅ **Riemann's hypothesis and tests for primality**. Miller, Gary L., 1976. _Journal of Computer and System Sciences_. `research · paper · origin`. [link](https://doi.org/10.1016/S0022-0000%2876%2980043-8) · [DOI 10.1016/s0022-0000(76)80043-8](https://doi.org/10.1016/s0022-0000%2876%2980043-8)
   A fast primality test that is correct if the generalised Riemann hypothesis holds; Rabin turned it into the randomized Miller-Rabin test.
3. 🔒 **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
4. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.
5. ✅ **Expander Graphs Overview || @ CMU || Lecture 16a of CS Theory Toolkit**. O'Donnell, Ryan, 2020. _Ryan O'Donnell (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=4mVRXBqOJIo)
   A lecture introducing expander graphs, sparse yet highly connected networks, their spectral definition and their uses in derandomization and error correction.
6. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
