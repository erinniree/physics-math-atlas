# Crystals and electrons in solids

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › Crystals and electrons in solids

X-rays revealed that solids are ordered crystals; quantum mechanics then explained why some conduct electricity and others do not (band theory). This led to semiconductors, the transistor and all of electronics.

13 concepts · 31 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_band_theory["Band theory of solids"]
  c_quasiparticles_fermi_liquid["Quasiparticles and Landau Fermi-liquid th…"]
  c_crystal_lattices_x_ray_diffraction["Crystal lattices and X-ray diffraction"]
  c_lattice_vibrations_phonons["Lattice vibrations and phonons"]
  c_mott_insulator["Mott insulators and the Hubbard model"]
  c_bloch_theorem["Bloch’s theorem"]
  c_anderson_localization["Anderson localization"]
  c_density_functional_theory["Density functional theory DFT"]
  c_free_electron_model["Free-electron model of metals Drude and S…"]
  c_scanning_probe_microscopy["Scanning tunnelling and atomic force micr…"]
  c_semiconductors_and_transistor["Semiconductors, p-n junctions and the tra…"]
  c_giant_magnetoresistance["Giant magnetoresistance"]
  c_blue_led["Efficient blue light-emitting diode"]
  c_antiferromagnetism(["Antiferromagnetism and superexcha…"])
  c_atomic_structure(["The quantum atom atomic structure"])
  c_bcs_theory(["BCS theory of superconductivity"])
  c_berry_phase(["Berry phase geometric phase"])
  c_graphene_2d_materials(["Graphene and two-dimensional mate…"])
  c_quantum_hall_effect(["Integer quantum Hall effect"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_statistical_mechanics(["Statistical mechanics"])
  c_superconductivity(["Superconductivity"])
  c_superfluidity(["Superfluidity"])
  c_topological_insulators(["Topological insulators"])
  c_twisted_bilayer_moire(["Twisted bilayer graphene and moir…"])
  c_band_theory --> c_anderson_localization
  c_band_theory --> c_blue_led
  c_band_theory --> c_density_functional_theory
  c_band_theory --> c_giant_magnetoresistance
  c_band_theory --> c_mott_insulator
  c_band_theory --> c_scanning_probe_microscopy
  c_band_theory --> c_semiconductors_and_transistor
  c_bloch_theorem --> c_band_theory
  c_crystal_lattices_x_ray_diffraction --> c_band_theory
  c_crystal_lattices_x_ray_diffraction --> c_bloch_theorem
  c_crystal_lattices_x_ray_diffraction --> c_lattice_vibrations_phonons
  c_free_electron_model --> c_band_theory
  c_free_electron_model --> c_quasiparticles_fermi_liquid
  c_lattice_vibrations_phonons --> c_quasiparticles_fermi_liquid
  c_quasiparticles_fermi_liquid --> c_mott_insulator
  c_anderson_localization --> c_quantum_hall_effect
  c_atomic_structure --> c_crystal_lattices_x_ray_diffraction
  c_band_theory --> c_graphene_2d_materials
  c_band_theory --> c_quantum_hall_effect
  c_band_theory --> c_superconductivity
  c_band_theory --> c_topological_insulators
  c_band_theory --> c_twisted_bilayer_moire
  c_bloch_theorem --> c_berry_phase
  c_bloch_theorem --> c_topological_insulators
  c_lattice_vibrations_phonons --> c_bcs_theory
  c_lattice_vibrations_phonons --> c_superconductivity
  c_lattice_vibrations_phonons --> c_superfluidity
  c_mott_insulator --> c_antiferromagnetism
  c_mott_insulator --> c_twisted_bilayer_moire
  c_quantum_mechanics --> c_anderson_localization
  c_quantum_mechanics --> c_band_theory
  c_quantum_mechanics --> c_density_functional_theory
  c_quantum_mechanics --> c_free_electron_model
  c_quantum_mechanics --> c_lattice_vibrations_phonons
  c_quantum_mechanics --> c_mott_insulator
  c_quantum_mechanics --> c_scanning_probe_microscopy
  c_quasiparticles_fermi_liquid --> c_bcs_theory
  c_scanning_probe_microscopy --> c_graphene_2d_materials
  c_scanning_probe_microscopy --> c_twisted_bilayer_moire
  c_semiconductors_and_transistor --> c_graphene_2d_materials
  c_semiconductors_and_transistor --> c_quantum_hall_effect
  c_statistical_mechanics --> c_free_electron_model
  c_statistical_mechanics --> c_quasiparticles_fermi_liquid
  c_superfluidity --> c_quasiparticles_fermi_liquid
  classDef here fill:#fbe9f5,stroke:#e377c2
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_anderson_localization,c_band_theory,c_bloch_theorem,c_blue_led,c_crystal_lattices_x_ray_diffraction,c_density_functional_theory,c_free_electron_model,c_giant_magnetoresistance,c_lattice_vibrations_phonons,c_mott_insulator,c_quasiparticles_fermi_liquid,c_scanning_probe_microscopy,c_semiconductors_and_transistor here
  class c_antiferromagnetism,c_atomic_structure,c_bcs_theory,c_berry_phase,c_graphene_2d_materials,c_quantum_hall_effect,c_quantum_mechanics,c_statistical_mechanics,c_superconductivity,c_superfluidity,c_topological_insulators,c_twisted_bilayer_moire ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | [Crystal Fire: The Birth of the Information Age](https://openlibrary.org/isbn/9780393041248) — Riordan and Hoddeson | 1997 | popular | popular-book | [Semiconductors, p-n junctions and the transistor](semiconductors-and-transistor.md) |
| 2 | [Introduction to Solid State Physics](https://openlibrary.org/isbn/9780471415268) — Kittel | 1953 | undergrad | textbook | [Lattice vibrations and phonons](lattice-vibrations-phonons.md), [Crystal lattices and X-ray diffraction](crystal-lattices-x-ray-diffraction.md), [Semiconductors, p-n junctions and the transistor](semiconductors-and-transistor.md) |
| 3 | ⚠️ [The Oxford Solid State Basics](https://openlibrary.org/isbn/9780199680764) — Simon | 2013 | undergrad | textbook | [Band theory of solids](band-theory.md) |
| 4 | [Solid State Physics](https://openlibrary.org/isbn/9780030839931) — Ashcroft and Mermin | 1976 | grad | textbook | [Free-electron model of metals (Drude and Sommerfeld)](free-electron-model.md), [Band theory of solids](band-theory.md), [Bloch's theorem](bloch-theorem.md) |
| 5 | ✅ [Giant Magnetoresistance of (001)Fe/(001)Cr Magnetic Superlattices](https://doi.org/10.1103/PhysRevLett.61.2472) — Baibich et al. | 1988 | grad | paper | [Giant magnetoresistance](giant-magnetoresistance.md) |
| 6 | ✅ [Candela-class high-brightness InGaN/AlGaN double-heterostructure blue-light-emitting diodes](https://doi.org/10.1063/1.111832) — Nakamura et al. | 1994 | grad | paper | [Efficient blue light-emitting diode](blue-led.md) |
| 7 | ✅ [Metal-insulator transitions](https://doi.org/10.1103/RevModPhys.70.1039) — Imada et al. | 1998 | grad | survey | [Mott insulators and the Hubbard model](mott-insulator.md) |
| 8 | ⚠️ [Electronic Structure: Basic Theory and Practical Methods](https://openlibrary.org/isbn/9780521782852) — Martin | 2004 | grad | textbook | [Density functional theory (DFT)](density-functional-theory.md) |
| 9 | ⚠️ [Introduction to Many-Body Physics](https://openlibrary.org/isbn/9781139020916) — Coleman | 2015 | grad | textbook | [Quasiparticles and Landau Fermi-liquid theory](quasiparticles-fermi-liquid.md) |
| 10 | ⚠️ [Modern Condensed Matter Physics](https://openlibrary.org/isbn/9781107137394) — Girvin and Yang | 2019 | grad | textbook | [Anderson localization](anderson-localization.md) |
| 11 | ✅ [Zur Elektronentheorie der Metalle](https://doi.org/10.1002/andp.19003060312) — Drude | 1900 | research | paper | [Free-electron model of metals (Drude and Sommerfeld)](free-electron-model.md) |
| 12 | ✅ [Die Plancksche Theorie der Strahlung und die Theorie der spezifischen Wärme](https://doi.org/10.1002/andp.19063270110) — Einstein | 1907 | research | paper | [Lattice vibrations and phonons](lattice-vibrations-phonons.md) |
| 13 | ✅ [Zur Theorie der spezifischen Wärmen](https://doi.org/10.1002/andp.19123441404) — Debye | 1912 | research | paper | [Lattice vibrations and phonons](lattice-vibrations-phonons.md) |
| 14 | ✅ [Interferenzerscheinungen bei Röntgenstrahlen](https://doi.org/10.1002/andp.19133461004) — Friedrich et al. | 1913 | research | paper | [Crystal lattices and X-ray diffraction](crystal-lattices-x-ray-diffraction.md) |
| 15 | ✅ [The reflection of X-rays by crystals](https://doi.org/10.1098/rspa.1913.0040) — Bragg and Bragg | 1913 | research | paper | [Crystal lattices and X-ray diffraction](crystal-lattices-x-ray-diffraction.md) |
| 16 | ✅ [Zur Elektronentheorie der Metalle auf Grund der Fermischen Statistik](https://doi.org/10.1007/BF01391052) — Sommerfeld | 1928 | research | paper | [Free-electron model of metals (Drude and Sommerfeld)](free-electron-model.md) |
| 17 | ✅ [Über die Quantenmechanik der Elektronen in Kristallgittern](https://doi.org/10.1007/BF01339455) — Bloch | 1929 | research | paper | [Band theory of solids](band-theory.md), [Bloch's theorem](bloch-theorem.md) |
| 18 | ✅ [The theory of electronic semi-conductors](https://doi.org/10.1098/rspa.1931.0162) — Wilson | 1931 | research | paper | [Band theory of solids](band-theory.md) |
| 19 | ✅ [Theory of the Superfluidity of Helium II](https://doi.org/10.1103/PhysRev.60.356) — Landau | 1941 | research | paper | [Quasiparticles and Landau Fermi-liquid theory](quasiparticles-fermi-liquid.md) |
| 20 | ✅ [The Transistor, A Semi-Conductor Triode](https://doi.org/10.1103/PhysRev.74.230) — Bardeen and Brattain | 1948 | research | paper | [Semiconductors, p-n junctions and the transistor](semiconductors-and-transistor.md) |
| 21 | ✅ [The Basis of the Electron Theory of Metals, with Special Reference to the Transition Metals](https://doi.org/10.1088/0370-1298/62/7/303) — Mott | 1949 | research | paper | [Mott insulators and the Hubbard model](mott-insulator.md) |
| 22 | ✅ [The Theory of p-n Junctions in Semiconductors and p-n Junction Transistors](https://doi.org/10.1002/j.1538-7305.1949.tb03645.x) — Shockley | 1949 | research | paper | [Semiconductors, p-n junctions and the transistor](semiconductors-and-transistor.md) |
| 23 | The theory of a Fermi liquid — Landau | 1956 | research | paper | [Quasiparticles and Landau Fermi-liquid theory](quasiparticles-fermi-liquid.md) |
| 24 | ✅ [Absence of Diffusion in Certain Random Lattices](https://doi.org/10.1103/PhysRev.109.1492) — Anderson | 1958 | research | paper | [Anderson localization](anderson-localization.md) |
| 25 | ✅ [Electron correlations in narrow energy bands](https://doi.org/10.1098/rspa.1963.0204) — Hubbard | 1963 | research | paper | [Mott insulators and the Hubbard model](mott-insulator.md) |
| 26 | ✅ [Inhomogeneous Electron Gas](https://doi.org/10.1103/PhysRev.136.B864) — Hohenberg and Kohn | 1964 | research | paper | [Density functional theory (DFT)](density-functional-theory.md) |
| 27 | ✅ [Self-Consistent Equations Including Exchange and Correlation Effects](https://doi.org/10.1103/PhysRev.140.A1133) — Kohn and Sham | 1965 | research | paper | [Density functional theory (DFT)](density-functional-theory.md) |
| 28 | ✅ [Surface Studies by Scanning Tunneling Microscopy](https://doi.org/10.1103/PhysRevLett.49.57) — Binnig et al. | 1982 | research | paper | [Scanning tunnelling and atomic force microscopy](scanning-probe-microscopy.md) |
| 29 | ✅ [Atomic Force Microscope](https://doi.org/10.1103/PhysRevLett.56.930) — Binnig et al. | 1986 | research | paper | [Scanning tunnelling and atomic force microscopy](scanning-probe-microscopy.md) |
| 30 | ✅ [Metalorganic Vapor Phase Epitaxial Growth of a High Quality GaN Film Using an AlN Buffer Layer](https://doi.org/10.1063/1.96549) — Amano et al. | 1986 | research | paper | [Efficient blue light-emitting diode](blue-led.md) |
| 31 | ✅ [Enhanced magnetoresistance in layered magnetic structures with antiferromagnetic interlayer exchange](https://doi.org/10.1103/PhysRevB.39.4828) — Binasch et al. | 1989 | research | paper | [Giant magnetoresistance](giant-magnetoresistance.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Free-electron model of metals (Drude and Sommerfeld)](free-electron-model.md) | theory | 1900 | ★★☆☆☆ | settled | 3 | 3 |
| [Lattice vibrations and phonons](lattice-vibrations-phonons.md) | theory | 1907 | ★★☆☆☆ | settled | 3 | 3 |
| [Crystal lattices and X-ray diffraction](crystal-lattices-x-ray-diffraction.md) | discovery | 1912 | ★★☆☆☆ | settled | 3 | 3 |
| [Band theory of solids](band-theory.md) | theory | 1928 | ★★★☆☆ | settled | 4 | 10 |
| [Bloch's theorem](bloch-theorem.md) | theorem | 1928 | ★★★☆☆ | settled | 2 | 3 |
| [Semiconductors, p-n junctions and the transistor](semiconductors-and-transistor.md) | discovery | 1947 | ★★☆☆☆ | settled | 4 | 7 |
| [Mott insulators and the Hubbard model](mott-insulator.md) | theory | 1949 | ★★★★☆ | open-problem | 3 | 7 |
| [Quasiparticles and Landau Fermi-liquid theory](quasiparticles-fermi-liquid.md) | theory | 1956 | ★★★★☆ | active-research | 3 | 9 |
| [Anderson localization](anderson-localization.md) | theory | 1958 | ★★★★☆ | settled | 2 | 5 |
| [Density functional theory (DFT)](density-functional-theory.md) | technique | 1964 | ★★★★☆ | active-research | 3 | 5 |
| [Scanning tunnelling and atomic force microscopy](scanning-probe-microscopy.md) | technique | 1982 | ★★☆☆☆ | settled | 2 | 1 |
| [Giant magnetoresistance](giant-magnetoresistance.md) | discovery | 1988 | ★★★☆☆ | settled | 2 | 1 |
| [Efficient blue light-emitting diode](blue-led.md) | discovery | 1994 | ★★☆☆☆ | settled | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
