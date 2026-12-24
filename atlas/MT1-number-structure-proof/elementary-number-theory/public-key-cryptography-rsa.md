# Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Elementary number theory](README.md) › Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)

_Also known as:_ RSA, Diffie-Hellman, ECC

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★☆☆☆ | 1976 | Diffie, Whitfield; Hellman, Martin E.; Rivest, Ronald L.; Shamir, Adi; Adleman, Leonard; Koblitz, Neal |

**Origin work:** ✅ [New directions in cryptography](https://doi.org/10.1109/TIT.1976.1055638) (Diffie and Hellman, 1976)

## What it is

Encryption where anyone can lock a message with a public key but only the owner of a secret key can unlock it. RSA relies on how hard it is to factor a product of two large primes; Diffie-Hellman and elliptic-curve cryptography rely on how hard it is to undo exponentiation in a finite group.

## Why it matters in the big picture

It turned number theory, long praised by Hardy as useless, into the foundation of internet security, banking and digital signatures. It also explains why the search for quantum computers and 'post-quantum' cryptography matters so much today.

## Builds on

- [Elliptic curves and the Mordell-Weil theorem](../arithmetic-geometry-and-langlands/elliptic-curves.md) _(Arithmetic geometry and the Langlands programme)_
- [Fermat's little theorem and Euler's theorem](fermat-euler-theorem.md)
- [Modular arithmetic (congruences)](modular-arithmetic.md)
- [Primality testing and integer factorisation](primality-testing-and-factoring.md)

## Leads to

- [Information theory](../../MT4-chance-information-computation/information-theory/information-theory.md) _(Information theory, Chance, information and computation)_
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_

## MUST read/watch

1. ✅ **A method for obtaining digital signatures and public-key cryptosystems**. Rivest, Ronald L.; Shamir, Adi; Adleman, Leonard, 1978. _Communications of the ACM_. `undergrad · paper · origin`. [DOI 10.1145/359340.359342](https://doi.org/10.1145/359340.359342)
   The RSA system: security rests on the fact that multiplying two big primes is easy but factoring the product is hard. Turned pure number theory (Fermat-Euler theorem) into the backbone of internet security; Turing Award 2002.
2. ✅ **New directions in cryptography**. Diffie, Whitfield; Hellman, Martin E., 1976. _IEEE Transactions on Information Theory_. `research · paper · origin`. [DOI 10.1109/tit.1976.1055638](https://doi.org/10.1109/tit.1976.1055638)
   Shows how two strangers can agree on a secret key over a public channel, and proposes public-key cryptography and digital signatures. It is the foundation of secure internet communication; Turing Award 2015.
3. ✅ **An Introduction to Mathematical Cryptography**. Hoffstein, Jeffrey; Pipher, Jill; Silverman, Joseph H., 2008. _Springer, Undergraduate Texts in Mathematics_. `undergrad · textbook · textbook`. [DOI 10.1007/978-0-387-77993-5](https://doi.org/10.1007/978-0-387-77993-5)
   Undergraduate textbook covering Diffie-Hellman, RSA, factoring and primality algorithms, elliptic-curve and lattice-based cryptography.

## SHOULD read/watch

1. ✅ **Elliptic Curve Cryptosystems**. Koblitz, Neal, 1987. _Mathematics of Computation_. `undergrad · paper · origin`. [DOI 10.1090/s0025-5718-1987-0866109-5](https://doi.org/10.1090/s0025-5718-1987-0866109-5)
   Proposes (independently of Victor Miller) building cryptography on the group of points of an elliptic curve over a finite field; elliptic-curve cryptography now secures most web traffic.
2. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
3. **The Code Book**. Singh, Simon, 1999. _Fourth Estate / Doubleday_. `popular · popular-book · learning`
   Popular history of secret codes culminating in the invention of public-key cryptography and RSA, with clear explanations of the number theory used.

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
