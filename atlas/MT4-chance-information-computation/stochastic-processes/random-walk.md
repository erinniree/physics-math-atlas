# Random walk

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Random walk

_Also known as:_ drunkard's walk, Pólya's recurrence theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1921 | Pólya, George; Bachelier, Louis; Pearson, Karl |

**Origin work:** ✅ [Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz](https://doi.org/10.1007/BF01458701) (Pólya, 1921)

## What it is

A path built by taking successive random steps, for example left or right with equal chance. Pólya proved in 1921 that on a grid it returns to its start for sure in one or two dimensions but not in three or more.

## Why it matters in the big picture

The random walk is the simplest model of diffusion, stock prices, polymers and animal foraging, and in the limit of tiny steps it becomes Brownian motion. It links probability to electrical networks, harmonic functions and the geometry of space.

## Builds on

- [Classical probability (counting equally likely cases)](../classical-probability/classical-probability-foundations.md) _(Classical probability)_
- [Law of large numbers](../classical-probability/law-of-large-numbers.md) _(Classical probability)_
- [Stochastic processes](stochastic-processes.md)

## Leads to

- [Brownian motion (Wiener process)](brownian-motion.md)
- [Markov chains](markov-chains.md)
- [Percolation](percolation.md)
- [Schramm-Loewner evolution (SLE) and conformal invariance](schramm-loewner-evolution.md)

## MUST read/watch

1. ✅ **Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz**. Pólya, George, 1921. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01458701](https://doi.org/10.1007/bf01458701)
   Pólya proves that a random walker on a grid surely returns home in one or two dimensions but may wander off forever in three ('a drunk man finds his way home, a drunk bird may not').
2. **An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. ISBN [9780471257080](https://openlibrary.org/isbn/9780471257080)
   The classic that made probability a mainstream mathematical subject after the war: volume 1 does discrete probability, random walks and Markov chains with unmatched intuition; volume 2 the continuous theory.
3. ✅ **Théorie de la spéculation**. Bachelier, Louis, 1900. _Annales scientifiques de l'École Normale Supérieure_. `research · paper · origin`. [DOI 10.24033/asens.476](https://doi.org/10.24033/asens.476)
   Bachelier's thesis models stock prices as a random walk and in effect describes Brownian motion mathematically five years before Einstein; the forgotten origin of mathematical finance.

## SHOULD read/watch

1. **Brownian Motion**. Mörters, Peter; Peres, Yuval, 2010. _Cambridge University Press_. `grad · textbook · textbook`
   A modern, beautifully illustrated graduate account of Brownian motion's path properties, its link to random walks and harmonic functions, and its fractal geometry.
2. **Probability and Random Processes (3rd edition)**. Grimmett, Geoffrey; Stirzaker, David, 2001. _Oxford University Press_. `undergrad · textbook · textbook`
   A comprehensive undergraduate-to-graduate text on probability and random processes (Markov chains, queues, martingales, diffusion), with a large companion problem book.
3. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.

<details><summary>Also worth a look (COULD)</summary>

- **The Drunkard's Walk: How Randomness Rules Our Lives**. Mlodinow, Leonard, 2008. _Pantheon Books_. `popular · popular-book · learning`

</details>

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
