# Primality testing and integer factorisation

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Elementary number theory](README.md) › Primality testing and integer factorisation

_Also known as:_ Miller-Rabin test, AKS test, elliptic curve method

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★☆☆☆ | 1980 | Rabin, Michael O.; Agrawal, Manindra; Lenstra, Hendrik W.; Shor, Peter W. |

**Origin work:** ✅ [Probabilistic algorithm for testing primality](https://doi.org/10.1016/0022-314X%2880%2990084-0) (Rabin, 1980)

## What it is

Two computational questions: is a given large number prime, and if not, what are its prime factors? Testing primality turns out to be fast (Miller-Rabin in practice, AKS provably), while factoring very large numbers appears to be very hard for ordinary computers.

## Why it matters in the big picture

This gap between easy testing and hard factoring is what secures RSA. Shor showed a quantum computer would factor quickly, so the question ties number theory to computational complexity and quantum physics.

## Builds on

- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Fermat's little theorem and Euler's theorem](fermat-euler-theorem.md)

## Leads to

- [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md)
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_

## MUST read/watch

1. ✅ **Prime Numbers: A Computational Perspective**. Crandall, Richard; Pomerance, Carl, 2005. _Springer (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1007/0-387-28979-8](https://doi.org/10.1007/0-387-28979-8)
   The standard reference on algorithms for primes: primality tests (including AKS), factoring methods (quadratic and number field sieves, ECM) and their theory.
2. ✅ **PRIMES is in P**. Agrawal, Manindra; Kayal, Neeraj; Saxena, Nitin, 2004. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2004.160.781](https://doi.org/10.4007/annals.2004.160.781)
   Gives the first fast, deterministic, always-correct test for whether a number is prime, answering an ancient question; Gödel Prize 2006. It showed that a problem thought to need randomness does not.
3. ✅ **Probabilistic algorithm for testing primality**. Rabin, Michael O., 1980. _Journal of Number Theory_. `research · paper · origin`. [link](https://doi.org/10.1016/0022-314X%2880%2990084-0) · [DOI 10.1016/0022-314x(80)90084-0](https://doi.org/10.1016/0022-314x%2880%2990084-0)
   The Miller-Rabin test: flip coins to check primality with tiny error probability. It showed randomness as a practical computing resource and is still used to generate RSA keys.

## SHOULD read/watch

1. ✅ **Factoring Integers with Elliptic Curves**. Lenstra, Hendrik W., 1987. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1971363](https://doi.org/10.2307/1971363)
   Uses the group of points on random elliptic curves to factor large numbers: a striking practical use of abstract arithmetic geometry.
2. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
3. ✅ **An Introduction to Mathematical Cryptography**. Hoffstein, Jeffrey; Pipher, Jill; Silverman, Joseph H., 2008. _Springer, Undergraduate Texts in Mathematics_. `undergrad · textbook · textbook`. [DOI 10.1007/978-0-387-77993-5](https://doi.org/10.1007/978-0-387-77993-5)
   Undergraduate textbook covering Diffie-Hellman, RSA, factoring and primality algorithms, elliptic-curve and lattice-based cryptography.

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
