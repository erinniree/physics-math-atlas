# Gauge theories and the forces

[Atlas index](../../README.md) › [The quantum world](../README.md) › Gauge theories and the forces

The idea that forces arise from a hidden local symmetry. Yang-Mills theory, symmetry breaking and the Higgs mechanism explain the weak and strong forces alongside electromagnetism.

15 concepts · 34 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_gauge_theory["Gauge theory"]
  c_electroweak_unification["Electroweak unification"]
  c_spontaneous_symmetry_breaking["Spontaneous symmetry breaking"]
  c_higgs_mechanism["Higgs mechanism"]
  c_quantum_chromodynamics["Quantum chromodynamics"]
  c_yang_mills_theory["Yang-Mills theory"]
  c_asymptotic_freedom["Asymptotic freedom"]
  c_lattice_gauge_theory["Lattice gauge theory and lattice QCD"]
  c_renormalizability_of_gauge_theories["Renormalisability of gauge theories"]
  c_color_confinement["Colour confinement"]
  c_fermi_theory_weak_interaction["Fermi’s theory of the weak interaction"]
  c_parity_violation["Parity violation"]
  c_yukawa_meson_theory["Yukawa’s meson theory of the nuclear force"]
  c_v_a_theory["V minus A theory of the weak force"]
  c_yang_mills_mass_gap["Yang-Mills existence and mass gap"]
  c_bcs_theory(["BCS theory of superconductivity"])
  c_charm_and_november_revolution(["Charm quark and the November Revo…"])
  c_cp_violation_ckm(["CP violation and the CKM matrix"])
  c_deep_inelastic_scattering_partons(["Deep inelastic scattering and par…"])
  c_electromagnetic_unification(["Maxwell’s unification of electric…"])
  c_emergence(["Emergence and complex systems"])
  c_feynman_diagrams(["Feynman diagrams and the path int…"])
  c_fiber_bundles(["Fibre bundles and vector bundles"])
  c_grand_unification(["Grand unification"])
  c_higgs_boson_discovery(["Discovery of the Higgs boson"])
  c_quantum_field_theory(["Quantum field theory"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_asymptotic_freedom --> c_color_confinement
  c_asymptotic_freedom --> c_quantum_chromodynamics
  c_color_confinement --> c_lattice_gauge_theory
  c_color_confinement --> c_yang_mills_mass_gap
  c_electroweak_unification --> c_higgs_mechanism
  c_fermi_theory_weak_interaction --> c_electroweak_unification
  c_fermi_theory_weak_interaction --> c_parity_violation
  c_fermi_theory_weak_interaction --> c_v_a_theory
  c_gauge_theory --> c_electroweak_unification
  c_gauge_theory --> c_higgs_mechanism
  c_gauge_theory --> c_quantum_chromodynamics
  c_gauge_theory --> c_yang_mills_theory
  c_higgs_mechanism --> c_electroweak_unification
  c_higgs_mechanism --> c_renormalizability_of_gauge_theories
  c_lattice_gauge_theory --> c_color_confinement
  c_parity_violation --> c_electroweak_unification
  c_parity_violation --> c_v_a_theory
  c_quantum_chromodynamics --> c_color_confinement
  c_quantum_chromodynamics --> c_lattice_gauge_theory
  c_quantum_chromodynamics --> c_yang_mills_mass_gap
  c_renormalizability_of_gauge_theories --> c_asymptotic_freedom
  c_renormalizability_of_gauge_theories --> c_electroweak_unification
  c_spontaneous_symmetry_breaking --> c_electroweak_unification
  c_spontaneous_symmetry_breaking --> c_higgs_mechanism
  c_spontaneous_symmetry_breaking --> c_quantum_chromodynamics
  c_v_a_theory --> c_electroweak_unification
  c_yang_mills_mass_gap --> c_color_confinement
  c_yang_mills_theory --> c_asymptotic_freedom
  c_yang_mills_theory --> c_electroweak_unification
  c_yang_mills_theory --> c_higgs_mechanism
  c_yang_mills_theory --> c_quantum_chromodynamics
  c_yang_mills_theory --> c_renormalizability_of_gauge_theories
  c_yang_mills_theory --> c_yang_mills_mass_gap
  c_yukawa_meson_theory --> c_higgs_mechanism
  c_asymptotic_freedom --> c_grand_unification
  c_bcs_theory --> c_higgs_mechanism
  c_bcs_theory --> c_spontaneous_symmetry_breaking
  c_charm_and_november_revolution --> c_quantum_chromodynamics
  c_deep_inelastic_scattering_partons --> c_asymptotic_freedom
  c_deep_inelastic_scattering_partons --> c_quantum_chromodynamics
  c_electromagnetic_unification --> c_electroweak_unification
  c_electromagnetic_unification --> c_gauge_theory
  c_electroweak_unification --> c_charm_and_november_revolution
  c_electroweak_unification --> c_cp_violation_ckm
  c_electroweak_unification --> c_grand_unification
  c_electroweak_unification --> c_higgs_boson_discovery
  c_electroweak_unification --> c_standard_model
  c_emergence --> c_spontaneous_symmetry_breaking
  c_feynman_diagrams --> c_lattice_gauge_theory
  c_feynman_diagrams --> c_renormalizability_of_gauge_theories
  c_fiber_bundles --> c_gauge_theory
  c_gauge_theory --> c_fiber_bundles
  c_gauge_theory --> c_grand_unification
  c_gauge_theory --> c_standard_model
  c_higgs_mechanism --> c_higgs_boson_discovery
  c_higgs_mechanism --> c_standard_model
  c_parity_violation --> c_cp_violation_ckm
  c_quantum_chromodynamics --> c_standard_model
  c_quantum_field_theory --> c_electroweak_unification
  c_quantum_field_theory --> c_gauge_theory
  c_quantum_field_theory --> c_spontaneous_symmetry_breaking
  c_renormalizability_of_gauge_theories --> c_standard_model
  c_spontaneous_symmetry_breaking --> c_emergence
  c_v_a_theory --> c_cp_violation_ckm
  c_yang_mills_theory --> c_grand_unification
  c_yukawa_meson_theory --> c_quantum_field_theory
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_asymptotic_freedom,c_color_confinement,c_electroweak_unification,c_fermi_theory_weak_interaction,c_gauge_theory,c_higgs_mechanism,c_lattice_gauge_theory,c_parity_violation,c_quantum_chromodynamics,c_renormalizability_of_gauge_theories,c_spontaneous_symmetry_breaking,c_v_a_theory,c_yang_mills_mass_gap,c_yang_mills_theory,c_yukawa_meson_theory here
  class c_bcs_theory,c_charm_and_november_revolution,c_cp_violation_ckm,c_deep_inelastic_scattering_partons,c_electromagnetic_unification,c_emergence,c_feynman_diagrams,c_fiber_bundles,c_grand_unification,c_higgs_boson_discovery,c_quantum_field_theory,c_standard_model ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Gauge Theories of the Forces between Elementary Particles](https://doi.org/10.1038/scientificamerican0680-104) — 't Hooft | 1980 | popular | survey | [Gauge theory](gauge-theory.md) |
| 2 | ✅ [The Lightness of Being: Mass, Ether, and the Unification of Forces](https://archive.org/details/lightnessofbeing0000wilc) — Wilczek | 2008 | popular | popular-book | [Asymptotic freedom](asymptotic-freedom.md), [Quantum chromodynamics](quantum-chromodynamics.md), [Colour confinement](color-confinement.md) |
| 3 | The Particle at the End of the Universe: How the Hunt for the Higgs Boson Leads Us to the Edge of a New World — Carroll | 2012 | popular | popular-book | [Higgs mechanism](higgs-mechanism.md) |
| 4 | ✅ [Introduction to Elementary Particles (2nd revised edition)](https://www.wiley-vch.de/en/areas-interest/natural-sciences/introduction-to-elementary-particles-978-3-527-40601-2) — Griffiths | 2008 | undergrad | textbook | [Fermi's theory of the weak interaction](fermi-theory-weak-interaction.md), [Yukawa's meson theory of the nuclear force](yukawa-meson-theory.md) |
| 5 | ✅ [Question of Parity Conservation in Weak Interactions](https://doi.org/10.1103/PhysRev.104.254) — Lee and Yang | 1956 | grad | paper | [Parity violation](parity-violation.md) |
| 6 | [An Introduction to Quantum Field Theory](https://openlibrary.org/isbn/9780201503975) — Peskin and Schroeder | 1995 | grad | textbook | [Yang-Mills theory](yang-mills-theory.md) |
| 7 | ✅ [Nobel Lecture: A confrontation with infinity](https://doi.org/10.1103/RevModPhys.72.333) — 't Hooft | 2000 | grad | survey | [Renormalisability of gauge theories](renormalizability-of-gauge-theories.md) |
| 8 | [Quantum Field Theory in a Nutshell](https://openlibrary.org/isbn/9780691010199) — Zee | 2003 | grad | textbook | [Gauge theory](gauge-theory.md) |
| 9 | ✅ [Nobel Lecture: Spontaneous symmetry breaking in particle physics: A case of cross fertilization](https://doi.org/10.1103/RevModPhys.81.1015) — Nambu | 2009 | grad | survey | [Spontaneous symmetry breaking](spontaneous-symmetry-breaking.md) |
| 10 | ✅ [Quantum Chromodynamics on the Lattice: An Introductory Presentation](https://doi.org/10.1007/978-3-642-01850-3) — Gattringer and Lang | 2010 | grad | textbook | [Lattice gauge theory and lattice QCD](lattice-gauge-theory.md) |
| 11 | ⚠️ [Quantum Field Theory and the Standard Model](https://www.cambridge.org/us/9781107034730) — Schwartz | 2014 | grad | textbook | [Gauge theory](gauge-theory.md), [Quantum chromodynamics](quantum-chromodynamics.md) |
| 12 | ✅ [Versuch einer Theorie der ?-Strahlen. I](https://doi.org/10.1007/BF01351864) — Fermi | 1934 | research | paper | [Fermi's theory of the weak interaction](fermi-theory-weak-interaction.md) |
| 13 | ✅ [On the Interaction of Elementary Particles. I](https://doi.org/10.11429/ppmsj1919.17.0_48) — Yukawa | 1935 | research | paper | [Yukawa's meson theory of the nuclear force](yukawa-meson-theory.md) |
| 14 | ✅ [Conservation of Isotopic Spin and Isotopic Gauge Invariance](https://doi.org/10.1103/PhysRev.96.191) — Yang and Mills | 1954 | research | paper | [Gauge theory](gauge-theory.md), [Yang-Mills theory](yang-mills-theory.md) |
| 15 | ✅ [Experimental Test of Parity Conservation in Beta Decay](https://doi.org/10.1103/PhysRev.105.1413) — Wu et al. | 1957 | research | paper | [Parity violation](parity-violation.md) |
| 16 | ✅ [Chirality Invariance and the Universal Fermi Interaction](https://doi.org/10.1103/PhysRev.109.1860.2) — Sudarshan and Marshak | 1958 | research | paper | [V minus A theory of the weak force](v-a-theory.md) |
| 17 | ✅ [Theory of the Fermi Interaction](https://doi.org/10.1103/PhysRev.109.193) — Feynman and Gell-Mann | 1958 | research | paper | [V minus A theory of the weak force](v-a-theory.md) |
| 18 | ✅ [Dynamical Model of Elementary Particles Based on an Analogy with Superconductivity. I](https://doi.org/10.1103/PhysRev.122.345) — Nambu and Jona-Lasinio | 1961 | research | paper | [Spontaneous symmetry breaking](spontaneous-symmetry-breaking.md) |
| 19 | ✅ [Field theories with « Superconductor » solutions](https://doi.org/10.1007/BF02812722) — Goldstone | 1961 | research | paper | [Spontaneous symmetry breaking](spontaneous-symmetry-breaking.md) |
| 20 | ✅ [Partial-symmetries of weak interactions](https://doi.org/10.1016/0029-5582%2861%2990469-2) — Glashow | 1961 | research | paper | [Electroweak unification](electroweak-unification.md) |
| 21 | ✅ [Broken Symmetries and the Masses of Gauge Bosons](https://doi.org/10.1103/PhysRevLett.13.508) — Higgs | 1964 | research | paper | [Higgs mechanism](higgs-mechanism.md) |
| 22 | ✅ [Broken Symmetry and the Mass of Gauge Vector Mesons](https://doi.org/10.1103/PhysRevLett.13.321) — Englert and Brout | 1964 | research | paper | [Higgs mechanism](higgs-mechanism.md) |
| 23 | ✅ [Global Conservation Laws and Massless Particles](https://doi.org/10.1103/PhysRevLett.13.585) — Guralnik et al. | 1964 | research | paper | [Higgs mechanism](higgs-mechanism.md) |
| 24 | ✅ [A Model of Leptons](https://doi.org/10.1103/PhysRevLett.19.1264) — Weinberg | 1967 | research | paper | [Electroweak unification](electroweak-unification.md) |
| 25 | Weak and electromagnetic interactions — Salam | 1968 | research | paper | [Electroweak unification](electroweak-unification.md) |
| 26 | ✅ [Renormalizable Lagrangians for massive Yang-Mills fields](https://doi.org/10.1016/0550-3213%2871%2990139-8) — 't Hooft | 1971 | research | paper | [Electroweak unification](electroweak-unification.md), [Renormalisability of gauge theories](renormalizability-of-gauge-theories.md) |
| 27 | ✅ [Regularization and renormalization of gauge fields](https://doi.org/10.1016/0550-3213%2872%2990279-9) — 't Hooft and Veltman | 1972 | research | paper | [Renormalisability of gauge theories](renormalizability-of-gauge-theories.md) |
| 28 | ✅ [Advantages of the color octet gluon picture](https://doi.org/10.1016/0370-2693%2873%2990625-4) — Fritzsch et al. | 1973 | research | paper | [Quantum chromodynamics](quantum-chromodynamics.md) |
| 29 | ✅ [Reliable Perturbative Results for Strong Interactions?](https://doi.org/10.1103/PhysRevLett.30.1346) — Politzer | 1973 | research | paper | [Asymptotic freedom](asymptotic-freedom.md), [Quantum chromodynamics](quantum-chromodynamics.md) |
| 30 | ✅ [Ultraviolet Behavior of Non-Abelian Gauge Theories](https://doi.org/10.1103/PhysRevLett.30.1343) — Gross and Wilczek | 1973 | research | paper | [Asymptotic freedom](asymptotic-freedom.md), [Quantum chromodynamics](quantum-chromodynamics.md) |
| 31 | ✅ [Confinement of quarks](https://doi.org/10.1103/PhysRevD.10.2445) — Wilson | 1974 | research | paper | [Colour confinement](color-confinement.md), [Lattice gauge theory and lattice QCD](lattice-gauge-theory.md) |
| 32 | ✅ [Monte Carlo study of quantized SU(2) gauge theory](https://doi.org/10.1103/PhysRevD.21.2308) — Creutz | 1980 | research | paper | [Colour confinement](color-confinement.md) |
| 33 | 🔗 [Quantum Yang-Mills Theory (Clay Millennium Prize problem description)](https://www.arthurjaffe.com/Assets/pdf/QuantumYangMillsWebRevised.pdf) — Jaffe and Witten | 2000 | research | problem-list | [Yang-Mills existence and mass gap](yang-mills-mass-gap.md) |
| 34 | ✅ [Ab Initio Determination of Light Hadron Masses](https://doi.org/10.1126/science.1163233) — Dürr | 2008 | research | paper | [Lattice gauge theory and lattice QCD](lattice-gauge-theory.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Fermi's theory of the weak interaction](fermi-theory-weak-interaction.md) | theory | 1934 | ★★★☆☆ | settled | 2 | 2 |
| [Yukawa's meson theory of the nuclear force](yukawa-meson-theory.md) | theory | 1935 | ★★☆☆☆ | settled | 2 | 2 |
| [Gauge theory](gauge-theory.md) | framework | 1954 | ★★★★☆ | settled | 4 | 26 |
| [Yang-Mills theory](yang-mills-theory.md) | theory | 1954 | ★★★★☆ | settled | 2 | 6 |
| [Parity violation](parity-violation.md) | discovery | 1956 | ★★☆☆☆ | settled | 2 | 3 |
| [V minus A theory of the weak force](v-a-theory.md) | theory | 1958 | ★★★☆☆ | settled | 2 | 2 |
| [Spontaneous symmetry breaking](spontaneous-symmetry-breaking.md) | framework | 1961 | ★★★★☆ | settled | 3 | 12 |
| [Higgs mechanism](higgs-mechanism.md) | theory | 1964 | ★★★★☆ | settled | 4 | 10 |
| [Electroweak unification](electroweak-unification.md) | theory | 1967 | ★★★★☆ | settled | 4 | 14 |
| [Renormalisability of gauge theories](renormalizability-of-gauge-theories.md) | theorem | 1971 | ★★★★★ | settled | 3 | 5 |
| [Asymptotic freedom](asymptotic-freedom.md) | discovery | 1973 | ★★★★☆ | settled | 3 | 6 |
| [Quantum chromodynamics](quantum-chromodynamics.md) | theory | 1973 | ★★★★☆ | settled | 5 | 12 |
| [Colour confinement](color-confinement.md) | problem | 1974 | ★★★★★ | open-problem | 3 | 3 |
| [Lattice gauge theory and lattice QCD](lattice-gauge-theory.md) | technique | 1974 | ★★★★★ | active-research | 3 | 6 |
| [Yang-Mills existence and mass gap](yang-mills-mass-gap.md) | problem | 2000 | ★★★★★ | open-problem | 1 | 6 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
