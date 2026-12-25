# Spectral theorem

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Linear algebra](README.md) › Spectral theorem

_Also known as:_ principal axis theorem, diagonalisation of symmetric matrices

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★☆☆ | 1829 | Cauchy, Augustin-Louis; Hilbert, David; von Neumann, John |

## What it is

Any symmetric (or, for complex numbers, Hermitian) matrix can be rotated into a form where it just stretches along perpendicular axes; its eigenvalues are real and its eigenvectors can be chosen at right angles.

## Why it matters in the big picture

From the principal axes of rotating bodies (Euler, Cauchy) to Hilbert's and von Neumann's infinite-dimensional version, this theorem is why measurable quantities in quantum mechanics have real values and definite states. It is the core of linear algebra's 'change to the right coordinates' idea.

## Builds on

- [Eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md)

## Leads to

- [Functional analysis](../../MT3-change-continuity/functional-analysis-and-pde/functional-analysis.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [Hilbert space](../../MT3-change-continuity/functional-analysis-and-pde/hilbert-space.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [Quantum measurement problem](../../MT7-quantum-world/interpretations-and-foundations/quantum-measurement.md) _(What quantum mechanics means, The quantum world)_
- [Singular value decomposition (SVD)](singular-value-decomposition.md)

## MUST read/watch

1. ✅ **Linear Algebra Done Right**. Axler, Sheldon, 1996. _Springer (Undergraduate Texts in Mathematics; 4th ed. 2024 open access)_. `undergrad · textbook · textbook`. [link](https://linear.axler.net/) · ISBN [9783319110806](https://openlibrary.org/isbn/9783319110806)
   A second course in linear algebra centred on linear maps rather than matrices, proving the spectral theorem cleanly with determinants postponed to the end. The newest edition is free online.
2. **Introduction to Linear Algebra**. Strang, Gilbert, 1993. _Wellesley-Cambridge Press (6th ed. 2023)_. `intro · textbook · textbook`. [link](https://openlibrary.org/works/OL3285486W) · ISBN [9781733146654](https://openlibrary.org/isbn/9781733146654)
   The friendliest serious introduction: the four fundamental subspaces, elimination, eigenvalues and the SVD, with applications. The companion to MIT 18.06.

## SHOULD read/watch

1. ⚠️ **Finite-Dimensional Vector Spaces**. Halmos, Paul R., 1942. _Princeton University Press (2nd ed. Van Nostrand 1958; Springer UTM)_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL2776846W) · ISBN [9780387900933](https://openlibrary.org/isbn/9780387900933)
   Halmos's classic, written in the spirit of von Neumann's operator theory, taught linear algebra abstractly in a way that prepares for infinite-dimensional (Hilbert space) methods.
2. ⚠️ **Matrix Analysis**. Horn, Roger A.; Johnson, Charles R., 1985. _Cambridge University Press (2nd ed. 2012)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL21367998W) · ISBN [9780521386326](https://openlibrary.org/isbn/9780521386326)
   The standard reference for the theory of matrices: canonical forms, eigenvalue inequalities, positive matrices and norms.
3. ✅ **Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem**. Marcus, Adam W.; Spielman, Daniel A.; Srivastava, Nikhil, 2015. _Annals of Mathematics 182_. `research · paper · milestone`. [DOI 10.4007/annals.2015.182.1.8](https://doi.org/10.4007/annals.2015.182.1.8)
   Solved the 1959 Kadison-Singer problem by controlling eigenvalues of sums of random matrices; awarded the 2021 Pólya Prize and cited in Spielman's Breakthrough Prize.

---

_Filed by: m03-algebra._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
