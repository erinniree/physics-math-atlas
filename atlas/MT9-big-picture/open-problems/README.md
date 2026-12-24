# Open problems that defined eras

[Atlas index](../../README.md) › [The big picture: unifications, open problems and method](../README.md) › Open problems that defined eras

The great problem lists (Hilbert's 23 problems, Smale's problems, the Clay Millennium Prize Problems) and the big unsolved questions of physics, with what has and has not been solved.

6 concepts · 12 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_millennium_prize_problems["Millennium Prize Problems"]
  c_physics_open_problems["The great open problems of physics"]
  c_hilbert_sixth_problem["Hilbert’s sixth problem axiomatise physics"]
  c_naturalness_problem["Naturalness, fine-tuning and the hierarch…"]
  c_smale_problems["Smale’s problems"]
  c_landau_problems["Landau’s problems on primes"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_atoms_and_heat_unification(["Heat is motion the unification of…"])
  c_axiomatic_method(["The axiomatic method"])
  c_chaos(["Deterministic chaos and the butte…"])
  c_computational_complexity(["Computational complexity theory"])
  c_dark_energy(["Dark energy and the cosmological…"])
  c_dark_matter(["Dark matter"])
  c_hilbert_problems(["Hilbert’s 23 problems"])
  c_poincare_conjecture(["Poincare conjecture"])
  c_prime_numbers(["Prime numbers and their infinitude"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_naturalness_problem --> c_physics_open_problems
  c_physics_open_problems --> c_naturalness_problem
  c_smale_problems --> c_millennium_prize_problems
  c_algebraic_geometry --> c_millennium_prize_problems
  c_atoms_and_heat_unification --> c_hilbert_sixth_problem
  c_axiomatic_method --> c_hilbert_sixth_problem
  c_computational_complexity --> c_millennium_prize_problems
  c_computational_complexity --> c_smale_problems
  c_hilbert_problems --> c_hilbert_sixth_problem
  c_hilbert_problems --> c_millennium_prize_problems
  c_hilbert_problems --> c_smale_problems
  c_hilbert_sixth_problem --> c_atoms_and_heat_unification
  c_hilbert_sixth_problem --> c_quantum_mechanics
  c_millennium_prize_problems --> c_poincare_conjecture
  c_naturalness_problem --> c_dark_energy
  c_physics_open_problems --> c_dark_energy
  c_physics_open_problems --> c_dark_matter
  c_poincare_conjecture --> c_millennium_prize_problems
  c_prime_numbers --> c_landau_problems
  c_prime_numbers --> c_millennium_prize_problems
  c_quantum_mechanics --> c_physics_open_problems
  c_smale_problems --> c_chaos
  c_standard_model --> c_naturalness_problem
  c_standard_model --> c_physics_open_problems
  classDef here fill:#ebebeb,stroke:#7f7f7f
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_hilbert_sixth_problem,c_landau_problems,c_millennium_prize_problems,c_naturalness_problem,c_physics_open_problems,c_smale_problems here
  class c_algebraic_geometry,c_atoms_and_heat_unification,c_axiomatic_method,c_chaos,c_computational_complexity,c_dark_energy,c_dark_matter,c_hilbert_problems,c_poincare_conjecture,c_prime_numbers,c_quantum_mechanics,c_standard_model ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The Millennium Prize Problems](https://www.claymath.org/millennium-problems/) — Institute | 2000 | popular | problem-list | [Millennium Prize Problems](millennium-prize-problems.md) |
| 2 | ✅ [What Don't We Know? (125 open questions, Science 125th anniversary issue)](https://doi.org/10.1126/science.309.5731.75) — Kennedy and Norman | 2005 | popular | survey | [The great open problems of physics](physics-open-problems.md) |
| 3 | ✅ [Open Questions in Physics](https://math.ucr.edu/home/baez/physics/General/open_questions.html) — Baez | 2006 | intro | problem-list | [The great open problems of physics](physics-open-problems.md) |
| 4 | ✅ [Mathematical Problems (English translation of the 1900 Paris ICM address)](https://doi.org/10.1090/S0002-9904-1902-00923-3) — Hilbert | 1902 | undergrad | historical-text | [Hilbert's sixth problem: axiomatise physics](hilbert-sixth-problem.md) |
| 5 | ✅ [Mathematical problems for the next century](https://doi.org/10.1007/BF03025291) — Smale | 1998 | undergrad | paper | [Smale's problems](smale-problems.md) |
| 6 | 🔗 [The Riemann Hypothesis (official Clay Millennium Problem description)](https://www.claymath.org/millennium/riemann-hypothesis/) — Bombieri | 2000 | grad | survey | [Millennium Prize Problems](millennium-prize-problems.md) |
| 7 | 🔗 [The Millennium Prize Problems](https://www.claymath.org/library/monographs/MPPc.pdf) — Carlson et al. | 2006 | grad | book | [Millennium Prize Problems](millennium-prize-problems.md) |
| 8 | ✅ [Naturally Speaking: The Naturalness Criterion and Physics at the LHC](https://arxiv.org/abs/0801.2562) — Giudice | 2008 | grad | survey | [Naturalness, fine-tuning and the hierarchy problem](naturalness-problem.md) |
| 9 | ✅ [Hilbert's sixth problem: the endless road to rigour](https://doi.org/10.1098/rsta.2017.0238) — Gorban | 2018 | grad | survey | [Hilbert's sixth problem: axiomatise physics](hilbert-sixth-problem.md) |
| 10 | 🔒 [Geloste und ungeloste Probleme aus der Theorie der Primzahlverteilung und der Riemannschen Zetafunktion](https://eudml.org/doc/145337) — Landau | 1912 | research | historical-text | [Landau's problems on primes](landau-problems.md) |
| 11 | ✅ [The cosmological constant problem](https://doi.org/10.1103/RevModPhys.61.1) — Weinberg | 1989 | research | survey | [Naturalness, fine-tuning and the hierarchy problem](naturalness-problem.md), [The great open problems of physics](physics-open-problems.md) |
| 12 | ✅ [Bounded gaps between primes](https://doi.org/10.4007/annals.2014.179.3.7) — Zhang | 2014 | research | paper | [Landau's problems on primes](landau-problems.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Hilbert's sixth problem: axiomatise physics](hilbert-sixth-problem.md) | problem | 1900 | ★★★★☆ | active-research | 2 | 5 |
| [Landau's problems on primes](landau-problems.md) | problem | 1912 | ★☆☆☆☆ | open-problem | 2 | 6 |
| [Naturalness, fine-tuning and the hierarchy problem](naturalness-problem.md) | problem | 1979 | ★★★★☆ | open-problem | 2 | 4 |
| [Smale's problems](smale-problems.md) | problem | 1998 | ★★★☆☆ | open-problem | 1 | 3 |
| [Millennium Prize Problems](millennium-prize-problems.md) | problem | 2000 | ★★★☆☆ | open-problem | 3 | 10 |
| [The great open problems of physics](physics-open-problems.md) | problem | 2005 | ★★☆☆☆ | open-problem | 3 | 8 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
