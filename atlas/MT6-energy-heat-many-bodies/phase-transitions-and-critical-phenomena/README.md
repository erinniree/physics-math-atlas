# Phase transitions and the renormalisation group

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Phase transitions and the renormalisation group

Why water boils and magnets lose their magnetism at a sharp temperature, and why very different systems behave identically near such points. Wilson's renormalisation group explained this universality.

16 concepts · 27 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_renormalization_group["Renormalization group"]
  c_phase_transitions["Phase transitions"]
  c_universality["Universality and universality classes"]
  c_spin_glasses["Spin glasses"]
  c_critical_exponents["Critical exponents"]
  c_ising_model["Ising model"]
  c_landau_theory["Landau theory of phase transitions"]
  c_order_parameter["Order parameter"]
  c_scaling_hypothesis["Scaling hypothesis and scaling laws"]
  c_block_spin_scaling["Kadanoff block-spin construction"]
  c_critical_point["Critical point and critical opalescence"]
  c_glass_transition["The glass transition"]
  c_mermin_wagner_theorem["Mermin-Wagner theorem"]
  c_onsager_exact_solution["Onsager’s exact solution of the 2D Ising…"]
  c_hopfield_network["Hopfield networks and Boltzmann machines"]
  c_replica_symmetry_breaking["Replica symmetry breaking Parisi solution"]
  c_active_matter(["Active matter and flocking"])
  c_computational_complexity(["Computational complexity theory"])
  c_conformal_field_theory(["Conformal field theory"])
  c_effective_theories(["Effective theories"])
  c_emergence(["Emergence and complex systems"])
  c_ferromagnetism_exchange(["Ferromagnetism and the exchange i…"])
  c_glass_and_jamming(["Glass transition and jamming"])
  c_kosterlitz_thouless_transition(["Berezinskii-Kosterlitz-Thouless t…"])
  c_kpz_universality(["KPZ universality of growing inter…"])
  c_percolation(["Percolation"])
  c_spontaneous_symmetry_breaking(["Spontaneous symmetry breaking"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_block_spin_scaling --> c_renormalization_group
  c_critical_exponents --> c_renormalization_group
  c_critical_exponents --> c_scaling_hypothesis
  c_critical_exponents --> c_universality
  c_critical_point --> c_critical_exponents
  c_critical_point --> c_universality
  c_ising_model --> c_block_spin_scaling
  c_ising_model --> c_onsager_exact_solution
  c_ising_model --> c_renormalization_group
  c_ising_model --> c_spin_glasses
  c_landau_theory --> c_order_parameter
  c_landau_theory --> c_renormalization_group
  c_onsager_exact_solution --> c_critical_exponents
  c_onsager_exact_solution --> c_scaling_hypothesis
  c_order_parameter --> c_mermin_wagner_theorem
  c_phase_transitions --> c_critical_point
  c_phase_transitions --> c_glass_transition
  c_phase_transitions --> c_landau_theory
  c_phase_transitions --> c_renormalization_group
  c_phase_transitions --> c_spin_glasses
  c_phase_transitions --> c_universality
  c_renormalization_group --> c_universality
  c_scaling_hypothesis --> c_block_spin_scaling
  c_scaling_hypothesis --> c_renormalization_group
  c_spin_glasses --> c_glass_transition
  c_spin_glasses --> c_hopfield_network
  c_spin_glasses --> c_replica_symmetry_breaking
  c_universality --> c_renormalization_group
  c_conformal_field_theory --> c_renormalization_group
  c_ferromagnetism_exchange --> c_phase_transitions
  c_ferromagnetism_exchange --> c_spin_glasses
  c_glass_and_jamming --> c_spin_glasses
  c_glass_transition --> c_active_matter
  c_kosterlitz_thouless_transition --> c_renormalization_group
  c_landau_theory --> c_spontaneous_symmetry_breaking
  c_mermin_wagner_theorem --> c_kosterlitz_thouless_transition
  c_order_parameter --> c_spontaneous_symmetry_breaking
  c_percolation --> c_phase_transitions
  c_percolation --> c_renormalization_group
  c_percolation --> c_universality
  c_phase_transitions --> c_active_matter
  c_phase_transitions --> c_conformal_field_theory
  c_phase_transitions --> c_emergence
  c_phase_transitions --> c_glass_and_jamming
  c_phase_transitions --> c_kosterlitz_thouless_transition
  c_phase_transitions --> c_spontaneous_symmetry_breaking
  c_renormalization_group --> c_effective_theories
  c_renormalization_group --> c_kosterlitz_thouless_transition
  c_renormalization_group --> c_kpz_universality
  c_replica_symmetry_breaking --> c_computational_complexity
  c_spin_glasses --> c_computational_complexity
  c_spin_glasses --> c_glass_and_jamming
  c_spontaneous_symmetry_breaking --> c_mermin_wagner_theorem
  c_statistical_mechanics --> c_hopfield_network
  c_statistical_mechanics --> c_phase_transitions
  c_statistical_mechanics --> c_renormalization_group
  c_statistical_mechanics --> c_spin_glasses
  c_statistical_mechanics --> c_universality
  c_universality --> c_effective_theories
  c_universality --> c_emergence
  c_universality --> c_kpz_universality
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_block_spin_scaling,c_critical_exponents,c_critical_point,c_glass_transition,c_hopfield_network,c_ising_model,c_landau_theory,c_mermin_wagner_theorem,c_onsager_exact_solution,c_order_parameter,c_phase_transitions,c_renormalization_group,c_replica_symmetry_breaking,c_scaling_hypothesis,c_spin_glasses,c_universality here
  class c_active_matter,c_computational_complexity,c_conformal_field_theory,c_effective_theories,c_emergence,c_ferromagnetism_exchange,c_glass_and_jamming,c_kosterlitz_thouless_transition,c_kpz_universality,c_percolation,c_spontaneous_symmetry_breaking,c_statistical_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Scaling, universality, and renormalization: Three pillars of modern critical phenomena](https://doi.org/10.1103/RevModPhys.71.S358) — Stanley | 1999 | undergrad | survey | [Universality and universality classes](universality.md) |
| 2 | [Magnetism in Condensed Matter](https://openlibrary.org/isbn/9780198505921) — Blundell | 2001 | undergrad | textbook | [Spin glasses](spin-glasses.md) |
| 3 | ✅ [Statistical Mechanics: Entropy, Order Parameters, and Complexity](https://sethna.lassp.cornell.edu/statistical_mechanics_entropy_order_parameters_and_complexity) — Sethna | 2006 | undergrad | textbook | [Order parameter](order-parameter.md) |
| 4 | ✅ [Lectures on Statistical Physics](https://www.damtp.cam.ac.uk/user/tong/statphys.html) — Tong | 2012 | undergrad | lecture-notes | [Phase transitions](phase-transitions.md) |
| 5 | ✅ [Exactly Solved Models in Statistical Mechanics](https://archive.org/details/exactlysolvedmod0000baxt) — Baxter | 1982 | grad | textbook | [Onsager's exact solution of the 2D Ising model](onsager-exact-solution.md) |
| 6 | [Lectures on Phase Transitions and the Renormalization Group](https://openlibrary.org/works/OL4289742W) — Goldenfeld | 1992 | grad | textbook | [Critical point and critical opalescence](critical-point.md), [Phase transitions](phase-transitions.md), [Ising model](ising-model.md) |
| 7 | ✅ [Renormalization group theory: Its basis and formulation in statistical physics](https://doi.org/10.1103/RevModPhys.70.653) — Fisher | 1998 | grad | survey | [Universality and universality classes](universality.md) |
| 8 | ✅ [Statistical Physics of Fields](https://openlibrary.org/works/OL8332704W) — Kardar | 2007 | grad | textbook | [Landau theory of phase transitions](landau-theory.md), [Critical exponents](critical-exponents.md), [Universality and universality classes](universality.md) |
| 9 | ✅ [Lectures on Statistical Field Theory](https://www.damtp.cam.ac.uk/user/tong/sft.html) — Tong | 2017 | grad | lecture-notes | [Ising model](ising-model.md), [Kadanoff block-spin construction](block-spin-scaling.md) |
| 10 | ✅ [The Bakerian Lecture: On the continuity of the gaseous and liquid states of matter](https://doi.org/10.1098/rstl.1869.0021) — Andrews | 1869 | research | experiment | [Critical point and critical opalescence](critical-point.md) |
| 11 | Over de Continuiteit van den Gas- en Vloeistoftoestand — van der Waals | 1873 | research | historical-text | [Critical point and critical opalescence](critical-point.md) |
| 12 | ✅ [Beitrag zur Theorie des Ferromagnetismus](https://doi.org/10.1007/BF02980577) — Ising | 1925 | research | paper | [Ising model](ising-model.md) |
| 13 | ✅ On the theory of phase transitions — Landau | 1937 | research | paper | [Landau theory of phase transitions](landau-theory.md), [Order parameter](order-parameter.md) |
| 14 | ✅ [Crystal Statistics. I. A Two-Dimensional Model with an Order-Disorder Transition](https://doi.org/10.1103/PhysRev.65.117) — Onsager | 1944 | research | paper | [Onsager's exact solution of the 2D Ising model](onsager-exact-solution.md) |
| 15 | ✅ [Statistical Theory of Equations of State and Phase Transitions. I. Theory of Condensation](https://doi.org/10.1103/PhysRev.87.404) — Yang and Lee | 1952 | research | paper | [Phase transitions](phase-transitions.md) |
| 16 | ✅ [Equation of State in the Neighborhood of the Critical Point](https://doi.org/10.1063/1.1696618) — Widom | 1965 | research | paper | [Scaling hypothesis and scaling laws](scaling-hypothesis.md) |
| 17 | ✅ [Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models](https://doi.org/10.1103/PhysRevLett.17.1133) — Mermin and Wagner | 1966 | research | paper | [Mermin-Wagner theorem](mermin-wagner-theorem.md) |
| 18 | ✅ [Scaling laws for Ising models near Tc](https://doi.org/10.1103/PhysicsPhysiqueFizika.2.263) — Kadanoff | 1966 | research | paper | [Scaling hypothesis and scaling laws](scaling-hypothesis.md), [Kadanoff block-spin construction](block-spin-scaling.md) |
| 19 | ✅ [Renormalization Group and Critical Phenomena. I. Renormalization Group and the Kadanoff Scaling Picture](https://doi.org/10.1103/PhysRevB.4.3174) — Wilson | 1971 | research | paper | [Universality and universality classes](universality.md), [Renormalization group](renormalization-group.md) |
| 20 | ✅ [The renormalization group and the ε expansion](https://doi.org/10.1016/0370-1573%2874%2990023-4) — Wilson and Kogut | 1974 | research | survey | [Renormalization group](renormalization-group.md) |
| 21 | ✅ [Theory of spin glasses](https://doi.org/10.1088/0305-4608/5/5/017) — Edwards and Anderson | 1975 | research | paper | [Spin glasses](spin-glasses.md) |
| 22 | ✅ [Infinite Number of Order Parameters for Spin-Glasses](https://doi.org/10.1103/PhysRevLett.43.1754) — Parisi | 1979 | research | paper | [Spin glasses](spin-glasses.md), [Replica symmetry breaking (Parisi solution)](replica-symmetry-breaking.md) |
| 23 | ✅ [Neural networks and physical systems with emergent collective computational abilities](https://doi.org/10.1073/pnas.79.8.2554) — Hopfield | 1982 | research | paper | [Hopfield networks and Boltzmann machines](hopfield-network.md) |
| 24 | ✅ [A Learning Algorithm for Boltzmann Machines](https://doi.org/10.1207/s15516709cog0901_7) — Ackley et al. | 1985 | research | paper | [Hopfield networks and Boltzmann machines](hopfield-network.md) |
| 25 | Spin Glass Theory and Beyond — Mezard et al. | 1987 | research | book | [Spin glasses](spin-glasses.md), [Replica symmetry breaking (Parisi solution)](replica-symmetry-breaking.md) |
| 26 | ✅ [Supercooled liquids and the glass transition](https://doi.org/10.1038/35065704) — Debenedetti and Stillinger | 2001 | research | survey | [The glass transition](glass-transition.md) |
| 27 | ✅ [The Parisi formula](https://doi.org/10.4007/annals.2006.163.221) — Talagrand | 2006 | research | paper | [Spin glasses](spin-glasses.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Critical point and critical opalescence](critical-point.md) | discovery | 1869 | ★★☆☆☆ | settled | 3 | 8 |
| [Phase transitions](phase-transitions.md) | framework | 1873 | ★★★☆☆ | settled | 3 | 14 |
| [Ising model](ising-model.md) | structure | 1925 | ★★☆☆☆ | settled | 3 | 9 |
| [Landau theory of phase transitions](landau-theory.md) | theory | 1937 | ★★★☆☆ | settled | 3 | 7 |
| [Order parameter](order-parameter.md) | structure | 1937 | ★★★☆☆ | settled | 2 | 2 |
| [Onsager's exact solution of the 2D Ising model](onsager-exact-solution.md) | theorem | 1944 | ★★★★☆ | settled | 2 | 3 |
| [Critical exponents](critical-exponents.md) | law | 1945 | ★★★☆☆ | settled | 2 | 7 |
| [Universality and universality classes](universality.md) | discovery | 1945 | ★★★★☆ | settled | 4 | 14 |
| [Scaling hypothesis and scaling laws](scaling-hypothesis.md) | theory | 1965 | ★★★★☆ | settled | 3 | 6 |
| [Kadanoff block-spin construction](block-spin-scaling.md) | technique | 1966 | ★★★★☆ | settled | 2 | 5 |
| [Mermin-Wagner theorem](mermin-wagner-theorem.md) | theorem | 1966 | ★★★★☆ | settled | 2 | 3 |
| [Renormalization group](renormalization-group.md) | framework | 1971 | ★★★★☆ | settled | 4 | 18 |
| [Spin glasses](spin-glasses.md) | structure | 1975 | ★★★★☆ | active-research | 5 | 7 |
| [Replica symmetry breaking (Parisi solution)](replica-symmetry-breaking.md) | technique | 1979 | ★★★★★ | active-research | 2 | 4 |
| [Hopfield networks and Boltzmann machines](hopfield-network.md) | framework | 1982 | ★★★☆☆ | active-research | 2 | 4 |
| [The glass transition](glass-transition.md) | problem | 2001 | ★★★★★ | open-problem | 1 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
