# Chance, information and computation

[Atlas index](../README.md) › Chance, information and computation

> **The question:** How do we reason under uncertainty, count possibilities, and what can be computed?

This meta-theme is about randomness, counting and algorithms. Probability started with gambling problems and became a precise theory of uncertainty; statistics turned it into a way to learn from data; information theory measured how much a message really says. Combinatorics and graph theory count and connect discrete objects, while the theory of computation asks which problems a computer can solve at all, and which can be solved quickly. Cryptography, error-correcting codes and game theory are its practical fruits.

10 topics · 80 concepts · 165 MUST works · 210 SHOULD works

## How its topics connect

An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.

```mermaid
flowchart TD
  t_classical_probability["Classical probability<br/>8 concepts"]
  t_measure_theoretic_probability["Modern probability theory<br/>4 concepts"]
  t_stochastic_processes["Random processes<br/>10 concepts"]
  t_statistics_and_inference["Statistics and inference<br/>10 concepts"]
  t_information_theory["Information theory<br/>7 concepts"]
  t_combinatorics["Combinatorics<br/>10 concepts"]
  t_graph_theory["Graph theory<br/>9 concepts"]
  t_algorithms_and_complexity["Algorithms and computational complexity<br/>10 concepts"]
  t_cryptography_and_coding["Cryptography and error-correcting codes<br/>4 concepts"]
  t_game_theory_and_optimization["Game theory and optimisation<br/>8 concepts"]
  t_classical_probability -->|13| t_statistics_and_inference
  t_classical_probability -->|7| t_measure_theoretic_probability
  t_classical_probability -->|7| t_stochastic_processes
  t_graph_theory -->|7| t_algorithms_and_complexity
  t_measure_theoretic_probability -->|6| t_stochastic_processes
  t_algorithms_and_complexity -->|5| t_cryptography_and_coding
  t_classical_probability -->|5| t_information_theory
  t_combinatorics -->|3| t_algorithms_and_complexity
  t_combinatorics -->|3| t_graph_theory
  t_game_theory_and_optimization -->|3| t_algorithms_and_complexity
  t_information_theory -->|3| t_cryptography_and_coding
  t_algorithms_and_complexity -->|2| t_game_theory_and_optimization
  t_algorithms_and_complexity -->|2| t_graph_theory
  t_cryptography_and_coding -->|2| t_algorithms_and_complexity
  t_graph_theory -->|2| t_combinatorics
  t_graph_theory -->|2| t_cryptography_and_coding
  t_information_theory -->|2| t_algorithms_and_complexity
  t_information_theory -->|2| t_statistics_and_inference
  t_measure_theoretic_probability -->|2| t_information_theory
  t_measure_theoretic_probability -->|2| t_statistics_and_inference
  t_statistics_and_inference -->|2| t_information_theory
  t_algorithms_and_complexity -->|1| t_combinatorics
  t_combinatorics -->|1| t_measure_theoretic_probability
  t_cryptography_and_coding -->|1| t_graph_theory
  t_game_theory_and_optimization -->|1| t_graph_theory
  t_graph_theory -->|1| t_game_theory_and_optimization
  t_graph_theory -->|1| t_statistics_and_inference
  t_graph_theory -->|1| t_stochastic_processes
  t_information_theory -->|1| t_measure_theoretic_probability
  t_measure_theoretic_probability -->|1| t_algorithms_and_complexity
  t_measure_theoretic_probability -->|1| t_combinatorics
  t_measure_theoretic_probability -->|1| t_game_theory_and_optimization
  t_measure_theoretic_probability -->|1| t_graph_theory
  t_statistics_and_inference -->|1| t_measure_theoretic_probability
  t_statistics_and_inference -->|1| t_stochastic_processes
  t_stochastic_processes -->|1| t_measure_theoretic_probability
  t_stochastic_processes -->|1| t_statistics_and_inference
  x_MT6_energy_heat_many_bodies(["Energy, heat and many bodies"])
  style x_MT6_energy_heat_many_bodies fill:#f6f6f6,stroke:#e377c2,stroke-dasharray:4 3
  x_MT1_number_structure_proof(["Number, structure and proof"])
  style x_MT1_number_structure_proof fill:#f6f6f6,stroke:#1f77b4,stroke-dasharray:4 3
  x_MT3_change_continuity(["Change and continuity"])
  style x_MT3_change_continuity fill:#f6f6f6,stroke:#d62728,stroke-dasharray:4 3
  x_MT7_quantum_world(["The quantum world"])
  style x_MT7_quantum_world fill:#f6f6f6,stroke:#17becf,stroke-dasharray:4 3
  x_MT9_big_picture(["The big picture unifications, open prob…"])
  style x_MT9_big_picture fill:#f6f6f6,stroke:#7f7f7f,stroke-dasharray:4 3
  x_MT2_space_shape(["Space and shape"])
  style x_MT2_space_shape fill:#f6f6f6,stroke:#2ca02c,stroke-dasharray:4 3
  t_stochastic_processes -.->|14| x_MT6_energy_heat_many_bodies
  x_MT1_number_structure_proof -.->|10| t_algorithms_and_complexity
  t_measure_theoretic_probability -.->|8| x_MT6_energy_heat_many_bodies
  x_MT1_number_structure_proof -.->|7| t_combinatorics
  x_MT6_energy_heat_many_bodies -.->|6| t_information_theory
  x_MT6_energy_heat_many_bodies -.->|6| t_stochastic_processes
  t_measure_theoretic_probability -.->|6| x_MT3_change_continuity
  t_measure_theoretic_probability -.->|6| x_MT7_quantum_world
  x_MT1_number_structure_proof -.->|5| t_cryptography_and_coding
  x_MT1_number_structure_proof -.->|5| t_graph_theory
  x_MT3_change_continuity -.->|5| t_stochastic_processes
  t_combinatorics -.->|5| x_MT1_number_structure_proof
  t_graph_theory -.->|5| x_MT6_energy_heat_many_bodies
  t_information_theory -.->|5| x_MT6_energy_heat_many_bodies
  t_algorithms_and_complexity -.->|4| x_MT7_quantum_world
  x_MT1_number_structure_proof -.->|3| t_game_theory_and_optimization
  x_MT1_number_structure_proof -.->|3| t_information_theory
  x_MT1_number_structure_proof -.->|3| t_statistics_and_inference
  x_MT3_change_continuity -.->|3| t_statistics_and_inference
  x_MT7_quantum_world -.->|3| t_algorithms_and_complexity
  t_classical_probability -.->|3| x_MT6_energy_heat_many_bodies
  t_information_theory -.->|3| x_MT7_quantum_world
  x_MT1_number_structure_proof -.->|2| t_measure_theoretic_probability
  x_MT1_number_structure_proof -.->|2| t_stochastic_processes
  x_MT3_change_continuity -.->|2| t_classical_probability
  x_MT3_change_continuity -.->|2| t_combinatorics
  x_MT3_change_continuity -.->|2| t_game_theory_and_optimization
  x_MT3_change_continuity -.->|2| t_measure_theoretic_probability
  x_MT6_energy_heat_many_bodies -.->|2| t_algorithms_and_complexity
  x_MT6_energy_heat_many_bodies -.->|2| t_statistics_and_inference
  style t_classical_probability fill:#eee7f4,stroke:#9467bd
  style t_measure_theoretic_probability fill:#eee7f4,stroke:#9467bd
  style t_stochastic_processes fill:#eee7f4,stroke:#9467bd
  style t_statistics_and_inference fill:#eee7f4,stroke:#9467bd
  style t_information_theory fill:#eee7f4,stroke:#9467bd
  style t_combinatorics fill:#eee7f4,stroke:#9467bd
  style t_graph_theory fill:#eee7f4,stroke:#9467bd
  style t_algorithms_and_complexity fill:#eee7f4,stroke:#9467bd
  style t_cryptography_and_coding fill:#eee7f4,stroke:#9467bd
  style t_game_theory_and_optimization fill:#eee7f4,stroke:#9467bd
```

