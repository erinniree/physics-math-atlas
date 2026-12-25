# Ergodic theory

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Ergodic theory

When does following one system for a long time tell you the same as averaging over all its states? Ergodic theory answers this, linking dynamics to statistical physics and, surprisingly, to number theory.

5 concepts · 10 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_ergodic_theorem["Ergodic theorems Birkhoff and von Neumann"]
  c_hyperbolic_dynamics["Hyperbolic dynamics and structural stabil…"]
  c_homogeneous_dynamics["Homogeneous dynamics and rigidity"]
  c_kolmogorov_sinai_entropy["Kolmogorov-Sinai entropy"]
  c_ergodic_ramsey_theory["Ergodic Ramsey theory Furstenberg multipl…"]
  c_differential_geometry(["Differential geometry of curves a…"])
  c_dynamical_systems(["Dynamical systems"])
  c_information_theory(["Information theory"])
  c_lie_groups_lie_algebras(["Lie groups and Lie algebras"])
  c_lyapunov_exponents(["Lyapunov exponents"])
  c_measure_theory(["Measure theory"])
  c_prime_numbers(["Prime numbers and their infinitude"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_smale_horseshoe(["Smale horseshoe"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_ergodic_ramsey_theory --> c_homogeneous_dynamics
  c_ergodic_theorem --> c_ergodic_ramsey_theory
  c_ergodic_theorem --> c_homogeneous_dynamics
  c_ergodic_theorem --> c_hyperbolic_dynamics
  c_ergodic_theorem --> c_kolmogorov_sinai_entropy
  c_kolmogorov_sinai_entropy --> c_hyperbolic_dynamics
  c_differential_geometry --> c_hyperbolic_dynamics
  c_dynamical_systems --> c_ergodic_theorem
  c_ergodic_theorem --> c_statistical_mechanics
  c_homogeneous_dynamics --> c_prime_numbers
  c_hyperbolic_dynamics --> c_statistical_mechanics
  c_information_theory --> c_kolmogorov_sinai_entropy
  c_lie_groups_lie_algebras --> c_homogeneous_dynamics
  c_lyapunov_exponents --> c_kolmogorov_sinai_entropy
  c_measure_theory --> c_ergodic_theorem
  c_prime_numbers --> c_ergodic_ramsey_theory
  c_probability_theory --> c_ergodic_theorem
  c_smale_horseshoe --> c_hyperbolic_dynamics
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_ergodic_ramsey_theory,c_ergodic_theorem,c_homogeneous_dynamics,c_hyperbolic_dynamics,c_kolmogorov_sinai_entropy here
  class c_differential_geometry,c_dynamical_systems,c_information_theory,c_lie_groups_lie_algebras,c_lyapunov_exponents,c_measure_theory,c_prime_numbers,c_probability_theory,c_smale_horseshoe,c_statistical_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | An Introduction to Ergodic Theory — Walters | 1982 | grad | textbook | [Ergodic theorems (Birkhoff and von Neumann)](ergodic-theorem.md), [Kolmogorov-Sinai entropy](kolmogorov-sinai-entropy.md) |
| 2 | ✅ [Introduction to the Modern Theory of Dynamical Systems](https://doi.org/10.1017/CBO9780511809187) — Katok and Hasselblatt | 1995 | grad | textbook | [Hyperbolic dynamics and structural stability](hyperbolic-dynamics.md) |
| 3 | ✅ [Ergodic Theory with a view towards Number Theory](https://doi.org/10.1007/978-0-85729-021-2) — Einsiedler and Ward | 2011 | grad | textbook | [Ergodic Ramsey theory (Furstenberg multiple recurrence)](ergodic-ramsey-theory.md), [Homogeneous dynamics and rigidity](homogeneous-dynamics.md) |
| 4 | ✅ [Proof of the ergodic theorem](https://doi.org/10.1073/pnas.17.12.656) — Birkhoff | 1931 | research | paper | [Ergodic theorems (Birkhoff and von Neumann)](ergodic-theorem.md) |
| 5 | ✅ [Proof of the quasi-ergodic hypothesis](https://doi.org/10.1073/pnas.18.1.70) — von Neumann | 1932 | research | paper | [Ergodic theorems (Birkhoff and von Neumann)](ergodic-theorem.md) |
| 6 | ⚠️ A new metric invariant of transitive dynamical systems and automorphisms of Lebesgue spaces — Kolmogorov | 1958 | research | paper | [Kolmogorov-Sinai entropy](kolmogorov-sinai-entropy.md) |
| 7 | On the notion of entropy of a dynamical system — Sinai | 1959 | research | paper | [Kolmogorov-Sinai entropy](kolmogorov-sinai-entropy.md) |
| 8 | ✅ [Differentiable dynamical systems](https://doi.org/10.1090/S0002-9904-1967-11798-1) — Smale | 1967 | research | paper | [Hyperbolic dynamics and structural stability](hyperbolic-dynamics.md) |
| 9 | ✅ [Ergodic behavior of diagonal measures and a theorem of Szemerédi on arithmetic progressions](https://doi.org/10.1007/BF02813304) — Furstenberg | 1977 | research | paper | [Ergodic Ramsey theory (Furstenberg multiple recurrence)](ergodic-ramsey-theory.md) |
| 10 | Formes quadratiques indéfinies et flots unipotents sur les espaces homogènes — Margulis | 1987 | research | paper | [Homogeneous dynamics and rigidity](homogeneous-dynamics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Ergodic theorems (Birkhoff and von Neumann)](ergodic-theorem.md) | theorem | 1931 | ★★★★☆ | settled | 3 | 6 |
| [Kolmogorov-Sinai entropy](kolmogorov-sinai-entropy.md) | structure | 1958 | ★★★★☆ | settled | 3 | 5 |
| [Hyperbolic dynamics and structural stability](hyperbolic-dynamics.md) | theory | 1967 | ★★★★★ | active-research | 2 | 5 |
| [Ergodic Ramsey theory (Furstenberg multiple recurrence)](ergodic-ramsey-theory.md) | theorem | 1977 | ★★★★★ | active-research | 2 | 4 |
| [Homogeneous dynamics and rigidity](homogeneous-dynamics.md) | theory | 1987 | ★★★★★ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
