# The Physics and Mathematics Atlas

**A map of the important ideas in physics and mathematics from Babylon to 2026, with the works that created
each idea and the best ways to learn it today.**

It is written for a curious adult without a PhD. Every idea has a two-sentence plain-English definition,
a short note on **why it matters in the big picture**, links to what it **builds on** and what it **leads to**,
and a list of **MUST** and **SHOULD** readings and videos.

| | |
|---|---|
| **Ideas (focal points)** | 916 concepts in 89 topics and 10 meta-themes |
| **Works** | 3667 papers, books, historical texts, courses, lecture notes and videos (1543 marked MUST) |
| **Links between ideas** | 3423 "builds on" and "leads to" links |
| **Time span** | about 1800 BCE (Babylonian tablets) to December 2026 |

**Where to go:**
[🗺️ Atlas index](atlas/README.md) ·
[📚 Reading list: every MUST item, easiest first](atlas/READING-LIST.md) ·
[🕸️ Interactive graph](docs/index.html) (download the repo and open the file in a browser; it works offline) ·
[🔎 How this was researched, and how complete it is](SEARCH_STRATEGY.md) ·
[📏 Measured gaps](data/merged/coverage.md)

---

## The big picture in one diagram

Physics and mathematics are one long conversation around eight big questions. Arrows show the main way
ideas flowed: each meta-theme supplied tools or puzzles to the next.

```mermaid
flowchart TB
  MT0["🏺 Origins<br/>Babylon, Egypt, Greece, China,<br/>India, Islamic world, to 1700"]
  MT1["🔢 Number, structure and proof<br/>What are numbers? How can we be sure?"]
  MT2["📐 Space and shape<br/>What is space? What survives bending?"]
  MT3["📈 Change and continuity<br/>Calculus and equations of change"]
  MT4["🎲 Chance, information, computation<br/>Uncertainty, counting, algorithms"]
  MT5["🍎 Motion, fields and forces<br/>Newton, Maxwell: classical physics"]
  MT6["🔥 Energy, heat and many bodies<br/>Entropy, phases, materials"]
  MT7["⚛️ The quantum world<br/>Atoms, particles, quantum fields"]
  MT8["🌌 Spacetime and the cosmos<br/>Relativity, black holes, Big Bang"]
  MT9["🧭 The big picture<br/>Unifications, open problems, method"]
  MT0 --> MT1
  MT0 --> MT2
  MT0 --> MT5
  MT1 -- "algebra, groups" --> MT7
  MT1 <--> MT2
  MT2 -- "curved geometry" --> MT8
  MT3 -- "calculus" --> MT5
  MT3 -- "waves, operators" --> MT7
  MT4 -- "probability" --> MT6
  MT5 -- "fields, energy" --> MT6
  MT5 -- "light, atoms" --> MT7
  MT5 -- "gravity" --> MT8
  MT6 -- "quantum statistics" --> MT7
  MT7 <-- "quantum gravity" --> MT8
  MT7 --> MT9
  MT8 --> MT9
  MT1 --> MT9
```

The atlas index has the same map drawn from the data, with every link counted:
[atlas/README.md](atlas/README.md).

## The story, meta-theme by meta-theme

**🏺 [Origins](atlas/MT0-origins/README.md).** Counting, measuring land and tracking the sky gave the first
mathematics: Babylonian place-value numbers, Egyptian fractions, Greek proof (Euclid), Chinese and Indian
algorithms, zero and negative numbers, algebra from Baghdad, and the astronomy of Ptolemy, Copernicus, Kepler
and Galileo. Everything later stands on this.

**🔢 [Number, structure and proof](atlas/MT1-number-structure-proof/README.md).** What numbers are (primes,
infinity, the real numbers), the abstract structures behind them (groups, rings, fields, vector spaces), and
what "proof" means. Its high points: Galois explaining why some equations have no formula, Gödel showing that
no set of rules captures all mathematical truth, Wiles proving Fermat's Last Theorem, and the Langlands
programme, a web of conjectures that links number theory to geometry and physics.

