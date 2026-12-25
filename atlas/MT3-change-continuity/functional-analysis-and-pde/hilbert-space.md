# Hilbert space

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Functional analysis and partial differential equations](README.md) › Hilbert space

_Also known as:_ inner-product space, L2 space

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| structure | settled | ★★★★☆ | 1912 | Hilbert, David; Schmidt, Erhard; von Neumann, John |

**Origin work:** Grundzüge einer allgemeinen Theorie der linearen Integralgleichungen (Hilbert, 1912)

## What it is

An infinite-dimensional space with lengths and angles, in which every sequence that bunches together has a limit. Square-integrable functions form the standard example; Fourier series are coordinates in it.

## Why it matters in the big picture

It grew out of Hilbert's 1904-1910 work on integral equations and was axiomatized by von Neumann in 1929-1932 as the arena of quantum mechanics: quantum states are vectors in Hilbert space. Geometry in infinite dimensions became a routine tool.

## Builds on

- [Fourier analysis (series and transform)](../fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis)_
- [Functional analysis](functional-analysis.md)
- [Integral equations (Fredholm and Hilbert theory)](integral-equations.md)
- [Lebesgue integral](../measure-and-integration/lebesgue-integral.md) _(Measure and integration)_
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Lp spaces and the Riesz-Fischer theorem](../measure-and-integration/lp-spaces.md) _(Measure and integration)_
- [Mathematical methods of physics (the classic toolkit)](../../MT8-spacetime-cosmos/mathematical-methods-of-physics/mathematical-methods-classics.md) _(Mathematics in physics, Spacetime and the cosmos)_
- [Spectral theorem](../../MT1-number-structure-proof/linear-algebra/spectral-theorem.md) _(Linear algebra, Number, structure and proof)_

## Leads to

- [Hilbert-space formalism of quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-hilbert-space-formalism.md) _(Quantum mechanics: the formalism, The quantum world)_
- [Quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-mechanics.md) _(Quantum mechanics: the formalism, The quantum world)_
- [Spectral theory](spectral-theory.md)
- [Wavelets](../fourier-and-harmonic-analysis/wavelets.md) _(Fourier and harmonic analysis)_

## MUST read/watch

1. **Grundzüge einer allgemeinen Theorie der linearen Integralgleichungen**. Hilbert, David, 1912. _B. G. Teubner, Leipzig_. `research · book · origin`
   Collects Hilbert's six papers (1904-1910) on integral equations, where he treats functions through their infinite sequences of coefficients and develops the spectral theory of symmetric operators; the birthplace of 'Hilbert space'.
2. 🔒 **Mathematische Grundlagen der Quantenmechanik**. von Neumann, John, 1932. _Springer, Berlin (English: Mathematical Foundations of Quantum Mechanics, Princeton 1955)_. `research · book · origin`. [link](https://zbmath.org/?q=an%3A58.0929.06) · ISBN [9780691080031](https://openlibrary.org/isbn/9780691080031)
   Von Neumann puts quantum mechanics on rigorous footing: states as vectors in Hilbert space, observables as self-adjoint operators, the density matrix, quantum entropy, and a precise account of measurement and 'collapse'. It also contains his famous (and later criticised) no-hidden-variables proof.
3. **Introductory Functional Analysis with Applications**. Kreyszig, Erwin, 1978. _Wiley_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL1400343W) · ISBN [9780471507314](https://openlibrary.org/isbn/9780471507314)
   The gentlest introduction to functional analysis, needing only linear algebra and calculus; widely used by engineers and physicists.

## SHOULD read/watch

1. **Real Analysis: Measure Theory, Integration, and Hilbert Spaces (Princeton Lectures in Analysis III)**. Stein, Elias M.; Shakarchi, Rami, 2005. _Princeton University Press_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1081.28001) · ISBN [9780691113869](https://openlibrary.org/isbn/9780691113869)
   A motivated introduction to Lebesgue measure and integration and Hilbert spaces, always tied back to the Fourier-analysis problems that created them.
2. ⚠️ **Methods of Modern Mathematical Physics (4 vols.), Vol. 1: Functional Analysis**. Reed, Michael; Simon, Barry, 1972. _Academic Press_. `grad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A0242.46001)
   The standard reference for functional analysis as used in quantum mechanics: self-adjoint operators, spectral theory, Fourier analysis and scattering, across four volumes.
3. ⚠️ **Functional Analysis**. Lax, Peter D., 2002. _Wiley-Interscience_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL3299034W) · ISBN [9780471556046](https://openlibrary.org/isbn/9780471556046)
   A broad, applications-minded graduate text by an Abel laureate, with historical notes and many links to PDE and mathematical physics.
4. 🔒 **Sur les systèmes orthogonaux de fonctions**. Riesz, Frigyes, 1907. _Comptes Rendus de l'Académie des Sciences 144, 615-619_. `research · paper · origin`. [link](https://zbmath.org/?q=an%3A38.0420.04)
   Riesz (simultaneously with Fischer) proves that square-integrable functions form a complete space and correspond exactly to square-summable Fourier coefficients: the Riesz-Fischer theorem, showing functions can be treated as infinite-dimensional vectors.
5. ✅ **Modern Quantum Mechanics (3rd ed.)**. Sakurai, J. J.; Napolitano, Jim, 2020. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/9781108587280](https://doi.org/10.1017/9781108587280) · ISBN [9780201539295](https://openlibrary.org/isbn/9780201539295)
   The standard first-year graduate text; famous for opening with the Stern-Gerlach experiment and building everything from states and operators.
6. ✅ **Principles of Quantum Mechanics**. Shankar, Ramamurti, 1980. _Plenum_. `undergrad · textbook · textbook`. [DOI 10.1007/978-1-4757-0576-8](https://doi.org/10.1007/978-1-4757-0576-8) · ISBN [9780306403972](https://openlibrary.org/isbn/9780306403972)
   Self-contained advanced undergraduate text with an excellent opening chapter on the linear algebra of Hilbert spaces and a strong treatment of path integrals.
7. ✅ **8.05 Quantum Physics II (Fall 2013)**. Zwiebach, Barton, 2013. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/8-05-quantum-physics-ii-fall-2013/)
   The mathematical heart of quantum mechanics: state spaces, operators, spin, angular momentum and entanglement, taught on video by Barton Zwiebach.
8. 🔒 **The Principles of Quantum Mechanics**. Dirac, P. A. M., 1930. _Clarendon Press, Oxford (4th ed. 1958)_. `grad · textbook · origin`. [link](https://zbmath.org/?q=an:56.0745.05)
   Dirac's book presents quantum mechanics as one abstract theory of states and operators (with his bra-ket notation), unifying the matrix and wave versions. It is still read as a model of clarity.
9. ✅ **Quantum Mechanics (SEP entry)**. Ismael, Jenann, 2000. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/qm/)
   A careful non-technical overview of the structure of quantum mechanics and why its interpretation is debated.

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
