# Computability theory

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Computability and type theory](README.md) › Computability theory

_Also known as:_ recursion theory, theory of algorithms

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | active-research | ★★★☆☆ | 1936 | Turing, Alan M.; Church, Alonzo; Kleene, Stephen C.; Post, Emil L. |

**Origin work:** ✅ [On Computable Numbers, with an Application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) (Turing, 1936)

## What it is

The study of which problems can be solved by an algorithm at all, regardless of time or memory, and of how unsolvable problems compare in difficulty.

## Why it matters in the big picture

Created in 1936 by Church, Turing, Kleene and Post to answer Hilbert’s questions, it gave the precise idea of an algorithm, showed that many problems are unsolvable, and founded computer science. Its later theory of degrees maps the landscape of the unsolvable.

## Builds on

- [Entscheidungsproblem (decision problem)](entscheidungsproblem.md)
- [Euclidean algorithm](../../MT0-origins/premodern-mathematics/euclidean-algorithm.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Gödel’s incompleteness theorems](../logic-and-incompleteness/godel-incompleteness.md) _(Logic and incompleteness)_
- [Hilbert's tenth problem](../elementary-number-theory/hilberts-tenth-problem.md) _(Elementary number theory)_
- [Hilbert’s 23 problems](../axioms-and-proof/hilbert-problems.md) _(Axioms and proof)_
- [Mathematical logic](../logic-and-incompleteness/mathematical-logic.md) _(Logic and incompleteness)_

## Leads to

- [Algorithms and their analysis](../../MT4-chance-information-computation/algorithms-and-complexity/algorithm-analysis.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Computational complexity theory](../../MT4-chance-information-computation/algorithms-and-complexity/computational-complexity.md) _(Algorithms and computational complexity, Chance, information and computation)_
- [Hilbert's tenth problem](../elementary-number-theory/hilberts-tenth-problem.md) _(Elementary number theory)_
- [Information theory](../../MT4-chance-information-computation/information-theory/information-theory.md) _(Information theory, Chance, information and computation)_
- [Kolmogorov complexity (algorithmic information)](../../MT4-chance-information-computation/information-theory/kolmogorov-complexity.md) _(Information theory, Chance, information and computation)_
- [Lambda calculus](lambda-calculus.md)
- [Quantum computing](../../MT7-quantum-world/quantum-information-and-computation/quantum-computation.md) _(Quantum information and computing, The quantum world)_
- [Quantum information theory](../../MT7-quantum-world/quantum-information-and-computation/quantum-information.md) _(Quantum information and computing, The quantum world)_
- [Turing machine and universal machine](turing-machine.md)

## MUST read/watch

1. ✅ **On Computable Numbers, with an Application to the Entscheidungsproblem**. Turing, Alan M., 1936. _Proceedings of the London Mathematical Society s2-42_. `research · paper · origin`. [DOI 10.1112/plms/s2-42.1.230](https://doi.org/10.1112/plms/s2-42.1.230)
   Turing describes an imaginary machine that captures everything a human calculator can do, a universal machine that can simulate any other, and proves no machine can decide every mathematical question. It founded computer science.
2. ✅ **Introduction to the Theory of Computation**. Sipser, Michael, 1996. _PWS Publishing; later Cengage_. `undergrad · textbook · textbook`. [link](https://archive.org/details/introductiontoth00sips) · ISBN [9780534947286](https://openlibrary.org/isbn/9780534947286)
   The most widely used undergraduate text on automata, Turing machines, decidability and complexity, famous for clear proof ideas before each proof.
3. ✅ **Sets, Logic, Computation: An Open Introduction to Metalogic**. Zach, Richard; Open Logic Project, 2017. _Open Logic Project (free, CC BY)_. `undergrad · textbook · learning`. [link](https://slc.openlogicproject.org)
   A free, regularly updated undergraduate textbook covering sets, first-order logic, completeness, Turing machines and incompleteness: the whole core of this sub-domain in one open book.

## SHOULD read/watch

1. ✅ **General Recursive Functions of Natural Numbers**. Kleene, Stephen C., 1936. _Mathematische Annalen 112_. `research · paper · origin`. [DOI 10.1007/bf01565439](https://doi.org/10.1007/bf01565439)
   Kleene develops the general recursive functions, a third equivalent definition of computability alongside Church’s and Turing’s, including the normal form theorem.
2. ✅ **Recursively Enumerable Sets of Positive Integers and Their Decision Problems**. Post, Emil L., 1944. _Bulletin of the American Mathematical Society 50_. `research · paper · origin`. [DOI 10.1090/s0002-9904-1944-08111-1](https://doi.org/10.1090/s0002-9904-1944-08111-1)
   Post asks how unsolvable problems compare in difficulty, introducing degrees of unsolvability and many basic ideas of computability theory in a famously readable style.
3. ✅ **Recursive Predicates and Quantifiers**. Kleene, Stephen C., 1943. _Transactions of the American Mathematical Society 53_. `research · paper · origin`. [DOI 10.1090/s0002-9947-1943-0007371-8](https://doi.org/10.1090/s0002-9947-1943-0007371-8)
   Kleene sorts unsolvable problems into the arithmetical hierarchy by how many "for all / there exists" quantifiers they need, and states Church’s thesis by name.
4. ✅ **Two Recursively Enumerable Sets of Incomparable Degrees of Unsolvability (Solution of Post’s Problem, 1944)**. Friedberg, Richard M., 1957. _Proceedings of the National Academy of Sciences 43_. `research · paper · milestone`. [DOI 10.1073/pnas.43.2.236](https://doi.org/10.1073/pnas.43.2.236)
   Solves Post’s problem with the "priority method": there are unsolvable problems that are neither as hard as the halting problem nor solvable. Opened the rich structure theory of Turing degrees.
5. **The Undecidable: Basic Papers on Undecidable Propositions, Unsolvable Problems and Computable Functions**. Davis, Martin (ed.), 1965. _Raven Press (Dover reprint)_. `research · book · survey`
   The original papers of Gödel, Church, Turing, Rosser, Kleene and Post in English, the founding documents of computability.
6. ✅ **Computability and Logic (5th ed.)**. Boolos, George S.; Burgess, John P.; Jeffrey, Richard C., 2007. _Cambridge University Press_. `undergrad · textbook · textbook`. [DOI 10.1017/cbo9780511804076](https://doi.org/10.1017/cbo9780511804076)
   Leads from Turing machines and recursive functions to the completeness and incompleteness theorems in one accessible arc.
7. **Introduction to Metamathematics**. Kleene, Stephen C., 1952. _North-Holland / Van Nostrand_. `grad · textbook · textbook`
   The classic mid-century synthesis of recursion theory and metamathematics that trained a generation of logicians.
8. ✅ **Turing Computability: Theory and Applications**. Soare, Robert I., 2016. _Springer_. `grad · textbook · textbook`. [DOI 10.1007/978-3-642-31933-4](https://doi.org/10.1007/978-3-642-31933-4)
   Modern graduate text on Turing degrees, the priority method and computably enumerable sets.
9. ✅ **Systems of Logic Based on Ordinals**. Turing, Alan M., 1939. _Proceedings of the London Mathematical Society s2-45_. `research · paper · origin`. [DOI 10.1112/plms/s2-45.1.161](https://doi.org/10.1112/plms/s2-45.1.161)
   Turing’s Princeton thesis: tries to escape incompleteness by adding consistency statements again and again, and introduces oracle machines, the basis of relative computability.
10. ✅ **The Church-Turing Thesis**. Stanford Encyclopedia of Philosophy, 1997. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/church-turing/)
   What the thesis says, what it does not say, and the evidence for it.
11. ✅ **A Mathematical Introduction to Logic**. Enderton, Herbert B., 1972. _Academic Press_. `undergrad · textbook · textbook`. [link](https://archive.org/details/mathematicalintr00ende) · ISBN [9780122384509](https://openlibrary.org/isbn/9780122384509)
   The classic undergraduate logic text: propositional and first-order logic, completeness, compactness, and an introduction to incompleteness.
12. 🔒 **Gödel, Escher, Bach: An Eternal Golden Braid**. Hofstadter, Douglas R., 1979. _Basic Books_. `popular · popular-book · learning`. [link](https://www.pulitzer.org/winners/douglas-r-hofstadter) · ISBN [9780465026562](https://openlibrary.org/isbn/9780465026562)
   Pulitzer-winning exploration of self-reference in Gödel, Escher’s art and Bach’s music, and what it might say about minds. Teaches formal systems through games and dialogues.
13. 🔗 **Enumerable sets are Diophantine**. Matiyasevich, Yuri V., 1970. _Doklady Akademii Nauk SSSR 191 (English: Soviet Mathematics Doklady 11)_. `research · paper · origin`. [link](https://mathnet.ru/eng/dan35274)
   The final step (with Davis, Putnam and Robinson) showing that no algorithm can decide whether a whole-number polynomial equation has solutions, answering Hilbert’s tenth problem in the negative.
14. **The Universal Computer: The Road from Leibniz to Turing (Engines of Logic)**. Davis, Martin, 2000. _W. W. Norton_. `popular · popular-book · learning`
   A logician tells the story from Leibniz’s dream of a calculus of reasoning through Boole, Frege, Cantor, Hilbert and Gödel to Turing and the computer.
15. ✅ **Beginning Mathematical Logic: A Study Guide**. Smith, Peter, 2024. _Logic Matters (free PDF)_. `intro · lecture-notes · learning`. [link](https://www.logicmatters.net/tyl/)
   A free annotated reading map of the whole of mathematical logic (successor of "Teach Yourself Logic"), saying which book to read first for each topic and why. Ideal for self-learners.
16. **The Information: A History, a Theory, a Flood**. Gleick, James, 2011. _Pantheon Books_. `popular · popular-book · learning`. ISBN [9780375423727](https://openlibrary.org/isbn/9780375423727)
   A prize-winning popular history of information, from talking drums and Babbage to Shannon, Kolmogorov complexity, genes and quantum information; the best big-picture read on the subject.
17. ✅ **Quantum theory, the Church-Turing principle and the universal quantum computer**. Deutsch, D., 1985. _Proceedings of the Royal Society A 400, 97-117_. `research · paper · origin`. [DOI 10.1098/rspa.1985.0070](https://doi.org/10.1098/rspa.1985.0070)
   Defines the universal quantum computer, a quantum Turing machine, and gives the first task where it beats any classical computer. It made quantum computing a branch of computer science.
18. ✅ **18.404J Theory of Computation (Fall 2020)**. Sipser, Michael, 2020. _MIT OpenCourseWare_. `undergrad · course · learning`. [link](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)
   Michael Sipser's video lectures on automata, Turing machines, undecidability and P versus NP, following his standard textbook. Explains what computers can and cannot do in principle.
19. **The Emperor's New Mind**. Penrose, Roger, 1989. _Oxford University Press_. `popular · popular-book · critique`
   A tour of computation, Godel's theorem, relativity and quantum mechanics, arguing (controversially) that the mind is not an algorithm.
20. ✅ **Godel's Incompleteness Theorems (SEP entry)**. Raatikainen, Panu, 2013. _Stanford Encyclopedia of Philosophy_. `undergrad · encyclopedia · survey`. [link](https://plato.stanford.edu/entries/goedel-incompleteness/)
   What Godel's incompleteness theorems actually say, how they are proved and what they do and do not imply.

<details><summary>Also worth a look (COULD)</summary>

- ⚠️ **Alan Turing: The Enigma**. Hodges, Andrew, 1983. _Burnett Books / Simon and Schuster_. `popular · popular-book · survey`. [link](https://archive.org/details/alanturingenigma00hodg) · ISBN [9780671492076](https://openlibrary.org/isbn/9780671492076)

</details>

---

_Filed by: m01-foundations-logic._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
