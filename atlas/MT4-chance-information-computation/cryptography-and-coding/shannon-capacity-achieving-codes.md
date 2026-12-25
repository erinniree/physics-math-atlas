# Capacity-approaching codes: LDPC, turbo and polar codes

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Cryptography and error-correcting codes](README.md) › Capacity-approaching codes: LDPC, turbo and polar codes

_Also known as:_ LDPC codes, turbo codes, polar codes, iterative decoding, belief propagation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1962 | Gallager, Robert; Berrou, Claude; Glavieux, Alain; MacKay, David; Arıkan, Erdal |

**Origin work:** ✅ [Low-density parity-check codes](https://doi.org/10.1109/TIT.1962.1057683) (Gallager, 1962)

## What it is

These are codes that transmit data at rates very close to the Shannon capacity, the theoretical maximum for a noisy channel. They are decoded by passing guesses back and forth along a sparse network until they agree.

## Why it matters in the big picture

Shannon proved in 1948 that such codes exist but gave no practical way to build them; for 45 years the gap stayed wide. Turbo codes (1993), rediscovered LDPC codes (Gallager 1962, MacKay and Neal 1996) and polar codes (Arıkan 2009) closed it, and they now carry Wi-Fi, 4G and 5G traffic and deep-space links, a link between graphs, probability and statistical physics.

## Builds on

- [Error-correcting codes](error-correcting-codes.md)
- [Graph theory and the Königsberg bridges](../graph-theory/graph-theory.md) _(Graph theory)_
- [Information theory](../information-theory/information-theory.md) _(Information theory)_

## Leads to

- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_

## MUST read/watch

1. ✅ **Low-density parity-check codes**. Gallager, Robert G., 1962. _IRE Transactions on Information Theory_. `research · paper · origin`. [DOI 10.1109/tit.1962.1057683](https://doi.org/10.1109/tit.1962.1057683)
   Introduces LDPC codes, defined by sparse networks of parity checks and decoded by passing messages. Forgotten for 30 years, they were rediscovered and now come close to Shannon's limit in Wi-Fi and 5G.
2. ✅ **Near Shannon limit error-correcting coding and decoding: Turbo-codes**. Berrou, Claude; Glavieux, Alain; Thitimajshima, Punya, 1993. _Proceedings of IEEE ICC 1993_. `research · paper · milestone`. [DOI 10.1109/icc.1993.397441](https://doi.org/10.1109/icc.1993.397441)
   Turbo codes were the first practical codes to come within a hair of Shannon's theoretical limit, using two simple codes that refine each other's guesses. They revived iterative decoding and LDPC codes.
3. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.

## SHOULD read/watch

1. ✅ **Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels**. Arıkan, Erdal, 2009. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.2009.2021379](https://doi.org/10.1109/tit.2009.2021379)
   Polar codes: the first explicit codes provably reaching Shannon capacity with efficient decoding; adopted in the 5G standard (Shannon Award 2018).
2. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
3. **Modern Coding Theory**. Richardson, Tom; Urbanke, Rüdiger, 2008. _Cambridge University Press_. `grad · textbook · textbook`
   The standard text on codes on graphs (LDPC, turbo) and their iterative decoding.
4. ✅ **Error Correction for 5G Communication (LDPC codes)**. Art of the Problem, 2018. _Art of the Problem (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=RWUxtGh-guY)
   A popular explanation of low-density parity-check codes and how they get close to Shannon's channel capacity in modern phones.
5. ✅ **Essential Coding Theory**. Guruswami, Venkatesan; Rudra, Atri; Sudan, Madhu, 2023. _free online book (University at Buffalo)_. `grad · textbook · textbook`. [link](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/)
   A free modern coding theory text written from the computer-science side, including list decoding and codes in complexity.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
