# Cryptography and error-correcting codes

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › Cryptography and error-correcting codes

Mathematics that keeps messages secret (public-key cryptography such as RSA) and messages intact (codes that detect and fix errors), both built on number theory and algebra.

4 concepts · 11 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_error_correcting_codes["Error-correcting codes"]
  c_public_key_cryptography["Public-key cryptography Diffie-Hellman, R…"]
  c_shannon_capacity_achieving_codes["Capacity-approaching codes LDPC, turbo an…"]
  c_lattice_cryptography["Lattice-based and post-quantum cryptograp…"]
  c_channel_capacity(["Channel capacity and the noisy-ch…"])
  c_computational_complexity(["Computational complexity theory"])
  c_expander_graphs(["Expander graphs"])
  c_graph_theory(["Graph theory and the Königsberg b…"])
  c_information_theory(["Information theory"])
  c_interactive_proofs_zero_knowledge(["Interactive proofs and zero-knowl…"])
  c_linear_algebra(["Linear algebra"])
  c_modular_arithmetic(["Modular arithmetic congruences"])
  c_p_vs_np(["The P versus NP problem"])
  c_pcp_theorem(["The PCP theorem"])
  c_prime_numbers(["Prime numbers and their infinitude"])
  c_quantum_complexity(["Quantum computing and quantum com…"])
  c_error_correcting_codes --> c_shannon_capacity_achieving_codes
  c_public_key_cryptography --> c_lattice_cryptography
  c_channel_capacity --> c_error_correcting_codes
  c_computational_complexity --> c_public_key_cryptography
  c_error_correcting_codes --> c_expander_graphs
  c_error_correcting_codes --> c_pcp_theorem
  c_expander_graphs --> c_error_correcting_codes
  c_graph_theory --> c_shannon_capacity_achieving_codes
  c_information_theory --> c_error_correcting_codes
  c_information_theory --> c_shannon_capacity_achieving_codes
  c_interactive_proofs_zero_knowledge --> c_public_key_cryptography
  c_linear_algebra --> c_error_correcting_codes
  c_linear_algebra --> c_lattice_cryptography
  c_modular_arithmetic --> c_public_key_cryptography
  c_p_vs_np --> c_public_key_cryptography
  c_prime_numbers --> c_public_key_cryptography
  c_public_key_cryptography --> c_interactive_proofs_zero_knowledge
  c_quantum_complexity --> c_lattice_cryptography
  classDef here fill:#eee7f4,stroke:#9467bd
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_error_correcting_codes,c_lattice_cryptography,c_public_key_cryptography,c_shannon_capacity_achieving_codes here
  class c_channel_capacity,c_computational_complexity,c_expander_graphs,c_graph_theory,c_information_theory,c_interactive_proofs_zero_knowledge,c_linear_algebra,c_modular_arithmetic,c_p_vs_np,c_pcp_theorem,c_prime_numbers,c_quantum_complexity ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [A method for obtaining digital signatures and public-key cryptosystems](https://doi.org/10.1145/359340.359342) — Rivest et al. | 1978 | undergrad | paper | [Public-key cryptography (Diffie-Hellman, RSA)](public-key-cryptography.md) |
| 2 | ✅ Introduction to Modern Cryptography — Katz and Lindell | 2007 | undergrad | textbook | [Public-key cryptography (Diffie-Hellman, RSA)](public-key-cryptography.md) |
| 3 | The Theory of Error-Correcting Codes — MacWilliams and Sloane | 1977 | grad | textbook | [Error-correcting codes](error-correcting-codes.md) |
| 4 | ✅ [Information Theory, Inference, and Learning Algorithms](http://www.inference.phy.cam.ac.uk/mackay/itila/) — MacKay | 2003 | grad | textbook | [Error-correcting codes](error-correcting-codes.md), [Capacity-approaching codes: LDPC, turbo and polar codes](shannon-capacity-achieving-codes.md) |
| 5 | ✅ [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://doi.org/10.6028/NIST.FIPS.203) — Technology | 2024 | grad | survey | [Lattice-based and post-quantum cryptography](lattice-cryptography.md) |
| 6 | ✅ [Error Detecting and Error Correcting Codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) — Hamming | 1950 | research | paper | [Error-correcting codes](error-correcting-codes.md) |
| 7 | ✅ [Polynomial Codes Over Certain Finite Fields](https://doi.org/10.1137/0108018) — Reed and Solomon | 1960 | research | paper | [Error-correcting codes](error-correcting-codes.md) |
| 8 | ✅ [Low-density parity-check codes](https://doi.org/10.1109/TIT.1962.1057683) — Gallager | 1962 | research | paper | [Capacity-approaching codes: LDPC, turbo and polar codes](shannon-capacity-achieving-codes.md) |
| 9 | ✅ [New directions in cryptography](https://doi.org/10.1109/TIT.1976.1055638) — Diffie and Hellman | 1976 | research | paper | [Public-key cryptography (Diffie-Hellman, RSA)](public-key-cryptography.md) |
| 10 | ✅ [Near Shannon limit error-correcting coding and decoding: Turbo-codes](https://doi.org/10.1109/ICC.1993.397441) — Berrou et al. | 1993 | research | paper | [Capacity-approaching codes: LDPC, turbo and polar codes](shannon-capacity-achieving-codes.md) |
| 11 | ✅ [On lattices, learning with errors, random linear codes, and cryptography](https://doi.org/10.1145/1060590.1060603) — Regev | 2005 | research | paper | [Lattice-based and post-quantum cryptography](lattice-cryptography.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Error-correcting codes](error-correcting-codes.md) | theory | 1950 | ★★★☆☆ | settled | 4 | 8 |
| [Capacity-approaching codes: LDPC, turbo and polar codes](shannon-capacity-achieving-codes.md) | technique | 1962 | ★★★★☆ | settled | 3 | 5 |
| [Public-key cryptography (Diffie-Hellman, RSA)](public-key-cryptography.md) | technique | 1976 | ★★☆☆☆ | settled | 3 | 5 |
| [Lattice-based and post-quantum cryptography](lattice-cryptography.md) | technique | 2005 | ★★★★☆ | active-research | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
