# Cold atoms and precision measurement

[Atlas index](../../README.md) › [The quantum world](../README.md) › Cold atoms and precision measurement

Cooling atoms with lasers to a hair above absolute zero, creating Bose-Einstein condensates, and building atomic clocks and frequency combs that measure time to astonishing precision.

11 concepts · 28 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_atomic_clock["Atomic clocks caesium and optical"]
  c_laser_cooling["Laser cooling Doppler and sub-Doppler coo…"]
  c_optical_lattice_quantum_simulation["Optical lattices and quantum simulation w…"]
  c_bose_einstein_condensate["Bose-Einstein condensation in atomic gases"]
  c_precision_tests_qed["Precision tests of fundamental physics wi…"]
  c_degenerate_fermi_gas["Ultracold Fermi gases and the BEC-BCS cro…"]
  c_ion_trapping["Ion traps and single-particle control"]
  c_optical_frequency_comb["Optical frequency comb"]
  c_rydberg_atoms["Rydberg atoms and neutral-atom quantum pr…"]
  c_magneto_optical_trap["Magneto-optical trap MOT"]
  c_feshbach_resonance["Feshbach resonances in cold atoms"]
  c_atomic_structure(["The quantum atom atomic structure"])
  c_band_theory(["Band theory of solids"])
  c_dark_matter(["Dark matter"])
  c_fourier_analysis(["Fourier analysis series and trans…"])
  c_general_relativity(["General relativity and the Einste…"])
  c_hydrogen_spectrum(["The hydrogen spectrum and the Ryd…"])
  c_lamb_shift(["Lamb shift"])
  c_lasers(["Maser and laser"])
  c_magnetic_resonance(["Magnetic resonance molecular-beam…"])
  c_optical_tweezers(["Optical tweezers and optical dipo…"])
  c_quantum_information(["Quantum information theory"])
  c_superconductivity(["Superconductivity"])
  c_atomic_clock --> c_precision_tests_qed
  c_bose_einstein_condensate --> c_degenerate_fermi_gas
  c_bose_einstein_condensate --> c_feshbach_resonance
  c_bose_einstein_condensate --> c_optical_lattice_quantum_simulation
  c_degenerate_fermi_gas --> c_optical_lattice_quantum_simulation
  c_feshbach_resonance --> c_degenerate_fermi_gas
  c_feshbach_resonance --> c_optical_lattice_quantum_simulation
  c_ion_trapping --> c_atomic_clock
  c_ion_trapping --> c_precision_tests_qed
  c_laser_cooling --> c_atomic_clock
  c_laser_cooling --> c_bose_einstein_condensate
  c_laser_cooling --> c_ion_trapping
  c_laser_cooling --> c_magneto_optical_trap
  c_laser_cooling --> c_rydberg_atoms
  c_magneto_optical_trap --> c_atomic_clock
  c_magneto_optical_trap --> c_bose_einstein_condensate
  c_optical_frequency_comb --> c_atomic_clock
  c_optical_frequency_comb --> c_precision_tests_qed
  c_rydberg_atoms --> c_optical_lattice_quantum_simulation
  c_atomic_clock --> c_dark_matter
  c_atomic_clock --> c_general_relativity
  c_atomic_structure --> c_atomic_clock
  c_atomic_structure --> c_ion_trapping
  c_atomic_structure --> c_laser_cooling
  c_band_theory --> c_optical_lattice_quantum_simulation
  c_bose_einstein_condensate --> c_superconductivity
  c_degenerate_fermi_gas --> c_superconductivity
  c_fourier_analysis --> c_optical_frequency_comb
  c_hydrogen_spectrum --> c_rydberg_atoms
  c_ion_trapping --> c_quantum_information
  c_lamb_shift --> c_precision_tests_qed
  c_lasers --> c_laser_cooling
  c_lasers --> c_optical_frequency_comb
  c_magnetic_resonance --> c_atomic_clock
  c_optical_lattice_quantum_simulation --> c_quantum_information
  c_optical_tweezers --> c_laser_cooling
  c_optical_tweezers --> c_optical_lattice_quantum_simulation
  c_optical_tweezers --> c_rydberg_atoms
  c_rydberg_atoms --> c_quantum_information
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_atomic_clock,c_bose_einstein_condensate,c_degenerate_fermi_gas,c_feshbach_resonance,c_ion_trapping,c_laser_cooling,c_magneto_optical_trap,c_optical_frequency_comb,c_optical_lattice_quantum_simulation,c_precision_tests_qed,c_rydberg_atoms here
  class c_atomic_structure,c_band_theory,c_dark_matter,c_fourier_analysis,c_general_relativity,c_hydrogen_spectrum,c_lamb_shift,c_lasers,c_magnetic_resonance,c_optical_tweezers,c_quantum_information,c_superconductivity ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Electromagnetic traps for charged and neutral particles](https://doi.org/10.1103/RevModPhys.62.531) — Paul | 1990 | undergrad | survey | [Ion traps and single-particle control](ion-trapping.md) |
| 2 | ✅ [Nobel Lecture: Laser cooling and trapping of neutral atoms](https://doi.org/10.1103/RevModPhys.70.721) — Phillips | 1998 | undergrad | survey | [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md) |
| 3 | ✅ [Nobel Lecture: Bose-Einstein condensation in a dilute gas, the first 70 years and some recent experiments](https://doi.org/10.1103/RevModPhys.74.875) — Cornell and Wieman | 2002 | undergrad | survey | [Bose-Einstein condensation in atomic gases](bose-einstein-condensate.md) |
| 4 | ✅ Atomic Physics — Foot | 2005 | undergrad | textbook | [Atomic clocks (caesium and optical)](atomic-clock.md), [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md), [Magneto-optical trap (MOT)](magneto-optical-trap.md) |
| 5 | ✅ [Nobel Lecture: Superposition, entanglement, and raising Schrödinger's cat](https://doi.org/10.1103/RevModPhys.85.1103) — Wineland | 2013 | undergrad | survey | [Ion traps and single-particle control](ion-trapping.md) |
| 6 | Laser Cooling and Trapping — Metcalf and van der Straten | 1999 | grad | textbook | [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md) |
| 7 | ⚠️ Bose-Einstein Condensation in Dilute Gases (2nd edition) — Pethick and Smith | 2008 | grad | textbook | [Bose-Einstein condensation in atomic gases](bose-einstein-condensate.md) |
| 8 | ✅ [Many-body physics with ultracold gases](https://doi.org/10.1103/RevModPhys.80.885) — Bloch et al. | 2008 | grad | survey | [Ultracold Fermi gases and the BEC-BCS crossover](degenerate-fermi-gas.md), [Optical lattices and quantum simulation with cold atoms](optical-lattice-quantum-simulation.md) |
| 9 | ✅ [Feshbach resonances in ultracold gases](https://doi.org/10.1103/RevModPhys.82.1225) — Chin et al. | 2010 | grad | survey | [Feshbach resonances in cold atoms](feshbach-resonance.md) |
| 10 | ✅ [Quantum information with Rydberg atoms](https://doi.org/10.1103/RevModPhys.82.2313) — Saffman et al. | 2010 | grad | survey | [Rydberg atoms and neutral-atom quantum processors](rydberg-atoms.md) |
| 11 | ✅ [Optical atomic clocks](https://doi.org/10.1103/RevModPhys.87.637) — Ludlow et al. | 2015 | grad | survey | [Atomic clocks (caesium and optical)](atomic-clock.md) |
| 12 | ✅ [Fine Structure of the Hydrogen Atom by a Microwave Method](https://doi.org/10.1103/PhysRev.72.241) — Lamb and Retherford | 1947 | research | experiment | [Precision tests of fundamental physics with atoms](precision-tests-qed.md) |
| 13 | ✅ [A Molecular Beam Resonance Method with Separated Oscillating Fields](https://doi.org/10.1103/PhysRev.78.695) — Ramsey | 1950 | research | paper | [Atomic clocks (caesium and optical)](atomic-clock.md) |
| 14 | ✅ [An Atomic Standard of Frequency and Time Interval: A Cæsium Resonator](https://doi.org/10.1038/176280a0) — Essen and Parry | 1955 | research | paper | [Atomic clocks (caesium and optical)](atomic-clock.md) |
| 15 | ✅ [Cooling of gases by laser radiation](https://doi.org/10.1016/0030-4018%2875%2990159-5) — Hänsch and Schawlow | 1975 | research | paper | [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md) |
| 16 | ✅ [Three-dimensional viscous confinement and cooling of atoms by resonance radiation pressure](https://doi.org/10.1103/PhysRevLett.55.48) — Chu et al. | 1985 | research | paper | [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md) |
| 17 | ✅ [Trapping of Neutral Sodium Atoms with Radiation Pressure](https://doi.org/10.1103/PhysRevLett.59.2631) — Raab et al. | 1987 | research | paper | [Magneto-optical trap (MOT)](magneto-optical-trap.md) |
| 18 | ✅ [Bose-Einstein Condensation in a Gas of Sodium Atoms](https://doi.org/10.1103/PhysRevLett.75.3969) — Davis et al. | 1995 | research | paper | [Bose-Einstein condensation in atomic gases](bose-einstein-condensate.md) |
| 19 | ✅ [Observation of Bose-Einstein Condensation in a Dilute Atomic Vapor](https://doi.org/10.1126/science.269.5221.198) — Anderson et al. | 1995 | research | paper | [Bose-Einstein condensation in atomic gases](bose-einstein-condensate.md) |
| 20 | ✅ [Quantum Computations with Cold Trapped Ions](https://doi.org/10.1103/PhysRevLett.74.4091) — Cirac and Zoller | 1995 | research | paper | [Ion traps and single-particle control](ion-trapping.md) |
| 21 | ✅ [Observation of Feshbach resonances in a Bose–Einstein condensate](https://doi.org/10.1038/32354) — Inouye et al. | 1998 | research | paper | [Feshbach resonances in cold atoms](feshbach-resonance.md) |
| 22 | ✅ [Onset of Fermi Degeneracy in a Trapped Atomic Gas](https://doi.org/10.1126/science.285.5434.1703) — DeMarco and Jin | 1999 | research | paper | [Ultracold Fermi gases and the BEC-BCS crossover](degenerate-fermi-gas.md) |
| 23 | ✅ [Carrier-Envelope Phase Control of Femtosecond Mode-Locked Lasers and Direct Optical Frequency Synthesis](https://doi.org/10.1126/science.288.5466.635) — Jones et al. | 2000 | research | paper | [Optical frequency comb](optical-frequency-comb.md) |
| 24 | ✅ [Quantum phase transition from a superfluid to a Mott insulator in a gas of ultracold atoms](https://doi.org/10.1038/415039a) — Greiner et al. | 2002 | research | paper | [Optical lattices and quantum simulation with cold atoms](optical-lattice-quantum-simulation.md) |
| 25 | ✅ [New Measurement of the Electron Magnetic Moment and the Fine Structure Constant](https://doi.org/10.1103/PhysRevLett.100.120801) — Hanneke et al. | 2008 | research | paper | [Precision tests of fundamental physics with atoms](precision-tests-qed.md) |
| 26 | ✅ [Probing many-body dynamics on a 51-atom quantum simulator](https://doi.org/10.1038/nature24622) — Bernien et al. | 2017 | research | paper | [Rydberg atoms and neutral-atom quantum processors](rydberg-atoms.md) |
| 27 | ✅ [Measurement of the Electron Magnetic Moment](https://doi.org/10.1103/PhysRevLett.130.071801) — Fan et al. | 2023 | research | paper | [Precision tests of fundamental physics with atoms](precision-tests-qed.md) |
| 28 | ✅ [Optical frequency metrology](https://doi.org/10.1038/416233a) — Udem et al. | 2002 | survey | paper | [Optical frequency comb](optical-frequency-comb.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Precision tests of fundamental physics with atoms](precision-tests-qed.md) | experiment | 1947 | ★★★★☆ | active-research | 3 | 6 |
| [Atomic clocks (caesium and optical)](atomic-clock.md) | technique | 1955 | ★★★☆☆ | active-research | 4 | 6 |
| [Laser cooling (Doppler and sub-Doppler cooling)](laser-cooling.md) | technique | 1975 | ★★★☆☆ | settled | 5 | 10 |
| [Magneto-optical trap (MOT)](magneto-optical-trap.md) | technique | 1987 | ★★★☆☆ | settled | 2 | 3 |
| [Ion traps and single-particle control](ion-trapping.md) | technique | 1990 | ★★★★☆ | active-research | 4 | 4 |
| [Bose-Einstein condensation in atomic gases](bose-einstein-condensate.md) | discovery | 1995 | ★★★★☆ | settled | 4 | 10 |
| [Feshbach resonances in cold atoms](feshbach-resonance.md) | technique | 1998 | ★★★★☆ | settled | 2 | 3 |
| [Ultracold Fermi gases and the BEC-BCS crossover](degenerate-fermi-gas.md) | discovery | 1999 | ★★★★☆ | active-research | 2 | 6 |
| [Optical frequency comb](optical-frequency-comb.md) | technique | 2000 | ★★★☆☆ | settled | 3 | 6 |
| [Optical lattices and quantum simulation with cold atoms](optical-lattice-quantum-simulation.md) | technique | 2002 | ★★★★☆ | active-research | 2 | 5 |
| [Rydberg atoms and neutral-atom quantum processors](rydberg-atoms.md) | technique | 2010 | ★★★★☆ | active-research | 2 | 4 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
