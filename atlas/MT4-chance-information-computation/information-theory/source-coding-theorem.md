# Source coding theorem and data compression

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Information theory](README.md) › Source coding theorem and data compression

_Also known as:_ noiseless coding theorem, Huffman coding, Lempel-Ziv compression

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1948 | Shannon, Claude E.; Huffman, David A.; Ziv, Jacob; Lempel, Abraham |

**Origin work:** ✅ [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) (Shannon, 1948)

## What it is

Shannon proved that data can be compressed, on average, down to its entropy and no further without losing information. Huffman (1952) and Lempel-Ziv (1977) gave practical methods that reach this limit.

## Why it matters in the big picture

This sets the fundamental limit for every compressed file, image and video. Its insight, that predictable data can be described more briefly, also underlies Kolmogorov complexity and modern language models.

## Builds on

- [Information theory](information-theory.md)
- [Shannon entropy (information content)](shannon-entropy.md)

## Leads to

- [Channel capacity and the noisy-channel coding theorem](channel-capacity.md)
- [Kolmogorov complexity (algorithmic information)](kolmogorov-complexity.md)

## MUST read/watch

1. ✅ **A Mathematical Theory of Communication**. Shannon, Claude E., 1948. _Bell System Technical Journal_. `undergrad · paper · origin`. [DOI 10.1002/j.1538-7305.1948.tb01338.x](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
   Founded information theory: it defines information as reduction of uncertainty, measures it in bits (entropy), and proves that data can be compressed down to its entropy and sent reliably over a noisy channel at any rate below its capacity. Almost all of digital communication rests on it.
2. ✅ **Elements of Information Theory**. Cover, Thomas M.; Thomas, Joy A., 1991. _Wiley_. `grad · textbook · textbook`. [link](https://archive.org/details/elementsofinform0000cove) · ISBN [9780471062592](https://openlibrary.org/isbn/9780471062592)
   The standard textbook of information theory: entropy, data compression, channel capacity, rate-distortion, network information theory and links to statistics and gambling.

## SHOULD read/watch

1. ✅ **A Method for the Construction of Minimum-Redundancy Codes**. Huffman, David A., 1952. _Proceedings of the IRE_. `undergrad · paper · milestone`. [DOI 10.1109/jrproc.1952.273898](https://doi.org/10.1109/jrproc.1952.273898)
   Gives a simple optimal way to build a prefix code from symbol frequencies (Huffman coding); still used inside ZIP, JPEG and MP3.
2. ✅ **A universal algorithm for sequential data compression**. Ziv, Jacob; Lempel, Abraham, 1977. _IEEE Transactions on Information Theory_. `research · paper · milestone`. [DOI 10.1109/tit.1977.1055714](https://doi.org/10.1109/tit.1977.1055714)
   The LZ77 algorithm compresses data without knowing its statistics in advance; ancestor of ZIP, gzip and PNG.
3. ✅ **Information Theory, Inference, and Learning Algorithms**. MacKay, David J. C., 2003. _Cambridge University Press (free online)_. `grad · textbook · textbook`. [link](http://www.inference.phy.cam.ac.uk/mackay/itila/) · ISBN [9780521642989](https://openlibrary.org/isbn/9780521642989)
   A free, beautifully written textbook covering Shannon's source and channel coding theorems, relative entropy, LDPC and turbo codes, and Monte Carlo methods including MCMC.
4. **How Computers Compress Text: Huffman Coding and Huffman Trees**. Tom Scott, 2017. _Tom Scott (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=JsTptu56GM8)
   A popular explanation of Huffman coding, giving frequent letters short codes, the practical side of Shannon's limit on lossless compression.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
