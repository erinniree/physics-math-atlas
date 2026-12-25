# Optics and light

[Atlas index](../../README.md) › [Motion, fields and forces (classical physics)](../README.md) › Optics and light

How light reflects, bends and interferes: from Ibn al-Haytham and Newton to Young's double slit and Fresnel's waves, and on to modern photonics, holography and optical fibres.

19 concepts · 34 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_wave_optics["Wave optics interference and diffraction"]
  c_nonlinear_optics["Nonlinear optics"]
  c_fiber_optics["Optical fibres and fibre communication"]
  c_optical_coherence["Coherence of light and the start of quant…"]
  c_ray_optics_and_refraction["Geometric optics rays, reflection and ref…"]
  c_metamaterials_and_transformation_optics["Metamaterials, negative refraction and tr…"]
  c_plasmonics["Plasmonics and surface plasmons"]
  c_photonic_crystals["Photonic crystals and photonic band gaps"]
  c_holography["Holography"]
  c_newton_theory_of_colour["Newton’s theory of colour and the prism"]
  c_optoelectronics["Optoelectronics LEDs and image sensors"]
  c_diffraction_limit_and_microscopy["The diffraction limit and super-resolutio…"]
  c_fermat_principle["Fermat’s principle of least time"]
  c_huygens_principle["Huygens’ principle Huygens-Fresnel princi…"]
  c_optical_trapping["Optical tweezers and optical trapping"]
  c_polarization_of_light["Polarisation of light"]
  c_speed_of_light["Measuring the speed of light"]
  c_topological_photonics["Topological photonics"]
  c_ultrafast_and_attosecond_optics["Ultrafast optics chirped pulses, frequenc…"]
  c_aharonov_bohm_effect(["Aharonov-Bohm effect"])
  c_atomic_structure(["The quantum atom atomic structure"])
  c_attosecond_physics(["Attosecond physics and high-harmo…"])
  c_band_theory(["Band theory of solids"])
  c_dispersion_and_kramers_kronig(["Dispersion, refractive index and…"])
  c_electromagnetic_spectrum(["The electromagnetic spectrum"])
  c_electromagnetic_waves(["Electromagnetic waves light as an…"])
  c_lasers(["Maser and laser"])
  c_light_scattering(["Scattering of light Rayleigh, Mie…"])
  c_maxwell_equations(["Maxwell’s equations"])
  c_quantum_information(["Quantum information theory"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_diffraction_limit_and_microscopy --> c_metamaterials_and_transformation_optics
  c_diffraction_limit_and_microscopy --> c_plasmonics
  c_fiber_optics --> c_nonlinear_optics
  c_fiber_optics --> c_optoelectronics
  c_holography --> c_optical_coherence
  c_huygens_principle --> c_holography
  c_huygens_principle --> c_wave_optics
  c_metamaterials_and_transformation_optics --> c_plasmonics
  c_newton_theory_of_colour --> c_wave_optics
  c_nonlinear_optics --> c_optical_coherence
  c_nonlinear_optics --> c_ultrafast_and_attosecond_optics
  c_optoelectronics --> c_fiber_optics
  c_photonic_crystals --> c_metamaterials_and_transformation_optics
  c_photonic_crystals --> c_topological_photonics
  c_plasmonics --> c_metamaterials_and_transformation_optics
  c_ray_optics_and_refraction --> c_fermat_principle
  c_ray_optics_and_refraction --> c_fiber_optics
  c_ray_optics_and_refraction --> c_huygens_principle
  c_ray_optics_and_refraction --> c_metamaterials_and_transformation_optics
  c_ray_optics_and_refraction --> c_newton_theory_of_colour
  c_ray_optics_and_refraction --> c_speed_of_light
  c_ultrafast_and_attosecond_optics --> c_optical_coherence
  c_wave_optics --> c_diffraction_limit_and_microscopy
  c_wave_optics --> c_holography
  c_wave_optics --> c_optical_coherence
  c_wave_optics --> c_photonic_crystals
  c_wave_optics --> c_polarization_of_light
  c_aharonov_bohm_effect --> c_topological_photonics
  c_band_theory --> c_optoelectronics
  c_band_theory --> c_photonic_crystals
  c_dispersion_and_kramers_kronig --> c_fiber_optics
  c_dispersion_and_kramers_kronig --> c_nonlinear_optics
  c_electromagnetic_spectrum --> c_optoelectronics
  c_electromagnetic_waves --> c_fiber_optics
  c_electromagnetic_waves --> c_nonlinear_optics
  c_electromagnetic_waves --> c_plasmonics
  c_lasers --> c_fiber_optics
  c_lasers --> c_holography
  c_lasers --> c_nonlinear_optics
  c_lasers --> c_optical_coherence
  c_lasers --> c_optical_trapping
  c_lasers --> c_ultrafast_and_attosecond_optics
  c_light_scattering --> c_fiber_optics
  c_light_scattering --> c_plasmonics
  c_maxwell_equations --> c_metamaterials_and_transformation_optics
  c_maxwell_equations --> c_nonlinear_optics
  c_maxwell_equations --> c_photonic_crystals
  c_newton_theory_of_colour --> c_dispersion_and_kramers_kronig
  c_newton_theory_of_colour --> c_electromagnetic_spectrum
  c_nonlinear_optics --> c_attosecond_physics
  c_nonlinear_optics --> c_quantum_information
  c_optical_coherence --> c_quantum_information
  c_optical_trapping --> c_atomic_structure
  c_polarization_of_light --> c_electromagnetic_waves
  c_quantum_mechanics --> c_optical_coherence
  c_speed_of_light --> c_electromagnetic_waves
  c_wave_optics --> c_electromagnetic_waves
  c_wave_optics --> c_quantum_mechanics
  classDef here fill:#ffebd8,stroke:#ff7f0e
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_diffraction_limit_and_microscopy,c_fermat_principle,c_fiber_optics,c_holography,c_huygens_principle,c_metamaterials_and_transformation_optics,c_newton_theory_of_colour,c_nonlinear_optics,c_optical_coherence,c_optical_trapping,c_optoelectronics,c_photonic_crystals,c_plasmonics,c_polarization_of_light,c_ray_optics_and_refraction,c_speed_of_light,c_topological_photonics,c_ultrafast_and_attosecond_optics,c_wave_optics here
  class c_aharonov_bohm_effect,c_atomic_structure,c_attosecond_physics,c_band_theory,c_dispersion_and_kramers_kronig,c_electromagnetic_spectrum,c_electromagnetic_waves,c_lasers,c_light_scattering,c_maxwell_equations,c_quantum_information,c_quantum_mechanics ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [Opticks: or, A Treatise of the Reflexions, Refractions, Inflexions and Colours of Light](https://archive.org/details/optickstreatise00newta) — Newton | 1704 | intro | historical-text | [Newton's theory of colour and the prism](newton-theory-of-colour.md) |
| 2 | 🔗 [Traité de la lumière (Treatise on Light)](https://archive.org/details/bub_gb_kVxsaYdZaaoC) — Huygens | 1690 | undergrad | historical-text | [Huygens' principle (Huygens-Fresnel principle)](huygens-principle.md) |
| 3 | ⚠️ [Optics (5th ed.)](https://openlibrary.org/works/OL29783W) — Hecht | 2017 | undergrad | textbook | [Geometric optics: rays, reflection and refraction](ray-optics-and-refraction.md), [Fermat's principle of least time](fermat-principle.md), [Measuring the speed of light](speed-of-light.md) |
| 4 | ⚠️ [Fundamentals of Photonics (3rd ed.)](https://openlibrary.org/works/OL14943409W) — Saleh and Teich | 2019 | undergrad | textbook | [Optical fibres and fibre communication](fiber-optics.md), [Optoelectronics: LEDs and image sensors](optoelectronics.md) |
| 5 | [Optical Coherence and Quantum Optics](https://openlibrary.org/works/OL3960978W) — Mandel and Wolf | 1995 | grad | textbook | [Coherence of light and the start of quantum optics](optical-coherence.md) |
| 6 | [Principles of Optics (7th ed.)](https://openlibrary.org/works/OL717864W) — Born and Wolf | 1999 | grad | textbook | [Huygens' principle (Huygens-Fresnel principle)](huygens-principle.md), [Wave optics: interference and diffraction](wave-optics.md), [The diffraction limit and super-resolution microscopy](diffraction-limit-and-microscopy.md) |
| 7 | ⚠️ [Introduction to Fourier Optics (3rd ed.)](https://openlibrary.org/works/OL3008985W) — Goodman | 2005 | grad | textbook | [Holography](holography.md) |
| 8 | Plasmonics: Fundamentals and Applications — Maier | 2007 | grad | textbook | [Plasmonics and surface plasmons](plasmonics.md) |
| 9 | 🔗 [Photonic Crystals: Molding the Flow of Light (2nd ed.)](http://ab-initio.mit.edu/book/) — Joannopoulos et al. | 2008 | grad | textbook | [Photonic crystals and photonic band gaps](photonic-crystals.md) |
| 10 | ⚠️ [Principles of Nano-Optics (2nd ed.)](https://openlibrary.org/works/OL21404599W) — Novotny and Hecht | 2012 | grad | textbook | [Optical tweezers and optical trapping](optical-trapping.md) |
| 11 | ⚠️ [Nonlinear Optics (4th ed.)](https://openlibrary.org/works/OL4079855W) — Boyd | 2020 | grad | textbook | [Nonlinear optics](nonlinear-optics.md) |
| 12 | 🔗 [Kitab al-Manazir (Book of Optics); Latin ed. Opticae Thesaurus (1572)](https://archive.org/details/bub_gb_V27nL0HJd78C) — (Alhazen) | 1021 | research | historical-text | [Geometric optics: rays, reflection and refraction](ray-optics-and-refraction.md) |
| 13 | 🔗 [Synthesis ad refractiones (in Varia Opera Mathematica)](https://archive.org/details/variaoperamathe00ferm) — Fermat | 1662 | research | historical-text | [Fermat's principle of least time](fermat-principle.md) |
| 14 | ✅ [A Letter of Mr. Isaac Newton ... Containing his New Theory about Light and Colors](https://doi.org/10.1098/rstl.1671.0072) — Newton | 1672 | research | paper | [Newton's theory of colour and the prism](newton-theory-of-colour.md) |
| 15 | ✅ [A Demonstration Concerning the Motion of Light](https://doi.org/10.1098/rstl.1677.0024) — Rømer | 1677 | research | historical-text | [Measuring the speed of light](speed-of-light.md) |
| 16 | ✅ [Experiments and Calculations Relative to Physical Optics (Bakerian Lecture)](https://doi.org/10.1098/rstl.1804.0001) — Young | 1804 | research | paper | [Wave optics: interference and diffraction](wave-optics.md) |
| 17 | 🔗 [Oeuvres complètes d'Augustin Fresnel (incl. Mémoire sur la diffraction de la lumière, 1818)](https://archive.org/details/oeuvrescomplte02fresuoft) — Fresnel | 1866 | research | historical-text | [Polarisation of light](polarization-of-light.md) |
| 18 | ✅ [Beiträge zur Theorie des Mikroskops und der mikroskopischen Wahrnehmung](https://doi.org/10.1007/BF02956173) — Abbe | 1873 | research | paper | [The diffraction limit and super-resolution microscopy](diffraction-limit-and-microscopy.md) |
| 19 | ✅ [A New Microscopic Principle](https://doi.org/10.1038/161777a0) — Gabor | 1948 | research | paper | [Holography](holography.md) |
| 20 | ✅ [Plasma Losses by Fast Electrons in Thin Films](https://doi.org/10.1103/PhysRev.106.874) — Ritchie | 1957 | research | paper | [Plasmonics and surface plasmons](plasmonics.md) |
| 21 | ✅ [Generation of Optical Harmonics](https://doi.org/10.1103/PhysRevLett.7.118) — Franken et al. | 1961 | research | paper | [Nonlinear optics](nonlinear-optics.md) |
| 22 | ✅ [The Quantum Theory of Optical Coherence](https://doi.org/10.1103/PhysRev.130.2529) — Glauber | 1963 | research | paper | [Coherence of light and the start of quantum optics](optical-coherence.md) |
| 23 | ✅ [Dielectric-Fibre Surface Waveguides for Optical Frequencies](https://doi.org/10.1049/piee.1966.0189) — Kao and Hockham | 1966 | research | paper | [Optical fibres and fibre communication](fiber-optics.md) |
| 24 | ✅ [Charge Coupled Semiconductor Devices](https://doi.org/10.1002/j.1538-7305.1970.tb01790.x) — Boyle and Smith | 1970 | research | paper | [Optoelectronics: LEDs and image sensors](optoelectronics.md) |
| 25 | ✅ [Compression of Amplified Chirped Optical Pulses](https://doi.org/10.1016/0030-4018%2885%2990151-8) — Strickland and Mourou | 1985 | research | paper | [Ultrafast optics: chirped pulses, frequency combs and attosecond light](ultrafast-and-attosecond-optics.md) |
| 26 | ✅ [Observation of a single-beam gradient force optical trap for dielectric particles](https://doi.org/10.1364/OL.11.000288) — Ashkin et al. | 1986 | research | paper | [Optical tweezers and optical trapping](optical-trapping.md) |
| 27 | ✅ [Inhibited Spontaneous Emission in Solid-State Physics and Electronics](https://doi.org/10.1103/PhysRevLett.58.2059) — Yablonovitch | 1987 | research | paper | [Photonic crystals and photonic band gaps](photonic-crystals.md) |
| 28 | ✅ [Breaking the Diffraction Resolution Limit by Stimulated Emission: Stimulated-Emission-Depletion Fluorescence Microscopy](https://doi.org/10.1364/OL.19.000780) — Hell and Wichmann | 1994 | research | paper | [The diffraction limit and super-resolution microscopy](diffraction-limit-and-microscopy.md) |
| 29 | ✅ [Negative Refraction Makes a Perfect Lens](https://doi.org/10.1103/PhysRevLett.85.3966) — Pendry | 2000 | research | paper | [Metamaterials, negative refraction and transformation optics](metamaterials-and-transformation-optics.md) |
| 30 | ✅ [Observation of a Train of Attosecond Pulses from High Harmonic Generation](https://doi.org/10.1126/science.1059413) — Paul et al. | 2001 | research | paper | [Ultrafast optics: chirped pulses, frequency combs and attosecond light](ultrafast-and-attosecond-optics.md) |
| 31 | ✅ [Controlling Electromagnetic Fields](https://doi.org/10.1126/science.1125907) — Pendry et al. | 2006 | research | paper | [Metamaterials, negative refraction and transformation optics](metamaterials-and-transformation-optics.md) |
| 32 | ✅ [Possible Realization of Directional Optical Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry](https://doi.org/10.1103/PhysRevLett.100.013904) — Haldane and Raghu | 2008 | research | paper | [Topological photonics](topological-photonics.md) |
| 33 | ✅ [Topological Photonics](https://doi.org/10.1103/RevModPhys.91.015006) — Ozawa et al. | 2019 | research | survey | [Topological photonics](topological-photonics.md) |
| 34 | ✅ [Optical frequency metrology](https://doi.org/10.1038/416233a) — Udem et al. | 2002 | survey | paper | [Ultrafast optics: chirped pulses, frequency combs and attosecond light](ultrafast-and-attosecond-optics.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Geometric optics: rays, reflection and refraction](ray-optics-and-refraction.md) | law | 1021 | ★☆☆☆☆ | settled | 2 | 11 |
| [Fermat's principle of least time](fermat-principle.md) | law | 1662 | ★★☆☆☆ | settled | 2 | 3 |
| [Newton's theory of colour and the prism](newton-theory-of-colour.md) | discovery | 1672 | ★☆☆☆☆ | settled | 2 | 7 |
| [Measuring the speed of light](speed-of-light.md) | experiment | 1676 | ★☆☆☆☆ | settled | 2 | 3 |
| [Huygens' principle (Huygens-Fresnel principle)](huygens-principle.md) | law | 1690 | ★★☆☆☆ | settled | 2 | 4 |
| [Wave optics: interference and diffraction](wave-optics.md) | theory | 1804 | ★★☆☆☆ | settled | 3 | 21 |
| [Polarisation of light](polarization-of-light.md) | discovery | 1808 | ★★☆☆☆ | settled | 2 | 8 |
| [The diffraction limit and super-resolution microscopy](diffraction-limit-and-microscopy.md) | law | 1873 | ★★★☆☆ | active-research | 3 | 5 |
| [Holography](holography.md) | technique | 1948 | ★★★☆☆ | settled | 2 | 4 |
| [Plasmonics and surface plasmons](plasmonics.md) | structure | 1957 | ★★★★☆ | active-research | 2 | 5 |
| [Nonlinear optics](nonlinear-optics.md) | theory | 1961 | ★★★★☆ | settled | 2 | 7 |
| [Coherence of light and the start of quantum optics](optical-coherence.md) | theory | 1963 | ★★★★☆ | settled | 2 | 3 |
| [Optical fibres and fibre communication](fiber-optics.md) | technique | 1966 | ★★☆☆☆ | settled | 2 | 5 |
| [Optoelectronics: LEDs and image sensors](optoelectronics.md) | technique | 1970 | ★★★☆☆ | settled | 2 | 2 |
| [Ultrafast optics: chirped pulses, frequency combs and attosecond light](ultrafast-and-attosecond-optics.md) | technique | 1985 | ★★★★☆ | active-research | 3 | 6 |
| [Optical tweezers and optical trapping](optical-trapping.md) | technique | 1986 | ★★★☆☆ | settled | 2 | 2 |
| [Photonic crystals and photonic band gaps](photonic-crystals.md) | structure | 1987 | ★★★★☆ | active-research | 2 | 2 |
| [Metamaterials, negative refraction and transformation optics](metamaterials-and-transformation-optics.md) | structure | 2000 | ★★★★☆ | active-research | 2 | 4 |
| [Topological photonics](topological-photonics.md) | discovery | 2008 | ★★★★★ | active-research | 2 | 5 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
