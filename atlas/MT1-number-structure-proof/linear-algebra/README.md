# Linear algebra

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › Linear algebra

Vectors, matrices and linear maps: the mathematics of things that add and scale. It is the most widely used part of mathematics, behind quantum mechanics, computer graphics, statistics and machine learning.

8 concepts · 11 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_linear_algebra["Linear algebra"]
  c_eigenvalues_and_eigenvectors["Eigenvalues and eigenvectors"]
  c_spectral_theorem["Spectral theorem"]
  c_tensor_and_exterior_algebra["Tensor, exterior and Clifford algebras"]
  c_jordan_normal_form["Jordan normal form"]
  c_matrices_and_determinants["Matrices, matrix multiplication and deter…"]
  c_singular_value_decomposition["Singular value decomposition SVD"]
  c_perron_frobenius_theorem["Perron-Frobenius theorem"]
  c_algebraic_geometry(["Algebraic geometry"])
  c_algebraic_varieties(["Algebraic varieties and projectiv…"])
  c_analytic_geometry(["Analytic coordinate geometry"])
  c_backpropagation(["Backpropagation and gradient-base…"])
  c_cap_set_problem(["The cap set problem and the polyn…"])
  c_character_theory(["Character theory of finite groups"])
  c_compressed_sensing(["Compressed sensing"])
  c_functional_analysis(["Functional analysis"])
  c_hilbert_space(["Hilbert space"])
  c_modules(["Modules"])
  c_numerical_analysis(["Numerical analysis"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_eigenvalues_and_eigenvectors --> c_jordan_normal_form
  c_eigenvalues_and_eigenvectors --> c_perron_frobenius_theorem
  c_eigenvalues_and_eigenvectors --> c_singular_value_decomposition
  c_eigenvalues_and_eigenvectors --> c_spectral_theorem
  c_linear_algebra --> c_eigenvalues_and_eigenvectors
  c_linear_algebra --> c_matrices_and_determinants
  c_linear_algebra --> c_tensor_and_exterior_algebra
  c_matrices_and_determinants --> c_eigenvalues_and_eigenvectors
  c_matrices_and_determinants --> c_jordan_normal_form
  c_spectral_theorem --> c_singular_value_decomposition
  c_analytic_geometry --> c_linear_algebra
  c_eigenvalues_and_eigenvectors --> c_quantum_mechanics
  c_linear_algebra --> c_algebraic_geometry
  c_linear_algebra --> c_algebraic_varieties
  c_linear_algebra --> c_backpropagation
  c_linear_algebra --> c_cap_set_problem
  c_linear_algebra --> c_character_theory
  c_linear_algebra --> c_compressed_sensing
  c_linear_algebra --> c_functional_analysis
  c_linear_algebra --> c_hilbert_space
  c_linear_algebra --> c_modules
  c_linear_algebra --> c_numerical_analysis
  c_linear_algebra --> c_quantum_mechanics
  c_matrices_and_determinants --> c_numerical_analysis
  c_modules --> c_jordan_normal_form
  c_singular_value_decomposition --> c_numerical_analysis
  c_spectral_theorem --> c_functional_analysis
  c_spectral_theorem --> c_hilbert_space
  classDef here fill:#dbe9f3,stroke:#1f77b4
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_eigenvalues_and_eigenvectors,c_jordan_normal_form,c_linear_algebra,c_matrices_and_determinants,c_perron_frobenius_theorem,c_singular_value_decomposition,c_spectral_theorem,c_tensor_and_exterior_algebra here
  class c_algebraic_geometry,c_algebraic_varieties,c_analytic_geometry,c_backpropagation,c_cap_set_problem,c_character_theory,c_compressed_sensing,c_functional_analysis,c_hilbert_space,c_modules,c_numerical_analysis,c_quantum_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Introduction to Linear Algebra](https://openlibrary.org/works/OL3285486W) — Strang | 1993 | intro | textbook | [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md), [Spectral theorem](spectral-theorem.md), [Linear algebra](linear-algebra.md) |
| 2 | ✅ [18.06 Linear Algebra (Spring 2010)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) — Strang | 2010 | intro | course | [Linear algebra](linear-algebra.md) |
| 3 | ✅ [Essence of Linear Algebra (video series)](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) — Sanderson | 2016 | intro | video | [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md), [Linear algebra](linear-algebra.md), [Matrices, matrix multiplication and determinants](matrices-and-determinants.md) |
| 4 | ✅ [Linear Algebra Done Right](https://linear.axler.net/) — Axler | 1996 | undergrad | textbook | [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md), [Spectral theorem](spectral-theorem.md), [Linear algebra](linear-algebra.md) |
| 5 | ⚠️ [Matrix Analysis](https://openlibrary.org/works/OL21367998W) — Horn and Johnson | 1985 | grad | textbook | [Perron-Frobenius theorem](perron-frobenius-theorem.md) |
| 6 | ✅ [Die lineale Ausdehnungslehre, ein neuer Zweig der Mathematik (2nd printing 1878 of the 1844 work)](https://archive.org/details/dieausdehnungsl06grasgoog) — Grassmann | 1844 | research | historical-text | [Linear algebra](linear-algebra.md), [Tensor, exterior and Clifford algebras](tensor-and-exterior-algebra.md) |
| 7 | ✅ [A memoir on the theory of matrices](https://doi.org/10.1098/rstl.1858.0002) — Cayley | 1858 | research | paper | [Matrices, matrix multiplication and determinants](matrices-and-determinants.md) |
| 8 | ✅ [Traité des substitutions et des équations algébriques](https://archive.org/details/traitdessubsti00jorduoft) — Jordan | 1870 | research | historical-text | [Jordan normal form](jordan-normal-form.md) |
| 9 | ✅ [Applications of Grassmann's Extensive Algebra](https://doi.org/10.2307/2369379) — Clifford | 1878 | research | paper | [Tensor, exterior and Clifford algebras](tensor-and-exterior-algebra.md) |
| 10 | ✅ [Zur Theorie der Matrices](https://doi.org/10.1007/BF01449896) — Perron | 1907 | research | paper | [Perron-Frobenius theorem](perron-frobenius-theorem.md) |
| 11 | ✅ [The Approximation of One Matrix by Another of Lower Rank](https://doi.org/10.1007/BF02288367) — Eckart and Young | 1936 | research | paper | [Singular value decomposition (SVD)](singular-value-decomposition.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md) | structure | 1829 | ★★☆☆☆ | settled | 3 | 5 |
| [Spectral theorem](spectral-theorem.md) | theorem | 1829 | ★★★☆☆ | settled | 2 | 3 |
| [Linear algebra](linear-algebra.md) | theory | 1844 | ★★☆☆☆ | settled | 5 | 24 |
| [Tensor, exterior and Clifford algebras](tensor-and-exterior-algebra.md) | structure | 1844 | ★★★★☆ | settled | 2 | 7 |
| [Matrices, matrix multiplication and determinants](matrices-and-determinants.md) | technique | 1858 | ★★☆☆☆ | active-research | 3 | 5 |
| [Jordan normal form](jordan-normal-form.md) | theorem | 1870 | ★★★☆☆ | settled | 2 | 2 |
| [Perron-Frobenius theorem](perron-frobenius-theorem.md) | theorem | 1907 | ★★★☆☆ | settled | 2 | 3 |
| [Singular value decomposition (SVD)](singular-value-decomposition.md) | theorem | 1936 | ★★★☆☆ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
