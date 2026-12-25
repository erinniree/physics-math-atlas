# Martingales

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Modern probability theory](README.md) › Martingales

_Also known as:_ fair game process, Doob's martingale theory

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★★☆ | 1953 | Ville, Jean; Lévy, Paul; Doob, Joseph L. |

**Origin work:** ✅ Stochastic Processes (Doob, 1953)

## What it is

A martingale is a random process whose expected next value, given everything so far, equals its current value: the mathematical model of a fair game. Ville named them in 1939 and Doob built their theory.

## Why it matters in the big picture

Martingale theorems (convergence, optional stopping) are among the most powerful tools in probability: they prove you cannot beat a fair casino, underlie the theory of option pricing, and give the modern proofs of the laws of large numbers and of stochastic integration.

## Builds on

- [Conditional probability and independence](../classical-probability/conditional-probability.md) _(Classical probability)_
- [Expected value](../classical-probability/expected-value.md) _(Classical probability)_
- [Probability theory on Kolmogorov's axioms](probability-theory.md)
- [Stochastic processes](../stochastic-processes/stochastic-processes.md) _(Random processes)_

## Leads to

- [Itô calculus (stochastic integration)](../stochastic-processes/ito-calculus.md) _(Random processes)_
- [Statistical inference](../statistics-and-inference/statistical-inference.md) _(Statistics and inference)_
- [Stochastic differential equations](../stochastic-processes/stochastic-differential-equations.md) _(Random processes)_

## MUST read/watch

1. ✅ **Stochastic Processes**. Doob, Joseph L., 1953. _Wiley_. `research · textbook · origin`
   Doob's treatise put the theory of stochastic processes on Kolmogorov's foundations and developed martingale theory (convergence theorems, optional stopping), which became one of probability's main tools.
2. **Probability with Martingales**. Williams, David, 1991. _Cambridge University Press_. `grad · textbook · textbook`
   A short, witty introduction to measure-theoretic probability built around martingales; the favourite first graduate text of many.
3. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.

## SHOULD read/watch

1. **Brownian Motion and Stochastic Calculus (2nd edition)**. Karatzas, Ioannis; Shreve, Steven E., 1991. _Springer (Graduate Texts in Mathematics 113)_. `grad · textbook · textbook`
   The standard rigorous graduate text on continuous-time martingales, Brownian motion and Itô calculus.
2. **Probability and Random Processes (3rd edition)**. Grimmett, Geoffrey; Stirzaker, David, 2001. _Oxford University Press_. `undergrad · textbook · textbook`
   A comprehensive undergraduate-to-graduate text on probability and random processes (Markov chains, queues, martingales, diffusion), with a large companion problem book.
3. **Probability and Measure (3rd edition)**. Billingsley, Patrick, 1995. _Wiley_. `grad · textbook · textbook`
   The standard bridge from measure theory to probability: builds Kolmogorov's framework carefully and proves the main limit theorems, with a famous chapter on Brownian motion (first ed. 1979).
4. ✅ **Grundbegriffe der Wahrscheinlichkeitsrechnung (Foundations of the Theory of Probability)**. Kolmogorov, Andrey N., 1933. _Springer, Berlin (Ergebnisse der Mathematik)_. `grad · historical-text · origin`. [DOI 10.1007/978-3-642-49888-6](https://doi.org/10.1007/978-3-642-49888-6) · ISBN [9783642495960](https://openlibrary.org/isbn/9783642495960)
   A 62-page book that put probability on rigorous footing using measure theory: probability is a measure of total mass one, random variables are measurable functions, and conditional expectation is defined in general. Answered part of Hilbert's sixth problem and is the basis of all modern probability.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
