# How this atlas was built, and how far you can trust its coverage

Short version: the atlas was built by **23 researchers working in parallel**, each with a fixed slice of
physics or mathematics, plus four **cross-cutting sweeps** that check the slices from the outside. Each
researcher started from the standard textbooks, encyclopedias and prize lists of the slice, then followed the
citations back to the original works and forward to today. Every citation was then checked against a public
bibliographic database by a separate script.

No list of "everything important" can be perfect. What this design aims for is that **an important idea has
several independent chances to be caught**, and that the places where coverage is still thin are measured
and shown to you (see [data/merged/coverage.md](data/merged/coverage.md)), not hidden.

---

## 1. The map comes first: three levels

Before any search, the whole of physics and mathematics was split into a fixed map, so every researcher files
ideas into the same boxes and the boxes can be checked for holes.

| Level | What it is | How many | Example |
|---|---|---|---|
| **Meta-theme** | One of the big questions humans have asked | 8 (+ Origins + Big picture) | *Spacetime and the cosmos* |
| **Big topic** | A field that answers part of that question | about 75 | *Black holes* |
| **Focal point** | One idea a learner should be able to explain | several hundred | *Hawking radiation* |

The 8 meta-themes are the big questions:

1. **Number, structure and proof** — what are numbers and structures, and how can we be certain?
2. **Space and shape** — what is space, and what stays the same when you bend it?
3. **Change and continuity** — how do we describe smooth change? (calculus, equations of change)
4. **Chance, information and computation** — how to reason under uncertainty; what can be computed?
5. **Motion, fields and forces** — classical physics: mechanics, electricity, light
6. **Energy, heat and many bodies** — how order and disorder emerge from huge numbers of particles
7. **The quantum world** — what matter is made of at the smallest scales
8. **Spacetime and the cosmos** — gravity, relativity, the history of the universe

Two extra groups sit around them: **Origins** (Babylon to 1700) and **The big picture** (great unifications,
open problems, philosophy of the subject).

Why this split? It follows how both the *Mathematics Subject Classification (MSC2020)* and the
*Physics Subject Headings (PhySH)* divide the fields, but grouped by *question* instead of by department,
because that is how a non-specialist builds a mental map. Every MSC top-level area and every PhySH discipline
falls inside one of the 8 meta-themes; a researcher was told to include boundary items rather than drop them.

## 2. Nineteen slices, each owned by one researcher

| Mathematics | Physics |
|---|---|
| Foundations, logic and computability | Classical mechanics and fluids |
| Number theory (primes to Langlands) | Electricity, magnetism, light and waves |
| Algebra (groups, linear algebra, representations) | Thermodynamics, statistical mechanics, complex systems |
| Geometry and topology | Special and general relativity, black holes, gravitational waves |
| Algebraic geometry | Quantum mechanics and quantum information |
| Analysis and differential equations | Quantum field theory and the Standard Model |
| Probability, statistics and information | Quantum gravity, strings and mathematical physics |
| Discrete maths, combinatorics and complexity | Condensed matter and materials |
| Dynamical systems, chaos, numerical maths | Atomic, molecular, optical and nuclear physics |
| | Astronomy, astrophysics and cosmology |

Each researcher got a written scope and a list of **seed works** (the obvious classics, e.g. Newton's
*Principia*, Maxwell 1865, Einstein 1905, Gödel 1931, Riemann 1859). Seeds are a floor, not a ceiling: every
seed had to be confirmed like any other item, and the researcher had to go beyond them.

## 3. The search method inside each slice (seven passes)

1. **Start from consensus sources** — the standard textbooks, the *Princeton Companion to Mathematics*,
   the *Stanford Encyclopedia of Philosophy*, review articles and prize citations. If several of these treat
   something as a landmark, it is a landmark.
2. **Backward snowballing** — follow those sources back to the work each one names as the *origin* of an idea.
   An idea counts as "originated by" a work only when two or more sources agree.
3. **Forward to today (1990–2026)** — new proofs (Fermat, Poincaré, sphere packing, geometric Langlands),
   discoveries (Higgs boson, gravitational waves, black-hole images), and the problems still open.
