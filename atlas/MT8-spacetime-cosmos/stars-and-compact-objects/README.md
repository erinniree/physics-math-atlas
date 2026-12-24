# Stars, white dwarfs and neutron stars

[Atlas index](../../README.md) › [Spacetime and the cosmos](../README.md) › Stars, white dwarfs and neutron stars

How stars shine, how they make the chemical elements, and what they leave behind when they die: white dwarfs, neutron stars and pulsars.

9 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_stellar_structure["Stellar structure and evolution"]
  c_neutron_stars["Neutron stars"]
  c_supernovae["Supernovae"]
  c_white_dwarfs["White dwarfs"]
  c_chandrasekhar_limit["Chandrasekhar limit"]
  c_stellar_fusion["Nuclear fusion as the power source of sta…"]
  c_pulsars["Pulsars"]
  c_high_energy_neutrino_astronomy["High-energy neutrino astronomy"]
  c_solar_neutrino_problem["Solar neutrino problem"]
  c_accelerating_universe(["Accelerating expansion of the uni…"])
  c_binary_pulsar(["Binary pulsar Hulse-Taylor and or…"])
  c_black_holes(["Black holes and event horizons"])
  c_exoplanets(["Exoplanets"])
  c_fermi_dirac_statistics(["Fermi-Dirac statistics"])
  c_general_relativity(["General relativity and the Einste…"])
  c_gravitational_waves(["Gravitational waves"])
  c_hertzsprung_russell_diagram(["Hertzsprung-Russell diagram"])
  c_nuclear_physics(["Nuclear physics the atomic nucleus"])
  c_special_relativity(["Special relativity"])
  c_standard_model(["The Standard Model of particle ph…"])
  c_stellar_nucleosynthesis(["Stellar nucleosynthesis how stars…"])
  c_chandrasekhar_limit --> c_neutron_stars
  c_chandrasekhar_limit --> c_supernovae
  c_neutron_stars --> c_pulsars
  c_stellar_fusion --> c_solar_neutrino_problem
  c_stellar_structure --> c_stellar_fusion
  c_stellar_structure --> c_supernovae
  c_stellar_structure --> c_white_dwarfs
  c_supernovae --> c_neutron_stars
  c_white_dwarfs --> c_chandrasekhar_limit
  c_white_dwarfs --> c_supernovae
  c_chandrasekhar_limit --> c_black_holes
  c_fermi_dirac_statistics --> c_stellar_structure
  c_general_relativity --> c_neutron_stars
  c_hertzsprung_russell_diagram --> c_stellar_structure
  c_hertzsprung_russell_diagram --> c_white_dwarfs
  c_neutron_stars --> c_black_holes
  c_neutron_stars --> c_gravitational_waves
  c_nuclear_physics --> c_high_energy_neutrino_astronomy
  c_nuclear_physics --> c_neutron_stars
  c_nuclear_physics --> c_stellar_fusion
  c_pulsars --> c_exoplanets
  c_pulsars --> c_gravitational_waves
  c_solar_neutrino_problem --> c_standard_model
  c_special_relativity --> c_chandrasekhar_limit
  c_special_relativity --> c_stellar_fusion
  c_standard_model --> c_high_energy_neutrino_astronomy
  c_stellar_fusion --> c_stellar_nucleosynthesis
  c_stellar_nucleosynthesis --> c_stellar_structure
  c_stellar_nucleosynthesis --> c_supernovae
  c_stellar_structure --> c_binary_pulsar
  c_stellar_structure --> c_black_holes
  c_supernovae --> c_accelerating_universe
  c_supernovae --> c_stellar_nucleosynthesis
  c_white_dwarfs --> c_accelerating_universe
  classDef here fill:#f4f4dc,stroke:#bcbd22
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_chandrasekhar_limit,c_high_energy_neutrino_astronomy,c_neutron_stars,c_pulsars,c_solar_neutrino_problem,c_stellar_fusion,c_stellar_structure,c_supernovae,c_white_dwarfs here
  class c_accelerating_universe,c_binary_pulsar,c_black_holes,c_exoplanets,c_fermi_dirac_statistics,c_general_relativity,c_gravitational_waves,c_hertzsprung_russell_diagram,c_nuclear_physics,c_special_relativity,c_standard_model,c_stellar_nucleosynthesis ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The Internal Constitution of the Stars](https://doi.org/10.1038/106014a0) — Eddington | 1920 | intro | paper | [Nuclear fusion as the power source of stars](stellar-fusion.md) |
| 2 | ✅ [Observation of a Rapidly Pulsating Radio Source](https://doi.org/10.1038/217709a0) — Hewish et al. | 1968 | intro | paper | [Pulsars](pulsars.md) |
| 3 | ✅ [On Super-Novae](https://doi.org/10.1073/pnas.20.5.254) — Baade and Zwicky | 1934 | undergrad | paper | [Neutron stars](neutron-stars.md), [Supernovae](supernovae.md) |
| 4 | ✅ [Rotating Neutron Stars as the Origin of the Pulsating Radio Sources](https://doi.org/10.1038/218731a0) — Gold | 1968 | undergrad | paper | [Pulsars](pulsars.md) |
| 5 | ✅ [Observation of a neutrino burst from the supernova SN1987A](https://doi.org/10.1103/PhysRevLett.58.1490) — Hirata and al. | 1987 | undergrad | paper | [Supernovae](supernovae.md) |
| 6 | The Internal Constitution of the Stars — Eddington | 1926 | grad | book | [Stellar structure and evolution](stellar-structure.md) |
| 7 | ✅ [The Maximum Mass of Ideal White Dwarfs](https://doi.org/10.1086/143324) — Chandrasekhar | 1931 | grad | paper | [White dwarfs](white-dwarfs.md), [Chandrasekhar limit](chandrasekhar-limit.md) |
| 8 | ✅ [On Massive Neutron Cores](https://doi.org/10.1103/PhysRev.55.374) — Oppenheimer and Volkoff | 1939 | grad | paper | [Neutron stars](neutron-stars.md) |
| 9 | ✅ [Solar Neutrinos. I. Theoretical](https://doi.org/10.1103/PhysRevLett.12.300) — Bahcall | 1964 | grad | paper | [Solar neutrino problem](solar-neutrino-problem.md) |
| 10 | ✅ [Search for Neutrinos from the Sun](https://doi.org/10.1103/PhysRevLett.20.1205) — Davis et al. | 1968 | grad | paper | [Solar neutrino problem](solar-neutrino-problem.md) |
| 11 | [Black Holes, White Dwarfs, and Neutron Stars: The Physics of Compact Objects](https://openlibrary.org/isbn/9780471873167) — Shapiro and Teukolsky | 1983 | grad | textbook | [White dwarfs](white-dwarfs.md), [Chandrasekhar limit](chandrasekhar-limit.md), [Neutron stars](neutron-stars.md) |
| 12 | ⚠️ [Stellar Structure and Evolution (2nd edition)](https://link.springer.com/978-3-642-30255-8) — Kippenhahn et al. | 2012 | grad | textbook | [Stellar structure and evolution](stellar-structure.md) |
| 13 | ✅ [Evidence for High-Energy Extraterrestrial Neutrinos at the IceCube Detector](https://doi.org/10.1126/science.1242856) — Collaboration | 2013 | grad | paper | [High-energy neutrino astronomy](high-energy-neutrino-astronomy.md) |
| 14 | ✅ [Multimessenger observations of a flaring blazar coincident with high-energy neutrino IceCube-170922A](https://doi.org/10.1126/science.aat1378) — Collaboration | 2018 | grad | paper | [High-energy neutrino astronomy](high-energy-neutrino-astronomy.md) |
| 15 | ✅ [Energy Production in Stars](https://doi.org/10.1103/PhysRev.55.434) — Bethe | 1939 | research | paper | [Nuclear fusion as the power source of stars](stellar-fusion.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Stellar structure and evolution](stellar-structure.md) | theory | 1926 | ★★★☆☆ | settled | 2 | 8 |
| [White dwarfs](white-dwarfs.md) | discovery | 1926 | ★★★☆☆ | settled | 2 | 1 |
| [Chandrasekhar limit](chandrasekhar-limit.md) | theorem | 1931 | ★★★☆☆ | settled | 2 | 5 |
| [Neutron stars](neutron-stars.md) | discovery | 1934 | ★★★☆☆ | active-research | 3 | 11 |
| [Supernovae](supernovae.md) | discovery | 1934 | ★★☆☆☆ | active-research | 2 | 2 |
| [Nuclear fusion as the power source of stars](stellar-fusion.md) | theory | 1939 | ★★★☆☆ | settled | 2 | 4 |
| [Pulsars](pulsars.md) | discovery | 1968 | ★★☆☆☆ | settled | 2 | 6 |
| [Solar neutrino problem](solar-neutrino-problem.md) | problem | 1968 | ★★★☆☆ | settled | 2 | 5 |
| [High-energy neutrino astronomy](high-energy-neutrino-astronomy.md) | discovery | 2013 | ★★★☆☆ | active-research | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
