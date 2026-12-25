# Sieve methods

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Analytic number theory](README.md) › Sieve methods

_Also known as:_ sieve of Eratosthenes, Brun sieve, Selberg sieve, large sieve

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | active-research | ★★★★☆ | 1919 | Eratosthenes; Brun, Viggo; Selberg, Atle; Bombieri, Enrico; Maynard, James |

**Origin work:** ⚠️ La série 1/5 + 1/7 + 1/11 + 1/13 + ... où les dénominateurs sont nombres premiers jumeaux est convergente ou finie (Brun, 1919)

## What it is

Methods that count primes, or numbers with few prime factors, by systematically crossing out multiples, as in the ancient sieve of Eratosthenes. Modern sieves (Brun, Selberg, the large sieve, Maynard-Tao) give upper and lower bounds when exact counting is impossible.

## Why it matters in the big picture

Sieves are the main tool for attacking famous problems such as twin primes and Goldbach. Their known limitation (the 'parity problem') explains why those problems stay open, while recent refinements gave bounded gaps between primes.

## Builds on

- [Dirichlet's theorem on primes in arithmetic progressions and L-functions](dirichlet-primes-in-progressions.md)
- [Goldbach conjecture (strong and weak)](goldbach-conjecture.md)
- [Prime number theorem](prime-number-theorem.md)
- [Prime numbers and their infinitude](../elementary-number-theory/prime-numbers.md) _(Elementary number theory)_

## Leads to

- [Bounded gaps between primes and the twin prime conjecture](bounded-gaps-between-primes.md)
- [Goldbach conjecture (strong and weak)](goldbach-conjecture.md)

## MUST read/watch

1. ✅ **Opera de Cribro**. Friedlander, John; Iwaniec, Henryk, 2010. _American Mathematical Society, Colloquium Publications 57_. `research · textbook · textbook`. [DOI 10.1090/coll/057](https://doi.org/10.1090/coll/057)
   The definitive modern treatise on sieve methods, including the parity problem and the Friedlander-Iwaniec theorem on primes of the form a^2 + b^4.
2. ✅ **Small gaps between primes**. Maynard, James, 2015. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.4007/annals.2015.181.1.7](https://doi.org/10.4007/annals.2015.181.1.7) · [arXiv:1311.4600](https://arxiv.org/abs/1311.4600)
   A much simpler and stronger sieve method than Zhang's, cutting the gap to 600 and showing clusters of many primes close together; cited in Maynard's 2022 Fields Medal.

## SHOULD read/watch

1. ⚠️ **La série 1/5 + 1/7 + 1/11 + 1/13 + ... où les dénominateurs sont nombres premiers jumeaux est convergente ou finie**. Brun, Viggo, 1919. _Bulletin des Sciences Mathématiques_. `research · paper · origin`
   Founds modern sieve theory and shows the sum of reciprocals of twin primes converges (Brun's constant), so twin primes are comparatively rare.
2. ✅ **On the large sieve**. Bombieri, Enrico, 1965. _Mathematika_. `research · paper · milestone`. [DOI 10.1112/s0025579300005313](https://doi.org/10.1112/s0025579300005313)
   Proves the Bombieri-Vinogradov theorem: primes are evenly spread among residue classes 'on average', almost as well as the generalised Riemann hypothesis would give; key input to Zhang and Maynard. Fields 1974.
3. ✅ **Primes in tuples I**. Goldston, Daniel A.; Pintz, János; Yıldırım, Cem Y., 2009. _Annals of Mathematics_. `research · paper · milestone`. [DOI 10.4007/annals.2009.170.819](https://doi.org/10.4007/annals.2009.170.819)
   The GPY sieve shows prime gaps can be arbitrarily small compared with the average gap, and that slightly better distribution of primes would give bounded gaps: the springboard for Zhang and Maynard.
4. ✅ **Analytic Number Theory**. Iwaniec, Henryk; Kowalski, Emmanuel, 2004. _American Mathematical Society, Colloquium Publications 53_. `research · textbook · textbook`. [DOI 10.1090/coll/053](https://doi.org/10.1090/coll/053)
   The encyclopedic modern graduate reference for analytic number theory: L-functions, sieves, exponential sums, automorphic forms.
5. ✅ **Primes with restricted digits**. Maynard, James, 2019. _Inventiones mathematicae_. `research · paper · milestone`. [link](https://arxiv.org/abs/1604.01041) · [DOI 10.1007/s00222-019-00865-6](https://doi.org/10.1007/s00222-019-00865-6) · [arXiv:1604.01041](https://arxiv.org/abs/1604.01041)
   Shows there are infinitely many primes with no digit 7 (in base 10): primes are hard to avoid even in very thin sets.
6. ✅ **Unheralded Mathematician Bridges the Prime Gap**. Erica Klarreich, 2013. _Quanta Magazine_. `popular · survey · learning`. [link](https://www.quantamagazine.org/yitang-zhang-proves-landmark-theorem-in-distribution-of-prime-numbers-20130519/)
   The popular account of Yitang Zhang's proof that prime gaps stay below 70 million infinitely often, built on refined sieve methods.
7. **The Little Book of Bigger Primes**. Ribenboim, Paulo, 2004. _Springer (2nd ed.)_. `undergrad · textbook · textbook`
   A compact, readable catalogue of what is known about primes: how many there are, their gaps, twin primes, Goldbach's conjecture, primes of the form n squared plus 1 and the sieve results behind partial answers.
8. **Additive Number Theory: The Classical Bases**. Nathanson, Melvyn B., 1996. _Springer (Graduate Texts in Mathematics 164)_. `undergrad · textbook · textbook`
   A carefully paced text that proves Waring's problem with the Hardy-Littlewood circle method, Vinogradov's three-primes theorem towards Goldbach and Chen's theorem with sieve methods.
9. ✅ **An Introduction to Sieve Methods and Their Applications**. Cojocaru, Alina Carmen; Murty, M. Ram, 2006. _Cambridge University Press (LMS Student Texts 66)_. `undergrad · textbook · textbook`
   A student text that builds sieve methods from Eratosthenes through Brun and Selberg to the large sieve, with applications to twin primes and other Landau-type problems.
10. **On the representation of a larger even integer as the sum of a prime and the product of at most two primes**. Chen, Jingrun, 1973. _Scientia Sinica_. `research · paper · milestone`
   Chen's theorem: every large even number is a prime plus a number with at most two prime factors, the closest sieve methods have come to Goldbach.
11. ✅ **Multiplicative Number Theory**. Davenport, Harold, 1980. _Springer, Graduate Texts in Mathematics 74 (2nd ed., revised by H. L. Montgomery; 1st ed. 1967; 3rd ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1007/978-1-4757-5927-3](https://doi.org/10.1007/978-1-4757-5927-3)
   The classic graduate route through Dirichlet L-functions, the prime number theorem in progressions, and the large sieve, with historical notes on who proved what.
12. ✅ **Primes in intervals of bounded length**. Granville, Andrew, 2015. _Bulletin of the American Mathematical Society_. `grad · survey · survey`. [DOI 10.1090/s0273-0979-2015-01480-1](https://doi.org/10.1090/s0273-0979-2015-01480-1)
   Clear expository account of the Zhang, Maynard-Tao and Polymath work on bounded prime gaps and its history.

---

_Filed by: m02-number-theory._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
