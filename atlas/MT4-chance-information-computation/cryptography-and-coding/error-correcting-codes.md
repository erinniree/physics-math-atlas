# Error-correcting codes

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Cryptography and error-correcting codes](README.md) › Error-correcting codes

_Also known as:_ coding theory, Hamming codes, Reed-Solomon codes, Golay code, linear codes, LDPC codes, polar codes

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★★★☆☆ | 1950 | Hamming, Richard; Golay, Marcel; Reed, Irving; Solomon, Gustave; MacWilliams, Jessie; Sloane, Neil; Hamming, Richard W.; Gallager, Robert G.; Arıkan, Erdal |

**Origin work:** ✅ [Error Detecting and Error Correcting Codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) (Hamming, 1950)

## What it is

An error-correcting code adds carefully designed redundancy to a message so that the receiver can detect and fix errors caused by noise. Hamming codes fix single flipped bits; Reed-Solomon codes fix bursts of errors using polynomials over finite fields.

## Why it matters in the big picture

Hamming (1950), Golay (1949) and Reed-Solomon (1960) answered Shannon's 1948 promise that reliable communication over noisy channels is possible. Codes protect everything from QR codes and CDs to spacecraft and computer memory, and they later became tools in complexity theory (PCP theorem) and in quantum error correction.

## Builds on

- [Channel capacity and the noisy-channel coding theorem](../information-theory/channel-capacity.md) _(Information theory)_
- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Information theory](../information-theory/information-theory.md) _(Information theory)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Rings and fields](../../MT1-number-structure-proof/rings-fields-modules/rings-and-fields.md) _(Rings, fields and modules, Number, structure and proof)_

## Leads to

- [Capacity-approaching codes: LDPC, turbo and polar codes](shannon-capacity-achieving-codes.md)
- [Expander graphs](../graph-theory/expander-graphs.md) _(Graph theory)_
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_
- [The PCP theorem](../algorithms-and-complexity/pcp-theorem.md) _(Algorithms and computational complexity)_

## MUST read/watch

1. ✅ **Error Detecting and Error Correcting Codes**. Hamming, Richard W., 1950. _Bell System Technical Journal_. `research · paper · origin`. [DOI 10.1002/j.1538-7305.1950.tb00463.x](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x)
   Invents codes that add a few check bits so a computer can detect and fix a flipped bit automatically. It began coding theory, the mathematics of reliable communication over noisy channels.
2. ✅ **Polynomial Codes Over Certain Finite Fields**. Reed, Irving S.; Solomon, Gustave, 1960. _Journal of the Society for Industrial and Applied Mathematics_. `research · paper · origin`. [DOI 10.1137/0108018](https://doi.org/10.1137/0108018)
   Introduces Reed-Solomon codes, built from polynomials over finite fields, that can repair bursts of errors. They protect CDs, DVDs, QR codes and deep-space signals.
3. **The Theory of Error-Correcting Codes**. MacWilliams, F. Jessie; Sloane, Neil J. A., 1977. _North-Holland_. `grad · textbook · textbook`
   The classic encyclopaedic reference of algebraic coding theory.
4. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.

## SHOULD read/watch

1. ⚠️ **Notes on digital coding**. Golay, Marcel J. E., 1949. _Proceedings of the IRE (Correspondence)_. `research · paper · origin`. [DOI 10.1109/jrproc.1949.233620](https://doi.org/10.1109/jrproc.1949.233620)
   A half-page note introducing the perfect Golay codes, later used on the Voyager probes and tied to remarkable symmetric structures (the Leech lattice, sporadic groups).
2. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
3. ✅ **Essential Coding Theory**. Guruswami, Venkatesan; Rudra, Atri; Sudan, Madhu, 2023. _free online book (University at Buffalo)_. `grad · textbook · textbook`. [link](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/)
   A free modern coding theory text written from the computer-science side, including list decoding and codes in complexity.
4. ✅ **But what are Hamming codes? The origin of error correction**. 3Blue1Brown (Sanderson, Grant), 2020. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=X8jsijhllIA)
   A clear animated explanation of how Hamming codes locate and fix a flipped bit, with the history behind them.
5. ✅ **Low-density parity-check codes**. Gallager, Robert G., 1962. _IRE Transactions on Information Theory_. `research · paper · origin`. [DOI 10.1109/tit.1962.1057683](https://doi.org/10.1109/tit.1962.1057683)
   Introduces LDPC codes, defined by sparse networks of parity checks and decoded by passing messages. Forgotten for 30 years, they were rediscovered and now come close to Shannon's limit in Wi-Fi and 5G.
6. ✅ **Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels**. Arıkan, Erdal, 2009. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.2009.2021379](https://doi.org/10.1109/tit.2009.2021379)
   Polar codes: the first explicit codes provably reaching Shannon capacity with efficient decoding; adopted in the 5G standard (Shannon Award 2018).
7. **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.
8. **A Course in Combinatorics**. van Lint, J. H.; Wilson, R. M., 1992. _Cambridge University Press_. `undergrad · textbook · textbook`
   A broad, rigorous one-volume survey of combinatorics, from graphs and designs to codes and partitions.

---

_Filed by: m07-probability-statistics-information, m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
