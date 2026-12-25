# Riemann zeta function and the Euler product

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Analytic number theory](README.md) › Riemann zeta function and the Euler product

_Also known as:_ zeta function, Euler product, Basel problem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★☆☆ | 1859 | Euler, Leonhard; Riemann, Bernhard |

**Origin work:** 🔗 [Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse (On the Number of Prime Numbers less than a Given Quantity)](https://www.claymath.org/wp-content/uploads/2023/04/Wilkins-translation.pdf) (Riemann, 1859)

## What it is

The zeta function adds up 1 + 1/2^s + 1/3^s + ...; Euler showed in 1737 this sum equals a product over all primes, so it secretly encodes the primes. Riemann in 1859 extended it to complex numbers s and showed its zeros control how primes are spread out.

## Why it matters in the big picture

The Euler product is the bridge between multiplication (primes) and analysis (smooth functions), and it founded analytic number theory. Zeta and its cousins, the L-functions, became central objects across number theory and even appear in physics (Casimir effect, quantum chaos, string theory).

## Builds on

- [Complex analysis (holomorphic functions)](../../MT3-change-continuity/complex-analysis/complex-analysis.md) _(Complex analysis, Change and continuity)_
- [Fundamental theorem of arithmetic](../elementary-number-theory/fundamental-theorem-of-arithmetic.md) _(Elementary number theory)_
- [Prime numbers and their infinitude](../elementary-number-theory/prime-numbers.md) _(Elementary number theory)_

## Leads to

- [Dirichlet's theorem on primes in arithmetic progressions and L-functions](dirichlet-primes-in-progressions.md)
- [Prime number theorem](prime-number-theorem.md)
- [Riemann hypothesis](riemann-hypothesis.md)
- [Weil conjectures](../../MT2-space-shape/schemes-and-sheaves/weil-conjectures.md) _(Schemes, sheaves and Grothendieck's revolution, Space and shape)_
- [Zeta zeros and random matrices (Montgomery-Dyson)](random-matrix-theory-and-zeta.md)

## MUST read/watch

1. 🔗 **Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse (On the Number of Prime Numbers less than a Given Quantity)**. Riemann, Bernhard, 1859. _Monatsberichte der Berliner Akademie (English translation D. R. Wilkins, 1998)_. `grad · historical-text · origin`. [link](https://www.claymath.org/wp-content/uploads/2023/04/Wilkins-translation.pdf)
   Riemann's only paper on number theory, eight pages long: extends zeta to complex numbers, proves its functional equation, links its zeros to an exact formula for primes, and states the Riemann hypothesis in passing.
2. ✅ **Variae observationes circa series infinitas (E72)**. Euler, Leonhard, 1737. _Commentarii academiae scientiarum Petropolitanae; Euler Archive_. `undergrad · historical-text · origin`. [link](https://scholarlycommons.pacific.edu/euler-works/72/)
   Contains the Euler product: the sum of 1/n^s equals a product over all primes, giving a new proof that there are infinitely many primes and founding the link between primes and analysis.
3. **Riemann's Zeta Function**. Edwards, Harold M., 1974. _Academic Press (Dover reprint 2001)_. `grad · textbook · textbook`
   Reads Riemann's 1859 paper line by line and explains the mathematics needed to understand it and its sequels (Hadamard, de la Vallée Poussin, Hardy, Siegel).

## SHOULD read/watch

1. **The Theory of the Riemann Zeta-Function**. Titchmarsh, E. C., 1986. _Oxford University Press (2nd ed., revised by D. R. Heath-Brown; 1st ed. 1951)_. `research · textbook · textbook`
   The classic research monograph on the zeta function: zeros, growth, mean values, and results equivalent to RH.
2. ✅ **But what is the Riemann hypothesis? Visualizing the zeta function**. Sanderson, Grant, 2016. _3Blue1Brown (YouTube)_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=sD0NjbwqlYw)
   Animated explanation of how the zeta function is extended to complex numbers (analytic continuation) and what the Riemann hypothesis says, with no prerequisites beyond high-school maths.
3. ✅ **Prime Obsession: Bernhard Riemann and the Greatest Unsolved Problem in Mathematics**. Derbyshire, John, 2003. _Joseph Henry Press_. `popular · popular-book · learning`. [link](https://archive.org/details/primeobsessionbe00derb_0) · ISBN [9780309085496](https://openlibrary.org/isbn/9780309085496)
   Alternates chapters of gentle mathematics with history to take a general reader all the way to what the Riemann hypothesis says and why random matrices appear.
4. ✅ **Prime Numbers and the Riemann Hypothesis**. Mazur, Barry; Stein, William, 2016. _Cambridge University Press_. `intro · popular-book · learning`. [DOI 10.1017/cbo9781316182277](https://doi.org/10.1017/cbo9781316182277)
   Two leading number theorists explain the Riemann hypothesis with pictures and minimal formulas, building from counting primes to the spectrum of zeta zeros; aimed at curious non-specialists.
5. ✅ **Sur la distribution des zéros de la fonction zeta(s) et ses conséquences arithmétiques**. Hadamard, Jacques, 1896. _Bulletin de la Société mathématique de France_. `research · paper · origin`. [DOI 10.24033/bsmf.545](https://doi.org/10.24033/bsmf.545)
   One of the two independent 1896 proofs of the prime number theorem (the other by de la Vallée Poussin), done by showing the zeta function has no zeros on the line Re(s)=1: Riemann's programme made rigorous.
6. ✅ **Multiplicative Number Theory**. Davenport, Harold, 1980. _Springer, Graduate Texts in Mathematics 74 (2nd ed., revised by H. L. Montgomery; 1st ed. 1967; 3rd ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1007/978-1-4757-5927-3](https://doi.org/10.1007/978-1-4757-5927-3)
   The classic graduate route through Dirichlet L-functions, the prime number theorem in progressions, and the large sieve, with historical notes on who proved what.
7. ✅ **Introduction to Analytic Number Theory**. Apostol, Tom M., 1976. _Springer, Undergraduate Texts in Mathematics_. `undergrad · textbook · textbook`. [DOI 10.1007/978-1-4757-5579-4](https://doi.org/10.1007/978-1-4757-5579-4)
   The standard first course in analytic number theory: arithmetic functions, Dirichlet's theorem and a complete proof of the prime number theorem, accessible after calculus.
8. ✅ **Analytic Number Theory**. Iwaniec, Henryk; Kowalski, Emmanuel, 2004. _American Mathematical Society, Colloquium Publications 53_. `research · textbook · textbook`. [DOI 10.1090/coll/053](https://doi.org/10.1090/coll/053)
   The encyclopedic modern graduate reference for analytic number theory: L-functions, sieves, exponential sums, automorphic forms.
9. ✅ **Multiplicative Number Theory I: Classical Theory**. Montgomery, Hugh L.; Vaughan, Robert C., 2006. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511618314](https://doi.org/10.1017/cbo9780511618314)
   Modern, carefully written graduate text on classical prime distribution and the zeta function, with many exercises.

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
