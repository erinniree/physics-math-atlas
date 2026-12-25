# Algorithms and computational complexity

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Algorithms and computational complexity

Which problems can be solved quickly by a computer? This topic covers algorithms and the P versus NP question, one of the Millennium Prize Problems, along with randomness and quantum computing's place in the picture.

10 concepts · 20 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_computational_complexity["Computational complexity theory"]
  c_algorithm_analysis["Algorithms and their analysis"]
  c_randomness_and_derandomization["Randomized algorithms and derandomization"]
  c_approximation_algorithms["Approximation algorithms and hardness of…"]
  c_interactive_proofs_zero_knowledge["Interactive proofs and zero-knowledge"]
  c_pcp_theorem["The PCP theorem"]
  c_np_completeness["NP-completeness and reductions"]
  c_p_vs_np["The P versus NP problem"]
  c_quantum_complexity["Quantum computing and quantum complexity"]
  c_sensitivity_conjecture["The sensitivity conjecture"]
  c_additive_combinatorics(["Additive combinatorics"])
  c_algorithmic_game_theory(["Algorithmic game theory"])
  c_church_turing_thesis(["Church–Turing thesis"])
  c_computability(["Computability theory"])
  c_convex_optimization(["Convex optimisation"])
  c_error_correcting_codes(["Error-correcting codes"])
  c_expander_graphs(["Expander graphs"])
  c_generating_functions(["Generating functions and analytic…"])
  c_graph_minors(["Graph minors theorem Robertson-Se…"])
  c_graph_theory(["Graph theory and the Königsberg b…"])
  c_network_flows_and_matching(["Network flows, matchings and the…"])
  c_public_key_cryptography(["Public-key cryptography Diffie-He…"])
  c_algorithm_analysis --> c_computational_complexity
  c_approximation_algorithms --> c_pcp_theorem
  c_computational_complexity --> c_interactive_proofs_zero_knowledge
  c_computational_complexity --> c_np_completeness
  c_computational_complexity --> c_p_vs_np
  c_computational_complexity --> c_quantum_complexity
  c_computational_complexity --> c_randomness_and_derandomization
  c_computational_complexity --> c_sensitivity_conjecture
  c_interactive_proofs_zero_knowledge --> c_pcp_theorem
  c_np_completeness --> c_approximation_algorithms
  c_np_completeness --> c_interactive_proofs_zero_knowledge
  c_np_completeness --> c_p_vs_np
  c_np_completeness --> c_pcp_theorem
  c_p_vs_np --> c_approximation_algorithms
  c_p_vs_np --> c_pcp_theorem
  c_pcp_theorem --> c_approximation_algorithms
  c_randomness_and_derandomization --> c_interactive_proofs_zero_knowledge
  c_sensitivity_conjecture --> c_computational_complexity
  c_additive_combinatorics --> c_randomness_and_derandomization
  c_algorithm_analysis --> c_generating_functions
  c_algorithm_analysis --> c_network_flows_and_matching
  c_approximation_algorithms --> c_convex_optimization
  c_church_turing_thesis --> c_computational_complexity
  c_computability --> c_algorithm_analysis
  c_computability --> c_computational_complexity
  c_computational_complexity --> c_algorithmic_game_theory
  c_computational_complexity --> c_public_key_cryptography
  c_convex_optimization --> c_approximation_algorithms
  c_error_correcting_codes --> c_pcp_theorem
  c_expander_graphs --> c_pcp_theorem
  c_expander_graphs --> c_randomness_and_derandomization
  c_generating_functions --> c_algorithm_analysis
  c_graph_minors --> c_algorithm_analysis
  c_graph_theory --> c_sensitivity_conjecture
  c_interactive_proofs_zero_knowledge --> c_public_key_cryptography
  c_network_flows_and_matching --> c_algorithm_analysis
  c_network_flows_and_matching --> c_p_vs_np
  c_p_vs_np --> c_public_key_cryptography
  c_public_key_cryptography --> c_interactive_proofs_zero_knowledge
  c_randomness_and_derandomization --> c_expander_graphs
  c_randomness_and_derandomization --> c_public_key_cryptography
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_algorithm_analysis,c_approximation_algorithms,c_computational_complexity,c_interactive_proofs_zero_knowledge,c_np_completeness,c_p_vs_np,c_pcp_theorem,c_quantum_complexity,c_randomness_and_derandomization,c_sensitivity_conjecture here
  class c_additive_combinatorics,c_algorithmic_game_theory,c_church_turing_thesis,c_computability,c_convex_optimization,c_error_correcting_codes,c_expander_graphs,c_generating_functions,c_graph_minors,c_graph_theory,c_network_flows_and_matching,c_public_key_cryptography ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ The Golden Ticket: P, NP, and the Search for the Impossible — Fortnow | 2013 | popular | popular-book | [The P versus NP problem](p-vs-np.md) |
