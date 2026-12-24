# Markov chains

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Random processes](README.md) › Markov chains

_Also known as:_ Markov process, memoryless process

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★☆☆☆ | 1906 | Markov, Andrey A.; Kolmogorov, Andrey N. |

**Origin work:** 🔒 [Extension of the law of large numbers to quantities depending on each other (Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga)](https://eudml.org/doc/128778) (Markov, 1906)

## What it is

A random process in which the next state depends only on the current state, not on the full history. Markov introduced them in 1906 to show the law of large numbers works for dependent events.

## Why it matters in the big picture

Markov chains model weather, queues, genetics, language (he first applied them to letters in Pushkin) and web search (PageRank), and they power Monte Carlo simulation. How fast a chain forgets its starting point (mixing) is a lively research topic.

## Builds on

- [Conditional probability and independence](../classical-probability/conditional-probability.md) _(Classical probability)_
- [Law of large numbers](../classical-probability/law-of-large-numbers.md) _(Classical probability)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Random walk](random-walk.md)
- [Stochastic processes](stochastic-processes.md)

## Leads to

- [Markov chain Monte Carlo (MCMC)](markov-chain-monte-carlo.md)
- [Statistical mechanics](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Stochastic processes](stochastic-processes.md)

## MUST read/watch

1. 🔒 **Extension of the law of large numbers to quantities depending on each other (Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga)**. Markov, Andrey A., 1906. _Izvestiya Fiziko-Matematicheskogo Obshchestva pri Kazanskom Universitete, 2nd series 15_. `research · paper · origin`. [link](https://eudml.org/doc/128778)
   Markov shows that the law of large numbers holds even for dependent quantities, introducing chains in which the next step depends only on the present state. Markov chains now model everything from text to genes to web search (PageRank).
2. **Markov Chains**. Norris, James R., 1997. _Cambridge University Press_. `undergrad · textbook · textbook`
   A clear, compact undergraduate text on discrete and continuous-time Markov chains, used in the Cambridge course.
3. ✅ **Statistics 110: Probability (Harvard), lecture videos and handouts**. Blitzstein, Joseph K., 2013. _Harvard University / YouTube_. `undergrad · course · learning`. [link](https://stat110.hsites.harvard.edu/)
   A famous free course of 34 recorded lectures covering counting, conditioning, random variables, the main distributions, limit theorems and Markov chains, with strong stories and problem-solving.

## SHOULD read/watch

1. **Markov Chains and Mixing Times (2nd edition)**. Levin, David A.; Peres, Yuval; Wilmer, Elizabeth L., 2017. _American Mathematical Society_. `grad · textbook · textbook`
   How fast does a random process forget where it started (how many shuffles mix a deck)? The standard modern text on mixing times, free PDF from the authors.
2. ✅ **Über die analytischen Methoden in der Wahrscheinlichkeitsrechnung**. Kolmogorov, Andrey N., 1931. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01457949](https://doi.org/10.1007/bf01457949)
   Founds the general theory of continuous-time Markov processes and derives the Kolmogorov forward and backward equations, linking random processes to differential equations (diffusion).
3. **An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. ISBN [9780471257080](https://openlibrary.org/isbn/9780471257080)
   The classic that made probability a mainstream mathematical subject after the war: volume 1 does discrete probability, random walks and Markov chains with unmatched intuition; volume 2 the continuous theory.
4. ✅ **The Markov chain Monte Carlo revolution**. Diaconis, Persi, 2008. _Bulletin of the American Mathematical Society_. `undergrad · survey · survey`. [DOI 10.1090/s0273-0979-08-01238-x](https://doi.org/10.1090/s0273-0979-08-01238-x)
   A readable survey (starting with decoding a prison message) of how MCMC works and why it converges, and how it changed science.
5. ✅ **MIT 6.041SC Probabilistic Systems Analysis and Applied Probability (OCW Scholar)**. Tsitsiklis, John N., 2013. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/)
   Complete free MIT course with lectures by Tsitsiklis plus worked recitation videos; follows Bertsekas and Tsitsiklis's Introduction to Probability.
6. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.
7. **Probability and Random Processes (3rd edition)**. Grimmett, Geoffrey; Stirzaker, David, 2001. _Oxford University Press_. `undergrad · textbook · textbook`
   A comprehensive undergraduate-to-graduate text on probability and random processes (Markov chains, queues, martingales, diffusion), with a large companion problem book.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
