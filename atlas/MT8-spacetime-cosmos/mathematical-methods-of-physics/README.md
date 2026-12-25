# Mathematics in physics

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › Mathematics in physics

The mathematical tools physics runs on and the physics that inspired new mathematics, together with the question of why mathematics is so unreasonably effective at describing nature.

4 concepts · 9 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_unreasonable_effectiveness["The unreasonable effectiveness of mathema…"]
  c_conformal_field_theory["Conformal field theory"]
  c_integrable_systems["Integrable systems and the Bethe ansatz"]
  c_mathematical_methods_classics["Mathematical methods of physics the class…"]
  c_calculus(["Calculus differential and integral"])
  c_chern_simons_knot_invariants(["Chern-Simons theory and knot inva…"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_functional_analysis(["Functional analysis"])
  c_gauge_fields_as_connections(["Gauge fields as connections on fi…"])
  c_group_theory_in_quantum_mechanics(["Group theory and representations…"])
  c_hilbert_space(["Hilbert space"])
  c_holography_ads_cft(["AdS/CFT correspondence"])
  c_linear_algebra(["Linear algebra"])
  c_philosophy_of_mathematics(["Philosophy of mathematics what ar…"])
  c_scientific_realism(["Scientific realism and structural…"])
  c_integrable_systems --> c_conformal_field_theory
  c_calculus --> c_mathematical_methods_classics
  c_complex_analysis --> c_conformal_field_theory
  c_conformal_field_theory --> c_holography_ads_cft
  c_integrable_systems --> c_chern_simons_knot_invariants
  c_integrable_systems --> c_holography_ads_cft
  c_linear_algebra --> c_mathematical_methods_classics
  c_mathematical_methods_classics --> c_fourier_analysis
  c_mathematical_methods_classics --> c_functional_analysis
  c_mathematical_methods_classics --> c_hilbert_space
  c_philosophy_of_mathematics --> c_unreasonable_effectiveness
  c_scientific_realism --> c_unreasonable_effectiveness
  c_unreasonable_effectiveness --> c_gauge_fields_as_connections
  c_unreasonable_effectiveness --> c_group_theory_in_quantum_mechanics
  c_unreasonable_effectiveness --> c_philosophy_of_mathematics
  c_unreasonable_effectiveness --> c_scientific_realism
  classDef here fill:#f4f4dc,stroke:#bcbd22
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_conformal_field_theory,c_integrable_systems,c_mathematical_methods_classics,c_unreasonable_effectiveness here
  class c_calculus,c_chern_simons_knot_invariants,c_complex_analysis,c_fourier_analysis,c_functional_analysis,c_gauge_fields_as_connections,c_group_theory_in_quantum_mechanics,c_hilbert_space,c_holography_ads_cft,c_linear_algebra,c_philosophy_of_mathematics,c_scientific_realism ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The unreasonable effectiveness of mathematics in the natural sciences](https://doi.org/10.1002/cpa.3160130102) — Wigner | 1960 | popular | paper | [The unreasonable effectiveness of mathematics](unreasonable-effectiveness.md) |
| 2 | ✅ [The Unreasonable Effectiveness of Mathematics](https://doi.org/10.2307/2321982) — Hamming | 1980 | popular | paper | [The unreasonable effectiveness of mathematics](unreasonable-effectiveness.md) |
| 3 | ✅ [Mathematical Methods in the Physical Sciences](https://archive.org/details/mathematicalmeth00boas) — Boas | 1966 | intro | textbook | [Mathematical methods of physics (the classic toolkit)](mathematical-methods-classics.md) |
| 4 | ✅ [Mathematical Methods for Physicists](https://archive.org/details/mathematicalmeth0000arfk) — Arfken et al. | 1966 | undergrad | textbook | [Mathematical methods of physics (the classic toolkit)](mathematical-methods-classics.md) |
| 5 | ✅ [Methods of Mathematical Physics](https://archive.org/details/methodsofmathema0002cour) — Courant and Hilbert | 1924 | grad | textbook | [Mathematical methods of physics (the classic toolkit)](mathematical-methods-classics.md) |
| 6 | ✅ [Exactly Solved Models in Statistical Mechanics](https://archive.org/details/exactlysolvedmod0000baxt) — Baxter | 1982 | grad | textbook | [Integrable systems and the Bethe ansatz](integrable-systems.md) |
| 7 | ⚠️ [Conformal Field Theory](https://openlibrary.org/works/OL3276255W) — Di Francesco et al. | 1997 | grad | textbook | [Conformal field theory](conformal-field-theory.md) |
| 8 | ✅ [Zur Theorie der Metalle I. Eigenwerte und Eigenfunktionen der linearen Atomkette](https://doi.org/10.1007/BF01341708) — Bethe | 1931 | research | paper | [Integrable systems and the Bethe ansatz](integrable-systems.md) |
| 9 | ✅ [Infinite conformal symmetry in two-dimensional quantum field theory](https://doi.org/10.1016/0550-3213%2884%2990052-X) — Belavin et al. | 1984 | research | paper | [Conformal field theory](conformal-field-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Mathematical methods of physics (the classic toolkit)](mathematical-methods-classics.md) | technique | 1924 | ★★☆☆☆ | settled | 3 | 2 |
| [Integrable systems and the Bethe ansatz](integrable-systems.md) | technique | 1931 | ★★★★☆ | active-research | 2 | 8 |
| [The unreasonable effectiveness of mathematics](unreasonable-effectiveness.md) | problem | 1960 | ★☆☆☆☆ | open-problem | 2 | 8 |
| [Conformal field theory](conformal-field-theory.md) | framework | 1984 | ★★★★☆ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
