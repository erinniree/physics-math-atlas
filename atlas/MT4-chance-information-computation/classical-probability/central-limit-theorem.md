# Central limit theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Classical probability](README.md) › Central limit theorem

_Also known as:_ CLT, de Moivre-Laplace theorem, Lindeberg-Lévy theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1810 | de Moivre, Abraham; Laplace, Pierre-Simon; Lyapunov, Aleksandr; Lindeberg, Jarl Waldemar |

**Origin work:** ✅ [Théorie analytique des probabilités](https://archive.org/details/thorieanalytiqu01laplgoog) (Laplace, 1812)

## What it is

Add up many small independent random effects and, whatever their individual shapes, the total follows a bell curve. De Moivre saw it for coin tosses, Laplace stated it generally, and Lyapunov and Lindeberg proved it rigorously.

## Why it matters in the big picture

It explains why the normal distribution rules science and justifies the error bars of nearly every measurement. It is the prototype of 'universality': details wash out and a simple law emerges, an idea later found again in random matrices and phase transitions.

## Builds on

- [Fourier analysis (series and transform)](../../MT3-change-continuity/fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis, Change and continuity)_
- [Law of large numbers](law-of-large-numbers.md)
- [Normal (Gaussian) distribution](normal-distribution.md)

## Leads to

- [Brownian motion (Wiener process)](../stochastic-processes/brownian-motion.md) _(Random processes)_
- [Confidence intervals](../statistics-and-inference/confidence-intervals.md) _(Statistics and inference)_
- [Large deviations](../measure-theoretic-probability/large-deviations.md) _(Modern probability theory)_
- [Random matrix theory](../measure-theoretic-probability/random-matrix-theory.md) _(Modern probability theory)_
- [Significance and hypothesis testing](../statistics-and-inference/hypothesis-testing.md) _(Statistics and inference)_
- [Statistical inference](../statistics-and-inference/statistical-inference.md) _(Statistics and inference)_

## MUST read/watch

1. ✅ **But what is the Central Limit Theorem?**. Sanderson, Grant, 2023. _3Blue1Brown (YouTube)_. `popular · video · learning`. [link](https://www.3blue1brown.com/lessons/clt)
   A 31-minute visual explanation, starting from a Galton board and dice, of why sums of many random things end up bell-shaped. The best first stop for the central limit theorem.
2. ✅ **Théorie analytique des probabilités**. Laplace, Pierre-Simon, 1812. _Courcier, Paris_. `research · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu01laplgoog)
   Laplace's great synthesis of probability: generating functions, the general central limit theorem, inverse (Bayesian) probability, and least squares justified by probability. It defined the field for a century.
3. ✅ **The Doctrine of Chances: or, A Method of Calculating the Probability of Events in Play**. de Moivre, Abraham, 1718. _W. Pearson, London (2nd ed. 1738, 3rd ed. 1756)_. `undergrad · historical-text · origin`. [link](https://archive.org/details/b30412390)
   The leading probability textbook of the 18th century. Its 1738 edition contains de Moivre's discovery that the binomial distribution is approximated by the bell curve, the first central limit theorem.
4. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.

## SHOULD read/watch

1. ✅ **Eine neue Herleitung des Exponentialgesetzes in der Wahrscheinlichkeitsrechnung**. Lindeberg, Jarl Waldemar, 1922. _Mathematische Zeitschrift_. `research · paper · milestone`. [DOI 10.1007/bf01494395](https://doi.org/10.1007/bf01494395)
   Gives a clean general proof of the central limit theorem under the Lindeberg condition, settling when sums of many small independent effects become bell-shaped.
2. **Probability and Measure (3rd edition)**. Billingsley, Patrick, 1995. _Wiley_. `grad · textbook · textbook`
   The standard bridge from measure theory to probability: builds Kolmogorov's framework carefully and proves the main limit theorems, with a famous chapter on Brownian motion (first ed. 1979).
3. 🔗 **Introduction to Probability (2nd edition)**. Blitzstein, Joseph K.; Hwang, Jessica, 2019. _Chapman and Hall/CRC (free online edition)_. `undergrad · textbook · textbook`. [link](http://probabilitybook.net)
   The textbook for Harvard's popular Stat 110 course, with free lecture videos and a free book; builds strong probabilistic intuition through stories.
4. **The History of Statistics: The Measurement of Uncertainty before 1900**. Stigler, Stephen M., 1986. _Harvard University Press_. `intro · book · survey`
   The standard history of how astronomers and social scientists combined observations, from least squares (Legendre, Gauss, Laplace) to Galton's regression and Pearson's correlation.
5. ✅ **Statistics 110: Probability (Harvard), lecture videos and handouts**. Blitzstein, Joseph K., 2013. _Harvard University / YouTube_. `undergrad · course · learning`. [link](https://stat110.hsites.harvard.edu/)
   A famous free course of 34 recorded lectures covering counting, conditioning, random variables, the main distributions, limit theorems and Markov chains, with strong stories and problem-solving.
6. **An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. ISBN [9780471257080](https://openlibrary.org/isbn/9780471257080)
   The classic that made probability a mainstream mathematical subject after the war: volume 1 does discrete probability, random walks and Markov chains with unmatched intuition; volume 2 the continuous theory.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
