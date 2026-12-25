# String theory and holography

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › String theory and holography

The proposal that particles are tiny vibrating strings, with extra dimensions and dualities, and the holographic principle (AdS/CFT), which says some theories of gravity are equivalent to theories without gravity on a boundary.

16 concepts · 31 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_string_theory["String theory"]
  c_holography_ads_cft["AdS/CFT correspondence"]
  c_m_theory_and_dualities["String dualities and M-theory second supe…"]
  c_ryu_takayanagi["Ryu-Takayanagi formula entanglement = geo…"]
  c_er_epr["ER=EPR"]
  c_black_hole_microstates["Black hole entropy from string microstates"]
  c_calabi_yau_compactification["Calabi-Yau compactification"]
  c_d_branes["D-branes"]
  c_green_schwarz_anomaly_cancellation["Green-Schwarz anomaly cancellation first…"]
  c_holographic_principle["Holographic principle"]
  c_string_landscape["The string landscape"]
  c_dual_resonance_model["Veneziano amplitude and the dual resonanc…"]
  c_large_n_expansion["’t Hooft large-N expansion"]
  c_string_theory_critiques["Critiques of string theory"]
  c_swampland["The swampland programme"]
  c_scattering_amplitudes_geometry["Modern scattering amplitudes and the ampl…"]
  c_anomalies(["Quantum anomalies"])
  c_black_hole_information_paradox(["Black-hole information paradox"])
  c_black_holes(["Black holes and event horizons"])
  c_conformal_field_theory(["Conformal field theory"])
  c_dark_energy(["Dark energy and the cosmological…"])
  c_entropy(["Entropy"])
  c_page_curve_islands(["The Page curve, islands and repli…"])
  c_quantum_entanglement(["Quantum entanglement"])
  c_quantum_field_theory(["Quantum field theory"])
  c_quantum_gravity(["Quantum gravity"])
  c_quantum_information(["Quantum information theory"])
  c_supersymmetry(["Supersymmetry"])
  c_black_hole_microstates --> c_holography_ads_cft
  c_calabi_yau_compactification --> c_string_landscape
  c_d_branes --> c_black_hole_microstates
  c_d_branes --> c_holography_ads_cft
  c_d_branes --> c_m_theory_and_dualities
  c_dual_resonance_model --> c_large_n_expansion
  c_dual_resonance_model --> c_string_theory
  c_green_schwarz_anomaly_cancellation --> c_calabi_yau_compactification
  c_green_schwarz_anomaly_cancellation --> c_m_theory_and_dualities
  c_holographic_principle --> c_holography_ads_cft
  c_holographic_principle --> c_ryu_takayanagi
  c_holography_ads_cft --> c_er_epr
  c_holography_ads_cft --> c_ryu_takayanagi
  c_large_n_expansion --> c_holography_ads_cft
  c_m_theory_and_dualities --> c_black_hole_microstates
  c_m_theory_and_dualities --> c_d_branes
  c_m_theory_and_dualities --> c_holography_ads_cft
  c_ryu_takayanagi --> c_er_epr
  c_string_landscape --> c_string_theory_critiques
  c_string_landscape --> c_swampland
  c_string_theory --> c_calabi_yau_compactification
  c_string_theory --> c_d_branes
  c_string_theory --> c_green_schwarz_anomaly_cancellation
  c_string_theory --> c_holography_ads_cft
  c_string_theory --> c_m_theory_and_dualities
  c_string_theory --> c_string_landscape
  c_string_theory --> c_string_theory_critiques
  c_string_theory_critiques --> c_swampland
  c_anomalies --> c_green_schwarz_anomaly_cancellation
  c_anomalies --> c_string_theory
  c_black_hole_information_paradox --> c_er_epr
  c_black_hole_information_paradox --> c_holographic_principle
  c_black_hole_information_paradox --> c_holography_ads_cft
  c_black_hole_microstates --> c_black_hole_information_paradox
  c_black_holes --> c_black_hole_microstates
  c_black_holes --> c_er_epr
  c_black_holes --> c_holographic_principle
  c_conformal_field_theory --> c_holography_ads_cft
  c_conformal_field_theory --> c_string_theory
  c_dark_energy --> c_holography_ads_cft
  c_dark_energy --> c_string_landscape
  c_entropy --> c_black_hole_microstates
  c_entropy --> c_holographic_principle
  c_entropy --> c_ryu_takayanagi
  c_er_epr --> c_page_curve_islands
  c_er_epr --> c_quantum_information
  c_holography_ads_cft --> c_page_curve_islands
  c_holography_ads_cft --> c_quantum_gravity
  c_quantum_entanglement --> c_er_epr
  c_quantum_entanglement --> c_holography_ads_cft
  c_quantum_entanglement --> c_ryu_takayanagi
  c_quantum_field_theory --> c_large_n_expansion
  c_quantum_field_theory --> c_scattering_amplitudes_geometry
  c_quantum_field_theory --> c_string_theory
  c_quantum_gravity --> c_holography_ads_cft
  c_quantum_gravity --> c_string_theory
  c_quantum_gravity --> c_swampland
  c_quantum_information --> c_holography_ads_cft
  c_ryu_takayanagi --> c_page_curve_islands
  c_ryu_takayanagi --> c_quantum_information
  c_scattering_amplitudes_geometry --> c_quantum_gravity
  c_string_theory --> c_quantum_gravity
  c_supersymmetry --> c_green_schwarz_anomaly_cancellation
  c_supersymmetry --> c_holography_ads_cft
  c_supersymmetry --> c_m_theory_and_dualities
  c_supersymmetry --> c_string_theory
  c_swampland --> c_dark_energy
  classDef here fill:#f4f4dc,stroke:#bcbd22
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_black_hole_microstates,c_calabi_yau_compactification,c_d_branes,c_dual_resonance_model,c_er_epr,c_green_schwarz_anomaly_cancellation,c_holographic_principle,c_holography_ads_cft,c_large_n_expansion,c_m_theory_and_dualities,c_ryu_takayanagi,c_scattering_amplitudes_geometry,c_string_landscape,c_string_theory,c_string_theory_critiques,c_swampland here
  class c_anomalies,c_black_hole_information_paradox,c_black_holes,c_conformal_field_theory,c_dark_energy,c_entropy,c_page_curve_islands,c_quantum_entanglement,c_quantum_field_theory,c_quantum_gravity,c_quantum_information,c_supersymmetry ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The Elegant Universe](https://archive.org/details/elegantuniverses0000gree) — Greene | 1999 | popular | popular-book | [String theory](string-theory.md) |
| 2 | ✅ [Not Even Wrong: The Failure of String Theory and the Search for Unity in Physical Law](https://archive.org/details/notevenwrongfail00woit) — Woit | 2006 | popular | popular-book | [Critiques of string theory](string-theory-critiques.md) |
| 3 | ✅ [The Trouble with Physics: The Rise of String Theory, the Fall of a Science, and What Comes Next](https://archive.org/details/troublewithphysi0000smol_l5h1) — Smolin | 2006 | popular | popular-book | [Critiques of string theory](string-theory-critiques.md) |
| 4 | [A First Course in String Theory](https://openlibrary.org/works/OL8331896W) — Zwiebach | 2004 | undergrad | textbook | [String theory](string-theory.md), [D-branes](d-branes.md) |
| 5 | ✅ [Aspects of Symmetry: Selected Erice Lectures](https://doi.org/10.1017/cbo9780511565045) — Coleman | 1985 | grad | book | ['t Hooft large-N expansion](large-n-expansion.md) |
| 6 | ⚠️ [Superstring Theory (2 volumes)](https://openlibrary.org/works/OL8321758W) — Green et al. | 1987 | grad | textbook | [Green-Schwarz anomaly cancellation (first superstring revolution)](green-schwarz-anomaly-cancellation.md), [Calabi-Yau compactification](calabi-yau-compactification.md) |
| 7 | [String Theory (Volume 1: An Introduction to the Bosonic String; Volume 2: Superstring Theory and Beyond)](https://openlibrary.org/works/OL1811028W) — Polchinski | 1998 | grad | textbook | [String theory](string-theory.md) |
| 8 | ⚠️ [String Theory and M-Theory: A Modern Introduction](https://openlibrary.org/works/OL16955668W) — Becker et al. | 2007 | grad | textbook | [String dualities and M-theory (second superstring revolution)](m-theory-and-dualities.md) |
| 9 | ⚠️ [Gauge/Gravity Duality: Foundations and Applications](https://openlibrary.org/works/OL21090070W) — Ammon and Erdmenger | 2015 | grad | textbook | [AdS/CFT correspondence](holography-ads-cft.md) |
| 10 | ✅ [The Swampland: Introduction and Review](https://arxiv.org/abs/1903.06239) — Palti | 2019 | grad | survey | [The swampland programme](swampland.md) |
| 11 | ✅ [Construction of a crossing-symmetric, Regge-behaved amplitude for linearly rising trajectories](https://doi.org/10.1007/BF02824451) — Veneziano | 1968 | research | paper | [Veneziano amplitude and the dual resonance model](dual-resonance-model.md) |
| 12 | ✅ [Black Holes and Entropy](https://doi.org/10.1103/PhysRevD.7.2333) — Bekenstein | 1973 | research | paper | [Black hole entropy from string microstates](black-hole-microstates.md) |
| 13 | ✅ [A planar diagram theory for strong interactions](https://doi.org/10.1016/0550-3213%2874%2990154-0) — 't Hooft | 1974 | research | paper | ['t Hooft large-N expansion](large-n-expansion.md) |
| 14 | ✅ [Dual models for non-hadrons](https://doi.org/10.1016/0550-3213%2874%2990010-8) — Scherk and Schwarz | 1974 | research | paper | [String theory](string-theory.md) |
| 15 | ✅ [Anomaly cancellations in supersymmetric D=10 gauge theory and superstring theory](https://doi.org/10.1016/0370-2693%2884%2991565-X) — Green and Schwarz | 1984 | research | paper | [Green-Schwarz anomaly cancellation (first superstring revolution)](green-schwarz-anomaly-cancellation.md) |
| 16 | ✅ [Vacuum configurations for superstrings](https://doi.org/10.1016/0550-3213%2885%2990602-9) — Candelas et al. | 1985 | research | paper | [Calabi-Yau compactification](calabi-yau-compactification.md) |
| 17 | ✅ [Dimensional Reduction in Quantum Gravity](https://arxiv.org/abs/gr-qc/9310026) — 't Hooft | 1993 | research | paper | [Holographic principle](holographic-principle.md) |
| 18 | ✅ [Dirichlet-Branes and Ramond-Ramond Charges](https://arxiv.org/abs/hep-th/9510017) — Polchinski | 1995 | research | paper | [D-branes](d-branes.md) |
| 19 | ✅ [String Theory Dynamics In Various Dimensions](https://arxiv.org/abs/hep-th/9503124) — Witten | 1995 | research | paper | [String dualities and M-theory (second superstring revolution)](m-theory-and-dualities.md) |
| 20 | ✅ [The World as a Hologram](https://arxiv.org/abs/hep-th/9409089) — Susskind | 1995 | research | paper | [Holographic principle](holographic-principle.md) |
| 21 | ✅ [Microscopic Origin of the Bekenstein-Hawking Entropy](https://arxiv.org/abs/hep-th/9601029) — Strominger and Vafa | 1996 | research | paper | [Black hole entropy from string microstates](black-hole-microstates.md) |
| 22 | ✅ [The Large N Limit of Superconformal Field Theories and Supergravity](https://arxiv.org/abs/hep-th/9711200) — Maldacena | 1997 | research | paper | [AdS/CFT correspondence](holography-ads-cft.md) |
| 23 | ✅ [Anti de Sitter space and holography](https://doi.org/10.4310/ATMP.1998.v2.n2.a2) — Witten | 1998 | research | paper | [AdS/CFT correspondence](holography-ads-cft.md) |
| 24 | ✅ [Gauge Theory Correlators from Non-Critical String Theory](https://arxiv.org/abs/hep-th/9802109) — Gubser et al. | 1998 | research | paper | [AdS/CFT correspondence](holography-ads-cft.md) |
| 25 | ✅ [Quantization of Four-form Fluxes and Dynamical Neutralization of the Cosmological Constant](https://arxiv.org/abs/hep-th/0004134) — Bousso and Polchinski | 2000 | research | paper | [The string landscape](string-landscape.md) |
| 26 | ✅ [De Sitter Vacua in String Theory](https://arxiv.org/abs/hep-th/0301240) — Kachru et al. | 2003 | research | paper | [The string landscape](string-landscape.md) |
| 27 | ✅ [Perturbative Gauge Theory As A String Theory In Twistor Space](https://arxiv.org/abs/hep-th/0312171) — Witten | 2004 | research | paper | [Modern scattering amplitudes and the amplituhedron](scattering-amplitudes-geometry.md) |
| 28 | ✅ [The String Landscape and the Swampland](https://arxiv.org/abs/hep-th/0509212) — Vafa | 2005 | research | paper | [The swampland programme](swampland.md) |
| 29 | ✅ [Holographic Derivation of Entanglement Entropy from AdS/CFT](https://arxiv.org/abs/hep-th/0603001) — Ryu and Takayanagi | 2006 | research | paper | [Ryu-Takayanagi formula (entanglement = geometry)](ryu-takayanagi.md) |
| 30 | ✅ [Cool horizons for entangled black holes](https://arxiv.org/abs/1306.0533) — Maldacena and Susskind | 2013 | research | paper | [ER=EPR](er-epr.md) |
| 31 | ✅ [The Amplituhedron](https://arxiv.org/abs/1312.2007) — Arkani-Hamed and Trnka | 2014 | research | paper | [Modern scattering amplitudes and the amplituhedron](scattering-amplitudes-geometry.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Veneziano amplitude and the dual resonance model](dual-resonance-model.md) | discovery | 1968 | ★★★★☆ | settled | 1 | 2 |
| ['t Hooft large-N expansion](large-n-expansion.md) | technique | 1974 | ★★★★★ | settled | 2 | 3 |
| [String theory](string-theory.md) | theory | 1974 | ★★★★★ | active-research | 4 | 24 |
| [Green-Schwarz anomaly cancellation (first superstring revolution)](green-schwarz-anomaly-cancellation.md) | discovery | 1984 | ★★★★★ | settled | 2 | 3 |
| [Calabi-Yau compactification](calabi-yau-compactification.md) | technique | 1985 | ★★★★★ | active-research | 2 | 3 |
| [Holographic principle](holographic-principle.md) | framework | 1993 | ★★★★☆ | active-research | 2 | 4 |
| [D-branes](d-branes.md) | structure | 1995 | ★★★★★ | settled | 2 | 3 |
| [String dualities and M-theory (second superstring revolution)](m-theory-and-dualities.md) | theory | 1995 | ★★★★★ | active-research | 2 | 5 |
| [Black hole entropy from string microstates](black-hole-microstates.md) | discovery | 1996 | ★★★★★ | settled | 2 | 2 |
| [AdS/CFT correspondence](holography-ads-cft.md) | theory | 1997 | ★★★★★ | active-research | 4 | 9 |
| [Modern scattering amplitudes and the amplituhedron](scattering-amplitudes-geometry.md) | technique | 2003 | ★★★★★ | active-research | 2 | 1 |
| [The string landscape](string-landscape.md) | problem | 2003 | ★★★★★ | open-problem | 2 | 3 |
| [The swampland programme](swampland.md) | framework | 2005 | ★★★★★ | active-research | 2 | 5 |
| [Critiques of string theory](string-theory-critiques.md) | problem | 2006 | ★★☆☆☆ | active-research | 2 | 2 |
| [Ryu-Takayanagi formula (entanglement = geometry)](ryu-takayanagi.md) | law | 2006 | ★★★★★ | active-research | 1 | 5 |
| [ER=EPR](er-epr.md) | framework | 2013 | ★★★★★ | open-problem | 1 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
