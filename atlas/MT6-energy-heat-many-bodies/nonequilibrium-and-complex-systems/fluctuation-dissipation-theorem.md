# Fluctuation-dissipation theorem and linear response

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Non-equilibrium and complex systems](README.md) › Fluctuation-dissipation theorem and linear response

_Also known as:_ Kubo formula, Johnson-Nyquist noise, Einstein relation

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theorem | settled | ★★★★☆ | 1951 | Einstein, Albert; Nyquist, Harry; Callen, Herbert B.; Welton, Theodore A.; Kubo, Ryogo |

**Origin work:** ✅ [Irreversibility and Generalized Noise](https://doi.org/10.1103/PhysRev.83.34) (Callen and Welton, 1951)

## What it is

The way a system responds to a small push (friction, resistance) is fixed by how it jiggles on its own at equilibrium. Einstein's diffusion formula and resistor noise are examples.

## Why it matters in the big picture

Callen-Welton (1951) and Kubo (1957) turned scattered results since Einstein and Nyquist into a general theory: measuring noise tells you response and vice versa. It is the basis for computing conductivities and is violated in characteristic ways far from equilibrium.

## Builds on

- [Brownian motion (Wiener process)](../../MT4-chance-information-computation/stochastic-processes/brownian-motion.md) _(Random processes, Chance, information and computation)_
- [Gibbs ensembles and the partition function](../kinetic-theory-and-statistical-mechanics/gibbs-ensembles.md) _(Statistical mechanics)_
- [Onsager reciprocal relations](onsager-reciprocal-relations.md)

## Leads to

- [Fluctuation theorems (Jarzynski and Crooks)](fluctuation-theorems.md)
- [Stochastic thermodynamics](stochastic-thermodynamics.md)

## MUST read/watch

1. ✅ **Irreversibility and Generalized Noise**. Callen, Herbert B.; Welton, Theodore A., 1951. _Physical Review 83, 34_. `research · paper · origin`. [DOI 10.1103/physrev.83.34](https://doi.org/10.1103/physrev.83.34)
   General fluctuation-dissipation theorem: the friction a system exerts and the noise it produces are two faces of one property.
2. ✅ **Statistical-Mechanical Theory of Irreversible Processes. I.**. Kubo, Ryogo, 1957. _Journal of the Physical Society of Japan 12, 570_. `research · paper · origin`. [DOI 10.1143/jpsj.12.570](https://doi.org/10.1143/jpsj.12.570)
   Linear response theory: how a system in equilibrium responds to a small push is fixed by its spontaneous fluctuations (Kubo formulas for conductivity and more).

## SHOULD read/watch

1. ✅ **Thermal Agitation of Electric Charge in Conductors**. Nyquist, H., 1928. _Physical Review 32, 110_. `research · paper · origin`. [DOI 10.1103/physrev.32.110](https://doi.org/10.1103/physrev.32.110)
   Explains the electrical noise in every resistor (measured by Johnson) from thermal motion, an early fluctuation-dissipation relation.
2. **Principles of Condensed Matter Physics**. Chaikin, Paul M.; Lubensky, Tom C., 1995. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/isbn/9780521794503) · ISBN [9780521794503](https://openlibrary.org/isbn/9780521794503)
   Graduate text on order, symmetry breaking, topological defects and response functions, with a statistical-mechanics viewpoint.
3. ✅ **Lectures on Kinetic Theory**. Tong, David, 2012. _University of Cambridge, DAMTP_. `grad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/kinetic.html)
   Notes on how macroscopic irreversible behaviour emerges: Brownian motion and the Langevin and Fokker-Planck equations, the Boltzmann equation and H-theorem, and the derivation of fluid equations.
4. ✅ **Thermal Agitation of Electricity in Conductors**. Johnson, J. B., 1928. _Physical Review 32, 97_. `research · experiment · milestone`. [DOI 10.1103/physrev.32.97](https://doi.org/10.1103/physrev.32.97)
   Measures the electrical noise in resistors and shows it grows with temperature and resistance, the effect Nyquist explained.
5. 🔒 **Feynman Lectures Vol. I, Ch. 41: The Brownian Movement**. Feynman, Richard P.; Leighton, Robert B.; Sands, Matthew, 1963. _The Feynman Lectures on Physics (Caltech online edition)_. `undergrad · textbook · textbook`. [link](https://www.feynmanlectures.caltech.edu/I_41.html)
   Brownian motion, random walks and the Johnson-Nyquist link between noise and resistance, an early form of fluctuation-dissipation.
6. ✅ **17. Langevin Equation, Brownian Particle, Fluctuation-Dissipation Theorem**. PhysicsOfLifeLMU, 2025. _YouTube (PhysicsOfLifeLMU)_. `undergrad · video · learning`. [link](https://www.youtube.com/watch?v=jonJHFcYTso)
   University lecture deriving the Langevin equation for a Brownian particle and the link between friction and noise.
7. **Random Walks Tutorial: Fluctuation Dissipation Relationships**. Complexity Explorer, 2019. _YouTube (Complexity Explorer)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=gwoM-Hw8ztk)
   Short Santa Fe Institute tutorial on why random kicks and friction are tied together.

---

_Filed by: p03-thermo-statmech-complex._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