4. **How to learn it today** — the standard textbook at each level, free lecture notes (MIT OCW, David Tong),
   recorded courses, and the clearest videos.
5. **The popular book** that explains the idea best to a non-specialist.
6. **Critiques and controversies** — e.g. the string-theory debate, the ABC-conjecture dispute, the
   interpretation wars in quantum mechanics.
7. **Significance test** — an item stays only if it originated an idea, won a major prize, is a reference
   point in two or more textbooks/surveys, is *the* standard way to learn the topic, or is the experiment that
   settled a question.

## 4. Four sweeps that check the slices from outside

Slices are good at depth and bad at seams. Four researchers cut *across* all slices:

| Sweep | What it walks through | What it catches |
|---|---|---|
| **Prizes** | Every Nobel Prize in Physics (1901–2026), every Fields Medal and Abel Prize, plus Wolf, Breakthrough, Dirac, Shaw, Crafoord | Landmark work that a slice forgot; anything the community itself has singled out |
| **Learning paths** | MIT OCW cores, Feynman Lectures, Landau–Lifshitz, Susskind's *Theoretical Minimum*, Tong notes, 3Blue1Brown, PBS Space Time, the best popular books | The "how do I actually learn this" layer for a non-PhD reader |
| **Origins (before 1700)** | Babylon, Egypt, Greece, China, India, the Islamic world, medieval and Renaissance Europe | The non-European and pre-modern roots that modern textbooks skip |
| **Big picture** | Hilbert's 23 problems, Smale's problems, the Millennium Prize problems; the great unifications; Wigner, Kuhn, Popper, Lakatos, Thurston, Dyson | The top layer: what the whole enterprise is for, and what is still unknown |

**Why this gives good coverage.** An important idea normally gets caught several times: by its slice's
textbooks, by citation-chasing, by a prize list, by a learning-path list, and often by the big-picture
sweep. When the results are merged, each item records *which* researchers found it. Items found by only one
route are the ones most worth a second look; ideas found by many routes are very likely central.

## 5. Checking, not trusting

- **Honesty rules for researchers.** No guessed DOIs, ISBNs, URLs, years or authors. A locator is filled in
  only if the researcher actually saw it in a database result or page during the run; otherwise it stays
  empty and the item is marked *unconfirmed*.
- **Independent verification.** A separate script (`tools/verify.py`) re-checks every record against
  Crossref/OpenAlex (DOIs), arXiv (preprints), Open Library (books) and YouTube (videos), and checks that the
  title matches. Each concept page shows the result as a badge: ✅ verified, 🔗 link reachable, ⚠️ unverified.
- **De-duplication.** The merge step joins records found by several researchers (same DOI, arXiv id, ISBN, or
  same title+year+author) and joins concepts that two slices both defined.
- **Measured gaps.** `tools/coverage.py` lists, per topic: concepts without an origin work, concepts without
  a beginner-friendly resource, thin topics, and anchor ideas nobody defined. These are the known holes.

## 6. MUST, SHOULD, COULD

- **MUST** — anyone mapping the field should know it: the work that created a central idea, or *the*
  standard way to learn it. Every focal point has at least one.
- **SHOULD** — the important next reading once you have the MUSTs.
- **COULD** — specialist or supplementary.

Each resource also carries a **level** (popular → intro → undergrad → grad → research) and a **role**
(origin, milestone, textbook, survey, learning, critique), so you can pick, for any idea, "the original
paper" *or* "a friendly first explanation".

## 7. Known limits (read this)

- **Books and old works are harder to verify** than modern papers: many have no DOI, and there are many
  editions. They are listed with the best locator found (ISBN of a translation, archive.org, Wikisource).
- **The frontier moves.** Items from 2024–2026 reflect the state of knowledge in December 2026.
- **Applied fields are covered as bridges, not in full.** Engineering, chemistry, biology, computer science
  and machine learning appear only where they feed back into core physics or mathematics.
- **Videos are curated, not exhaustive.** Only well-known, high-quality series and lectures are included.
- See [data/merged/coverage.md](data/merged/coverage.md) for the measured gaps of this build.
