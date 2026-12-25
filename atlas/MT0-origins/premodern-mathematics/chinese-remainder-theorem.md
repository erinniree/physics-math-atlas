# Chinese remainder theorem

[Atlas index](../../README.md) › [Origins: ancient to early-modern](../README.md) › [Mathematics before 1700](README.md) › Chinese remainder theorem

_Also known as:_ Sunzi's theorem, dayan qiuyi shu

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 400 | Sunzi; Qin Jiushao |

**Origin work:** ✅ [Sunzi Suanjing (The Mathematical Classic of Master Sun)](https://mathshistory.st-andrews.ac.uk/Biographies/Sun_Zi/) (Sunzi, 400)

## What it is

If you know the remainders of an unknown number when divided by several numbers that share no common factor, you can find the number (up to a multiple of their product). Sunzi (about 400) posed the first example and Qin Jiushao (1247) gave a general method.

## Why it matters in the big picture

It is a basic tool of number theory and abstract algebra (as a statement about rings) and is used today in computer arithmetic and RSA cryptography. It is a prime example of an idea that grew from Chinese calendar calculations.

## Builds on

- [Kuttaka: solving linear equations in whole numbers](kuttaka-linear-indeterminate.md)
- [The Nine Chapters on the Mathematical Art](nine-chapters-methods.md)

## Leads to

- [Modular arithmetic (congruences)](../../MT1-number-structure-proof/elementary-number-theory/modular-arithmetic.md) _(Elementary number theory, Number, structure and proof)_
- [Rings and fields](../../MT1-number-structure-proof/rings-fields-modules/rings-and-fields.md) _(Rings, fields and modules, Number, structure and proof)_

## MUST read/watch

1. ✅ **Sunzi Suanjing (The Mathematical Classic of Master Sun)**. Sunzi, 400. _Chinese classic; problem translated in Libbrecht 1973 and Martzloff 1997_. `intro · historical-text · origin`. [link](https://mathshistory.st-andrews.ac.uk/Biographies/Sun_Zi/)
   Contains the famous problem: find a number that leaves remainder 2 when divided by 3, 3 when divided by 5 and 2 when divided by 7. Its solution is the first instance of what became the Chinese remainder theorem, basic in number theory and modern cryptography.
2. ⚠️ **Chinese Mathematics in the Thirteenth Century: The Shu-shu chiu-chang of Ch'in Chiu-shao**. Libbrecht, Ulrich, 1973. _MIT Press (Dover reprint 2005)_. `research · book · survey`. [link](https://openlibrary.org/works/OL2388764W) · ISBN [9780486446196](https://openlibrary.org/isbn/9780486446196)
   The detailed study of Qin Jiushao's 1247 Mathematical Treatise in Nine Sections, with his general method for simultaneous remainder problems (the Chinese remainder theorem) and numerical solution of high-degree equations.
3. ✅ **MacTutor History of Mathematics: Sun Zi**. O'Connor, John J.; Robertson, Edmund F., 2003. _MacTutor History of Mathematics Archive, University of St Andrews_. `popular · encyclopedia · survey`. [link](https://mathshistory.st-andrews.ac.uk/Biographies/Sun_Zi/)
   Sun Zi's Mathematical Classic and its remainder problem, the origin of the Chinese remainder theorem.

## SHOULD read/watch

1. ✅ **MacTutor History of Mathematics: Qin Jiushao**. O'Connor, John J.; Robertson, Edmund F., 2003. _MacTutor History of Mathematics Archive, University of St Andrews_. `popular · encyclopedia · survey`. [link](https://mathshistory.st-andrews.ac.uk/Biographies/Qin_Jiushao/)
   Qin Jiushao and his 1247 treatise with the general Great Extension method for remainder problems.
2. ✅ **A History of Chinese Mathematics**. Martzloff, Jean-Claude, 1997. _Springer (French orig. 1987)_. `undergrad · book · survey`. [link](https://archive.org/details/historyofchinese0000mart_g2q8) · ISBN [9783540337836](https://openlibrary.org/isbn/9783540337836)
   A systematic account of Chinese mathematics: counting-rod arithmetic and decimal place value, the remainder problem of Sunzi and Qin Jiushao, and the step-by-step numerical root extraction later known in Europe as Horner's method.
3. **A History of Mathematics: An Introduction (3rd ed.)**. Katz, Victor J., 2009. _Addison-Wesley / Pearson_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL1835829W) · ISBN [9780321387004](https://openlibrary.org/isbn/9780321387004)
   The standard university history of mathematics, unusually strong on Egypt, China, India and the Islamic world; it works through the actual methods (Egyptian fractions, kuttaka, chakravala, Khayyam's cubics, Fermat's tangents) so the reader can redo them.
4. ✅ **Mathematics and Its History**. Stillwell, John, 1989. _Springer, Undergraduate Texts in Mathematics (2nd ed. 2002, 3rd ed. 2010)_. `undergrad · book · learning`. [link](https://zbmath.org/1683527) · [DOI 10.1007/978-1-4419-6053-5](https://doi.org/10.1007/978-1-4419-6053-5) · ISBN [9780387953366](https://openlibrary.org/isbn/9780387953366)
   A history told through the mathematics itself: Greek exhaustion and Eudoxus, Pell's equation in Greece and India, cubic equations, the birth of calculus from tangent and area problems, elliptic and abelian integrals, and the later push for rigour.
5. ⚠️ **Elementary Number Theory: Primes, Congruences, and Secrets**. Stein, William, 2008. _Springer (free online edition)_. `undergrad · textbook · textbook`. [link](https://wstein.org/ent/)
   A free undergraduate number theory text with computer examples: congruences, the Chinese remainder theorem and solving linear equations in whole numbers by the extended Euclidean algorithm, the modern form of kuttaka.
6. **The Crest of the Peacock: Non-European Roots of Mathematics**. Joseph, George Gheverghese, 1991. _I. B. Tauris / Penguin (3rd ed. Princeton 2011)_. `popular · popular-book · survey`. [link](https://openlibrary.org/works/OL4212351W) · ISBN [9781400836369](https://openlibrary.org/isbn/9781400836369)
   A readable survey of Egyptian, Mesopotamian, Chinese, Indian and Islamic mathematics that shows how place value, zero and negatives, indeterminate equations, sine tables and numerical root-finding grew outside Europe.
7. 🔒 **The Nine Chapters on the Mathematical Art: Companion and Commentary (Jiuzhang suanshu)**. Shen, Kangshen; Crossley, John N.; Lun, Anthony W.-C., 1999. _Oxford University Press / Science Press Beijing (original text c. 200 BC-100 AD; commentary Liu Hui 263)_. `popular · historical-text · origin`. [link](https://academic.oup.com/book/52966/chapter/421961621) · ISBN [9780198539360](https://openlibrary.org/isbn/9780198539360)
   Full English translation of the Nine Chapters (compiled by about 100 AD) with Liu Hui's 263 AD commentary: 246 practical problems on fields, grain, taxes and engineering, including elimination for systems of linear equations (fangcheng) with negative numbers and square and cube roots.
8. ⚠️ **Science and Civilisation in China, Volume 3: Mathematics and the Sciences of the Heavens and the Earth**. Needham, Joseph; Wang, Ling, 1959. _Cambridge University Press_. `research · book · survey`. [link](https://openlibrary.org/works/OL1186463W) · ISBN [9780521058018](https://openlibrary.org/isbn/9780521058018)
   The volume of Needham's monumental series covering Chinese mathematics and astronomy; it put Chinese achievements on the world map of science history and posed the Needham question of why modern science arose in Europe.
9. ✅ **MacTutor History of Mathematics: Chinese overview**. O'Connor, John J.; Robertson, Edmund F., 2003. _MacTutor History of Mathematics Archive, University of St Andrews_. `popular · encyclopedia · survey`. [link](https://mathshistory.st-andrews.ac.uk/HistTopics/Chinese_overview/)
   Overview of the main periods and works of Chinese mathematics from the Zhou to the Qing dynasty.

---

_Filed by: s3-premodern-history._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
