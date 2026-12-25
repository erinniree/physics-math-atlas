# Lattice-based and post-quantum cryptography

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Cryptography and error-correcting codes](README.md) › Lattice-based and post-quantum cryptography

_Also known as:_ learning with errors, LWE, fully homomorphic encryption, post-quantum cryptography

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 2005 | Lenstra, Arjen; Lenstra, Hendrik; Lovász, László; Ajtai, Miklós; Regev, Oded; Gentry, Craig |

**Origin work:** ✅ [On lattices, learning with errors, random linear codes, and cryptography](https://doi.org/10.1145/1060590.1060603) (Regev, 2005)

## What it is

Lattice cryptography hides secrets in high-dimensional grids of points, relying on the difficulty of finding short vectors or of solving noisy linear equations (Learning With Errors). No quantum algorithm is known that breaks these problems.

## Why it matters in the big picture

The LLL algorithm (1982) first showed lattices could break codes; Ajtai (1996) and Regev (2005) turned them into codes with proofs of security. Lattices power fully homomorphic encryption (Gentry 2009), which allows computing on encrypted data, and the post-quantum standards that NIST published in 2024 to replace RSA before quantum computers arrive.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Public-key cryptography (Diffie-Hellman, RSA)](public-key-cryptography.md)
- [Quantum computing and quantum complexity](../algorithms-and-complexity/quantum-complexity.md) _(Algorithms and computational complexity)_

## Leads to

_Nothing listed yet._

## MUST read/watch

1. ✅ **On lattices, learning with errors, random linear codes, and cryptography**. Regev, Oded, 2005. _Proceedings of the 37th ACM STOC_. `research · paper · origin`. [DOI 10.1145/1060590.1060603](https://doi.org/10.1145/1060590.1060603)
   Introduces the Learning With Errors problem, whose hardness rests on lattice problems that seem hard even for quantum computers. It underpins the post-quantum encryption standards NIST adopted in 2024 (Gödel Prize 2018).
2. ✅ **FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard**. National Institute of Standards and Technology, 2024. _NIST_. `grad · survey · milestone`. [DOI 10.6028/nist.fips.203](https://doi.org/10.6028/nist.fips.203)
   The US post-quantum encryption standard (ML-KEM, from the Kyber scheme) built on lattice problems; it marks the start of the world-wide migration away from RSA and elliptic curves.

## SHOULD read/watch

1. ✅ **Factoring polynomials with rational coefficients**. Lenstra, Arjen K.; Lenstra, Hendrik W.; Lovász, László, 1982. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01457454](https://doi.org/10.1007/bf01457454)
   The LLL algorithm finds short vectors in lattices, breaking several early cryptosystems and later becoming the basic tool of lattice cryptography.
2. ✅ **Fully homomorphic encryption using ideal lattices**. Gentry, Craig, 2009. _Proceedings of the 41st ACM STOC_. `research · paper · milestone`. [DOI 10.1145/1536414.1536440](https://doi.org/10.1145/1536414.1536440)
   The first scheme that lets anyone compute on encrypted data without decrypting it, solving a problem open since 1978.
3. ✅ **Introduction to Modern Cryptography**. Katz, Jonathan; Lindell, Yehuda, 2007. _Chapman and Hall/CRC_. `undergrad · textbook · textbook`
   The standard textbook of cryptography as a rigorous science, with precise definitions and proofs of security (3rd ed. 2020 includes post-quantum topics).

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
