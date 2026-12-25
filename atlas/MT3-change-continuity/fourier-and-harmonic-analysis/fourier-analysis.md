# Fourier analysis (series and transform)

[Atlas index](../../README.md) › [Change and continuity](../README.md) › [Fourier and harmonic analysis](README.md) › Fourier analysis (series and transform)

_Also known as:_ Fourier series, Fourier transform, harmonic analysis, spectral decomposition

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | settled | ★★★☆☆ | 1822 | Fourier, Joseph; Dirichlet, Peter Gustav Lejeune; Riemann, Bernhard |

**Origin work:** ✅ [Théorie analytique de la chaleur](https://archive.org/details/thorieanalytiqu00fourgoog) (Fourier, 1822)

## What it is

The idea that any signal or function can be broken into a sum of pure waves (sines and cosines) of different frequencies, and rebuilt from them. The Fourier transform does the same for non-periodic functions, turning a function of time into a function of frequency.

## Why it matters in the big picture

Fourier introduced it in 1822 to solve the heat equation; it became one of the most powerful tools in all of science, used in signal processing, quantum mechanics, optics, image compression and number theory. Questions about when Fourier series converge drove the creation of rigorous analysis, set theory and the Lebesgue integral.

## Builds on

- [Calculus (differential and integral)](../calculus-and-its-founding/calculus.md) _(The invention of calculus)_
- [Cauchy's integral theorem, integral formula and residues](../complex-analysis/cauchy-integral-theorem.md) _(Complex analysis)_
- [Infinite series and power series](../calculus-and-its-founding/infinite-series.md) _(The invention of calculus)_
- [Kerala school infinite series](../../MT0-origins/premodern-mathematics/kerala-infinite-series.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Lebesgue integral](../measure-and-integration/lebesgue-integral.md) _(Measure and integration)_
- [Lp spaces and the Riesz-Fischer theorem](../measure-and-integration/lp-spaces.md) _(Measure and integration)_
- [Mathematical methods of physics (the classic toolkit)](../../MT8-spacetime-cosmos/mathematical-methods-of-physics/mathematical-methods-classics.md) _(Mathematics in physics, Spacetime and the cosmos)_
- [Origins of trigonometry: chords and sines](../../MT0-origins/premodern-mathematics/trigonometry-chord-tables.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Peter-Weyl theorem](../../MT1-number-structure-proof/representation-and-lie-theory/peter-weyl-theorem.md) _(Lie theory and representations, Number, structure and proof)_
- [The concept of a function](../calculus-and-its-founding/concept-of-function.md) _(The invention of calculus)_
- [Trigonometry as an independent science (Islamic world)](../../MT0-origins/premodern-mathematics/islamic-trigonometry.md) _(Mathematics before 1700, Origins: ancient to early-modern)_
- [Vibrations, normal modes and the wave equation](../../MT5-motion-fields-forces/birth-of-mechanics/vibrations-and-waves.md) _(The birth of mechanics, Motion, fields and forces (classical physics))_
- [Wave equation](../functional-analysis-and-pde/wave-equation.md) _(Functional analysis and partial differential equations)_
- [Wave motion and the wave equation](../../MT5-motion-fields-forces/waves-and-radiation/wave-motion-and-the-wave-equation.md) _(Waves and radiation, Motion, fields and forces (classical physics))_

## Leads to

- [Additive combinatorics](../../MT4-chance-information-computation/combinatorics/additive-combinatorics.md) _(Combinatorics, Chance, information and computation)_
- [Approximation theory and spectral methods](../numerical-and-scientific-computing/spectral-methods-approximation.md) _(Numerical analysis and scientific computing)_
- [Bloch's theorem](../../MT6-energy-heat-many-bodies/crystals-and-electrons/bloch-theorem.md) _(Crystals and electrons in solids, Energy, heat and many bodies)_
- [Carleson's theorem (almost-everywhere convergence of Fourier series)](carleson-theorem.md)
- [Central limit theorem](../../MT4-chance-information-computation/classical-probability/central-limit-theorem.md) _(Classical probability, Chance, information and computation)_
- [Compressed sensing](compressed-sensing.md)
- [Distributions (generalized functions)](../functional-analysis-and-pde/distributions.md) _(Functional analysis and partial differential equations)_
- [Fast Fourier Transform (FFT)](../numerical-and-scientific-computing/fast-fourier-transform.md) _(Numerical analysis and scientific computing)_
- [Hardy-Littlewood circle method](../../MT1-number-structure-proof/analytic-number-theory/hardy-littlewood-circle-method.md) _(Analytic number theory, Number, structure and proof)_
- [Heat (diffusion) equation](../functional-analysis-and-pde/heat-equation.md) _(Functional analysis and partial differential equations)_
- [Heisenberg uncertainty principle](../../MT7-quantum-world/quantum-formalism/uncertainty-principle.md) _(Quantum mechanics: the formalism, The quantum world)_
- [Hilbert space](../functional-analysis-and-pde/hilbert-space.md) _(Functional analysis and partial differential equations)_
- [Linear PDE theory and microlocal analysis](../functional-analysis-and-pde/microlocal-analysis.md) _(Functional analysis and partial differential equations)_
- [Optical frequency comb](../../MT7-quantum-world/cold-atoms-and-precision/optical-frequency-comb.md) _(Cold atoms and precision measurement, The quantum world)_
- [Peter-Weyl theorem](../../MT1-number-structure-proof/representation-and-lie-theory/peter-weyl-theorem.md) _(Lie theory and representations, Number, structure and proof)_
- [Quantum mechanics](../../MT7-quantum-world/quantum-formalism/quantum-mechanics.md) _(Quantum mechanics: the formalism, The quantum world)_
- [Shor's algorithm](../../MT7-quantum-world/quantum-information-and-computation/shor-algorithm.md) _(Quantum information and computing, The quantum world)_
- [Singular integrals and Calderón-Zygmund theory](singular-integrals.md)
- [Solitons and integrable systems](../dynamical-systems-and-chaos/solitons-integrable-systems.md) _(Dynamical systems and chaos)_
- [Sphere packing and the Kepler conjecture](../../MT2-space-shape/classical-geometry/sphere-packing.md) _(Classical geometry, Space and shape)_
- [Wavelets](wavelets.md)

_Also linked, but not yet in the atlas:_ `complex-numbers`

## MUST read/watch

1. ✅ **Théorie analytique de la chaleur**. Fourier, Joseph, 1822. _Firmin Didot, Paris_. `undergrad · historical-text · origin`. [link](https://archive.org/details/thorieanalytiqu00fourgoog)
   Fourier derives the heat equation and solves it by writing any temperature profile as a sum of sines and cosines. The claim that 'arbitrary' functions have such expansions forced mathematicians to ask what a function, a limit and an integral really are, and launched Fourier analysis.
2. 🔒 **Fourier Analysis: An Introduction (Princeton Lectures in Analysis I)**. Stein, Elias M.; Shakarchi, Rami, 2003. _Princeton University Press_. `undergrad · textbook · textbook`. [link](https://zbmath.org/?q=an%3A1026.42001) · ISBN [9780691113845](https://openlibrary.org/isbn/9780691113845)
   An accessible first course on Fourier series and transforms with applications to the heat and wave equations, finite Fourier analysis and number theory; volume 1 of a four-volume series written to show analysis as one story.
3. ⚠️ **But what is a Fourier series? From heat flow to drawing with circles (Differential Equations, chapter 4)**. Sanderson, Grant (3Blue1Brown), 2019. _3Blue1Brown (YouTube)_. `popular · video · learning`. [link](https://3blue1brown.com/lessons/fourier-series)
   An animated explanation of how Fourier solved the heat equation by breaking temperature into waves, and how sums of rotating circles can draw any shape.

## SHOULD read/watch

1. ⚠️ **Fourier Analysis**. Körner, T. W., 1988. _Cambridge University Press_. `undergrad · textbook · learning`. [link](https://openlibrary.org/works/OL25683645W) · ISBN [9781009230056](https://openlibrary.org/isbn/9781009230056)
   A famously readable collection of short chapters on Fourier series and their uses, including the long story of pointwise convergence that ended with Carleson's 1966 theorem and an introduction to distributions.
2. ⚠️ **An Introduction to Harmonic Analysis**. Katznelson, Yitzhak, 1968. _Wiley (3rd ed. Cambridge University Press 2004)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL6037233W) · ISBN [9780521543590](https://openlibrary.org/isbn/9780521543590)
   A compact classic on Fourier series and integrals on the circle and line, including convergence, divergence and the structure of Fourier coefficients.
3. **Sur la convergence des séries trigonométriques qui servent à représenter une fonction arbitraire entre des limites données**. Dirichlet, Peter Gustav Lejeune, 1829. _Journal für die reine und angewandte Mathematik 4, 157-169_. `grad · paper · origin`
   The first rigorous proof that Fourier series converge for a broad class of functions; along the way Dirichlet gave the modern 'any rule' definition of a function and his famous nowhere-continuous example.
4. ⚠️ **Classical Fourier Analysis (2nd ed.)**. Grafakos, Loukas, 2008. _Springer (Graduate Texts in Mathematics 249)_. `research · textbook · textbook`. [link](https://openlibrary.org/works/OL7945288W) · ISBN [9780387094311](https://openlibrary.org/isbn/9780387094311)
   Comprehensive modern graduate text on real-variable harmonic analysis, including singular integrals, Littlewood-Paley theory and a full proof of Carleson's theorem.
5. ✅ **The Princeton Companion to Mathematics**. Gowers, Timothy; Barrow-Green, June; Leader, Imre, 2008. _Princeton University Press_. `undergrad · encyclopedia · survey`. [link](https://zbmath.org/5356592) · [DOI 10.1515/9781400830398](https://doi.org/10.1515/9781400830398) · ISBN [9780691118802](https://openlibrary.org/isbn/9780691118802)
   A one-volume encyclopedia of modern mathematics by leading mathematicians, with clear articles on geometry, topology, manifolds, knots, Ricci flow and their history. The best single map of the whole subject for a serious amateur.
6. **A Radical Approach to Real Analysis**. Bressoud, David M., 1994. _Mathematical Association of America_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL14861748W) · ISBN [9780883857014](https://openlibrary.org/isbn/9780883857014)
   Teaches real analysis through the crises that forced it, Fourier series that broke the old calculus, and shows how Cauchy, Dirichlet, Riemann and Weierstrass rebuilt calculus on precise statements about numbers.
7. ⚠️ **Une série de Fourier-Lebesgue divergente presque partout**. Kolmogorov, Andrey N., 1923. _Fundamenta Mathematicae 4, 324-328_. `research · paper · critique`. [link](https://zbmath.org/?q=an%3A49.0205.02)
   A 19-year-old Kolmogorov builds an integrable function whose Fourier series diverges almost everywhere (later everywhere), showing that Carleson's theorem cannot extend to all integrable functions.
8. **Über die Darstellbarkeit einer Function durch eine trigonometrische Reihe (Habilitationsschrift)**. Riemann, Bernhard, 1854. _Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen 13 (published 1867)_. `grad · paper · origin`. [link](https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Papers.html)
   To decide which functions have Fourier series, Riemann first had to say exactly what an integral is: he defines the Riemann integral by sums over finer and finer partitions. This is the integral taught in every calculus course.
9. **Über die Ausdehnung eines Satzes aus der Theorie der trigonometrischen Reihen**. Cantor, Georg, 1872. _Mathematische Annalen 5, 123-132_. `grad · paper · origin`
   While studying where Fourier series may fail, Cantor built the real numbers from convergent (Cauchy) sequences of rationals and began studying sets of points; this work on trigonometric series is the seed of set theory.
10. ✅ **On convergence and growth of partial sums of Fourier series**. Carleson, Lennart, 1966. _Acta Mathematica 116, 135-157_. `research · paper · origin`. [DOI 10.1007/bf02392815](https://doi.org/10.1007/bf02392815)
   Proves Lusin's conjecture: the Fourier series of any square-integrable function converges almost everywhere. A landmark that settled a 150-year-old question and was cited in Carleson's 2006 Abel Prize.
11. ✅ **Orthonormal bases of compactly supported wavelets**. Daubechies, Ingrid, 1988. _Communications on Pure and Applied Mathematics 41(7), 909-996_. `research · paper · origin`. [DOI 10.1002/cpa.3160410705](https://doi.org/10.1002/cpa.3160410705)
   Constructs wavelets that are zero outside a finite interval yet as smooth as desired, giving fast, practical wavelet transforms; the paper that made wavelets a workhorse of signal and image processing.
12. **The World According to Wavelets: The Story of a Mathematical Technique in the Making**. Hubbard, Barbara Burke, 1996. _A K Peters_. `popular · popular-book · learning`
   A science writer's clear account of how wavelets emerged from geophysics, quantum physics and pure harmonic analysis, with a gentle explanation of Fourier analysis first.
13. ✅ **Mathematical Methods in the Physical Sciences**. Boas, Mary, 1966. _Wiley (3rd ed. 2006)_. `intro · textbook · textbook`. [link](https://archive.org/details/mathematicalmeth00boas) · ISBN [9780471044093](https://openlibrary.org/isbn/9780471044093)
   The standard one-volume toolkit of mathematics for physics students: series, matrices, vector calculus, Fourier methods and differential equations.
14. ✅ **The multiplier problem for the ball**. Fefferman, Charles, 1971. _Annals of Mathematics_. `research · paper · origin`. [DOI 10.2307/1970864](https://doi.org/10.2307/1970864)
   Fefferman used Kakeya-set constructions to show the ball multiplier is unbounded, a surprise in Fourier analysis.
15. ✅ **Wavelets and Operators**. Meyer, Yves, 1992. _Cambridge University Press_. `grad · textbook · textbook`. [DOI 10.1017/cbo9780511662294.012](https://doi.org/10.1017/cbo9780511662294.012)
   Meyer's theory of wavelets, which break signals into localised wiggles, behind JPEG2000 and the LIGO data analysis.
16. ✅ **Differential Equations (video series)**. Sanderson, Grant, 2019. _3Blue1Brown (YouTube)_. `intro · video · learning`. [link](https://www.youtube.com/playlist?list=PLZHQObOWTQDNPOjrT6KVlfJuKtYTftqH6)
   Visual series on differential equations: phase space, the heat equation and Fourier series, and why exponentials of matrices matter.
17. ✅ **3Blue1Brown: all lesson topics (website index)**. Sanderson, Grant, 2015. _3blue1brown.com_. `intro · video · learning`. [link](https://www.3blue1brown.com/topics)
   Index of all 3Blue1Brown lessons grouped by topic, including standalone classics on the Fourier transform, the Riemann zeta function, group theory and quantum mechanics.
18. 🔗 **Steve Brunton (YouTube channel: data-driven science, control, Fourier and differential equations)**. Brunton, Steven L., 2012. _University of Washington (YouTube)_. `undergrad · video · learning`. [link](https://www.youtube.com/@Eigensteve)
   Clear lecture series on the singular value decomposition, Fourier transforms, differential equations, control and machine learning for science.
19. ✅ **8.03SC Physics III: Vibrations and Waves (Fall 2016)**. Lee, Yen-Jie, 2016. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/)
   Oscillators, coupled oscillations, waves, interference and diffraction. Waves are the common language of sound, light and quantum mechanics, and this course teaches it.
20. ✅ **18.03 Differential Equations (Spring 2010)**. Mattuck, Arthur; Miller, Haynes, 2010. _MIT OpenCourseWare_. `intro · course · learning`. [link](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/)
   How to solve the equations that say how things change: oscillators, growth and decay, Laplace and Fourier methods. Almost every law of physics is written as a differential equation, so this course turns laws into predictions.

<details><summary>Also worth a look (COULD)</summary>

- 🔗 **BetterExplained**. Azad, Kalid, 2007. _betterexplained.com_. `popular · lecture-notes · learning`. [link](https://betterexplained.com/)
- ✅ **What's new (Terence Tao's research blog)**. Tao, Terence, 2007. _WordPress_. `research · lecture-notes · learning`. [link](https://terrytao.wordpress.com/)

</details>

---

_Filed by: m06-analysis-pde._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
