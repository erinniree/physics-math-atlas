# Light, matter and lasers

[Atlas index](../../README.md) › [The quantum world](../README.md) › Light, matter and lasers

How light and atoms exchange energy, leading to magnetic resonance (MRI), the maser and the laser, optical tweezers and attosecond pulses.

10 concepts · 23 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_lasers["Maser and laser"]
  c_attosecond_physics["Attosecond physics and high-harmonic gene…"]
  c_quantum_optics_photon_statistics["Quantum optics photons, coherence and pho…"]
  c_magnetic_resonance["Magnetic resonance molecular-beam resonan…"]
  c_high_harmonic_generation["High-harmonic generation"]
  c_optical_tweezers["Optical tweezers and optical dipole traps"]
  c_stimulated_emission["Stimulated emission Einstein A and B coef…"]
  c_cavity_qed["Cavity quantum electrodynamics"]
  c_ultrafast_intense_lasers["Ultrafast and ultra-intense lasers chirpe…"]
  c_chirped_pulse_amplification["Chirped pulse amplification"]
  c_atomic_clock(["Atomic clocks caesium and optical"])
  c_atomic_structure(["The quantum atom atomic structure"])
  c_bohr_model(["Bohr model of the atom"])
  c_bose_einstein_statistics(["Bose-Einstein statistics"])
  c_electromagnetic_waves(["Electromagnetic waves light as an…"])
  c_electron_spin(["Electron spin"])
  c_fiber_optics(["Optical fibres and fibre communic…"])
  c_laser_cooling(["Laser cooling Doppler and sub-Dop…"])
  c_nonlinear_optics(["Nonlinear optics"])
  c_optical_frequency_comb(["Optical frequency comb"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_attosecond_physics --> c_high_harmonic_generation
  c_chirped_pulse_amplification --> c_attosecond_physics
  c_chirped_pulse_amplification --> c_high_harmonic_generation
  c_high_harmonic_generation --> c_attosecond_physics
  c_lasers --> c_attosecond_physics
  c_lasers --> c_chirped_pulse_amplification
  c_lasers --> c_high_harmonic_generation
  c_lasers --> c_optical_tweezers
  c_lasers --> c_quantum_optics_photon_statistics
  c_lasers --> c_ultrafast_intense_lasers
  c_magnetic_resonance --> c_lasers
  c_quantum_optics_photon_statistics --> c_cavity_qed
  c_stimulated_emission --> c_lasers
  c_stimulated_emission --> c_magnetic_resonance
  c_ultrafast_intense_lasers --> c_attosecond_physics
  c_atomic_structure --> c_attosecond_physics
  c_atomic_structure --> c_cavity_qed
  c_atomic_structure --> c_lasers
  c_bohr_model --> c_stimulated_emission
  c_bose_einstein_statistics --> c_lasers
  c_cavity_qed --> c_quantum_information
  c_electromagnetic_waves --> c_lasers
  c_electromagnetic_waves --> c_optical_tweezers
  c_electromagnetic_waves --> c_quantum_optics_photon_statistics
  c_electron_spin --> c_magnetic_resonance
  c_lasers --> c_fiber_optics
  c_lasers --> c_laser_cooling
  c_lasers --> c_nonlinear_optics
  c_lasers --> c_optical_frequency_comb
  c_magnetic_resonance --> c_atomic_clock
  c_magnetic_resonance --> c_quantum_information
  c_nonlinear_optics --> c_attosecond_physics
  c_nonlinear_optics --> c_high_harmonic_generation
  c_nonlinear_optics --> c_quantum_optics_photon_statistics
  c_nonlinear_optics --> c_ultrafast_intense_lasers
  c_optical_tweezers --> c_laser_cooling
  c_quantum_mechanics --> c_attosecond_physics
  c_quantum_mechanics --> c_quantum_optics_photon_statistics
  c_quantum_optics_photon_statistics --> c_quantum_information
  c_stimulated_emission --> c_laser_cooling
  c_ultrafast_intense_lasers --> c_optical_frequency_comb
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_attosecond_physics,c_cavity_qed,c_chirped_pulse_amplification,c_high_harmonic_generation,c_lasers,c_magnetic_resonance,c_optical_tweezers,c_quantum_optics_photon_statistics,c_stimulated_emission,c_ultrafast_intense_lasers here
  class c_atomic_clock,c_atomic_structure,c_bohr_model,c_bose_einstein_statistics,c_electromagnetic_waves,c_electron_spin,c_fiber_optics,c_laser_cooling,c_nonlinear_optics,c_optical_frequency_comb,c_quantum_information,c_quantum_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ Atomic Physics — Foot | 2005 | undergrad | textbook | [Stimulated emission (Einstein A and B coefficients)](stimulated-emission.md), [Magnetic resonance (molecular-beam resonance, NMR, MRI)](magnetic-resonance.md) |
| 2 | ✅ Quantum Optics: An Introduction — Fox | 2006 | undergrad | textbook | [Cavity quantum electrodynamics](cavity-qed.md), [Quantum optics: photons, coherence and photon statistics](quantum-optics-photon-statistics.md) |
| 3 | Principles of Lasers (5th edition) — Svelto | 2010 | undergrad | textbook | [Ultrafast and ultra-intense lasers (chirped pulse amplification)](ultrafast-intense-lasers.md) |
| 4 | ✅ [Nobel Lecture: Controlling photons in a box and exploring the quantum to classical boundary](https://doi.org/10.1103/RevModPhys.85.1083) — Haroche | 2013 | undergrad | survey | [Cavity quantum electrodynamics](cavity-qed.md) |
| 5 | [Lasers](https://openlibrary.org/works/OL9215354W) — Siegman | 1986 | grad | textbook | [Maser and laser](lasers.md) |
| 6 | ✅ [Optical Dipole Traps for Neutral Atoms](https://doi.org/10.1016/S1049-250X%2808%2960186-X) — Grimm et al. | 2000 | grad | survey | [Optical tweezers and optical dipole traps](optical-tweezers.md) |
| 7 | The Quantum Theory of Light (3rd edition) — Loudon | 2000 | grad | textbook | [Quantum optics: photons, coherence and photon statistics](quantum-optics-photon-statistics.md) |
| 8 | Zur Quantentheorie der Strahlung — Einstein | 1917 | research | paper | [Stimulated emission (Einstein A and B coefficients)](stimulated-emission.md) |
| 9 | ✅ [A New Method of Measuring Nuclear Magnetic Moment](https://doi.org/10.1103/PhysRev.53.318) — Rabi et al. | 1938 | research | paper | [Magnetic resonance (molecular-beam resonance, NMR, MRI)](magnetic-resonance.md) |
| 10 | ✅ [Nuclear Induction](https://doi.org/10.1103/PhysRev.69.127) — Bloch et al. | 1946 | research | paper | [Magnetic resonance (molecular-beam resonance, NMR, MRI)](magnetic-resonance.md) |
| 11 | ✅ [Resonance Absorption by Nuclear Magnetic Moments in a Solid](https://doi.org/10.1103/PhysRev.69.37) — Purcell et al. | 1946 | research | paper | [Magnetic resonance (molecular-beam resonance, NMR, MRI)](magnetic-resonance.md) |
| 12 | ✅ [The Maser—New Type of Microwave Amplifier, Frequency Standard, and Spectrometer](https://doi.org/10.1103/PhysRev.99.1264) — Gordon et al. | 1955 | research | paper | [Maser and laser](lasers.md) |
| 13 | ✅ [Infrared and Optical Masers](https://doi.org/10.1103/PhysRev.112.1940) — Schawlow and Townes | 1958 | research | paper | [Maser and laser](lasers.md) |
| 14 | ✅ [Stimulated Optical Radiation in Ruby](https://doi.org/10.1038/187493a0) — Maiman | 1960 | research | paper | [Maser and laser](lasers.md) |
| 15 | ✅ [Comparison of quantum and semiclassical radiation theories with application to the beam maser](https://doi.org/10.1109/PROC.1963.1664) — Jaynes and Cummings | 1963 | research | paper | [Cavity quantum electrodynamics](cavity-qed.md) |
| 16 | ✅ [The Quantum Theory of Optical Coherence](https://doi.org/10.1103/PhysRev.130.2529) — Glauber | 1963 | research | paper | [Quantum optics: photons, coherence and photon statistics](quantum-optics-photon-statistics.md) |
| 17 | ✅ [Acceleration and Trapping of Particles by Radiation Pressure](https://doi.org/10.1103/PhysRevLett.24.156) — Ashkin | 1970 | research | paper | [Optical tweezers and optical dipole traps](optical-tweezers.md) |
| 18 | ✅ [Compression of amplified chirped optical pulses](https://doi.org/10.1016/0030-4018%2885%2990120-8) — Strickland and Mourou | 1985 | research | paper | [Chirped pulse amplification](chirped-pulse-amplification.md), [Ultrafast and ultra-intense lasers (chirped pulse amplification)](ultrafast-intense-lasers.md) |
| 19 | ✅ [Observation of a single-beam gradient force optical trap for dielectric particles](https://doi.org/10.1364/OL.11.000288) — Ashkin et al. | 1986 | research | paper | [Optical tweezers and optical dipole traps](optical-tweezers.md) |
| 20 | ✅ [Multiple-harmonic conversion of 1064 nm radiation in rare gases](https://doi.org/10.1088/0953-4075/21/3/001) — Ferray et al. | 1988 | research | paper | [Attosecond physics and high-harmonic generation](attosecond-physics.md), [High-harmonic generation](high-harmonic-generation.md) |
| 21 | ✅ [Plasma perspective on strong field multiphoton ionization](https://doi.org/10.1103/PhysRevLett.71.1994) — Corkum | 1993 | research | paper | [High-harmonic generation](high-harmonic-generation.md) |
| 22 | ✅ [Attosecond Metrology](https://doi.org/10.1038/35107000) — Hentschel et al. | 2001 | research | experiment | [Attosecond physics and high-harmonic generation](attosecond-physics.md) |
| 23 | ✅ [Observation of a Train of Attosecond Pulses from High Harmonic Generation](https://doi.org/10.1126/science.1059413) — Paul et al. | 2001 | research | paper | [Attosecond physics and high-harmonic generation](attosecond-physics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Stimulated emission (Einstein A and B coefficients)](stimulated-emission.md) | law | 1917 | ★★☆☆☆ | settled | 2 | 2 |
| [Magnetic resonance (molecular-beam resonance, NMR, MRI)](magnetic-resonance.md) | technique | 1938 | ★★★☆☆ | settled | 4 | 5 |
| [Maser and laser](lasers.md) | technique | 1960 | ★★☆☆☆ | settled | 4 | 14 |
| [Cavity quantum electrodynamics](cavity-qed.md) | framework | 1963 | ★★★★☆ | active-research | 3 | 4 |
| [Quantum optics: photons, coherence and photon statistics](quantum-optics-photon-statistics.md) | theory | 1963 | ★★★★☆ | settled | 3 | 8 |
| [Chirped pulse amplification](chirped-pulse-amplification.md) | technique | 1985 | ★★★☆☆ | settled | 1 | 2 |
| [Ultrafast and ultra-intense lasers (chirped pulse amplification)](ultrafast-intense-lasers.md) | technique | 1985 | ★★★☆☆ | settled | 2 | 2 |
| [Optical tweezers and optical dipole traps](optical-tweezers.md) | technique | 1986 | ★★★☆☆ | settled | 3 | 6 |
| [Attosecond physics and high-harmonic generation](attosecond-physics.md) | technique | 1988 | ★★★★☆ | active-research | 3 | 3 |
| [High-harmonic generation](high-harmonic-generation.md) | discovery | 1988 | ★★★★☆ | active-research | 2 | 2 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