## Topics

| Topic | What it covers | Concepts | MUST works |
|---|---|---|---|
| [Classical probability](classical-probability/README.md) | From dice problems discussed by Pascal and Fermat to the law of large numbers, the bell curve and Bayes' rule for updating beliefs. The first mathematics of chance. | 8 | 16 |
| [Modern probability theory](measure-theoretic-probability/README.md) | Kolmogorov's 1933 axioms put probability on the footing of measure theory. Limit theorems, martingales and random structures are the modern core of the subject. | 4 | 10 |
| [Random processes](stochastic-processes/README.md) | Randomness that unfolds in time: random walks, Markov chains and Brownian motion, and the stochastic calculus used in physics, biology and finance. | 10 | 29 |
| [Statistics and inference](statistics-and-inference/README.md) | How to learn from data: least squares, estimation, hypothesis tests, Bayesian reasoning, the bootstrap and causal inference. The bridge from probability to real evidence. | 10 | 25 |
| [Information theory](information-theory/README.md) | Shannon's 1948 theory of how much information a message contains and how fast it can be sent reliably. It defined the bit, made modern communication possible and connects to entropy in physics. | 7 | 9 |
| [Combinatorics](combinatorics/README.md) | The art of counting and arranging: binomial coefficients, partitions, Ramsey theory and the probabilistic method, where randomness proves that certain structures must exist. | 10 | 19 |
| [Graph theory](graph-theory/README.md) | Networks of points joined by lines, from Euler's bridges of Konigsberg to the four-colour theorem, random graphs and the networks of the internet and society. | 9 | 19 |
| [Algorithms and computational complexity](algorithms-and-complexity/README.md) | Which problems can be solved quickly by a computer? This topic covers algorithms and the P versus NP question, one of the Millennium Prize Problems, along with randomness and quantum computing's place in the picture. | 10 | 20 |
| [Cryptography and error-correcting codes](cryptography-and-coding/README.md) | Mathematics that keeps messages secret (public-key cryptography such as RSA) and messages intact (codes that detect and fix errors), both built on number theory and algebra. | 4 | 11 |
| [Game theory and optimisation](game-theory-and-optimization/README.md) | How to choose the best option: linear programming, convex optimisation and the mathematics of strategic decisions between rational players, from von Neumann to Nash. | 8 | 15 |

## Links to other meta-themes

| Other meta-theme | Links from there into here | Links from here to there |
|---|---|---|
| [Energy, heat and many bodies](../MT6-energy-heat-many-bodies/README.md) | 16 | 38 |
| [Number, structure and proof](../MT1-number-structure-proof/README.md) | 41 | 10 |
| [Change and continuity](../MT3-change-continuity/README.md) | 16 | 13 |
| [The quantum world](../MT7-quantum-world/README.md) | 3 | 16 |
| [The big picture: unifications, open problems and method](../MT9-big-picture/README.md) | 0 | 5 |
| [Space and shape](../MT2-space-shape/README.md) | 2 | 2 |
| [Origins: ancient to early-modern](../MT0-origins/README.md) | 4 | 0 |
| [Motion, fields and forces (classical physics)](../MT5-motion-fields-forces/README.md) | 1 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
