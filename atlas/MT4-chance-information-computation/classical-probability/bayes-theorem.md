# Bayes' theorem

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Classical probability](README.md) › Bayes' theorem

_Also known as:_ Bayes' rule, inverse probability

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★☆☆☆☆ | 1763 | Bayes, Thomas; Price, Richard; Laplace, Pierre-Simon |

**Origin work:** ✅ [An essay towards solving a problem in the doctrine of chances](https://doi.org/10.1098/rstl.1763.0053) (Bayes, 1763)

## What it is

A rule for turning 'how likely is the evidence if the hypothesis is true' into 'how likely is the hypothesis given the evidence': the updated belief is proportional to prior belief times the likelihood of the evidence. Bayes found a special case; Laplace stated it generally.

## Why it matters in the big picture

It is the mathematics of learning from evidence, used in medicine, spam filters, courts, machine learning and code breaking. It started a 250-year debate about whether probability measures frequencies or degrees of belief.

## Builds on

- [Conditional probability and independence](conditional-probability.md)

## Leads to

- [Bayesian inference and its revival](../statistics-and-inference/bayesian-inference.md) _(Statistics and inference)_
- [Interpretations of probability (frequency vs degree of belief)](interpretations-of-probability.md)
- [Markov chain Monte Carlo (MCMC)](../stochastic-processes/markov-chain-monte-carlo.md) _(Random processes)_

## MUST read/watch

1. ✅ **An essay towards solving a problem in the doctrine of chances**. Bayes, Thomas, 1763. _Philosophical Transactions of the Royal Society_. `research · historical-text · origin`. [DOI 10.1098/rstl.1763.0053](https://doi.org/10.1098/rstl.1763.0053)
   Published posthumously by Richard Price: Bayes works out how to infer the unknown chance of an event from observed outcomes, the first use of what we now call Bayes' theorem to learn from data.
2. ✅ **Bayes theorem, the geometry of changing beliefs**. Sanderson, Grant, 2019. _3Blue1Brown (YouTube)_. `popular · video · learning`. [link](https://www.3blue1brown.com/lessons/bayes-theorem)
   A 15-minute visual explanation of Bayes' theorem as updating beliefs with evidence, using the 'Steve the librarian' puzzle; the clearest intuitive introduction.
3. 🔗 **Introduction to Probability (2nd edition)**. Blitzstein, Joseph K.; Hwang, Jessica, 2019. _Chapman and Hall/CRC (free online edition)_. `undergrad · textbook · textbook`. [link](http://probabilitybook.net)
   The textbook for Harvard's popular Stat 110 course, with free lecture videos and a free book; builds strong probabilistic intuition through stories.

## SHOULD read/watch

1. ✅ **Théorie analytique des probabilités**. Laplace, Pierre-Simon, 1812. _Courcier, Paris_. `research · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu01laplgoog)
   Laplace's great synthesis of probability: generating functions, the general central limit theorem, inverse (Bayesian) probability, and least squares justified by probability. It defined the field for a century.
2. ✅ **Probability Theory: The Logic of Science**. Jaynes, Edwin T., 2003. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511790423](https://doi.org/10.1017/cbo9780511790423) · ISBN [9780521592710](https://openlibrary.org/isbn/9780521592710)
   Jaynes's passionate case that probability is extended logic: derives the rules from Cox's theorem and develops Bayesian inference and maximum entropy; famous and opinionated.
3. ✅ **MIT 6.041SC Probabilistic Systems Analysis and Applied Probability (OCW Scholar)**. Tsitsiklis, John N., 2013. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/)
   Complete free MIT course with lectures by Tsitsiklis plus worked recitation videos; follows Bertsekas and Tsitsiklis's Introduction to Probability.
4. **The Theory That Would Not Die: How Bayes' Rule Cracked the Enigma Code, Hunted Down Russian Submarines, and Emerged Triumphant from Two Centuries of Controversy**. McGrayne, Sharon Bertsch, 2011. _Yale University Press_. `popular · popular-book · learning`. ISBN [9780300169690](https://openlibrary.org/isbn/9780300169690)
   Popular history of Bayes' rule: its invention, its banishment by 20th-century statisticians, its secret wartime uses and its computer-age comeback.

---

_Filed by: m07-probability-statistics-information._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
