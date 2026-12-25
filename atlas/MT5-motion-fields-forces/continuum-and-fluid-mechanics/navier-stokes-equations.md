# Navier-Stokes equations

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › [Fluids and continuous materials](README.md) › Navier-Stokes equations

_Also known as:_ viscous flow equations

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| law | settled | ★★★☆☆ | 1822 | Navier, Claude-Louis; Stokes, George Gabriel; Poisson, Siméon Denis; Saint-Venant, Adhémar Barré de |

**Origin work:** 🔗 [Mémoire sur les lois du mouvement des fluides](https://www.archive.org/download/mmoiresdelacad06memo/mmoiresdelacad06memo_bw.pdf) (Navier, 1822)

## What it is

The equations of motion of a viscous (sticky) fluid: Euler's equations plus a friction term proportional to how quickly the velocity changes from point to point. Navier derived them in 1822 from a molecular model, and Stokes in 1845 from a continuum argument.

## Why it matters in the big picture

They describe essentially all everyday flows, from tea and blood to air over wings and the weather, and are solved by computers in every engineering field. Yet their mathematics is so hard that proving solutions stay smooth is a Millennium Prize problem.

## Builds on

- [Continuum mechanics and the Cauchy stress tensor](continuum-mechanics-cauchy-stress.md)
- [Euler equations of fluid motion](euler-fluid-equations.md)
- [Fluid dynamics](fluid-dynamics.md)

## Leads to

- [Boundary-layer theory](boundary-layer-theory.md)
- [Navier-Stokes existence and smoothness problem](../../MT3-change-continuity/functional-analysis-and-pde/navier-stokes-existence-problem.md) _(Functional analysis and partial differential equations, Change and continuity)_
- [Reynolds number and the transition to turbulence](reynolds-number.md)
- [Turbulence and Kolmogorov's 1941 theory](turbulence-kolmogorov-1941.md)

## MUST read/watch

1. ✅ **On the theories of the internal friction of fluids in motion, and of the equilibrium and motion of elastic solids**. Stokes, George Gabriel, 1845. _Transactions of the Cambridge Philosophical Society 8, 287-319; reprinted in Mathematical and Physical Papers vol. 1_. `grad · paper · origin`. [link](https://www.cambridge.org/core/books/mathematical-and-physical-papers/on-the-theories-of-the-internal-friction-of-fluids-in-motion-and-of-the-equilibrium-and-motion-of-elastic-solids/03959CB979233BCA95EB128CC5FF6D41) · [DOI 10.1017/cbo9780511702242.005](https://doi.org/10.1017/cbo9780511702242.005)
   Stokes's careful derivation of the equations of motion of a viscous (sticky) fluid from the idea that friction depends on how fast neighbouring layers slide; together with Navier's earlier work these are the Navier-Stokes equations that govern almost all everyday flows.
2. **An Introduction to Fluid Dynamics**. Batchelor, George K., 1967. _Cambridge University Press_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL1345783W) · ISBN [9780521098175](https://openlibrary.org/isbn/9780521098175)
   The classic graduate fluid dynamics text from the Cambridge school: careful physical derivation of the equations of viscous flow, vorticity, boundary layers and irrotational flow.
3. ✅ **Elementary Fluid Dynamics**. Acheson, David J., 1990. _Oxford University Press (Oxford Applied Mathematics and Computing Science Series)_. `undergrad · textbook · textbook`. [DOI 10.1093/oso/9780198596608.001.0001](https://doi.org/10.1093/oso/9780198596608.001.0001)
   The friendliest rigorous introduction to fluid dynamics, full of real-world puzzles (why does a wing lift? why do vortices tilt?) and short historical notes; the best first textbook on fluids.

## SHOULD read/watch

1. 🔗 **Mémoire sur les lois du mouvement des fluides**. Navier, Claude-Louis, 1822. _Mémoires de l'Académie royale des sciences de l'Institut de France 6 (année 1823, publ. 1827), 389-440_. `grad · paper · origin`. [link](https://www.archive.org/download/mmoiresdelacad06memo/mmoiresdelacad06memo_bw.pdf)
   Read in 1822, Navier's memoir first wrote the equations of viscous flow, deriving the friction term from a model of molecular forces; Stokes later re-derived them on firmer ground.
2. ⚠️ **Fluid Mechanics (Course of Theoretical Physics, Vol. 6)**. Landau, Lev; Lifshitz, Evgeny, 1959. _Pergamon (2nd ed. 1987, Butterworth-Heinemann)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL15017291W) · ISBN [9780750627672](https://openlibrary.org/isbn/9780750627672)
   A physicist's compact tour of fluids: ideal and viscous flow, turbulence with Kolmogorov's scaling ideas, shock waves and sound; dense but deep.
3. ✅ **Lectures on Fluid Mechanics**. Tong, David, 2024. _University of Cambridge, DAMTP_. `undergrad · lecture-notes · learning`. [link](https://www.damtp.cam.ac.uk/user/tong/fluids.html)
   Tong's free notes on fluid mechanics for physicists: ideal flow, vortices, Navier-Stokes, waves, instabilities and turbulence, with historical papers such as Reynolds 1883 hosted alongside.
4. ✅ **Worlds of Flow: A History of Hydrodynamics from the Bernoullis to Prandtl**. Darrigol, Olivier, 2005. _Oxford University Press_. `undergrad · book · survey`. [DOI 10.1093/oso/9780198568438.001.0001](https://doi.org/10.1093/oso/9780198568438.001.0001)
   The authoritative history of fluid mechanics: why the elegant equations of Euler failed to describe real flows for 150 years and how viscosity, instability, turbulence and the boundary layer reconciled theory with engineering.
5. ✅ **Sur le mouvement d'un liquide visqueux emplissant l'espace**. Leray, Jean, 1934. _Acta Mathematica 63, 193-248_. `research · paper · origin`. [DOI 10.1007/bf02547354](https://doi.org/10.1007/bf02547354)
   Leray proves that the 3D Navier-Stokes equations have 'turbulent' (weak) solutions for all time, introducing weak solutions and energy methods to PDE, and asks whether smooth solutions can blow up; English translation on arXiv (1604.02484).

---

_Filed by: p01-classical-mechanics._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