**📐 [Space and shape](atlas/MT2-space-shape/README.md).** Euclid's geometry, then the shock that other
geometries are possible (Gauss, Bolyai, Lobachevsky, Riemann), then topology, which studies what survives
stretching. Riemann's curved geometry later became the language of Einstein's gravity; Perelman's proof of the
Poincaré conjecture and Grothendieck's algebraic geometry are its modern peaks.

**📈 [Change and continuity](atlas/MT3-change-continuity/README.md).** Calculus (Newton, Leibniz) made it
possible to describe motion and change exactly; the 19th century made it rigorous. Fourier showed that any
signal is a sum of waves. Differential equations describe heat, waves, fluids and quantum particles; chaos theory
showed that simple equations can be unpredictable.

**🎲 [Chance, information and computation](atlas/MT4-chance-information-computation/README.md).** Probability
began with gambling letters between Pascal and Fermat and became a full theory with Kolmogorov. Statistics
learns from data; Shannon's information theory measures information; Turing defined what a computer can
do, and P versus NP asks what it can do quickly.

**🍎 [Motion, fields and forces](atlas/MT5-motion-fields-forces/README.md).** Galileo and Newton found that the
same laws govern falling apples and orbiting planets. Lagrange and Hamilton rewrote mechanics around energy and
"least action"; Noether showed that every symmetry gives a conservation law. Faraday and Maxwell unified
electricity, magnetism and light.

**🔥 [Energy, heat and many bodies](atlas/MT6-energy-heat-many-bodies/README.md).** Steam engines led to the laws
of thermodynamics and to entropy. Boltzmann explained heat as the motion of atoms and entropy as counting.
Phase transitions, universality and the renormalisation group explain why very different systems behave alike.
Condensed matter (semiconductors, superconductors, topological materials) is where "more is different".

**⚛️ [The quantum world](atlas/MT7-quantum-world/README.md).** Planck, Einstein, Bohr, Heisenberg and
Schrödinger found that energy comes in lumps and particles behave like waves. Quantum field theory joined
quantum mechanics with special relativity and produced the Standard Model of particles (completed by the Higgs
boson in 2012). Entanglement and Bell's theorem turned the strangest part into a technology: quantum
information and computing.

**🌌 [Spacetime and the cosmos](atlas/MT8-spacetime-cosmos/README.md).** Einstein's relativity made space and time
one flexible fabric. It predicted black holes and gravitational waves, both now observed. Cosmology traced
the universe back to a hot Big Bang 13.8 billion years ago, and found dark matter and dark energy. Joining
gravity with quantum theory (string theory, loop quantum gravity, holography) is still open.

**🧭 [The big picture](atlas/MT9-big-picture/README.md).** The great unifications (heaven and earth; electricity,
magnetism and light; space and time; heat and atoms), the problem lists that steered each century (Hilbert 1900,
the Millennium Problems 2000), and essays on why mathematics describes nature so well.

## Start here: one first step for each meta-theme

These were picked by the data, not by hand: each is a MUST item at popular or intro level that several
researchers found independently.

| Meta-theme | First step | Then |
|---|---|---|
| Whole subject | Courant and Robbins, *What Is Mathematics?* (1941) | Kline, *Mathematical Thought from Ancient to Modern Times* (1972); Penrose, *The Road to Reality* (2004) |
| Origins | Al-Khalili, *The House of Wisdom* (2011) | Kuhn, *The Copernican Revolution* (1957); Derbyshire, *Unknown Quantity* (2006) |
| Number, structure and proof | Frenkel, *Love and Math* (2013) | Strang, MIT 18.06 *Linear Algebra* (video course); Lakatos, *Proofs and Refutations* (1976) |
| Change and continuity | Gleick, *Chaos* (1987) | Stewart, *17 Equations That Changed the World* (2012) |
| Chance, information, computation | Gleick, *The Information* (2011) | Singh, *The Code Book* (1999) |
| Motion, fields and forces | Feynman, *The Character of Physical Law* (1965) | *The Feynman Lectures on Physics*, vol. I (1963, free online) |
| Energy, heat and many bodies | Anderson, "More Is Different" (1972, a 4-page essay) | Laughlin, *A Different Universe* (2005) |
| The quantum world | Feynman, *QED: The Strange Theory of Light and Matter* (1985) | Close, *The Infinity Puzzle* (2011); Weinberg, *Dreams of a Final Theory* (1992) |
| Spacetime and the cosmos | Greene, *The Elegant Universe* (1999) | Smolin, *The Trouble with Physics* (2006) and Woit, *Not Even Wrong* (2006), the two critiques |
| Big picture | Wigner, "The Unreasonable Effectiveness of Mathematics" (1960) | Clay Institute, *The Millennium Prize Problems* (2000) |

