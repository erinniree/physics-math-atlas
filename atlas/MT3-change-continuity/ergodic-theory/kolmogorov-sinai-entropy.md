# Kolmogorov-Sinai entropy

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Ergodic theory](README.md) › Kolmogorov-Sinai entropy

_Also known as:_ metric entropy, measure-theoretic entropy, Ornstein isomorphism theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★★☆ | 1958 | Kolmogorov, Andrey N.; Sinai, Yakov G.; Ornstein, Donald S. |

**Origin work:** ⚠️ A new metric invariant of transitive dynamical systems and automorphisms of Lebesgue spaces (Kolmogorov, 1958)

## What it is

A number measuring how much new, unpredictable information a dynamical system produces per step, borrowed from Shannon's information theory. Zero means predictable; positive means chaotic.

## Why it matters in the big picture

It was the first invariant able to tell apart systems that looked identical to earlier methods, and Ornstein showed it completely classifies the most random ones. It connects chaos, information theory and thermodynamic entropy (Sinai's 2014 Abel Prize).

## Builds on

- [Ergodic theorems (Birkhoff and von Neumann)](ergodic-theorem.md)
- [Information theory](../../MT4-chance-information-computation/information-theory/information-theory.md) _(Information theory, Chance, information and computation)_
- [Lyapunov exponents](../dynamical-systems-and-chaos/lyapunov-exponents.md) _(Dynamical systems and chaos)_

## Leads to

- [Hyperbolic dynamics and structural stability](hyperbolic-dynamics.md)

## MUST read/watch

1. ⚠️ **A new metric invariant of transitive dynamical systems and automorphisms of Lebesgue spaces**. Kolmogorov, Andrey N., 1958. _Doklady Akademii Nauk SSSR 119_. `research · paper · origin`
   Kolmogorov imported Shannon's information entropy into dynamics, defining a number that measures how much new information a system generates per step and that distinguishes systems no earlier invariant could.
2. **On the notion of entropy of a dynamical system**. Sinai, Yakov G., 1959. _Doklady Akademii Nauk SSSR 124_. `research · paper · origin`
   Sinai's improved definition gave the Kolmogorov-Sinai entropy its modern form, applicable to every measure-preserving system; cited in his 2014 Abel Prize.
3. **An Introduction to Ergodic Theory**. Walters, Peter, 1982. _Springer (Graduate Texts in Mathematics 79)_. `grad · textbook · textbook`
   The standard graduate introduction: measure-preserving maps, ergodic theorems, mixing, entropy and topological dynamics.

## SHOULD read/watch

1. ✅ **Bernoulli shifts with the same entropy are isomorphic**. Ornstein, Donald S., 1970. _Advances in Mathematics 4_. `research · paper · milestone`. [link](https://doi.org/10.1016/0001-8708%2870%2990029-0) · [DOI 10.1016/0001-8708(70)90029-0](https://doi.org/10.1016/0001-8708%2870%2990029-0)
   Ornstein showed that for the most random systems (Bernoulli shifts) entropy is the complete invariant: two such systems are the same exactly when their entropies agree.
2. ✅ **Introduction to the Modern Theory of Dynamical Systems**. Katok, Anatole; Hasselblatt, Boris, 1995. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511809187](https://doi.org/10.1017/cbo9780511809187)
   The comprehensive graduate reference on modern dynamics: hyperbolicity, entropy, ergodic theory, Hamiltonian systems and low-dimensional dynamics.
3. **Introduction to Dynamical Systems**. Brin, Michael; Stuck, Garrett, 2002. _Cambridge University Press_. `undergrad · textbook · textbook`
   A clear advanced-undergraduate text covering hyperbolic dynamics and structural stability, Birkhoff and von Neumann ergodic theorems, Kolmogorov-Sinai entropy and examples from geodesic and homogeneous flows.
4. **Gregory Margulis: Kolmogorov-Sinai entropy and homogeneous dynamics**. Margulis, Gregory, 2020. _The Abel Prize (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=cuYO5NQieRA)
   An Abel laureate's lecture connecting Kolmogorov-Sinai entropy, which measures how fast a system generates new information, with rigidity in homogeneous dynamics.
5. **Entropy per unit time as a metric invariant of automorphisms**. Kolmogorov, A. N., 1959. _Doklady Akademii Nauk SSSR_. `research · paper · origin`
   Kolmogorov-Sinai entropy measures how chaotic a dynamical system is; Sinai made it a usable invariant.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
