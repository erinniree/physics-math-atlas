# Solitons and integrable systems

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Dynamical systems and chaos](README.md) › Solitons and integrable systems

_Also known as:_ soliton, KdV equation, inverse scattering transform, Lax pair

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| discovery | active-research | ★★★★☆ | 1965 | Russell, John Scott; Korteweg, Diederik J.; de Vries, Gustav; Kruskal, Martin D.; Zabusky, Norman J.; Lax, Peter D. |

**Origin work:** ✅ [Interaction of 'Solitons' in a Collisionless Plasma and the Recurrence of Initial States](https://doi.org/10.1103/PhysRevLett.15.240) (Zabusky and Kruskal, 1965)

## What it is

A soliton is a solitary wave that keeps its shape and survives collisions with other solitons like a particle. Equations with solitons (such as KdV) are 'integrable': they can be solved exactly by the inverse scattering transform.

## Why it matters in the big picture

Born from a computer puzzle (Fermi-Pasta-Ulam) and a canal wave, solitons showed nonlinear does not always mean chaotic. They gave exactly solvable models used in optical fibres, plasma and water waves, and links to geometry and quantum field theory.

## Builds on

- [Fourier analysis (series and transform)](../fourier-and-harmonic-analysis/fourier-analysis.md) _(Fourier and harmonic analysis)_
- [KAM theorem (Kolmogorov-Arnold-Moser)](../../MT5-motion-fields-forces/celestial-mechanics/kam-theorem.md) _(Celestial mechanics, Motion, fields and forces (classical physics))_
- [Partial differential equations (PDE)](../functional-analysis-and-pde/partial-differential-equations.md) _(Functional analysis and partial differential equations)_

## Leads to

- [Scientific computing and computer simulation](../numerical-and-scientific-computing/scientific-computing.md) _(Numerical analysis and scientific computing)_

## MUST read/watch

1. ✅ **Interaction of 'Solitons' in a Collisionless Plasma and the Recurrence of Initial States**. Zabusky, Norman J.; Kruskal, Martin D., 1965. _Physical Review Letters 15_. `research · paper · origin`. [DOI 10.1103/physrevlett.15.240](https://doi.org/10.1103/physrevlett.15.240)
   Computer experiments showing that KdV solitary waves pass through each other like particles and emerge unchanged; they coined the word 'soliton' and opened the modern theory of infinite-dimensional integrable systems.
2. ✅ **Method for Solving the Korteweg-deVries Equation**. Gardner, Clifford S.; Greene, John M.; Kruskal, Martin D. et al., 1967. _Physical Review Letters 19_. `research · paper · origin`. [DOI 10.1103/physrevlett.19.1095](https://doi.org/10.1103/physrevlett.19.1095)
   Discovered the inverse scattering transform: the nonlinear KdV equation can be solved exactly by linking it to quantum scattering, a 'nonlinear Fourier transform' that founded the modern theory of integrable systems.
3. ✅ **Solitons: An Introduction**. Drazin, P. G.; Johnson, R. S., 1989. _Cambridge University Press_. `undergrad · textbook · textbook`. [DOI 10.1017/cbo9781139172059](https://doi.org/10.1017/cbo9781139172059)
   The standard introductory text on solitons: the KdV equation, inverse scattering and why some nonlinear waves behave like particles.

## SHOULD read/watch

1. ✅ **On the change of form of long waves advancing in a rectangular canal, and on a new type of long stationary waves**. Korteweg, Diederik J.; de Vries, Gustav, 1895. _Philosophical Magazine 39_. `research · paper · origin`. [DOI 10.1080/14786449508620739](https://doi.org/10.1080/14786449508620739)
   The KdV equation for shallow-water waves, explaining the solitary wave John Scott Russell chased on horseback in 1834: a single hump that travels without changing shape because spreading and steepening exactly balance.
2. **Studies of nonlinear problems**. Fermi, Enrico; Pasta, John; Ulam, Stanislaw, 1955. _Los Alamos Scientific Laboratory report LA-1940_. `research · paper · origin`
   One of the first scientific computer experiments: a chain of nonlinearly coupled masses did not share energy evenly as expected but almost returned to its start, a puzzle that led to solitons and fed chaos theory.
3. ✅ **Integrals of nonlinear equations of evolution and solitary waves**. Lax, Peter D., 1968. _Communications on Pure and Applied Mathematics 21_. `research · paper · milestone`. [DOI 10.1002/cpa.3160210503](https://doi.org/10.1002/cpa.3160210503)
   Lax recast the inverse scattering method in terms of a 'Lax pair' of operators, the algebraic structure that identifies and explains integrable equations; cited for Lax's 2005 Abel Prize.
4. **Report on Waves**. Russell, John Scott, 1844. _Report of the 14th Meeting of the British Association for the Advancement of Science (York 1844), 311-390_. `undergrad · paper · origin`
   Russell's report of the 'great wave of translation' he followed on horseback along the Union Canal in 1834 and of his tank experiments: the discovery of the solitary wave.
5. **Exact theory of two-dimensional self-focusing and one-dimensional self-modulation of waves in nonlinear media**. Zakharov, Vladimir E.; Shabat, Alexei B., 1972. _Soviet Physics JETP 34_. `research · paper · milestone`
   Showed the nonlinear Schrödinger equation is also integrable by inverse scattering, proving the method was general and leading to optical solitons in fibres.
6. ✅ **Solitons and the Inverse Scattering Transform**. Ablowitz, Mark J.; Segur, Harvey, 1981. _SIAM_. `grad · textbook · textbook`. [DOI 10.1137/1.9781611970883](https://doi.org/10.1137/1.9781611970883)
   The standard research-level account of the inverse scattering transform and its applications.

---

_Filed by: m09-dynamics-applied-numerical._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
