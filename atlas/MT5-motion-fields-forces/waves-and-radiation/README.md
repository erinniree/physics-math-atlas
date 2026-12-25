# Waves and radiation

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › Waves and radiation

Electromagnetic waves, radiation from moving charges, Hertz's radio waves and the failed search for the ether that set the stage for relativity.

9 concepts · 15 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_electromagnetic_waves["Electromagnetic waves light as an electro…"]
  c_radiation_from_accelerated_charges["Radiation from accelerating charges and a…"]
  c_dispersion_and_kramers_kronig["Dispersion, refractive index and the Kram…"]
  c_wave_motion_and_the_wave_equation["Wave motion and the wave equation"]
  c_electromagnetic_spectrum["The electromagnetic spectrum"]
  c_light_scattering["Scattering of light Rayleigh, Mie and Ram…"]
  c_radiation_pressure["Radiation pressure and the momentum of li…"]
  c_radiation_reaction["Radiation reaction and the self-force pro…"]
  c_cherenkov_radiation["Cherenkov radiation"]
  c_atomic_structure(["The quantum atom atomic structure"])
  c_blackbody_radiation(["Blackbody radiation and Planck’s…"])
  c_calculus(["Calculus differential and integral"])
  c_complex_analysis(["Complex analysis holomorphic func…"])
  c_fiber_optics(["Optical fibres and fibre communic…"])
  c_maxwell_equations(["Maxwell’s equations"])
  c_newton_theory_of_colour(["Newton’s theory of colour and the…"])
  c_nonlinear_optics(["Nonlinear optics"])
  c_plasmonics(["Plasmonics and surface plasmons"])
  c_poynting_theorem(["Poynting’s theorem energy and mom…"])
  c_quantum_electrodynamics(["Quantum electrodynamics"])
  c_wave_optics(["Wave optics interference and diff…"])
  c_dispersion_and_kramers_kronig --> c_cherenkov_radiation
  c_electromagnetic_waves --> c_dispersion_and_kramers_kronig
  c_electromagnetic_waves --> c_electromagnetic_spectrum
  c_electromagnetic_waves --> c_light_scattering
  c_electromagnetic_waves --> c_radiation_from_accelerated_charges
  c_electromagnetic_waves --> c_radiation_pressure
  c_radiation_from_accelerated_charges --> c_cherenkov_radiation
  c_radiation_from_accelerated_charges --> c_light_scattering
  c_radiation_from_accelerated_charges --> c_radiation_reaction
  c_wave_motion_and_the_wave_equation --> c_electromagnetic_waves
  c_calculus --> c_wave_motion_and_the_wave_equation
  c_complex_analysis --> c_dispersion_and_kramers_kronig
  c_dispersion_and_kramers_kronig --> c_fiber_optics
  c_dispersion_and_kramers_kronig --> c_nonlinear_optics
  c_electromagnetic_spectrum --> c_atomic_structure
  c_electromagnetic_waves --> c_blackbody_radiation
  c_electromagnetic_waves --> c_fiber_optics
  c_electromagnetic_waves --> c_nonlinear_optics
  c_electromagnetic_waves --> c_plasmonics
  c_electromagnetic_waves --> c_quantum_electrodynamics
  c_light_scattering --> c_fiber_optics
  c_light_scattering --> c_plasmonics
  c_maxwell_equations --> c_electromagnetic_waves
  c_maxwell_equations --> c_radiation_from_accelerated_charges
  c_newton_theory_of_colour --> c_dispersion_and_kramers_kronig
  c_newton_theory_of_colour --> c_electromagnetic_spectrum
  c_poynting_theorem --> c_radiation_from_accelerated_charges
  c_poynting_theorem --> c_radiation_pressure
  c_radiation_from_accelerated_charges --> c_atomic_structure
  c_radiation_reaction --> c_quantum_electrodynamics
  c_wave_motion_and_the_wave_equation --> c_wave_optics
  c_wave_optics --> c_electromagnetic_waves
  classDef here fill:#ffebd8,stroke:#ff7f0e
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_cherenkov_radiation,c_dispersion_and_kramers_kronig,c_electromagnetic_spectrum,c_electromagnetic_waves,c_light_scattering,c_radiation_from_accelerated_charges,c_radiation_pressure,c_radiation_reaction,c_wave_motion_and_the_wave_equation here
  class c_atomic_structure,c_blackbody_radiation,c_calculus,c_complex_analysis,c_fiber_optics,c_maxwell_equations,c_newton_theory_of_colour,c_nonlinear_optics,c_plasmonics,c_poynting_theorem,c_quantum_electrodynamics,c_wave_optics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [8.03SC Physics III: Vibrations and Waves](https://ocw.mit.edu/courses/8-03sc-physics-iii-vibrations-and-waves-fall-2016/) — Physics | 2016 | undergrad | course | [Wave motion and the wave equation](wave-motion-and-the-wave-equation.md) |
| 2 | ⚠️ [Introduction to Electrodynamics (4th ed.)](https://openlibrary.org/works/OL1999763W) — Griffiths | 2017 | undergrad | textbook | [Electromagnetic waves: light as an electromagnetic wave](electromagnetic-waves.md), [Radiation from accelerating charges and antennas](radiation-from-accelerated-charges.md) |
| 3 | ⚠️ [Optics (5th ed.)](https://openlibrary.org/works/OL29783W) — Hecht | 2017 | undergrad | textbook | [The electromagnetic spectrum](electromagnetic-spectrum.md) |
| 4 | 🔗 [Recherches sur la courbe que forme une corde tendue mise en vibration](https://webusers.imj-prg.fr/~david.aubin/cours/Textes/Dalembert-HAB-1747-cordes-vibrantes.pdf) — d'Alembert | 1747 | grad | paper | [Wave motion and the wave equation](wave-motion-and-the-wave-equation.md) |
| 5 | [Classical Electrodynamics (3rd ed.)](https://openlibrary.org/works/OL2743722W) — Jackson | 1999 | grad | textbook | [Scattering of light (Rayleigh, Mie and Raman)](light-scattering.md), [Radiation from accelerating charges and antennas](radiation-from-accelerated-charges.md), [Radiation reaction and the self-force problem](radiation-reaction.md) |
| 6 | ✅ [A Dynamical Theory of the Electromagnetic Field](https://doi.org/10.1098/rstl.1865.0008) — Maxwell | 1865 | research | paper | [Electromagnetic waves: light as an electromagnetic wave](electromagnetic-waves.md) |
| 7 | ✅ [On the Light from the Sky, its Polarization and Colour](https://doi.org/10.1080/14786447108640452) — Strutt | 1871 | research | paper | [Scattering of light (Rayleigh, Mie and Raman)](light-scattering.md) |
| 8 | ✅ [A Treatise on Electricity and Magnetism](https://archive.org/details/electricandmagne01maxwrich) — Maxwell | 1873 | research | historical-text | [Radiation pressure and the momentum of light](radiation-pressure.md) |
| 9 | ✅ [Electric Waves: Being Researches on the Propagation of Electric Action with Finite Velocity through Space](https://archive.org/details/electricwavesbe00hertgoog) — Hertz | 1893 | research | book | [Electromagnetic waves: light as an electromagnetic wave](electromagnetic-waves.md) |
| 10 | ✅ [On a New Kind of Rays](https://doi.org/10.1038/053274b0) — Röntgen | 1896 | research | paper | [The electromagnetic spectrum](electromagnetic-spectrum.md) |
| 11 | ✅ [A Dynamical Theory of the Electric and Luminiferous Medium, Part III](https://doi.org/10.1098/rsta.1897.0020) — Larmor | 1897 | research | paper | [Radiation from accelerating charges and antennas](radiation-from-accelerated-charges.md) |
| 12 | ✅ [Untersuchungen über die Druckkräfte des Lichtes](https://doi.org/10.1002/andp.19013111102) — Lebedev | 1901 | research | experiment | [Radiation pressure and the momentum of light](radiation-pressure.md) |
| 13 | ✅ [On the Theory of Dispersion of X-Rays](https://doi.org/10.1364/JOSA.12.000547) — Kronig | 1926 | research | paper | [Dispersion, refractive index and the Kramers-Kronig relations](dispersion-and-kramers-kronig.md) |
| 14 | ✅ [Visible Radiation Produced by Electrons Moving in a Medium with Velocities Exceeding that of Light](https://doi.org/10.1103/PhysRev.52.378) — Cherenkov | 1937 | research | paper | [Cherenkov radiation](cherenkov-radiation.md) |
| 15 | ✅ [Classical Theory of Radiating Electrons](https://doi.org/10.1098/rspa.1938.0124) — Dirac | 1938 | research | paper | [Radiation reaction and the self-force problem](radiation-reaction.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Wave motion and the wave equation](wave-motion-and-the-wave-equation.md) | law | 1747 | ★★☆☆☆ | settled | 2 | 3 |
| [The electromagnetic spectrum](electromagnetic-spectrum.md) | discovery | 1800 | ★☆☆☆☆ | settled | 2 | 3 |
| [Electromagnetic waves: light as an electromagnetic wave](electromagnetic-waves.md) | discovery | 1865 | ★★☆☆☆ | settled | 3 | 16 |
| [Scattering of light (Rayleigh, Mie and Raman)](light-scattering.md) | law | 1871 | ★★☆☆☆ | settled | 2 | 7 |
| [Radiation pressure and the momentum of light](radiation-pressure.md) | law | 1873 | ★★☆☆☆ | settled | 2 | 4 |
| [Radiation from accelerating charges and antennas](radiation-from-accelerated-charges.md) | law | 1897 | ★★★☆☆ | settled | 3 | 9 |
| [Radiation reaction and the self-force problem](radiation-reaction.md) | problem | 1902 | ★★★★☆ | active-research | 2 | 4 |
| [Dispersion, refractive index and the Kramers-Kronig relations](dispersion-and-kramers-kronig.md) | theorem | 1926 | ★★★★☆ | settled | 2 | 5 |
| [Cherenkov radiation](cherenkov-radiation.md) | discovery | 1934 | ★★★☆☆ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
