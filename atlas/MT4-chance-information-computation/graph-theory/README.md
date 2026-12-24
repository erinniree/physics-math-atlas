# Graph theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Graph theory

Networks of points joined by lines, from Euler's bridges of Konigsberg to the four-colour theorem, random graphs and the networks of the internet and society.

9 concepts · 19 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_graph_theory["Graph theory and the Königsberg bridges"]
  c_expander_graphs["Expander graphs"]
  c_network_flows_and_matching["Network flows, matchings and the max-flow…"]
  c_random_graphs["Random graphs Erdős-Rényi"]
  c_four_colour_theorem["The four-colour theorem"]
  c_trees_and_spanning_trees["Trees, Cayley’s formula and the matrix-tr…"]
  c_complex_networks["Complex networks small worlds and scale-f…"]
  c_graph_minors["Graph minors theorem Robertson-Seymour"]
  c_threshold_phenomena["Thresholds and the Kahn-Kalai conjecture"]
  c_algorithm_analysis(["Algorithms and their analysis"])
  c_causal_inference(["Causal inference"])
  c_error_correcting_codes(["Error-correcting codes"])
  c_extremal_combinatorics(["Extremal combinatorics"])
  c_hodge_theory_of_matroids(["Hodge theory beyond geometry log-…"])
  c_linear_algebra(["Linear algebra"])
  c_linear_programming(["Linear programming and duality"])
  c_network_models(["Network models small worlds and s…"])
  c_phase_transitions(["Phase transitions"])
  c_probabilistic_method(["The probabilistic method"])
  c_proof(["Mathematical proof"])
  c_randomness_and_derandomization(["Randomized algorithms and derando…"])
  c_four_colour_theorem --> c_graph_minors
  c_graph_theory --> c_complex_networks
  c_graph_theory --> c_expander_graphs
  c_graph_theory --> c_four_colour_theorem
  c_graph_theory --> c_graph_minors
  c_graph_theory --> c_network_flows_and_matching
  c_graph_theory --> c_random_graphs
  c_graph_theory --> c_trees_and_spanning_trees
  c_random_graphs --> c_complex_networks
  c_random_graphs --> c_expander_graphs
  c_random_graphs --> c_threshold_phenomena
  c_trees_and_spanning_trees --> c_network_flows_and_matching
  c_algorithm_analysis --> c_network_flows_and_matching
  c_error_correcting_codes --> c_expander_graphs
  c_expander_graphs --> c_error_correcting_codes
  c_expander_graphs --> c_randomness_and_derandomization
  c_four_colour_theorem --> c_proof
  c_graph_minors --> c_algorithm_analysis
  c_graph_theory --> c_causal_inference
  c_graph_theory --> c_extremal_combinatorics
  c_graph_theory --> c_hodge_theory_of_matroids
  c_graph_theory --> c_network_models
  c_linear_algebra --> c_expander_graphs
  c_linear_algebra --> c_trees_and_spanning_trees
  c_linear_programming --> c_network_flows_and_matching
  c_network_flows_and_matching --> c_algorithm_analysis
  c_probabilistic_method --> c_expander_graphs
  c_probabilistic_method --> c_random_graphs
  c_probabilistic_method --> c_threshold_phenomena
  c_proof --> c_four_colour_theorem
  c_proof --> c_graph_theory
  c_random_graphs --> c_phase_transitions
  c_randomness_and_derandomization --> c_expander_graphs
  c_threshold_phenomena --> c_phase_transitions
  c_trees_and_spanning_trees --> c_algorithm_analysis
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_complex_networks,c_expander_graphs,c_four_colour_theorem,c_graph_minors,c_graph_theory,c_network_flows_and_matching,c_random_graphs,c_threshold_phenomena,c_trees_and_spanning_trees here
  class c_algorithm_analysis,c_causal_inference,c_error_correcting_codes,c_extremal_combinatorics,c_hodge_theory_of_matroids,c_linear_algebra,c_linear_programming,c_network_models,c_phase_transitions,c_probabilistic_method,c_proof,c_randomness_and_derandomization ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | Four Colors Suffice: How the Map Problem Was Solved — Wilson | 2002 | popular | popular-book | [The four-colour theorem](four-colour-theorem.md) |
