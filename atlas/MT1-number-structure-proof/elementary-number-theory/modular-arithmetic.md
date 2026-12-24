# Modular arithmetic (congruences)

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Elementary number theory](README.md) › Modular arithmetic (congruences)

_Also known as:_ clock arithmetic, congruences

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★☆☆☆☆ | 1801 | Gauss, Carl Friedrich |

**Origin work:** ✅ [Disquisitiones Arithmeticae](https://archive.org/details/disquisitionesa00gaus) (Gauss, 1801)

## What it is

Arithmetic where you only keep the remainder after dividing by a fixed number n, as on a clock face where 9 + 5 = 2 (mod 12). Gauss introduced the notation a ≡ b (mod n) and turned it into a systematic tool.

## Why it matters in the big picture

Congruences let you reason about huge or infinite questions by checking finitely many remainders, and they are the language of all later number theory. They also power modern cryptography and error-checking codes, and lead directly to finite groups and fields in algebra.

## Builds on

- [Chinese remainder theorem](../../MT0-origins/premodern-mathematics/chinese-remainder-theorem.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Euclid's theorem: there are infinitely many primes](../../MT0-origins/premodern-mathematics/euclid-infinitude-of-primes.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Euclidean algorithm](../../MT0-origins/premodern-mathematics/euclidean-algorithm.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Fermat's number theory](../../MT0-origins/premodern-mathematics/fermat-number-theory.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Kuttaka: solving linear equations in whole numbers](../../MT0-origins/premodern-mathematics/kuttaka-linear-indeterminate.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Prime numbers and their infinitude](prime-numbers.md)

## Leads to

- [Classical probability (counting equally likely cases)](../../MT4-chance-information-computation/classical-probability/classical-probability-foundations.md) _(Classical probability, Chance, information and computation)_
- [Diophantine equations](diophantine-equations.md)
- [Dirichlet's theorem on primes in arithmetic progressions and L-functions](../analytic-number-theory/dirichlet-primes-in-progressions.md) _(Analytic number theory)_
- [Fermat's little theorem and Euler's theorem](fermat-euler-theorem.md)
- [Group theory](../groups-and-symmetry/group-theory.md) _(Groups and symmetry)_
- [Landau's problems on primes](../../MT9-big-picture/open-problems/landau-problems.md) _(Open problems that defined eras, The big picture: unifications, open problems and method)_
- [Langlands programme as a grand unified theory of mathematics](../../MT9-big-picture/unifications/langlands-programme-as-unification.md) _(The great unifications, The big picture: unifications, open problems and method)_
- [p-adic numbers](../algebraic-number-theory/p-adic-numbers.md) _(Algebraic number theory)_
- [Public-key cryptography (Diffie-Hellman, RSA)](../../MT4-chance-information-computation/cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes, Chance, information and computation)_
- [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md)
- [Quadratic reciprocity](quadratic-reciprocity.md)
- [Rings and fields](../rings-fields-modules/rings-and-fields.md) _(Rings, fields and modules)_
- [Shor's algorithm](../../MT7-quantum-world/quantum-information-and-computation/shor-algorithm.md) _(Quantum information and computing, The quantum world)_
- [Sums of two and four squares](sums-of-squares.md)
- [Weil conjectures](../../MT2-space-shape/schemes-and-sheaves/weil-conjectures.md) _(Schemes, sheaves and Grothendieck's revolution, Space and shape)_

## MUST read/watch

1. ✅ **Disquisitiones Arithmeticae**. Gauss, Carl Friedrich, 1801. _Leipzig: Fleischer (English translation by A. A. Clarke, Springer 1986)_. `undergrad · historical-text · origin`. [link](https://archive.org/details/disquisitionesa00gaus) · ISBN [9780387962542](https://openlibrary.org/isbn/9780387962542)
   The book that founded number theory as a systematic discipline: congruence notation, the first proof of quadratic reciprocity, the theory of binary quadratic forms, and constructible polygons.
2. ✅ **A Classical Introduction to Modern Number Theory**. Ireland, Kenneth; Rosen, Michael, 1990. _Springer, Graduate Texts in Mathematics 84 (2nd ed.)_. `undergrad · textbook · textbook`. [DOI 10.1007/978-1-4757-2103-4](https://doi.org/10.1007/978-1-4757-2103-4)
   The standard bridge from elementary number theory (congruences, reciprocity) to modern ideas (Gauss and Jacobi sums, zeta functions of curves over finite fields, elliptic curves); much loved for its historical sense.

## SHOULD read/watch

1. ✅ **An Introduction to the Theory of Numbers**. Hardy, G. H.; Wright, E. M., 2008. _Oxford University Press (6th ed., revised by D. R. Heath-Brown and J. H. Silverman; 1st ed. 1938)_. `undergrad · textbook · textbook`. [link](https://india.oup.com/product/an-introduction-to-the-theory-of-numbers-sixth-edition-9780199219865) · ISBN [9780199219865](https://openlibrary.org/isbn/9780199219865)
   The classic tour of elementary and analytic number theory since 1938: primes, congruences, continued fractions, partitions, transcendence; the 6th edition adds elliptic curves.
2. **Number Theory Revealed: A Masterclass**. Granville, Andrew, 2019. _American Mathematical Society_. `undergrad · textbook · textbook`
   A modern undergraduate textbook by a leading analytic number theorist that links elementary topics to current research themes.
3. **Fermat's Enigma (UK: Fermat's Last Theorem)**. Singh, Simon, 1997. _Walker (US) / Fourth Estate (UK)_. `popular · popular-book · learning`. ISBN [9780802713315](https://openlibrary.org/isbn/9780802713315)
   Best-selling story of the 358-year quest from Fermat's margin note to Wiles's proof, explaining modularity and the Frey-Ribet link in plain language.
4. **The Man Who Knew Infinity: A Life of the Genius Ramanujan**. Kanigel, Robert, 1991. _Charles Scribner's Sons_. `popular · popular-book · learning`
   Biography of Ramanujan and his collaboration with Hardy, conveying partitions, modular forms and the culture of Cambridge mathematics.
5. ✅ **A method for obtaining digital signatures and public-key cryptosystems**. Rivest, Ronald L.; Shamir, Adi; Adleman, Leonard, 1978. _Communications of the ACM_. `undergrad · paper · origin`. [DOI 10.1145/359340.359342](https://doi.org/10.1145/359340.359342)
   The RSA system: security rests on the fact that multiplying two big primes is easy but factoring the product is hard. Turned pure number theory (Fermat-Euler theorem) into the backbone of internet security; Turing Award 2002.
6. ✅ **6.042J Mathematics for Computer Science (Fall 2010)**. Leighton, Tom; Dijk, Marten van, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/)
   An introduction to proofs, counting, number theory, graphs and discrete probability, with a free textbook. A friendly route into proof-based mathematics for people coming from computing.
7. ✅ **Numberphile (YouTube channel)**. Haran, Brady, 2011. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/@numberphile)
   Brady Haran's interviews with mathematicians on numbers, primes and famous problems; a gateway to the culture of mathematics.

<details><summary>Also worth a look (COULD)</summary>

- 🔗 **Richard E. Borcherds (YouTube channel: lecture courses in algebra, number theory, Lie groups)**. Borcherds, Richard E., 2020. _YouTube_. `grad · video · learning`. [link](https://www.youtube.com/@richarde.borcherds7998)

</details>

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
