# Quantum information and computing

[Atlas index](../../README.md) › [The quantum world](../README.md) › Quantum information and computing

Using quantum effects to process information: quantum cryptography, teleportation, quantum algorithms such as Shor's factoring algorithm, error correction and today's race to build quantum computers.

10 concepts · 21 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_quantum_information["Quantum information theory"]
  c_quantum_computation["Quantum computing"]
  c_quantum_error_correction["Quantum error correction and fault tolera…"]
  c_physical_qubits["Physical qubit platforms"]
  c_quantum_key_distribution["Quantum key distribution quantum cryptogr…"]
  c_quantum_teleportation["Quantum teleportation and superdense codi…"]
  c_shor_algorithm["Shor’s algorithm"]
  c_no_cloning_theorem["No-cloning theorem"]
  c_quantum_advantage_experiments["Quantum supremacy and advantage experimen…"]
  c_grover_algorithm["Grover’s search algorithm"]
  c_atomic_structure(["The quantum atom atomic structure"])
  c_bell_test_experiments(["Bell test experiments"])
  c_bell_theorem(["Bell’s theorem"])
  c_black_hole_information_paradox(["Black-hole information paradox"])
  c_computability(["Computability theory"])
  c_computational_complexity(["Computational complexity theory"])
  c_decoherence(["Decoherence"])
  c_density_matrix_open_systems(["Density matrix and open quantum s…"])
  c_linear_algebra(["Linear algebra"])
  c_quantum_entanglement(["Quantum entanglement"])
  c_quantum_hilbert_space_formalism(["Hilbert-space formalism of quantu…"])
  c_spin(["Spin"])
  c_no_cloning_theorem --> c_quantum_error_correction
  c_no_cloning_theorem --> c_quantum_key_distribution
  c_no_cloning_theorem --> c_quantum_teleportation
  c_physical_qubits --> c_quantum_advantage_experiments
  c_physical_qubits --> c_quantum_error_correction
  c_quantum_advantage_experiments --> c_quantum_error_correction
  c_quantum_computation --> c_grover_algorithm
  c_quantum_computation --> c_quantum_advantage_experiments
  c_quantum_computation --> c_quantum_error_correction
  c_quantum_computation --> c_shor_algorithm
  c_quantum_error_correction --> c_physical_qubits
  c_quantum_error_correction --> c_quantum_advantage_experiments
  c_quantum_information --> c_quantum_computation
  c_quantum_information --> c_quantum_error_correction
  c_quantum_information --> c_quantum_key_distribution
  c_quantum_information --> c_quantum_teleportation
  c_quantum_key_distribution --> c_quantum_information
  c_quantum_teleportation --> c_quantum_computation
  c_quantum_teleportation --> c_quantum_information
  c_shor_algorithm --> c_quantum_error_correction
  c_atomic_structure --> c_physical_qubits
  c_bell_test_experiments --> c_quantum_information
  c_bell_test_experiments --> c_quantum_key_distribution
  c_bell_test_experiments --> c_quantum_teleportation
  c_bell_theorem --> c_quantum_information
  c_bell_theorem --> c_quantum_key_distribution
  c_computability --> c_quantum_computation
  c_computability --> c_quantum_information
  c_computational_complexity --> c_quantum_advantage_experiments
  c_computational_complexity --> c_quantum_computation
  c_decoherence --> c_physical_qubits
  c_decoherence --> c_quantum_error_correction
  c_density_matrix_open_systems --> c_quantum_error_correction
  c_density_matrix_open_systems --> c_quantum_information
  c_grover_algorithm --> c_computational_complexity
  c_linear_algebra --> c_grover_algorithm
  c_linear_algebra --> c_quantum_information
  c_quantum_entanglement --> c_no_cloning_theorem
  c_quantum_entanglement --> c_quantum_computation
  c_quantum_entanglement --> c_quantum_information
  c_quantum_entanglement --> c_quantum_key_distribution
  c_quantum_entanglement --> c_quantum_teleportation
  c_quantum_hilbert_space_formalism --> c_no_cloning_theorem
  c_quantum_hilbert_space_formalism --> c_quantum_information
  c_quantum_information --> c_black_hole_information_paradox
  c_shor_algorithm --> c_computational_complexity
  c_spin --> c_physical_qubits
  c_spin --> c_quantum_information
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_grover_algorithm,c_no_cloning_theorem,c_physical_qubits,c_quantum_advantage_experiments,c_quantum_computation,c_quantum_error_correction,c_quantum_information,c_quantum_key_distribution,c_quantum_teleportation,c_shor_algorithm here
  class c_atomic_structure,c_bell_test_experiments,c_bell_theorem,c_black_hole_information_paradox,c_computability,c_computational_complexity,c_decoherence,c_density_matrix_open_systems,c_linear_algebra,c_quantum_entanglement,c_quantum_hilbert_space_formalism,c_spin ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [But what is quantum computing? (Grover's Algorithm)](https://www.3blue1brown.com/lessons/grover) — Sanderson | 2025 | intro | video | [Quantum computing](quantum-computation.md), [Grover's search algorithm](grover-algorithm.md) |
| 2 | ⚠️ [Quantum Computing in the NISQ era and beyond](https://doi.org/10.22331/q-2018-08-06-79) — Preskill | 2018 | undergrad | paper | [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md) |
| 3 | ✅ [Experimental quantum teleportation](https://doi.org/10.1038/37539) — Bouwmeester et al. | 1997 | grad | paper | [Quantum teleportation and superdense coding](quantum-teleportation.md) |
| 4 | ⚠️ [Lecture Notes for Physics 219/Computer Science 219: Quantum Computation](https://www.preskill.caltech.edu/ph219/) — Preskill | 1998 | grad | lecture-notes | [Quantum information theory](quantum-information.md) |
| 5 | ⚠️ [The Physical Implementation of Quantum Computation](https://arxiv.org/abs/quant-ph/0002077) — DiVincenzo | 2000 | grad | paper | [Physical qubit platforms](physical-qubits.md) |
| 6 | ✅ [Quantum Computation and Quantum Information (10th Anniversary Edition)](https://doi.org/10.1017/CBO9780511976667) — Nielsen and Chuang | 2010 | grad | textbook | [Quantum information theory](quantum-information.md), [No-cloning theorem](no-cloning-theorem.md), [Quantum computing](quantum-computation.md) |
| 7 | ✅ [Quantum cryptography: Public key distribution and coin tossing](https://doi.org/10.1016/j.tcs.2014.05.025) — Bennett and Brassard | 2014 | grad | paper | [Quantum key distribution (quantum cryptography)](quantum-key-distribution.md) |
| 8 | ✅ [A single quantum cannot be cloned](https://doi.org/10.1038/299802a0) — Wootters and Zurek | 1982 | research | paper | [No-cloning theorem](no-cloning-theorem.md) |
| 9 | ✅ [Simulating physics with computers](https://doi.org/10.1007/BF02650179) — Feynman | 1982 | research | paper | [Quantum computing](quantum-computation.md) |
| 10 | ✅ [Energy-Level Quantization in the Zero-Voltage State of a Current-Biased Josephson Junction](https://doi.org/10.1103/PhysRevLett.55.1543) — Martinis et al. | 1985 | research | paper | [Physical qubit platforms](physical-qubits.md) |
| 11 | ✅ [Quantum theory, the Church-Turing principle and the universal quantum computer](https://doi.org/10.1098/rspa.1985.0070) — Deutsch | 1985 | research | paper | [Quantum computing](quantum-computation.md) |
| 12 | ✅ [Quantum cryptography based on Bell's theorem](https://doi.org/10.1103/PhysRevLett.67.661) — Ekert | 1991 | research | paper | [Quantum key distribution (quantum cryptography)](quantum-key-distribution.md) |
| 13 | ✅ [Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels](https://doi.org/10.1103/PhysRevLett.70.1895) — Bennett et al. | 1993 | research | paper | [Quantum teleportation and superdense coding](quantum-teleportation.md) |
| 14 | ✅ [Algorithms for quantum computation: discrete logarithms and factoring](https://doi.org/10.1109/SFCS.1994.365700) — Shor | 1994 | research | paper | [Shor's algorithm](shor-algorithm.md) |
| 15 | ✅ [Quantum Computations with Cold Trapped Ions](https://doi.org/10.1103/PhysRevLett.74.4091) — Cirac and Zoller | 1995 | research | paper | [Physical qubit platforms](physical-qubits.md) |
| 16 | ✅ [Quantum coding](https://doi.org/10.1103/PhysRevA.51.2738) — Schumacher | 1995 | research | paper | [Quantum information theory](quantum-information.md) |
| 17 | ✅ [Scheme for reducing decoherence in quantum computer memory](https://doi.org/10.1103/PhysRevA.52.R2493) — Shor | 1995 | research | paper | [Quantum error correction and fault tolerance](quantum-error-correction.md) |
| 18 | ✅ [A fast quantum mechanical algorithm for database search](https://doi.org/10.1145/237814.237866) — Grover | 1996 | research | paper | [Grover's search algorithm](grover-algorithm.md) |
| 19 | ✅ [Fault-tolerant quantum computation by anyons](https://doi.org/10.1016/S0003-4916%2802%2900018-0) — Kitaev | 2003 | research | paper | [Quantum error correction and fault tolerance](quantum-error-correction.md) |
| 20 | ⚠️ [Quantum supremacy using a programmable superconducting processor](https://doi.org/10.1038/s41586-019-1666-5) — Arute and al. | 2019 | research | paper | [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md) |
| 21 | ⚠️ [Quantum error correction below the surface code threshold](https://doi.org/10.1038/s41586-024-08449-y) — Collaborators | 2025 | research | paper | [Quantum error correction and fault tolerance](quantum-error-correction.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Quantum information theory](quantum-information.md) | theory | 1973 | ★★★☆☆ | active-research | 3 | 17 |
| [No-cloning theorem](no-cloning-theorem.md) | theorem | 1982 | ★★★☆☆ | settled | 2 | 3 |
| [Quantum computing](quantum-computation.md) | framework | 1982 | ★★★☆☆ | active-research | 4 | 15 |
| [Quantum key distribution (quantum cryptography)](quantum-key-distribution.md) | technique | 1984 | ★★★☆☆ | settled | 3 | 4 |
| [Quantum teleportation and superdense coding](quantum-teleportation.md) | technique | 1993 | ★★★☆☆ | settled | 3 | 5 |
| [Shor's algorithm](shor-algorithm.md) | technique | 1994 | ★★★★☆ | settled | 2 | 4 |
| [Physical qubit platforms](physical-qubits.md) | technique | 1995 | ★★★★☆ | active-research | 3 | 12 |
| [Quantum error correction and fault tolerance](quantum-error-correction.md) | technique | 1995 | ★★★★☆ | active-research | 4 | 12 |
| [Grover's search algorithm](grover-algorithm.md) | technique | 1996 | ★★★☆☆ | settled | 3 | 2 |
| [Quantum supremacy and advantage experiments](quantum-advantage-experiments.md) | experiment | 2019 | ★★★★☆ | active-research | 2 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