For a full path through any one topic, open the topic page: it starts with a **reading path** of its MUST
items, easiest first.

## How the folders mirror the graph

```
atlas/
  README.md                      ← index + map of the 10 meta-themes
  READING-LIST.md                ← every MUST item, grouped, easiest first
  MT7-quantum-world/             ← a META-THEME (a big question)
    README.md                    ← its story, its topics, and a diagram of how they connect
    old-quantum-theory/          ← a BIG TOPIC
      README.md                  ← reading path + diagram of its ideas
      bohr-model.md                  ← a FOCAL POINT (one idea): definition, big picture,
                                        builds on / leads to, MUST and SHOULD works
docs/index.html                  ← interactive graph viewer (offline, no installs)
data/
  graph.json, graph.graphml      ← the knowledge graph for your own tools (Gephi, Obsidian, Python)
  concepts.csv, resources.csv    ← spreadsheets of every idea and every work
  raw/                           ← what each of the 23 researchers wrote, untouched
  merged/                        ← merged catalogue, verification results, coverage report
tools/                           ← the scripts that build everything from data/raw
```

Every concept page links sideways to the ideas it builds on and leads to, even across meta-themes, so you can
walk the graph on GitHub by clicking. The diagrams are Mermaid, which GitHub draws automatically.

## How to read a concept page

- **Difficulty ★ to ★★★★★**: ★ needs only school maths; ★★★★★ is the research frontier.
- **Status**: settled, active research, or open problem.
- **MUST / SHOULD**: MUST = know it to understand the field (usually the original work plus the standard way
  to learn it); SHOULD = the important next reading.
- **Level tags**: `popular` · `intro` · `undergrad` · `grad` · `research`. Start with popular and intro.
- **Role tags**: `origin` (where the idea was born) · `milestone` · `textbook` · `survey` · `learning` · `critique`.
- **Badges**: ✅ the citation was checked against Crossref, OpenAlex, arXiv, Open Library or YouTube by
  `tools/verify.py`; 🔗 the link works; ⚠️ not yet verified. Unbadged items were not checked yet (see below).

## Rebuild or extend

Standard-library Python only (3.9+), no installs:

```bash
sh tools/build.sh
```

```bash
python3 tools/verify.py --retry-failed
```

`build.sh` merges `data/raw/`, renders `atlas/` and `docs/`, writes the coverage report and checks every link and
diagram. `verify.py` re-checks citations (slow, because public databases limit request rates; it resumes from
its cache). To add knowledge, add lines to a file in `data/raw/` following
[tools/RESEARCH_BRIEF.md](tools/RESEARCH_BRIEF.md) and rebuild.

## Honest limits

- **Verification is partial.** An independent checker matched 2131 of the 3667 works against Crossref, OpenAlex, arXiv,
  Open Library or YouTube, and found the link working for 143 more. The rest could not be checked yet
  because the public databases throttled requests during the build. Separately, researchers marked 3078 works as
  *confirmed* (seen in a database or on the publisher's page during research). Run `verify.py` to continue.
- **Old books are hardest to check.** Many classics have no DOI and many editions; their locator is a
  translation ISBN, archive.org or a library record, or is left empty rather than guessed.
- **Applied fields appear only as bridges.** Engineering, chemistry, biology and machine learning are included
  only where they feed back into core physics or mathematics.
- The full list of measured gaps is in [data/merged/coverage.md](data/merged/coverage.md), and the method in
  [SEARCH_STRATEGY.md](SEARCH_STRATEGY.md).
