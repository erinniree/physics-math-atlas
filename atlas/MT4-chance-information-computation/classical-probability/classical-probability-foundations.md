# Classical probability (counting equally likely cases)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Classical probability](README.md) › Classical probability (counting equally likely cases)

_Also known as:_ problem of points, Laplace's definition of probability

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★☆☆☆☆ | 1654 | Cardano, Gerolamo; Pascal, Blaise; Fermat, Pierre de; Huygens, Christiaan |

**Origin work:** Correspondence between Pascal and Fermat on the problem of points (Pascal and Fermat, 1654)

## What it is

Probability as the number of favourable outcomes divided by the number of equally likely outcomes, first worked out for dice and card games. It began with Cardano's gambling notes and the 1654 Pascal-Fermat letters.

## Why it matters in the big picture

This is where the mathematics of uncertainty was born: for the first time people calculated with chance instead of treating it as fate. Everything later in probability, statistics and statistical physics grows from these counting arguments.

## Builds on

- [Modular arithmetic (congruences)](../../MT1-number-structure-proof/elementary-number-theory/modular-arithmetic.md) _(Elementary number theory, Number, structure and proof)_

## Leads to

- [Conditional probability and independence](conditional-probability.md)
- [Expected value](expected-value.md)
- [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md)
- [Law of large numbers](law-of-large-numbers.md)
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Random walk](../stochastic-processes/random-walk.md) _(Random processes)_
- [Shannon entropy (information content)](../information-theory/shannon-entropy.md) _(Information theory)_

## MUST read/watch

1. **Correspondence between Pascal and Fermat on the problem of points**. Pascal, Blaise; Fermat, Pierre de, 1654. _Letters (published in Fermat's Varia Opera 1679 and Pascal's works)_. `intro · historical-text · origin`
   In letters of summer 1654, Pascal and Fermat solve how to split the stakes of an interrupted game fairly: by counting how the game could have continued. This is usually taken as the birth of probability theory and of expected value.
2. ✅ **De ratiociniis in ludo aleae (On Reasoning in Games of Chance)**. Huygens, Christiaan, 1657. _Appendix to van Schooten, Exercitationum Mathematicarum (Leiden)_. `intro · historical-text · origin`. [link](https://web.universiteitleiden.nl/fsw/verduin/stathist/huygens/factfigs.htm)
   The first printed textbook of probability: Huygens turns the Pascal-Fermat ideas into 14 propositions built on the 'value of a chance' (expected value). It was the standard text for half a century.
3. 🔒 **Liber de ludo aleae (The Book on Games of Chance)**. Cardano, Gerolamo, 1663. _Opera omnia (Lyon), written c. 1564; English tr. S. H. Gould in Ore, Cardano: The Gambling Scholar (1953)_. `intro · historical-text · origin`. [link](https://press.princeton.edu/isbn/9780691607085)
   The first known book to reason about chance with numbers: a gambler-physician counts the equally likely outcomes of dice to judge fair bets, foreshadowing the classical definition of probability. Written around 1564, printed only in 1663.
4. 🔗 **Introduction to Probability (2nd edition)**. Blitzstein, Joseph K.; Hwang, Jessica, 2019. _Chapman and Hall/CRC (free online edition)_. `undergrad · textbook · textbook`. [link](http://probabilitybook.net)
   The textbook for Harvard's popular Stat 110 course, with free lecture videos and a free book; builds strong probabilistic intuition through stories.

## SHOULD read/watch

1. **The Unfinished Game: Pascal, Fermat, and the Seventeenth-Century Letter that Made the World Modern**. Devlin, Keith, 2008. _Basic Books_. `popular · popular-book · learning`. ISBN [9780465009107](https://openlibrary.org/isbn/9780465009107)
   Walks through the 1654 letters in which Pascal and Fermat solved the problem of dividing the stakes of an unfinished game, showing how counting arguments became the idea of probability and expected value.
2. **The Emergence of Probability**. Hacking, Ian, 1975. _Cambridge University Press_. `intro · book · survey`
   Philosophical history of why probability appeared around 1660 and why it has two faces from the start: chance in the world (frequencies) and degrees of belief.
3. **An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. ISBN [9780471257080](https://openlibrary.org/isbn/9780471257080)
   The classic that made probability a mainstream mathematical subject after the war: volume 1 does discrete probability, random walks and Markov chains with unmatched intuition; volume 2 the continuous theory.
4. ⚠️ **Cardano: The Gambling Scholar**. Ore, Øystein, 1953. _Princeton University Press_. `popular · book · survey`. [link](https://press.princeton.edu/isbn/9780691607085) · ISBN [9780691607085](https://openlibrary.org/isbn/9780691607085)
   Biography of Cardano that deciphers his work on gambling and includes the English translation of Liber de ludo aleae.
5. ✅ **Statistics 110: Probability (Harvard), lecture videos and handouts**. Blitzstein, Joseph K., 2013. _Harvard University / YouTube_. `undergrad · course · learning`. [link](https://stat110.hsites.harvard.edu/)
   A famous free course of 34 recorded lectures covering counting, conditioning, random variables, the main distributions, limit theorems and Markov chains, with strong stories and problem-solving.
6. ✅ **MIT 6.041SC Probabilistic Systems Analysis and Applied Probability (OCW Scholar)**. Tsitsiklis, John N., 2013. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/)
   Complete free MIT course with lectures by Tsitsiklis plus worked recitation videos; follows Bertsekas and Tsitsiklis's Introduction to Probability.
7. **Ars Conjectandi (The Art of Conjecturing)**. Bernoulli, Jacob, 1713. _Thurneysen, Basel (posthumous); English tr. E. D. Sylla, Johns Hopkins UP 2006_. `undergrad · historical-text · origin`. ISBN [9780801882357](https://openlibrary.org/isbn/9780801882357)
   Bernoulli proves the first law of large numbers ('golden theorem'): with enough trials, the observed frequency is almost certainly close to the true chance. It is the first bridge from probability to learning about the world from data.

<details><summary>Also worth a look (COULD)</summary>

- **The Drunkard's Walk: How Randomness Rules Our Lives**. Mlodinow, Leonard, 2008. _Pantheon Books_. `popular · popular-book · learning`

</details>

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