| 2 | ✅ [Introduction to the Theory of Computation](https://archive.org/details/introductiontoth00sips) — Sipser | 1996 | undergrad | textbook | [Computational complexity theory](computational-complexity.md) |
| 3 | ✅ [The P versus NP problem (Clay Millennium Prize official problem description)](https://www.claymath.org/millennium/p-vs-np/) — Cook | 2000 | undergrad | problem-list | [The P versus NP problem](p-vs-np.md) |
| 4 | ✅ [Computational Complexity: A Modern Approach](https://theory.cs.princeton.edu/complexity/) — Arora and Barak | 2009 | undergrad | textbook | [Computational complexity theory](computational-complexity.md), [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md), [The PCP theorem](pcp-theorem.md) |
| 5 | Introduction to Algorithms (3rd ed.; 4th ed. 2022) — Cormen et al. | 2009 | undergrad | textbook | [Algorithms and their analysis](algorithm-analysis.md) |
| 6 | ✅ [The Design of Approximation Algorithms](https://www.designofapproxalgs.com/) — Williamson and Shmoys | 2011 | undergrad | textbook | [Approximation algorithms and hardness of approximation](approximation-algorithms.md) |
| 7 | 🔒 [Quantum Computing since Democritus](https://zbmath.org/?q=an:1353.68003) — Aaronson | 2013 | undergrad | popular-book | [Quantum computing and quantum complexity](quantum-complexity.md) |
| 8 | The Art of Computer Programming (Vols 1-4B) — Knuth | 1968 | grad | textbook | [Algorithms and their analysis](algorithm-analysis.md) |
| 9 | Computers and Intractability: A Guide to the Theory of NP-Completeness — Garey and Johnson | 1979 | grad | textbook | [NP-completeness and reductions](np-completeness.md) |
| 10 | Randomized Algorithms — Motwani and Raghavan | 1995 | grad | textbook | [Randomized algorithms and derandomization](randomness-and-derandomization.md) |
| 11 | ✅ [Quantum Computation and Quantum Information (10th Anniversary Edition)](https://doi.org/10.1017/CBO9780511976667) — Nielsen and Chuang | 2010 | grad | textbook | [Quantum computing and quantum complexity](quantum-complexity.md) |
| 12 | ✅ [On the Computational Complexity of Algorithms](https://doi.org/10.1090/S0002-9947-1965-0170805-7) — Hartmanis and Stearns | 1965 | research | paper | [Computational complexity theory](computational-complexity.md) |
| 13 | ✅ [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) — Cook | 1971 | research | paper | [NP-completeness and reductions](np-completeness.md), [The P versus NP problem](p-vs-np.md) |
| 14 | ✅ [Reducibility among Combinatorial Problems](https://doi.org/10.1007/978-1-4684-2001-2_9) — Karp | 1972 | research | paper | [NP-completeness and reductions](np-completeness.md) |
| 15 | ✅ [The Knowledge Complexity of Interactive Proof Systems](https://doi.org/10.1137/0218012) — Goldwasser et al. | 1989 | research | paper | [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md) |
| 16 | ✅ [P = BPP if E requires exponential circuits: derandomizing the XOR lemma](https://doi.org/10.1145/258533.258590) — Impagliazzo and Wigderson | 1997 | research | paper | [Randomized algorithms and derandomization](randomness-and-derandomization.md) |
| 17 | ✅ [Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer](https://doi.org/10.1137/S0097539795293172) — Shor | 1997 | research | paper | [Quantum computing and quantum complexity](quantum-complexity.md) |
| 18 | ✅ [Proof verification and the hardness of approximation problems](https://doi.org/10.1145/278298.278306) — Arora et al. | 1998 | research | paper | [Approximation algorithms and hardness of approximation](approximation-algorithms.md), [The PCP theorem](pcp-theorem.md) |
| 19 | ✅ [PRIMES is in P](https://doi.org/10.4007/annals.2004.160.781) — Agrawal et al. | 2004 | research | paper | [Randomized algorithms and derandomization](randomness-and-derandomization.md) |
| 20 | ✅ [Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture](https://doi.org/10.4007/annals.2019.190.3.6) — Huang | 2019 | research | paper | [The sensitivity conjecture](sensitivity-conjecture.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Algorithms and their analysis](algorithm-analysis.md) | framework | 300 BCE | ★★☆☆☆ | settled | 2 | 11 |
| [Computational complexity theory](computational-complexity.md) | theory | 1965 | ★★★☆☆ | active-research | 3 | 22 |
| [NP-completeness and reductions](np-completeness.md) | theorem | 1971 | ★★★☆☆ | settled | 3 | 6 |
| [The P versus NP problem](p-vs-np.md) | problem | 1971 | ★★★☆☆ | open-problem | 3 | 12 |
| [Approximation algorithms and hardness of approximation](approximation-algorithms.md) | framework | 1974 | ★★★★☆ | active-research | 2 | 7 |
| [Randomized algorithms and derandomization](randomness-and-derandomization.md) | theory | 1977 | ★★★★☆ | active-research | 3 | 6 |
| [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md) | framework | 1985 | ★★★★☆ | active-research | 2 | 7 |
| [Quantum computing and quantum complexity](quantum-complexity.md) | theory | 1985 | ★★★★☆ | active-research | 3 | 7 |
| [The PCP theorem](pcp-theorem.md) | theorem | 1992 | ★★★★★ | settled | 2 | 5 |
| [The sensitivity conjecture](sensitivity-conjecture.md) | theorem | 2019 | ★★★★☆ | settled | 1 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
