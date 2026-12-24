# Law of large numbers

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Classical probability](README.md) › Law of large numbers

_Also known as:_ Bernoulli's golden theorem, LLN, strong law of large numbers

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★☆☆☆ | 1713 | Bernoulli, Jacob; Chebyshev, Pafnuty; Borel, Émile; Kolmogorov, Andrey N. |

**Origin work:** [Ars Conjectandi (The Art of Conjecturing)](https://openlibrary.org/isbn/9780801882357) (Bernoulli, 1713)

## What it is

When you repeat a random experiment many times, the average of the results gets closer and closer to the expected value. Jacob Bernoulli proved the first version in 1713; Borel and Kolmogorov proved the 'strong' versions.

## Why it matters in the big picture

It is the bridge between probability and the real world: it explains why frequencies are stable and why measuring more makes estimates more reliable, which is the basis of all statistics and of the reliability of thermodynamic averages.

## Builds on

- [Classical probability (counting equally likely cases)](classical-probability-foundations.md)
- [Expected value](expected-value.md)

## Leads to

- [Central limit theorem](central-limit-theorem.md)
- [Channel capacity and the noisy-channel coding theorem](../information-theory/channel-capacity.md) _(Information theory)_
- [Large deviations](../measure-theoretic-probability/large-deviations.md) _(Modern probability theory)_
- [Markov chains](../stochastic-processes/markov-chains.md) _(Random processes)_
- [Monte Carlo simulation (Metropolis algorithm)](../../MT6-energy-heat-many-bodies/kinetic-theory-and-statistical-mechanics/monte-carlo-method.md) _(Statistical mechanics, Energy, heat and many bodies)_
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [Random walk](../stochastic-processes/random-walk.md) _(Random processes)_
- [Statistical inference](../statistics-and-inference/statistical-inference.md) _(Statistics and inference)_

## MUST read/watch

1. **Ars Conjectandi (The Art of Conjecturing)**. Bernoulli, Jacob, 1713. _Thurneysen, Basel (posthumous); English tr. E. D. Sylla, Johns Hopkins UP 2006_. `undergrad · historical-text · origin`. ISBN [9780801882357](https://openlibrary.org/isbn/9780801882357)
   Bernoulli proves the first law of large numbers ('golden theorem'): with enough trials, the observed frequency is almost certainly close to the true chance. It is the first bridge from probability to learning about the world from data.
2. 🔗 **Introduction to Probability (2nd edition)**. Blitzstein, Joseph K.; Hwang, Jessica, 2019. _Chapman and Hall/CRC (free online edition)_. `undergrad · textbook · textbook`. [link](http://probabilitybook.net)
   The textbook for Harvard's popular Stat 110 course, with free lecture videos and a free book; builds strong probabilistic intuition through stories.
3. ✅ **Probability: Theory and Examples (5th edition)**. Durrett, Rick, 2019. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://sites.math.duke.edu/~rtd/PTE/pte.html) · ISBN [9781108473682](https://openlibrary.org/isbn/9781108473682)
   The standard graduate probability text: measure-theoretic foundations, laws of large numbers, central limit theorems, random walks, martingales, Markov chains and Brownian motion, with many examples. The author's page hosts a PDF.

## SHOULD read/watch

1. **An Introduction to Probability Theory and Its Applications, Vol. 1 (3rd ed. 1968) and Vol. 2 (1966)**. Feller, William, 1950. _Wiley_. `undergrad · textbook · textbook`. ISBN [9780471257080](https://openlibrary.org/isbn/9780471257080)
   The classic that made probability a mainstream mathematical subject after the war: volume 1 does discrete probability, random walks and Markov chains with unmatched intuition; volume 2 the continuous theory.
2. **Probability and Measure (3rd edition)**. Billingsley, Patrick, 1995. _Wiley_. `grad · textbook · textbook`
   The standard bridge from measure theory to probability: builds Kolmogorov's framework carefully and proves the main limit theorems, with a famous chapter on Brownian motion (first ed. 1979).
3. 🔒 **Extension of the law of large numbers to quantities depending on each other (Rasprostranenie zakona bol'shikh chisel na velichiny, zavisyashchie drug ot druga)**. Markov, Andrey A., 1906. _Izvestiya Fiziko-Matematicheskogo Obshchestva pri Kazanskom Universitete, 2nd series 15_. `research · paper · origin`. [link](https://eudml.org/doc/128778)
   Markov shows that the law of large numbers holds even for dependent quantities, introducing chains in which the next step depends only on the present state. Markov chains now model everything from text to genes to web search (PageRank).

<details><summary>Also worth a look (COULD)</summary>

- **The Drunkard's Walk: How Randomness Rules Our Lives**. Mlodinow, Leonard, 2008. _Pantheon Books_. `popular · popular-book · learning`

</details>

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
