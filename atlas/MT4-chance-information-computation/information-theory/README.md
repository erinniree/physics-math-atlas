# Information theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Information theory

Shannon's 1948 theory of how much information a message contains and how fast it can be sent reliably. It defined the bit, made modern communication possible and connects to entropy in physics.

7 concepts · 9 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_information_theory["Information theory"]
  c_maximum_entropy_principle["Maximum entropy principle"]
  c_shannon_entropy["Shannon entropy information content"]
  c_channel_capacity["Channel capacity and the noisy-channel co…"]
  c_kl_divergence_relative_entropy["Relative entropy Kullback-Leibler diverge…"]
  c_kolmogorov_complexity["Kolmogorov complexity algorithmic informa…"]
  c_source_coding_theorem["Source coding theorem and data compression"]
  c_bayesian_inference(["Bayesian inference and its revival"])
  c_boltzmann_entropy(["Boltzmann entropy S = k log W"])
  c_classical_probability_foundations(["Classical probability counting eq…"])
  c_computability(["Computability theory"])
  c_computational_complexity(["Computational complexity theory"])
  c_entropy(["Entropy"])
  c_error_correcting_codes(["Error-correcting codes"])
  c_expected_value(["Expected value"])
  c_landauer_principle(["Landauer’s principle"])
  c_large_deviations(["Large deviations"])
  c_quantum_information(["Quantum information theory"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_information_theory --> c_channel_capacity
  c_information_theory --> c_maximum_entropy_principle
  c_information_theory --> c_shannon_entropy
  c_information_theory --> c_source_coding_theorem
  c_kl_divergence_relative_entropy --> c_maximum_entropy_principle
  c_shannon_entropy --> c_channel_capacity
  c_shannon_entropy --> c_kl_divergence_relative_entropy
  c_shannon_entropy --> c_kolmogorov_complexity
  c_shannon_entropy --> c_maximum_entropy_principle
  c_shannon_entropy --> c_source_coding_theorem
  c_source_coding_theorem --> c_channel_capacity
  c_source_coding_theorem --> c_kolmogorov_complexity
  c_bayesian_inference --> c_maximum_entropy_principle
  c_boltzmann_entropy --> c_information_theory
  c_channel_capacity --> c_error_correcting_codes
  c_channel_capacity --> c_quantum_information
  c_classical_probability_foundations --> c_shannon_entropy
  c_computability --> c_information_theory
  c_computability --> c_kolmogorov_complexity
  c_entropy --> c_information_theory
  c_entropy --> c_maximum_entropy_principle
  c_expected_value --> c_information_theory
  c_expected_value --> c_shannon_entropy
  c_information_theory --> c_computational_complexity
  c_information_theory --> c_error_correcting_codes
  c_information_theory --> c_landauer_principle
  c_information_theory --> c_quantum_information
  c_kl_divergence_relative_entropy --> c_bayesian_inference
  c_kl_divergence_relative_entropy --> c_large_deviations
  c_kolmogorov_complexity --> c_computational_complexity
  c_large_deviations --> c_kl_divergence_relative_entropy
  c_maximum_entropy_principle --> c_entropy
  c_maximum_entropy_principle --> c_landauer_principle
  c_maximum_entropy_principle --> c_statistical_mechanics
  c_shannon_entropy --> c_entropy
  c_shannon_entropy --> c_quantum_information
  c_statistical_mechanics --> c_information_theory
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_channel_capacity,c_information_theory,c_kl_divergence_relative_entropy,c_kolmogorov_complexity,c_maximum_entropy_principle,c_shannon_entropy,c_source_coding_theorem here
  class c_bayesian_inference,c_boltzmann_entropy,c_classical_probability_foundations,c_computability,c_computational_complexity,c_entropy,c_error_correcting_codes,c_expected_value,c_landauer_principle,c_large_deviations,c_quantum_information,c_statistical_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) — Shannon | 1948 | undergrad | paper | [Channel capacity and the noisy-channel coding theorem](channel-capacity.md), [Information theory](information-theory.md), [Shannon entropy (information content)](shannon-entropy.md) |
| 2 | ✅ [Statistical Mechanics: Entropy, Order Parameters, and Complexity](https://sethna.lassp.cornell.edu/statistical_mechanics_entropy_order_parameters_and_complexity) — Sethna | 2006 | undergrad | textbook | [Maximum entropy principle](maximum-entropy-principle.md) |
| 3 | ✅ [Elements of Information Theory](https://archive.org/details/elementsofinform0000cove) — Cover and Thomas | 1991 | grad | textbook | [Channel capacity and the noisy-channel coding theorem](channel-capacity.md), [Information theory](information-theory.md), [Shannon entropy (information content)](shannon-entropy.md) |
| 4 | ✅ [Information Theory, Inference, and Learning Algorithms](http://www.inference.phy.cam.ac.uk/mackay/itila/) — MacKay | 2003 | grad | textbook | [Channel capacity and the noisy-channel coding theorem](channel-capacity.md), [Information theory](information-theory.md) |
| 5 | ✅ [Probability Theory: The Logic of Science](https://doi.org/10.1017/CBO9780511790423) — Jaynes | 2003 | grad | textbook | [Maximum entropy principle](maximum-entropy-principle.md) |
| 6 | An Introduction to Kolmogorov Complexity and Its Applications (3rd edition) — Li and Vitányi | 2008 | grad | textbook | [Kolmogorov complexity (algorithmic information)](kolmogorov-complexity.md) |
| 7 | ✅ [On Information and Sufficiency](https://doi.org/10.1214/aoms/1177729694) — Kullback and Leibler | 1951 | research | paper | [Relative entropy (Kullback-Leibler divergence)](kl-divergence-relative-entropy.md) |
| 8 | ✅ [Information Theory and Statistical Mechanics](https://doi.org/10.1103/PhysRev.106.620) — Jaynes | 1957 | research | paper | [Maximum entropy principle](maximum-entropy-principle.md) |
| 9 | ✅ [Three approaches to the quantitative definition of information](https://doi.org/10.1080/00207166808803030) — Kolmogorov | 1968 | research | paper | [Kolmogorov complexity (algorithmic information)](kolmogorov-complexity.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Channel capacity and the noisy-channel coding theorem](channel-capacity.md) | theorem | 1948 | ★★★☆☆ | settled | 3 | 4 |
| [Information theory](information-theory.md) | theory | 1948 | ★★☆☆☆ | settled | 3 | 7 |
| [Shannon entropy (information content)](shannon-entropy.md) | structure | 1948 | ★★☆☆☆ | settled | 2 | 5 |
| [Source coding theorem and data compression](source-coding-theorem.md) | theorem | 1948 | ★★★☆☆ | settled | 2 | 4 |
| [Relative entropy (Kullback-Leibler divergence)](kl-divergence-relative-entropy.md) | structure | 1951 | ★★★☆☆ | settled | 2 | 3 |
| [Maximum entropy principle](maximum-entropy-principle.md) | framework | 1957 | ★★★☆☆ | active-research | 3 | 3 |
| [Kolmogorov complexity (algorithmic information)](kolmogorov-complexity.md) | theory | 1965 | ★★★★☆ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
