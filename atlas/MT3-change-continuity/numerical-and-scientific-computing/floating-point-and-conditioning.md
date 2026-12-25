# Floating-point arithmetic, conditioning and numerical stability

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Numerical analysis and scientific computing](README.md) › Floating-point arithmetic, conditioning and numerical stability

_Also known as:_ rounding error, condition number, backward error analysis, IEEE 754

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★★☆☆☆ | 1948 | Turing, Alan M.; von Neumann, John; Wilkinson, James H.; Kahan, William |

**Origin work:** ✅ [Rounding-off errors in matrix processes](https://doi.org/10.1093/qjmam/1.1.287) (Turing, 1948)

## What it is

Computers store real numbers with a fixed number of digits, so each operation rounds slightly. The condition number says how much a problem itself amplifies small errors; a stable algorithm adds no more error than that.

## Why it matters in the big picture

Turing, von Neumann and Wilkinson's analysis of rounding errors is what makes it possible to trust computer answers at all. The IEEE 754 standard made arithmetic predictable on every machine, and the distinction between ill-conditioned problems and unstable algorithms is the central idea of numerical reliability.

## Builds on

- [Construction of the real numbers (Dedekind cuts, Cauchy sequences)](../real-analysis-and-rigor/real-numbers.md) _(Real analysis and rigour)_
- [Gaussian elimination and matrix factorization](gaussian-elimination.md)
- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Numerical analysis](numerical-analysis.md)

## Leads to

- [Numerical analysis](numerical-analysis.md)
- [Scientific computing and computer simulation](scientific-computing.md)

## MUST read/watch

1. ✅ **Rounding-off errors in matrix processes**. Turing, Alan M., 1948. _Quarterly Journal of Mechanics and Applied Mathematics 1_. `research · paper · origin`. [DOI 10.1093/qjmam/1.1.287](https://doi.org/10.1093/qjmam/1.1.287)
   Turing named the 'condition number' and introduced the LU factorisation view of elimination, explaining when small rounding errors can be hugely amplified.
2. ✅ **What every computer scientist should know about floating-point arithmetic**. Goldberg, David, 1991. _ACM Computing Surveys 23(1)_. `undergrad · survey · learning`. [DOI 10.1145/103162.103163](https://doi.org/10.1145/103162.103163)
   The classic tutorial on how computers store real numbers, why 0.1 + 0.2 is not exactly 0.3, and how rounding, cancellation and the IEEE standard work.
3. ✅ **Numerical Linear Algebra**. Trefethen, Lloyd N.; Bau, David, 1997. _SIAM_. `undergrad · textbook · textbook`. [DOI 10.1137/1.9780898719574](https://doi.org/10.1137/1.9780898719574) · ISBN [9780898713619](https://openlibrary.org/isbn/9780898713619)
   Forty short, beautifully written lectures that are the best first course in numerical linear algebra: SVD, QR, conditioning, stability, eigenvalues and Krylov methods.

## SHOULD read/watch

1. ✅ **Numerical inverting of matrices of high order**. von Neumann, John; Goldstine, Herman H., 1947. _Bulletin of the American Mathematical Society 53_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1947-08909-6](https://doi.org/10.1090/s0002-9904-1947-08909-6)
   Often called the first paper of modern numerical analysis: a rigorous study of how rounding errors grow when a computer solves large linear systems, introducing ideas behind the condition number.
2. ✅ **Rounding Errors in Algebraic Processes**. Wilkinson, James H., 1963. _Prentice-Hall / HMSO_. `research · book · origin`
   Wilkinson's backward error analysis: instead of asking how wrong the answer is, show the computed answer is the exact answer to a slightly changed problem. Turing Award 1970.
3. ✅ **Accuracy and Stability of Numerical Algorithms**. Higham, Nicholas J., 2002. _SIAM (2nd ed.)_. `grad · textbook · textbook`. [DOI 10.1137/1.9780898718027](https://doi.org/10.1137/1.9780898718027)
   The definitive reference on rounding error: floating point, conditioning, backward stability, and the error analysis of every major algorithm.
4. ✅ **IEEE Standard for Binary Floating-Point Arithmetic (ANSI/IEEE Std 754-1985)**. IEEE, 1985. _IEEE_. `undergrad · software · milestone`. [DOI 10.1109/ieeestd.1985.82928](https://doi.org/10.1109/ieeestd.1985.82928)
   The standard, led by William Kahan (Turing Award 1989), that fixed how virtually every computer does arithmetic on real numbers, including rounding rules, infinities and NaN.
5. **The Algebraic Eigenvalue Problem**. Wilkinson, James H., 1965. _Clarendon Press, Oxford_. `research · book · milestone`
   The bible of eigenvalue computation for decades, with a complete error analysis of the methods then in use.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
