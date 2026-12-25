# Channel capacity and the noisy-channel coding theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Channel capacity and the noisy-channel coding theorem

_Also known as:_ Shannon limit, Shannon-Hartley law

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1948 | Shannon, Claude E. |

**Origin work:** ✅ [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) (Shannon, 1948)

## What it is

Every noisy communication channel has a maximum rate, its capacity, below which information can be sent with as few errors as you like, and above which it cannot. Shannon proved this in 1948, a total surprise at the time.

## Why it matters in the big picture

It told engineers that reliable communication over noise is possible and exactly how fast; the half-century race to reach the 'Shannon limit' produced turbo, LDPC and polar codes now inside every phone.

## Builds on

- [Information theory](information-theory.md)
- [Law of large numbers](../classical-probability/law-of-large-numbers.md) _(Classical probability)_
- [Shannon entropy (information content)](shannon-entropy.md)
- [Source coding theorem and data compression](source-coding-theorem.md)

## Leads to

- [Error-correcting codes](../cryptography-and-coding/error-correcting-codes.md) _(Cryptography and error-correcting codes)_
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_

## MUST read/watch

1. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
2. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.
3. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.

## SHOULD read/watch

1. ✅ **Communication in the Presence of Noise**. Shannon, Claude E., 1949. _Proceedings of the IRE_. `research · paper · milestone`. [DOI 10.1109/jrproc.1949.232969](https://doi.org/10.1109/jrproc.1949.232969)
   Proves the sampling theorem and the capacity formula for a band-limited channel with Gaussian noise, the Shannon-Hartley law that sets the speed limit for every modem and phone link.
2. ✅ **Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels**. Arıkan, Erdal, 2009. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.2009.2021379](https://doi.org/10.1109/tit.2009.2021379)
   Polar codes: the first explicit codes provably reaching Shannon capacity with efficient decoding; adopted in the 5G standard (Shannon Award 2018).
3. ✅ **Error Correction for 5G Communication (LDPC codes)**. Art of the Problem, 2018. _Art of the Problem (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=RWUxtGh-guY)
   A popular explanation of low-density parity-check codes and how they get close to Shannon's channel capacity in modern phones.
4. **Noisy Channel Theorem | Information Theory | Episode 6**. Simon Oz, 2024. _YouTube_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=jO2NxbKeIfk)
   An intuitive explanation of Shannon's noisy-channel coding theorem: below capacity, errors can be made as rare as you like.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