| 2 | ✅ [Solutio problematis ad geometriam situs pertinentis](https://scholarlycommons.pacific.edu/euler-works/53/) — Euler | 1736 | intro | historical-text | [Graph theory and the Königsberg bridges](graph-theory.md) |
| 3 | 🔗 [A theorem on trees](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/) — Cayley | 1889 | undergrad | historical-text | [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md) |
| 4 | ✅ [Proofs from THE BOOK](https://doi.org/10.1007/978-3-662-57265-8) — Aigner and Ziegler | 1998 | undergrad | book | [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md) |
| 5 | Graph Theory — Bondy and Murty | 2008 | undergrad | textbook | [Graph theory and the Königsberg bridges](graph-theory.md) |
| 6 | Networks (2nd ed.) — Newman | 2018 | undergrad | textbook | [Complex networks: small worlds and scale-free graphs](complex-networks.md) |
| 7 | Random Graphs (2nd ed.) — Bollobás | 2001 | grad | textbook | [Random graphs (Erdős-Rényi)](random-graphs.md) |
| 8 | ✅ [Expander graphs and their applications](https://doi.org/10.1090/S0273-0979-06-01126-8) — Hoory et al. | 2006 | grad | survey | [Expander graphs](expander-graphs.md) |
| 9 | ✅ [Graph Theory (5th ed.)](https://diestel-graph-theory.com/) — Diestel | 2017 | grad | textbook | [Graph theory and the Königsberg bridges](graph-theory.md), [Graph minors theorem (Robertson-Seymour)](graph-minors.md) |
| 10 | ✅ [Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird](https://doi.org/10.1002/andp.18471481202) — Kirchhoff | 1847 | research | historical-text | [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md) |
| 11 | ✅ [Maximal Flow Through a Network](https://doi.org/10.4153/CJM-1956-045-5) — Ford and Fulkerson | 1956 | research | paper | [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md) |
| 12 | 🔗 [On the evolution of random graphs](https://static.renyi.hu/~p_erdos/1960-10.pdf) — Erdős and Rényi | 1960 | research | paper | [Random graphs (Erdős-Rényi)](random-graphs.md) |
| 13 | ✅ [Paths, Trees, and Flowers](https://doi.org/10.4153/CJM-1965-045-4) — Edmonds | 1965 | research | paper | [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md) |
| 14 | ✅ [Every planar map is four colorable. Part I: Discharging](https://doi.org/10.1215/ijm/1256049011) — Appel and Haken | 1977 | research | paper | [The four-colour theorem](four-colour-theorem.md) |
| 15 | ✅ [Collective dynamics of small-world networks](https://doi.org/10.1038/30918) — Watts and Strogatz | 1998 | research | paper | [Complex networks: small worlds and scale-free graphs](complex-networks.md) |
| 16 | ✅ [Emergence of Scaling in Random Networks](https://doi.org/10.1126/science.286.5439.509) — Barabási and Albert | 1999 | research | paper | [Complex networks: small worlds and scale-free graphs](complex-networks.md) |
| 17 | Combinatorial Optimization: Polyhedra and Efficiency — Schrijver | 2003 | research | textbook | [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md) |
| 18 | ✅ [Graph Minors. XX. Wagner's conjecture](https://doi.org/10.1016/j.jctb.2004.08.001) — Robertson and Seymour | 2004 | research | paper | [Graph minors theorem (Robertson-Seymour)](graph-minors.md) |
| 19 | ✅ [A proof of the Kahn-Kalai conjecture](https://doi.org/10.1090/jams/1028) — Park and Pham | 2024 | research | paper | [Thresholds and the Kahn-Kalai conjecture](threshold-phenomena.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Graph theory and the Königsberg bridges](graph-theory.md) | theory | 1736 | ★☆☆☆☆ | settled | 3 | 10 |
| [Trees, Cayley's formula and the matrix-tree theorem](trees-and-spanning-trees.md) | theorem | 1847 | ★★☆☆☆ | settled | 3 | 2 |
| [Network flows, matchings and the max-flow min-cut theorem](network-flows-and-matching.md) | theorem | 1956 | ★★★☆☆ | settled | 3 | 7 |
| [Random graphs (Erdős-Rényi)](random-graphs.md) | theory | 1959 | ★★★☆☆ | settled | 2 | 6 |
| [Expander graphs](expander-graphs.md) | structure | 1973 | ★★★★☆ | active-research | 1 | 7 |
| [The four-colour theorem](four-colour-theorem.md) | theorem | 1976 | ★★☆☆☆ | settled | 2 | 5 |
| [Complex networks: small worlds and scale-free graphs](complex-networks.md) | theory | 1998 | ★★☆☆☆ | active-research | 3 | 2 |
| [Graph minors theorem (Robertson-Seymour)](graph-minors.md) | theorem | 2004 | ★★★★☆ | settled | 2 | 2 |
| [Thresholds and the Kahn-Kalai conjecture](threshold-phenomena.md) | theorem | 2022 | ★★★★★ | settled | 1 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
