# The P versus NP problem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › The P versus NP problem

_Also known as:_ P = NP?, Clay Millennium Problem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| problem | open-problem | ★★★☆☆ | 1971 | Cook, Stephen; Levin, Leonid; Karp, Richard; Gödel, Kurt; Edmonds, Jack |

**Origin work:** ✅ [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) (Cook, 1971)

## What it is

P is the class of problems a computer can solve quickly; NP is the class whose proposed solutions can be checked quickly. The question is whether every problem whose answer is easy to check is also easy to solve.

## Why it matters in the big picture

Raised in Gödel's 1956 letter to von Neumann and formalised by Cook and Levin around 1971, it is a Clay Millennium Prize problem and arguably the central open question of computer science: a yes would break most cryptography and automate much of mathematical discovery. Barrier results (relativisation 1975, natural proofs 1994, algebrisation 2008) explain why known techniques cannot settle it.

## Builds on

- [Computational complexity theory](computational-complexity.md)
- [Network flows, matchings and the max-flow min-cut theorem](../graph-theory/network-flows-and-matching.md) _(Graph theory)_
- [NP-completeness and reductions](np-completeness.md)

## Leads to

- [Approximation algorithms and hardness of approximation](approximation-algorithms.md)
- [Public-key cryptography (Diffie-Hellman, RSA)](../cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes)_
- [The PCP theorem](pcp-theorem.md)

## MUST read/watch

1. ✅ **The complexity of theorem-proving procedures**. Cook, Stephen A., 1971. _Proceedings of the 3rd ACM Symposium on Theory of Computing (STOC)_. `research · paper · origin`. [DOI 10.1145/800157.805047](https://doi.org/10.1145/800157.805047)
   Shows that checking whether a logical formula can be made true (SAT) is as hard as every problem whose solutions are easy to check: the first NP-complete problem. It framed the P versus NP question and won Cook the 1982 Turing Award.
2. ✅ **The Golden Ticket: P, NP, and the Search for the Impossible**. Fortnow, Lance, 2013. _Princeton University Press_. `popular · popular-book · learning`
   A popular book imagining a world where P = NP and explaining in plain words why most experts believe it is not so.
3. ✅ **The P versus NP problem (Clay Millennium Prize official problem description)**. Cook, Stephen, 2000. _Clay Mathematics Institute_. `undergrad · problem-list · survey`. [link](https://www.claymath.org/millennium/p-vs-np/)
   Cook's official statement of the P vs NP Millennium Problem, with a US$1 million prize; a short, authoritative account of what is known and why it matters.

## SHOULD read/watch

1. ✅ **Paths, Trees, and Flowers**. Edmonds, Jack, 1965. _Canadian Journal of Mathematics_. `research · paper · origin`. [DOI 10.4153/cjm-1965-045-4](https://doi.org/10.4153/cjm-1965-045-4)
   Gives a fast algorithm for pairing up vertices in any network and argues that "good" algorithms are those running in polynomial time. This definition of efficiency became the class P.
2. ✅ **Relativizations of the P =? NP Question**. Baker, Theodore; Gill, John; Solovay, Robert, 1975. _SIAM Journal on Computing_. `research · paper · critique`. [DOI 10.1137/0204037](https://doi.org/10.1137/0204037)
   Shows that methods which work equally well with any "oracle" helper cannot settle P vs NP, since some oracles make P equal NP and others do not. The first barrier result.
3. ✅ **Natural Proofs**. Razborov, Alexander A.; Rudich, Steven, 1997. _Journal of Computer and System Sciences_. `research · paper · critique`. [DOI 10.1006/jcss.1997.1494](https://doi.org/10.1006/jcss.1997.1494)
   Shows that a broad family of proof techniques cannot separate P from NP if strong cryptography exists. One of three famous "barriers" explaining why P vs NP is so hard; Gödel Prize 2007.
4. ✅ **P =? NP**. Aaronson, Scott, 2016. _Open Problems in Mathematics (Springer)_. `grad · survey · survey`. [DOI 10.1007/978-3-319-32162-2_1](https://doi.org/10.1007/978-3-319-32162-2_1)
   A 120-page survey of what is known about P versus NP, the barriers, and the main approaches, written with unusual clarity.
5. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.
6. ✅ **Introduction to the Theory of Computation**. Sipser, Michael, 1996. _PWS Publishing; later Cengage_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontoth00sips) · ISBN [9780534947286](https://openlibrary.org/isbn/9780534947286)
   The most widely used undergraduate text on automata, Turing machines, decidability and complexity, famous for clear proof ideas before each proof.
7. ✅ **P vs. NP and the Computational Complexity Zoo**. hackerdashery, 2014. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=YX40hbAHx3s)
   A ten-minute animated explanation of P, NP and the complexity zoo, a good first exposure.
8. ✅ **PRIMES is in P**. Agrawal, Manindra; Kayal, Neeraj; Saxena, Nitin, 2004. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2004.160.781](https://doi.org/10.4007/annals.2004.160.781)
   Gives the first fast, deterministic, always-correct test for whether a number is prime, answering an ancient question; Gödel Prize 2006. It showed that a problem thought to need randomness does not.
9. **Computers and Intractability: A Guide to the Theory of NP-Completeness**. Garey, Michael R.; Johnson, David S., 1979. _W. H. Freeman_. `grad · textbook · textbook`
   The classic guide to proving problems NP-complete, with a catalogue of about 300 NP-complete problems still used as a reference.
10. 🔒 **Quantum Computing since Democritus**. Aaronson, Scott, 2013. _Cambridge University Press_. `undergrad · popular-book · learning`. [link](https://zbmath.org/?q=an:1353.68003) · ISBN [9780521199568](https://openlibrary.org/isbn/9780521199568)
   A witty, opinionated tour from logic and computability through complexity to quantum computing, grown from lecture notes that are free online.
11. ✅ **Universal sequential search problems**. Levin, Leonid A., 1973. _Problemy Peredachi Informatsii_. `research · paper · origin`. [link](https://www.mathnet.ru/eng/ppi914)
   Levin's independent discovery, in the Soviet Union, of NP-completeness for search problems, which is why the result is called the Cook-Levin theorem.
12. ✅ **Computational Complexity Theory (Stanford Encyclopedia of Philosophy)**. Dean, Walter, 2015. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/computational-complexity/)
   A careful, readable overview of complexity theory and its philosophical significance, including what P vs NP means for the nature of mathematical knowledge.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
