# Information theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Information theory

_Also known as:_ mathematical theory of communication

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★★☆☆☆ | 1948 | Shannon, Claude E.; Hartley, Ralph V. L.; Nyquist, Harry; Wiener, Norbert |

**Origin work:** ✅ [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) (Shannon, 1948)

## What it is

The mathematical study of how information can be measured, compressed, transmitted and protected against noise. Claude Shannon founded it in a single 1948 paper.

## Why it matters in the big picture

It is the theory behind the digital age (phones, internet, storage) and gives a universal currency, the bit, that now appears in physics (thermodynamics, black holes, quantum information), biology, statistics and machine learning.

## Builds on

- [Boltzmann entropy S = k log W](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/boltzmann-entropy.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Computability theory](../../MT1-number-structure-proof/computability-and-type-theory/computability.md) _(Computability and type theory, Number, structure and proof)_
- [Entropy](../../MT6-energy-heat-many-bodies/thermodynamics/entropy.md) _(Thermodynamics, Energy, heat and many bodies)_
- [Expected value](../classical-probability/expected-value.md) _(Classical probability)_
- [Logarithms](../../MT0-origins/premodern-mathematics/logarithms.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Maxwell's demon](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/maxwell-demon.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](../../MT1-number-structure-proof/elementary-number-theory/public-key-cryptography-rsa.md) _(Elementary number theory, Number, structure and proof)_
- [Sphere packing and the Kepler conjecture](../../MT2-space-shape/classical-geometry/sphere-packing.md) _(Classical geometry, Space and shape)_
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_

## Leads to

- [Capacity-approaching codes: LDPC, turbo and polar codes](../cryptography-and-coding/shannon-capacity-achieving-codes.md) _(Cryptography and error-correcting codes)_
- [Channel capacity and the noisy-channel coding theorem](channel-capacity.md)
- [Computational complexity theory](../algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity)_
- [Error-correcting codes](../cryptography-and-coding/error-correcting-codes.md) _(Cryptography and error-correcting codes)_
- [Kolmogorov-Sinai entropy](../../MT3-change-continuity/ergodic-theory/kolmogorov-sinai-entropy.md) _(Ergodic theory, Change and continuity)_
- [Landauer's principle](../../MT6-energy-heat-many-bodies/nonequilibrium-and-complex-systems/landauer-principle.md) _(Non-equilibrium and complex systems, Energy, heat and many bodies)_
- [Maximum entropy principle](maximum-entropy-principle.md)
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_
- [Shannon entropy (information content)](shannon-entropy.md)
- [Source coding theorem and data compression](source-coding-theorem.md)

## MUST read/watch

1. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
2. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.
3. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.

## SHOULD read/watch

1. ✅ **Transmission of Information**. Hartley, Ralph V. L., 1928. _Bell System Technical Journal_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1928.tb01236.x](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x)
   Proposes measuring information by the logarithm of the number of possible messages, the direct precursor of Shannon's entropy.
2. ✅ **Communication in the Presence of Noise**. Shannon, Claude E., 1949. _Proceedings of the IRE_. `research · paper · milestone`. [DOI 10.1109/jrproc.1949.232969](https://doi.org/10.1109/jrproc.1949.232969)
   Proves the sampling theorem and the capacity formula for a band-limited channel with Gaussian noise, the Shannon-Hartley law that sets the speed limit for every modem and phone link.
3. ✅ **Communication Theory of Secrecy Systems**. Shannon, Claude E., 1949. _Bell System Technical Journal_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1949.tb00928.x](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x)
   Brings information theory to cryptography and proves that the one-time pad is perfectly secret, founding mathematical cryptography.
4. ✅ **Irreversibility and Heat Generation in the Computing Process**. Landauer, Rolf, 1961. _IBM Journal of Research and Development_. `research · paper · origin`. [DOI 10.1147/rd.53.0183](https://doi.org/10.1147/rd.53.0183)
   Landauer's principle: erasing one bit of information must release a minimum amount of heat. 'Information is physical' links Shannon entropy to thermodynamic entropy.
5. **The Information: A History, a Theory, a Flood**. Gleick, James, 2011. _Pantheon Books_. `popular · popular-book · learning`. ISBN [9780375423727](https://openlibrary.org/isbn/9780375423727)
   A prize-winning popular history of information, from talking drums and Babbage to Shannon, Kolmogorov complexity, genes and quantum information; the best big-picture read on the subject.
6. **A Mind at Play: How Claude Shannon Invented the Information Age**. Soni, Jimmy; Goodman, Rob, 2017. _Simon & Schuster_. `popular · popular-book · learning`. ISBN [9781476766683](https://openlibrary.org/isbn/9781476766683)
   A readable biography of Claude Shannon that explains how his 1948 theory came about and why it mattered.
7. ✅ **In Pursuit of the Unknown: 17 Equations That Changed the World**. Stewart, Ian, 2012. _Basic Books / Profile_. `popular · popular-book · learning`. [link](https://archive.org/details/inpursuitofunkno0000stew) · ISBN [9780465029730](https://openlibrary.org/isbn/9780465029730)
   Seventeen equations, from Pythagoras to Black-Scholes, each explained with its history and its consequences: a compact map of how mathematics shaped physics and society.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
