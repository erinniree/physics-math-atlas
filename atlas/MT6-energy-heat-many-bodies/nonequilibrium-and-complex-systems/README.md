# Non-equilibrium and complex systems

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Non-equilibrium and complex systems

Systems driven away from balance, such as living things, glasses, networks and avalanches. Includes the thermodynamics of information, fluctuation theorems, spin glasses and network science.

14 concepts · 28 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_emergence["Emergence and complex systems"]
  c_active_matter["Active matter and flocking"]
  c_stochastic_thermodynamics["Stochastic thermodynamics"]
  c_dissipative_structures["Dissipative structures and self-organisat…"]
  c_fluctuation_dissipation_theorem["Fluctuation-dissipation theorem and linea…"]
  c_fluctuation_theorems["Fluctuation theorems Jarzynski and Crooks"]
  c_landauer_principle["Landauer’s principle"]
  c_langevin_equation["Langevin equation"]
  c_scale_free_networks["Scale-free networks and preferential atta…"]
  c_kpz_universality["KPZ universality of growing interfaces"]
  c_maxwell_demon["Maxwell’s demon"]
  c_onsager_reciprocal_relations["Onsager reciprocal relations"]
  c_self_organized_criticality["Self-organized criticality"]
  c_small_world_networks["Small-world networks"]
  c_arrow_of_time(["The arrow of time and the reversi…"])
  c_boltzmann_entropy(["Boltzmann entropy S = k log W"])
  c_brownian_motion(["Brownian motion Wiener process"])
  c_graph_theory(["Graph theory and the Königsberg b…"])
  c_information_theory(["Information theory"])
  c_phase_transitions(["Phase transitions"])
  c_quantum_information(["Quantum information theory"])
  c_second_law_of_thermodynamics(["Second law of thermodynamics"])
  c_spontaneous_symmetry_breaking(["Spontaneous symmetry breaking"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_stochastic_processes(["Stochastic processes"])
  c_universality(["Universality and universality cla…"])
  c_dissipative_structures --> c_active_matter
  c_dissipative_structures --> c_emergence
  c_emergence --> c_active_matter
  c_fluctuation_dissipation_theorem --> c_fluctuation_theorems
  c_fluctuation_dissipation_theorem --> c_stochastic_thermodynamics
  c_fluctuation_theorems --> c_stochastic_thermodynamics
  c_landauer_principle --> c_stochastic_thermodynamics
  c_langevin_equation --> c_kpz_universality
  c_langevin_equation --> c_stochastic_thermodynamics
  c_maxwell_demon --> c_landauer_principle
  c_onsager_reciprocal_relations --> c_dissipative_structures
  c_onsager_reciprocal_relations --> c_fluctuation_dissipation_theorem
  c_scale_free_networks --> c_emergence
  c_self_organized_criticality --> c_emergence
  c_small_world_networks --> c_scale_free_networks
  c_stochastic_thermodynamics --> c_active_matter
  c_arrow_of_time --> c_fluctuation_theorems
  c_boltzmann_entropy --> c_maxwell_demon
  c_brownian_motion --> c_fluctuation_dissipation_theorem
  c_brownian_motion --> c_langevin_equation
  c_emergence --> c_spontaneous_symmetry_breaking
  c_graph_theory --> c_scale_free_networks
  c_graph_theory --> c_small_world_networks
  c_information_theory --> c_landauer_principle
  c_kpz_universality --> c_stochastic_processes
  c_landauer_principle --> c_quantum_information
  c_langevin_equation --> c_stochastic_processes
  c_maxwell_demon --> c_information_theory
  c_phase_transitions --> c_active_matter
  c_phase_transitions --> c_emergence
  c_second_law_of_thermodynamics --> c_fluctuation_theorems
  c_second_law_of_thermodynamics --> c_maxwell_demon
  c_second_law_of_thermodynamics --> c_onsager_reciprocal_relations
  c_spontaneous_symmetry_breaking --> c_emergence
  c_statistical_mechanics --> c_emergence
  c_statistical_mechanics --> c_onsager_reciprocal_relations
  c_stochastic_thermodynamics --> c_quantum_information
  c_universality --> c_emergence
  c_universality --> c_kpz_universality
  c_universality --> c_self_organized_criticality
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_active_matter,c_dissipative_structures,c_emergence,c_fluctuation_dissipation_theorem,c_fluctuation_theorems,c_kpz_universality,c_landauer_principle,c_langevin_equation,c_maxwell_demon,c_onsager_reciprocal_relations,c_scale_free_networks,c_self_organized_criticality,c_small_world_networks,c_stochastic_thermodynamics here
  class c_arrow_of_time,c_boltzmann_entropy,c_brownian_motion,c_graph_theory,c_information_theory,c_phase_transitions,c_quantum_information,c_second_law_of_thermodynamics,c_spontaneous_symmetry_breaking,c_statistical_mechanics,c_stochastic_processes,c_universality ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [More Is Different](https://doi.org/10.1126/science.177.4047.393) — Anderson | 1972 | popular | paper | [Emergence and complex systems](emergence.md) |
| 2 | Order Out of Chaos: Man's New Dialogue with Nature — Prigogine and Stengers | 1984 | popular | popular-book | [Dissipative structures and self-organisation](dissipative-structures.md) |
| 3 | How Nature Works: The Science of Self-Organized Criticality — Bak | 1996 | popular | popular-book | [Self-organized criticality](self-organized-criticality.md) |
| 4 | Complexity: A Guided Tour — Mitchell | 2009 | popular | popular-book | [Emergence and complex systems](emergence.md) |
| 5 | ✅ [The Theory of Everything](https://doi.org/10.1073/pnas.97.1.28) — Laughlin and Pines | 2000 | intro | paper | [Emergence and complex systems](emergence.md) |
| 6 | ✅ [Introduction to Complexity](https://www.complexityexplorer.org/courses/185-introduction-to-complexity) — Mitchell | 2013 | intro | course | [Emergence and complex systems](emergence.md) |
| 7 | ✅ [Paul Langevin's 1908 paper "On the Theory of Brownian Motion"](https://doi.org/10.1119/1.18725) — Lemons and Gythiel | 1997 | undergrad | paper | [Langevin equation](langevin-equation.md) |
| 8 | ✅ [Network Science](http://barabasi.com/networksciencebook) — Barabasi | 2016 | undergrad | textbook | [Small-world networks](small-world-networks.md), [Scale-free networks and preferential attachment](scale-free-networks.md) |
| 9 | Stochastic Processes in Physics and Chemistry — van Kampen | 1981 | grad | textbook | [Langevin equation](langevin-equation.md) |
| 10 | [Principles of Condensed Matter Physics](https://openlibrary.org/isbn/9780521794503) — Chaikin and Lubensky | 1995 | grad | textbook | [Onsager reciprocal relations](onsager-reciprocal-relations.md) |
| 11 | ✅ [Stochastic thermodynamics, fluctuation theorems and molecular machines](https://doi.org/10.1088/0034-4885/75/12/126001) — Seifert | 2012 | grad | survey | [Fluctuation theorems (Jarzynski and Crooks)](fluctuation-theorems.md), [Stochastic thermodynamics](stochastic-thermodynamics.md) |
| 12 | ✅ [Thermodynamics of information](https://doi.org/10.1038/nphys3230) — Parrondo et al. | 2015 | grad | survey | [Maxwell's demon](maxwell-demon.md), [Landauer's principle](landauer-principle.md), [Stochastic thermodynamics](stochastic-thermodynamics.md) |
| 13 | ✅ [Uber die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen](https://doi.org/10.1007/BF01341281) — Szilard | 1929 | research | paper | [Maxwell's demon](maxwell-demon.md) |
| 14 | ✅ [Reciprocal Relations in Irreversible Processes. I.](https://doi.org/10.1103/PhysRev.37.405) — Onsager | 1931 | research | paper | [Onsager reciprocal relations](onsager-reciprocal-relations.md) |
| 15 | ✅ [Irreversibility and Generalized Noise](https://doi.org/10.1103/PhysRev.83.34) — Callen and Welton | 1951 | research | paper | [Fluctuation-dissipation theorem and linear response](fluctuation-dissipation-theorem.md) |
| 16 | ✅ [The chemical basis of morphogenesis](https://doi.org/10.1098/rstb.1952.0012) — Turing | 1952 | research | paper | [Dissipative structures and self-organisation](dissipative-structures.md) |
| 17 | ✅ [Statistical-Mechanical Theory of Irreversible Processes. I.](https://doi.org/10.1143/JPSJ.12.570) — Kubo | 1957 | research | paper | [Fluctuation-dissipation theorem and linear response](fluctuation-dissipation-theorem.md) |
| 18 | ✅ [Irreversibility and Heat Generation in the Computing Process](https://doi.org/10.1147/rd.53.0183) — Landauer | 1961 | research | paper | [Landauer's principle](landauer-principle.md) |
| 19 | Thermodynamic Theory of Structure, Stability and Fluctuations — Glansdorff and Prigogine | 1971 | research | book | [Dissipative structures and self-organisation](dissipative-structures.md) |
| 20 | ✅ [The thermodynamics of computation - a review](https://doi.org/10.1007/BF02084158) — Bennett | 1982 | research | survey | [Maxwell's demon](maxwell-demon.md) |
| 21 | ✅ [Dynamic Scaling of Growing Interfaces](https://doi.org/10.1103/PhysRevLett.56.889) — Kardar et al. | 1986 | research | paper | [KPZ universality of growing interfaces](kpz-universality.md) |
| 22 | ✅ [Self-organized criticality: An explanation of the 1/f noise](https://doi.org/10.1103/PhysRevLett.59.381) — Bak et al. | 1987 | research | paper | [Self-organized criticality](self-organized-criticality.md) |
| 23 | ✅ [Novel Type of Phase Transition in a System of Self-Driven Particles](https://doi.org/10.1103/PhysRevLett.75.1226) — Vicsek et al. | 1995 | research | paper | [Active matter and flocking](active-matter.md) |
| 24 | ✅ [Nonequilibrium Equality for Free Energy Differences](https://doi.org/10.1103/PhysRevLett.78.2690) — Jarzynski | 1997 | research | paper | [Fluctuation theorems (Jarzynski and Crooks)](fluctuation-theorems.md) |
| 25 | ✅ [Collective dynamics of small-world networks](https://doi.org/10.1038/30918) — Watts and Strogatz | 1998 | research | paper | [Small-world networks](small-world-networks.md) |
| 26 | ✅ [Emergence of Scaling in Random Networks](https://doi.org/10.1126/science.286.5439.509) — Barabási and Albert | 1999 | research | paper | [Scale-free networks and preferential attachment](scale-free-networks.md) |
| 27 | ✅ [Entropy production fluctuation theorem and the nonequilibrium work relation for free energy differences](https://doi.org/10.1103/PhysRevE.60.2721) — Crooks | 1999 | research | paper | [Fluctuation theorems (Jarzynski and Crooks)](fluctuation-theorems.md) |
| 28 | ✅ [Hydrodynamics of soft active matter](https://doi.org/10.1103/RevModPhys.85.1143) — Marchetti et al. | 2013 | research | survey | [Active matter and flocking](active-matter.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Langevin equation](langevin-equation.md) | technique | 1908 | ★★★☆☆ | settled | 2 | 4 |
| [Maxwell's demon](maxwell-demon.md) | problem | 1929 | ★★☆☆☆ | settled | 3 | 6 |
| [Onsager reciprocal relations](onsager-reciprocal-relations.md) | theorem | 1931 | ★★★★☆ | settled | 2 | 3 |
| [Fluctuation-dissipation theorem and linear response](fluctuation-dissipation-theorem.md) | theorem | 1951 | ★★★★☆ | settled | 2 | 7 |
| [Dissipative structures and self-organisation](dissipative-structures.md) | theory | 1952 | ★★★☆☆ | settled | 3 | 3 |
| [Landauer's principle](landauer-principle.md) | law | 1961 | ★★★☆☆ | settled | 2 | 6 |
| [Emergence and complex systems](emergence.md) | framework | 1972 | ★★☆☆☆ | active-research | 4 | 8 |
| [KPZ universality of growing interfaces](kpz-universality.md) | law | 1986 | ★★★★★ | active-research | 1 | 4 |
| [Self-organized criticality](self-organized-criticality.md) | theory | 1987 | ★★★☆☆ | active-research | 2 | 4 |
| [Active matter and flocking](active-matter.md) | theory | 1995 | ★★★★☆ | active-research | 2 | 3 |
| [Fluctuation theorems (Jarzynski and Crooks)](fluctuation-theorems.md) | theorem | 1997 | ★★★★☆ | active-research | 3 | 7 |
| [Small-world networks](small-world-networks.md) | discovery | 1998 | ★★☆☆☆ | settled | 2 | 5 |
| [Scale-free networks and preferential attachment](scale-free-networks.md) | theory | 1999 | ★★☆☆☆ | active-research | 2 | 7 |
| [Stochastic thermodynamics](stochastic-thermodynamics.md) | framework | 2012 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
