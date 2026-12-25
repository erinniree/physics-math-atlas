# Computational complexity theory

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Algorithms and computational complexity](README.md) › Computational complexity theory

_Also known as:_ complexity classes, time hierarchy theorem, P, PSPACE

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★☆☆ | 1965 | Hartmanis, Juris; Stearns, Richard; Rabin, Michael; Blum, Manuel; Cook, Stephen |

**Origin work:** ✅ [On the Computational Complexity of Algorithms](https://doi.org/10.1090/S0002-9947-1965-0170805-7) (Hartmanis and Stearns, 1965)

## What it is

Complexity theory sorts problems by the resources (time, memory, randomness, communication) that any algorithm must use to solve them. It groups problems into classes such as P (solvable quickly) and studies which classes are truly different.

## Why it matters in the big picture

Hartmanis and Stearns (1965) founded the field by measuring Turing machines by their running time, building on Turing's 1936 notion of computation. It turned "how hard is this problem?" into precise mathematics and shapes cryptography, optimisation and even physics, where it asks what nature can compute efficiently.

## Builds on

- [Algorithms and their analysis](algorithm-analysis.md)
- [Church–Turing thesis](../../MT1-number-structure-proof/computability-and-type-theory/church-turing-thesis.md) _(Computability and type theory, Number, structure and proof)_
- [Computability theory](../../MT1-number-structure-proof/computability-and-type-theory/computability.md) _(Computability and type theory, Number, structure and proof)_
- [Grover's search algorithm](../../MT7-quantum-world/quantum-information-and-computation/grover-algorithm.md) _(Quantum information and computing, The quantum world)_
- [Gröbner bases](../../MT1-number-structure-proof/rings-fields-modules/grobner-bases.md) _(Rings, fields and modules, Number, structure and proof)_
- [Halting problem and undecidability](../../MT1-number-structure-proof/computability-and-type-theory/halting-problem.md) _(Computability and type theory, Number, structure and proof)_
- [Information theory](../information-theory/information-theory.md) _(Information theory)_
- [Kolmogorov complexity (algorithmic information)](../information-theory/kolmogorov-complexity.md) _(Information theory)_
- [Propositional (Boolean) logic](../../MT1-number-structure-proof/logic-and-incompleteness/propositional-and-boolean-logic.md) _(Logic and incompleteness, Number, structure and proof)_
- [Replica symmetry breaking (Parisi solution)](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/replica-symmetry-breaking.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_
- [Shor's algorithm](../../MT7-quantum-world/quantum-information-and-computation/shor-algorithm.md) _(Quantum information and computing, The quantum world)_
- [Spin glasses](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/spin-glasses.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_
- [The sensitivity conjecture](sensitivity-conjecture.md)
- [Turing machine and universal machine](../../MT1-number-structure-proof/computability-and-type-theory/turing-machine.md) _(Computability and type theory, Number, structure and proof)_

## Leads to

- [Algorithmic game theory](../game-theory-and-optimization/algorithmic-game-theory.md) _(Game theory and optimisation)_
- [Interactive proofs and zero-knowledge](interactive-proofs-zero-knowledge.md)
- [Millennium Prize Problems](../../MT9-big-picture/open-problems/millennium-prize-problems.md) _(Open problems that defined eras, The big picture: unifications, open problems and method)_
- [NP-completeness and reductions](np-completeness.md)
- [Primality testing and integer factorisation](../../MT1-number-structure-proof/elementary-number-theory/primality-testing-and-factoring.md) _(Elementary number theory, Number, structure and proof)_
- [Public-key cryptography (Diffie-Hellman, RSA)](../cryptography-and-coding/public-key-cryptography.md) _(Cryptography and error-correcting codes)_
- [Quantum computing](../../MT7-quantum-world/quantum-information-and-computation/quantum-computation.md) _(Quantum information and computing, The quantum world)_
- [Quantum computing and quantum complexity](quantum-complexity.md)
- [Quantum supremacy and advantage experiments](../../MT7-quantum-world/quantum-information-and-computation/quantum-advantage-experiments.md) _(Quantum information and computing, The quantum world)_
- [Randomized algorithms and derandomization](randomness-and-derandomization.md)
- [Smale's problems](../../MT9-big-picture/open-problems/smale-problems.md) _(Open problems that defined eras, The big picture: unifications, open problems and method)_
- [The P versus NP problem](p-vs-np.md)
- [The sensitivity conjecture](sensitivity-conjecture.md)

## MUST read/watch

1. ✅ **On the Computational Complexity of Algorithms**. Hartmanis, Juris; Stearns, Richard E., 1965. _Transactions of the American Mathematical Society_. `research · paper · origin`. [DOI 10.1090/s0002-9947-1965-0170805-7](https://doi.org/10.1090/s0002-9947-1965-0170805-7)
   Founds complexity theory by measuring problems by the time a Turing machine needs, and proves that more time lets you solve strictly more problems (hierarchy theorem). Turing Award 1993.
2. ✅ **Introduction to the Theory of Computation**. Sipser, Michael, 1996. _PWS Publishing; later Cengage_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontoth00sips) · ISBN [9780534947286](https://openlibrary.org/isbn/9780534947286)
   The most widely used undergraduate text on automata, Turing machines, decidability and complexity, famous for clear proof ideas before each proof.
3. ✅ **Computational Complexity: A Modern Approach**. Arora, Sanjeev; Barak, Boaz, 2009. _Cambridge University Press (free draft online)_. `undergrad · textbook · textbook`. [link](https://theory.cs.princeton.edu/complexity/)
   The standard complexity textbook, with full chapters on interactive proofs, randomized computation and derandomization, expanders and the PCP theorem with hardness of approximation.

## SHOULD read/watch

1. **Computational Complexity**. Papadimitriou, Christos H., 1994. _Addison-Wesley_. `grad · textbook · textbook`
   An elegant classic graduate text that shaped how complexity theory is taught.
2. ⚠️ **Mathematics and Computation: A Theory Revolutionizing Technology and Science**. Wigderson, Avi, 2019. _Princeton University Press (free draft at author's IAS page)_. `undergrad · textbook · learning`. [link](https://www.math.ias.edu/avi/book)
   An Abel and Turing laureate's broad, mostly non-technical tour of complexity theory: P vs NP, randomness and pseudorandomness, expanders, interactive and zero-knowledge proofs, and the PCP theorem.
3. ✅ **The Complexity of Computing the Permanent**. Valiant, Leslie G., 1979. _Theoretical Computer Science_. `research · paper · origin`. [link](https://doi.org/10.1016/0304-3975%2879%2990044-6) · [DOI 10.1016/0304-3975(79)90044-6](https://doi.org/10.1016/0304-3975%2879%2990044-6)
   Introduces the class #P of counting problems and shows that computing the permanent of a matrix is #P-complete, even though the near-identical determinant is easy. Counting can be much harder than deciding.
4. ✅ **Complexity Zoo**. Aaronson, Scott; et al., 2002. _complexityzoo.net (wiki)_. `grad · encyclopedia · survey`. [link](https://complexityzoo.net/Complexity_Zoo)
   An online catalogue of hundreds of complexity classes and the known relations between them; a map of the field's landscape.
5. ✅ **Theory of Computation (MIT 18.404J, video lectures by Michael Sipser)**. Sipser, Michael, 2020. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)
   Sipser's own full lecture course on computability and complexity, free with videos.
6. ✅ **Graph Isomorphism in Quasipolynomial Time**. Babai, László, 2016. _arXiv; ACM STOC 2016_. `research · paper · milestone`. [link](https://arxiv.org/abs/1512.03547) · [arXiv:1512.03547](https://arxiv.org/abs/1512.03547)
   Shows that deciding whether two networks are the same up to relabelling can be done in "quasi-polynomial" time, a dramatic advance on a problem that sits mysteriously between P and NP-complete.
7. ✅ **Computational Complexity Theory (Stanford Encyclopedia of Philosophy)**. Dean, Walter, 2015. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/computational-complexity/)
   A careful, readable overview of complexity theory and its philosophical significance, including what P vs NP means for the nature of mathematical knowledge.
8. ✅ **The Nature of Computation**. Moore, Cristopher; Mertens, Stephan, 2011. _Oxford University Press_. `undergrad · textbook · learning`. [link](https://nature-of-computation.org/)
   A witty, physics-friendly tour of complexity theory, phase transitions in random problems and quantum computing.
9. ⚠️ **The Millennium Problems: The Seven Greatest Unsolved Mathematical Puzzles of Our Time**. Devlin, Keith, 2002. _Basic Books_. `popular · popular-book · learning`. [link](https://archive.org/details/millenniumproble0000devl_y0h3) · ISBN [9780465017294](https://openlibrary.org/isbn/9780465017294)
   Plain-language chapters on each Clay Millennium problem, including the Navier-Stokes existence problem and the Hodge conjecture, explaining what they ask and why they matter.
10. ✅ **Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer**. Shor, Peter W., 1997. _SIAM Journal on Computing_. `research · paper · origin`. [DOI 10.1137/s0097539795293172](https://doi.org/10.1137/s0097539795293172) · [arXiv:quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
   Shows a quantum computer could factor large numbers quickly, which would break RSA encryption. It turned quantum computing from a curiosity into a major field (conference version 1994; Nevanlinna Prize 1998).
11. ✅ **P vs. NP and the Computational Complexity Zoo**. hackerdashery, 2014. _YouTube_. `popular · video · learning`. [link](https://www.youtube.com/watch?v=YX40hbAHx3s)
   A ten-minute animated explanation of P, NP and the complexity zoo, a good first exposure.
12. ✅ **Quantum Computation and Quantum Information (10th Anniversary Edition)**. Nielsen, Michael A.; Chuang, Isaac L., 2010. _Cambridge University Press (1st ed. 2000)_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511976667](https://doi.org/10.1017/cbo9780511976667) · ISBN [9780511976667](https://openlibrary.org/isbn/9780511976667)
   'Mike and Ike', the standard textbook of the field: qubits, circuits, algorithms, noise, error correction and quantum information theory, all from scratch.
13. ⚠️ **Quantum Computing since Democritus**. Aaronson, Scott, 2013. _Cambridge University Press_. `undergrad · popular-book · learning`. [link](https://zbmath.org/?q=an:1353.68003) · ISBN [9780521199568](https://openlibrary.org/isbn/9780521199568)
   A witty, opinionated tour from logic and computability through complexity to quantum computing, grown from lecture notes that are free online.
14. ✅ **The complexity of theorem-proving procedures**. Cook, Stephen A., 1971. _Proceedings of the 3rd ACM Symposium on Theory of Computing (STOC)_. `research · paper · origin`. [DOI 10.1145/800157.805047](https://doi.org/10.1145/800157.805047)
   Shows that checking whether a logical formula can be made true (SAT) is as hard as every problem whose solutions are easy to check: the first NP-complete problem. It framed the P versus NP question and won Cook the 1982 Turing Award.
15. ✅ **Factoring polynomials with rational coefficients**. Lenstra, Arjen K.; Lenstra, Hendrik W.; Lovász, László, 1982. _Mathematische Annalen_. `research · paper · origin`. [DOI 10.1007/bf01457454](https://doi.org/10.1007/bf01457454)
   The LLL algorithm finds short vectors in lattices, breaking several early cryptosystems and later becoming the basic tool of lattice cryptography.
16. ✅ **Analytic and Algorithmic Solution of Random Satisfiability Problems**. Mezard, M.; Parisi, G.; Zecchina, R., 2002. _Science 297, 812_. `research · paper · milestone`. [DOI 10.1126/science.1073287](https://doi.org/10.1126/science.1073287)
   Spin-glass methods export to computer science: they predict where hard random logic puzzles become unsolvable and give a fast algorithm (survey propagation).
17. ✅ **Proofs that yield nothing but their validity or all languages in NP have zero-knowledge proof systems**. Goldreich, Oded; Micali, Silvio; Wigderson, Avi, 1991. _Journal of the ACM_. `research · paper · origin`. [DOI 10.1145/116825.116852](https://doi.org/10.1145/116825.116852)
   Every NP statement has a zero-knowledge proof: convince someone something is true without revealing why.
18. ✅ **18.404J Theory of Computation (Fall 2020)**. Sipser, Michael, 2020. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)
   Michael Sipser's video lectures on automata, Turing machines, undecidability and P versus NP, following his standard textbook. Explains what computers can and cannot do in principle.
19. 🔗 **Quanta Magazine (YouTube channel and magazine)**. Quanta Magazine, 2012. _Simons Foundation_. `popular · video · learning`. [link](https://www.quantamagazine.org/)
   Editorially independent magazine and video channel reporting new results in mathematics and physics accurately for a general audience; the best way to follow 2010 to 2026 breakthroughs.
20. ✅ **Lecture Notes for Physics 219/229: Quantum Information and Computation**. Preskill, John, 1998. _California Institute of Technology_. `grad · lecture-notes · learning`. [link](https://www.preskill.caltech.edu/ph229/)
   John Preskill's free Caltech notes on quantum information, entanglement, quantum algorithms and error correction, a foundational course for the field.
21. ✅ **The Millennium Prize Problems**. Clay Mathematics Institute, 2000. _Clay Mathematics Institute_. `popular · problem-list · survey`. [link](https://www.claymath.org/millennium-problems/)
   Seven great open problems with a million-dollar prize each (Riemann, P vs NP, Navier-Stokes, Yang-Mills, Hodge, Birch-Swinnerton-Dyer, Poincare, the last solved by Perelman); a map of the frontier.
22. 🔗 **The P versus NP Problem (official problem description)**. Cook, Stephen, 2000. _Clay Mathematics Institute_. `grad · problem-list · survey`. [link](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)
   The official description of whether every problem whose solution can be checked quickly can also be solved quickly, the central question of computer science.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
