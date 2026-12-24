# Elementary number theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Elementary number theory

Whole numbers, primes, divisibility and remainders: the oldest puzzles in mathematics, from Euclid's proof that primes never run out to Fermat's and Gauss's laws of congruences, now the basis of internet cryptography.

10 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_prime_numbers["Prime numbers and their infinitude"]
  c_modular_arithmetic["Modular arithmetic congruences"]
  c_diophantine_equations["Diophantine equations"]
  c_hilberts_tenth_problem["Hilbert’s tenth problem"]
  c_public_key_cryptography_rsa["Public-key cryptography RSA, Diffie-Hellm…"]
  c_sums_of_squares["Sums of two and four squares"]
  c_fermat_euler_theorem["Fermat’s little theorem and Euler’s theor…"]
  c_primality_testing_and_factoring["Primality testing and integer factorisati…"]
  c_quadratic_reciprocity["Quadratic reciprocity"]
  c_fundamental_theorem_of_arithmetic["Fundamental theorem of arithmetic"]
  c_abc_conjecture(["abc conjecture"])
  c_computability(["Computability theory"])
  c_elliptic_curves(["Elliptic curves and the Mordell-W…"])
  c_euclid_infinitude_of_primes(["Euclid’s theorem there are infini…"])
  c_fermat_number_theory(["Fermat’s number theory"])
  c_group_theory(["Group theory"])
  c_landau_problems(["Landau’s problems on primes"])
  c_public_key_cryptography(["Public-key cryptography Diffie-He…"])
  c_quadratic_forms_and_class_groups(["Binary quadratic forms and Gauss…"])
  c_quantum_information(["Quantum information theory"])
  c_riemann_zeta_function(["Riemann zeta function and the Eul…"])
  c_shor_algorithm(["Shor’s algorithm"])
  c_diophantine_equations --> c_hilberts_tenth_problem
  c_fermat_euler_theorem --> c_primality_testing_and_factoring
  c_fermat_euler_theorem --> c_public_key_cryptography_rsa
  c_modular_arithmetic --> c_diophantine_equations
  c_modular_arithmetic --> c_fermat_euler_theorem
  c_modular_arithmetic --> c_public_key_cryptography_rsa
  c_modular_arithmetic --> c_quadratic_reciprocity
  c_modular_arithmetic --> c_sums_of_squares
  c_primality_testing_and_factoring --> c_public_key_cryptography_rsa
  c_prime_numbers --> c_fundamental_theorem_of_arithmetic
  c_prime_numbers --> c_hilberts_tenth_problem
  c_prime_numbers --> c_modular_arithmetic
  c_prime_numbers --> c_sums_of_squares
  c_computability --> c_hilberts_tenth_problem
  c_diophantine_equations --> c_abc_conjecture
  c_diophantine_equations --> c_elliptic_curves
  c_diophantine_equations --> c_fermat_number_theory
  c_elliptic_curves --> c_public_key_cryptography_rsa
  c_euclid_infinitude_of_primes --> c_modular_arithmetic
  c_euclid_infinitude_of_primes --> c_prime_numbers
  c_fermat_euler_theorem --> c_group_theory
  c_fermat_number_theory --> c_modular_arithmetic
  c_fermat_number_theory --> c_prime_numbers
  c_fundamental_theorem_of_arithmetic --> c_riemann_zeta_function
  c_hilberts_tenth_problem --> c_computability
  c_modular_arithmetic --> c_group_theory
  c_modular_arithmetic --> c_landau_problems
  c_modular_arithmetic --> c_public_key_cryptography
  c_modular_arithmetic --> c_shor_algorithm
  c_primality_testing_and_factoring --> c_quantum_information
  c_prime_numbers --> c_abc_conjecture
  c_prime_numbers --> c_landau_problems
  c_prime_numbers --> c_public_key_cryptography
  c_prime_numbers --> c_riemann_zeta_function
  c_prime_numbers --> c_shor_algorithm
  c_public_key_cryptography_rsa --> c_quantum_information
  c_quadratic_reciprocity --> c_quadratic_forms_and_class_groups
  c_sums_of_squares --> c_quadratic_forms_and_class_groups
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_diophantine_equations,c_fermat_euler_theorem,c_fundamental_theorem_of_arithmetic,c_hilberts_tenth_problem,c_modular_arithmetic,c_primality_testing_and_factoring,c_prime_numbers,c_public_key_cryptography_rsa,c_quadratic_reciprocity,c_sums_of_squares here
  class c_abc_conjecture,c_computability,c_elliptic_curves,c_euclid_infinitude_of_primes,c_fermat_number_theory,c_group_theory,c_landau_problems,c_public_key_cryptography,c_quadratic_forms_and_class_groups,c_quantum_information,c_riemann_zeta_function,c_shor_algorithm ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [MacTutor History of Mathematics: Diophantus of Alexandria](https://mathshistory.st-andrews.ac.uk/Biographies/Diophantus/) — O'Connor and Robertson | 1999 | popular | encyclopedia | [Diophantine equations](diophantine-equations.md) |
| 2 | ✅ [The Thirteen Books of Euclid's Elements (tr. T. L. Heath)](https://archive.org/details/bub_gb_UhgPAAAAIAAJ) — Euclid and Heath | 300 BCE | undergrad | historical-text | [Fundamental theorem of arithmetic](fundamental-theorem-of-arithmetic.md), [Prime numbers and their infinitude](prime-numbers.md) |
| 3 | 🔗 [Diophantus of Alexandria: A Study in the History of Greek Algebra (with translation of the Arithmetica)](https://archive.org/details/diophantusofalex00heatiala) — Alexandria and Heath | 250 | undergrad | historical-text | [Diophantine equations](diophantine-equations.md) |
| 4 | ✅ [Disquisitiones Arithmeticae](https://archive.org/details/disquisitionesa00gaus) — Gauss | 1801 | undergrad | historical-text | [Fundamental theorem of arithmetic](fundamental-theorem-of-arithmetic.md), [Modular arithmetic (congruences)](modular-arithmetic.md), [Quadratic reciprocity](quadratic-reciprocity.md) |
| 5 | ✅ [Hilbert’s Tenth Problem is Unsolvable](https://doi.org/10.1080/00029890.1973.11993265) — Davis | 1973 | undergrad | paper | [Hilbert's tenth problem](hilberts-tenth-problem.md) |
| 6 | ✅ [A method for obtaining digital signatures and public-key cryptosystems](https://doi.org/10.1145/359340.359342) — Rivest et al. | 1978 | undergrad | paper | [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md) |
| 7 | ✅ [A Classical Introduction to Modern Number Theory](https://doi.org/10.1007/978-1-4757-2103-4) — Ireland and Rosen | 1990 | undergrad | textbook | [Fermat's little theorem and Euler's theorem](fermat-euler-theorem.md), [Modular arithmetic (congruences)](modular-arithmetic.md), [Quadratic reciprocity](quadratic-reciprocity.md) |
| 8 | ✅ [An Introduction to Mathematical Cryptography](https://doi.org/10.1007/978-0-387-77993-5) — Hoffstein et al. | 2008 | undergrad | textbook | [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md) |
| 9 | ✅ [An Introduction to the Theory of Numbers](https://india.oup.com/product/an-introduction-to-the-theory-of-numbers-sixth-edition-9780199219865) — Hardy and Wright | 2008 | undergrad | textbook | [Fundamental theorem of arithmetic](fundamental-theorem-of-arithmetic.md), [Prime numbers and their infinitude](prime-numbers.md), [Diophantine equations](diophantine-equations.md) |
| 10 | ✅ [Prime Numbers: A Computational Perspective](https://doi.org/10.1007/0-387-28979-8) — Crandall and Pomerance | 2005 | grad | textbook | [Primality testing and integer factorisation](primality-testing-and-factoring.md) |
| 11 | ✅ [Réflexions sur la résolution algébrique des équations](https://fr.wikisource.org/wiki/M%C3%A9moires_extraits_des_recueils_de_l%E2%80%99Acad%C3%A9mie_royale_de_Berlin%2FR%C3%A9flexions_sur_la_r%C3%A9solution_alg%C3%A9brique_des_%C3%A9quations) — Lagrange | 1770 | research | historical-text | [Sums of two and four squares](sums-of-squares.md) |
| 12 | 🔗 [Enumerable sets are Diophantine](https://mathnet.ru/eng/dan35274) — Matiyasevich | 1970 | research | paper | [Hilbert's tenth problem](hilberts-tenth-problem.md) |
| 13 | ✅ [New directions in cryptography](https://doi.org/10.1109/TIT.1976.1055638) — Diffie and Hellman | 1976 | research | paper | [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md) |
| 14 | ✅ [Probabilistic algorithm for testing primality](https://doi.org/10.1016/0022-314X%2880%2990084-0) — Rabin | 1980 | research | paper | [Primality testing and integer factorisation](primality-testing-and-factoring.md) |
| 15 | ✅ [PRIMES is in P](https://doi.org/10.4007/annals.2004.160.781) — Agrawal et al. | 2004 | research | paper | [Primality testing and integer factorisation](primality-testing-and-factoring.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Fundamental theorem of arithmetic](fundamental-theorem-of-arithmetic.md) | theorem | 300 BCE | ★☆☆☆☆ | settled | 3 | 1 |
| [Prime numbers and their infinitude](prime-numbers.md) | theorem | 300 BCE | ★☆☆☆☆ | settled | 2 | 28 |
| [Diophantine equations](diophantine-equations.md) | problem | 250 | ★★☆☆☆ | active-research | 3 | 11 |
| [Fermat's little theorem and Euler's theorem](fermat-euler-theorem.md) | theorem | 1736 | ★☆☆☆☆ | settled | 2 | 2 |
| [Sums of two and four squares](sums-of-squares.md) | theorem | 1770 | ★★☆☆☆ | settled | 2 | 3 |
| [Modular arithmetic (congruences)](modular-arithmetic.md) | framework | 1801 | ★☆☆☆☆ | settled | 2 | 7 |
| [Quadratic reciprocity](quadratic-reciprocity.md) | theorem | 1801 | ★★☆☆☆ | settled | 2 | 6 |
| [Hilbert's tenth problem](hilberts-tenth-problem.md) | theorem | 1970 | ★★★★☆ | settled | 2 | 5 |
| [Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve crypto)](public-key-cryptography-rsa.md) | technique | 1976 | ★★☆☆☆ | active-research | 3 | 3 |
| [Primality testing and integer factorisation](primality-testing-and-factoring.md) | technique | 1980 | ★★☆☆☆ | active-research | 3 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
