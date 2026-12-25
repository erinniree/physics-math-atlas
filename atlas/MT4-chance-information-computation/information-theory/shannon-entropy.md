# Shannon entropy (information content)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Shannon entropy (information content)

_Also known as:_ entropy of a source, bit, surprisal

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1948 | Shannon, Claude E.; Hartley, Ralph V. L. |

**Origin work:** ✅ [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) (Shannon, 1948)

## What it is

A measure of the average uncertainty, or surprise, in a random message: the average number of yes/no questions (bits) needed to pin down the outcome. A fair coin carries one bit; a predictable source carries less.

## Why it matters in the big picture

Shannon's entropy has the same formula as Boltzmann and Gibbs's entropy in physics, a deep link that Jaynes and Landauer turned into the idea that information is physical. It is the yardstick for compression, cryptography and learning.

## Builds on

- [Classical probability (counting equally likely cases)](../classical-probability/classical-probability-foundations.md) _(Classical probability)_
- [Expected value](../classical-probability/expected-value.md) _(Classical probability)_
- [Information theory](information-theory.md)

## Leads to

- [Channel capacity and the noisy-channel coding theorem](channel-capacity.md)
- [Entropy](../../MT6-energy-heat-many-bodies/thermodynamics/entropy.md) _(Thermodynamics, Energy, heat and many bodies)_
- [Kolmogorov complexity (algorithmic information)](kolmogorov-complexity.md)
- [Maximum entropy principle](maximum-entropy-principle.md)
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_
- [Relative entropy (Kullback-Leibler divergence)](kl-divergence-relative-entropy.md)
- [Source coding theorem and data compression](source-coding-theorem.md)

## MUST read/watch

1. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
2. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.

## SHOULD read/watch

1. ✅ **Transmission of Information**. Hartley, Ralph V. L., 1928. _Bell System Technical Journal_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1928.tb01236.x](https://doi.org/10.1002/j.1538-7305.1928.tb01236.x)
   Proposes measuring information by the logarithm of the number of possible messages, the direct precursor of Shannon's entropy.
2. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
3. ✅ **Information Theory and Statistical Mechanics**. Jaynes, Edwin T., 1957. _Physical Review_. `research · paper · origin`. [DOI 10.1103/physrev.106.620](https://doi.org/10.1103/physrev.106.620)
   Jaynes argues that statistical mechanics is just inference: pick the probability distribution with maximum Shannon entropy given what you know. It bridges information theory and physics.
4. ✅ **Irreversibility and Heat Generation in the Computing Process**. Landauer, Rolf, 1961. _IBM Journal of Research and Development_. `research · paper · origin`. [DOI 10.1147/rd.53.0183](https://doi.org/10.1147/rd.53.0183)
   Landauer's principle: erasing one bit of information must release a minimum amount of heat. 'Information is physical' links Shannon entropy to thermodynamic entropy.
5. **The Information: A History, a Theory, a Flood**. Gleick, James, 2011. _Pantheon Books_. `popular · popular-book · learning`. ISBN [9780375423727](https://openlibrary.org/isbn/9780375423727)
   A prize-winning popular history of information, from talking drums and Babbage to Shannon, Kolmogorov complexity, genes and quantum information; the best big-picture read on the subject.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
