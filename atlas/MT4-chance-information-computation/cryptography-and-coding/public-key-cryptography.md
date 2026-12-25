# Public-key cryptography (Diffie-Hellman, RSA)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Cryptography and error-correcting codes](README.md) › Public-key cryptography (Diffie-Hellman, RSA)

_Also known as:_ asymmetric encryption, digital signatures, RSA, Diffie-Hellman key exchange, elliptic-curve cryptography

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★☆☆☆ | 1976 | Diffie, Whitfield; Hellman, Martin; Merkle, Ralph; Rivest, Ronald; Shamir, Adi; Adleman, Leonard; Ellis, James; Cocks, Clifford |

**Origin work:** ✅ [New directions in cryptography](https://doi.org/10.1109/TIT.1976.1055638) (Diffie and Hellman, 1976)

## What it is

In public-key cryptography everyone has a public key that anyone may use to lock a message and a private key that only its owner can use to unlock it. Security rests on mathematical problems believed hard, such as factoring large numbers (RSA) or discrete logarithms (Diffie-Hellman).

## Why it matters in the big picture

Diffie and Hellman (1976) and Rivest, Shamir and Adleman (1977) solved the ancient key-distribution problem, making online banking, shopping and secure messaging possible (Turing Awards 2002 and 2015). It turned number theory, once the purest of mathematics, into infrastructure, and tied security to complexity theory: Shor's quantum algorithm would break it.

## Builds on

- [Computational complexity theory](../algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity)_
- [Interactive proofs and zero-knowledge](../algorithms-and-complexity/interactive-proofs-zero-knowledge.md) _(Algorithms and computational complexity)_
- [Modular arithmetic (congruences)](../../MT1-number-structure-proof/elementary-number-theory/modular-arithmetic.md) _(Elementary number theory, Number, structure and proof)_
- [Prime numbers and their infinitude](../../MT1-number-structure-proof/elementary-number-theory/prime-numbers.md) _(Elementary number theory, Number, structure and proof)_
- [Randomized algorithms and derandomization](../algorithms-and-complexity/randomness-and-derandomization.md) _(Algorithms and computational complexity)_
- [The P versus NP problem](../algorithms-and-complexity/p-vs-np.md) _(Algorithms and computational complexity)_

## Leads to

- [Interactive proofs and zero-knowledge](../algorithms-and-complexity/interactive-proofs-zero-knowledge.md) _(Algorithms and computational complexity)_
- [Lattice-based and post-quantum cryptography](lattice-cryptography.md)

## MUST read/watch

1. ✅ **New directions in cryptography**. Diffie, Whitfield; Hellman, Martin E., 1976. _IEEE Transactions on Information Theory_. `research · paper · origin`. [DOI 10.1109/tit.1976.1055638](https://doi.org/10.1109/tit.1976.1055638)
   Shows how two strangers can agree on a secret key over a public channel, and proposes public-key cryptography and digital signatures. It is the foundation of secure internet communication; Turing Award 2015.
2. ✅ **A method for obtaining digital signatures and public-key cryptosystems**. Rivest, Ronald L.; Shamir, Adi; Adleman, Leonard, 1978. _Communications of the ACM_. `undergrad · paper · origin`. [DOI 10.1145/359340.359342](https://doi.org/10.1145/359340.359342)
   The RSA system: security rests on the fact that multiplying two big primes is easy but factoring the product is hard. Turned pure number theory (Fermat-Euler theorem) into the backbone of internet security; Turing Award 2002.
3. ✅ **Introduction to Modern Cryptography**. Katz, Jonathan; Lindell, Yehuda, 2007. _Chapman and Hall/CRC_. `undergrad · textbook · textbook`
   The standard textbook of cryptography as a rigorous science, with precise definitions and proofs of security (3rd ed. 2020 includes post-quantum topics).

## SHOULD read/watch

1. ✅ **Probabilistic encryption**. Goldwasser, Shafi; Micali, Silvio, 1984. _Journal of Computer and System Sciences_. `research · paper · origin`. [link](https://doi.org/10.1016/0022-0000%2884%2990070-9) · [DOI 10.1016/0022-0000(84)90070-9](https://doi.org/10.1016/0022-0000%2884%2990070-9)
   Gives the first precise definition of what it means for encryption to be secure ("semantic security") and achieves it with randomness. It made cryptography a rigorous science; Turing Award 2012.
2. ✅ **Elliptic Curve Cryptosystems**. Koblitz, Neal, 1987. _Mathematics of Computation_. `undergrad · paper · origin`. [DOI 10.1090/s0025-5718-1987-0866109-5](https://doi.org/10.1090/s0025-5718-1987-0866109-5)
   Proposes (independently of Victor Miller) building cryptography on the group of points of an elliptic curve over a finite field; elliptic-curve cryptography now secures most web traffic.
3. **The Code Book**. Singh, Simon, 1999. _Fourth Estate / Doubleday_. `popular · popular-book · learning`
   Popular history of secret codes culminating in the invention of public-key cryptography and RSA, with clear explanations of the number theory used.
4. **Foundations of Cryptography (2 vols)**. Goldreich, Oded, 2001. _Cambridge University Press_. `research · textbook · textbook`
   The definitive theoretical treatment of pseudorandomness, zero knowledge and secure protocols.
5. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
