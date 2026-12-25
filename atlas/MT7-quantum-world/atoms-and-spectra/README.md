# Atoms and their light

[Atlas index](../../README.md) › [The quantum world](../README.md) › Atoms and their light

From the idea of atoms to the electron, the nucleus and the patterns of light (spectra) that atoms emit, the fingerprints that led to quantum theory.

15 concepts · 22 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_atomic_structure["The quantum atom atomic structure"]
  c_electron_discovery["Discovery of the electron"]
  c_pauli_exclusion_periodic_table["Pauli exclusion principle and the shell s…"]
  c_nuclear_atom["The nuclear atom Rutherford scattering"]
  c_spectroscopy["Spectroscopy and spectral lines"]
  c_electron_spin["Electron spin"]
  c_hydrogen_spectrum["The hydrogen spectrum and the Rydberg for…"]
  c_fine_structure_and_spin_orbit["Fine structure and spin-orbit coupling"]
  c_lamb_shift["Lamb shift"]
  c_many_electron_atoms["Many-electron atoms and the self-consiste…"]
  c_atomic_number["Atomic number and Moseley’s law"]
  c_atomic_theory_dalton["Dalton’s atomic theory"]
  c_chemical_bond_molecules["The quantum chemical bond and molecules"]
  c_stern_gerlach_experiment["Stern-Gerlach experiment"]
  c_zeeman_effect["Zeeman effect"]
  c_atomic_clock(["Atomic clocks caesium and optical"])
  c_atomic_hypothesis_confirmed(["Experimental proof that atoms exi…"])
  c_band_theory(["Band theory of solids"])
  c_bohr_model(["Bohr model of the atom"])
  c_lorentz_electron_theory(["Lorentz force and electron theory…"])
  c_magnetic_resonance(["Magnetic resonance molecular-beam…"])
  c_nuclear_physics(["Nuclear physics the atomic nucleus"])
  c_nuclear_shell_model(["Nuclear shell model and magic num…"])
  c_precision_tests_qed(["Precision tests of fundamental ph…"])
  c_quantum_mechanics(["Quantum mechanics"])
  c_schrodinger_equation(["Schrödinger equation"])
  c_x_rays_and_radioactivity_discovery(["Discovery of X-rays and radioacti…"])
  c_atomic_number --> c_pauli_exclusion_periodic_table
  c_atomic_structure --> c_chemical_bond_molecules
  c_atomic_structure --> c_many_electron_atoms
  c_atomic_theory_dalton --> c_atomic_structure
  c_atomic_theory_dalton --> c_electron_discovery
  c_atomic_theory_dalton --> c_spectroscopy
  c_chemical_bond_molecules --> c_spectroscopy
  c_electron_discovery --> c_atomic_structure
  c_electron_discovery --> c_nuclear_atom
  c_electron_spin --> c_fine_structure_and_spin_orbit
  c_electron_spin --> c_pauli_exclusion_periodic_table
  c_fine_structure_and_spin_orbit --> c_lamb_shift
  c_hydrogen_spectrum --> c_fine_structure_and_spin_orbit
  c_hydrogen_spectrum --> c_lamb_shift
  c_many_electron_atoms --> c_chemical_bond_molecules
  c_nuclear_atom --> c_atomic_number
  c_nuclear_atom --> c_atomic_structure
  c_pauli_exclusion_periodic_table --> c_chemical_bond_molecules
  c_pauli_exclusion_periodic_table --> c_many_electron_atoms
  c_spectroscopy --> c_atomic_structure
  c_spectroscopy --> c_hydrogen_spectrum
  c_spectroscopy --> c_zeeman_effect
  c_stern_gerlach_experiment --> c_electron_spin
  c_zeeman_effect --> c_electron_spin
  c_atomic_hypothesis_confirmed --> c_atomic_structure
  c_atomic_number --> c_nuclear_physics
  c_atomic_structure --> c_atomic_clock
  c_atomic_theory_dalton --> c_x_rays_and_radioactivity_discovery
  c_bohr_model --> c_atomic_number
  c_bohr_model --> c_atomic_structure
  c_bohr_model --> c_stern_gerlach_experiment
  c_electron_discovery --> c_band_theory
  c_electron_discovery --> c_lorentz_electron_theory
  c_electron_discovery --> c_quantum_mechanics
  c_electron_spin --> c_magnetic_resonance
  c_fine_structure_and_spin_orbit --> c_nuclear_shell_model
  c_hydrogen_spectrum --> c_bohr_model
  c_hydrogen_spectrum --> c_schrodinger_equation
  c_lamb_shift --> c_precision_tests_qed
  c_lorentz_electron_theory --> c_electron_discovery
  c_many_electron_atoms --> c_band_theory
  c_nuclear_atom --> c_bohr_model
  c_nuclear_atom --> c_nuclear_physics
  c_pauli_exclusion_periodic_table --> c_band_theory
  c_pauli_exclusion_periodic_table --> c_nuclear_shell_model
  c_quantum_mechanics --> c_atomic_structure
  c_quantum_mechanics --> c_electron_spin
  c_quantum_mechanics --> c_pauli_exclusion_periodic_table
  c_schrodinger_equation --> c_atomic_structure
  c_schrodinger_equation --> c_many_electron_atoms
  c_spectroscopy --> c_precision_tests_qed
  c_stern_gerlach_experiment --> c_magnetic_resonance
  c_x_rays_and_radioactivity_discovery --> c_nuclear_atom
  classDef here fill:#daf5f7,stroke:#17becf
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_atomic_number,c_atomic_structure,c_atomic_theory_dalton,c_chemical_bond_molecules,c_electron_discovery,c_electron_spin,c_fine_structure_and_spin_orbit,c_hydrogen_spectrum,c_lamb_shift,c_many_electron_atoms,c_nuclear_atom,c_pauli_exclusion_periodic_table,c_spectroscopy,c_stern_gerlach_experiment,c_zeeman_effect here
  class c_atomic_clock,c_atomic_hypothesis_confirmed,c_band_theory,c_bohr_model,c_lorentz_electron_theory,c_magnetic_resonance,c_nuclear_physics,c_nuclear_shell_model,c_precision_tests_qed,c_quantum_mechanics,c_schrodinger_equation,c_x_rays_and_radioactivity_discovery ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | The Discovery of Subatomic Particles — Weinberg | 1983 | popular | popular-book | [Dalton's atomic theory](atomic-theory-dalton.md), [Discovery of the electron](electron-discovery.md) |
| 2 | Physics of Atoms and Molecules (2nd edition) — Bransden and Joachain | 2003 | undergrad | textbook | [The quantum atom (atomic structure)](atomic-structure.md), [Pauli exclusion principle and the shell structure of atoms](pauli-exclusion-periodic-table.md), [The quantum chemical bond and molecules](chemical-bond-molecules.md) |
| 3 | ✅ Atomic Physics — Foot | 2005 | undergrad | textbook | [Spectroscopy and spectral lines](spectroscopy.md), [The hydrogen spectrum and the Rydberg formula](hydrogen-spectrum.md), [Zeeman effect](zeeman-effect.md) |
| 4 | ✅ [Wechselwirkung neutraler Atome und homoopolare Bindung nach der Quantenmechanik](https://doi.org/10.1007/BF01397394) — Heitler and London | 1927 | grad | paper | [The quantum chemical bond and molecules](chemical-bond-molecules.md) |
| 5 | ✅ [A New System of Chemical Philosophy](https://archive.org/details/newsystemofchemi01dalt) — Dalton | 1808 | research | historical-text | [Dalton's atomic theory](atomic-theory-dalton.md) |
| 6 | ✅ [Chemische Analyse durch Spectralbeobachtungen](https://doi.org/10.1002/andp.18601860602) — Kirchhoff and Bunsen | 1860 | research | paper | [Spectroscopy and spectral lines](spectroscopy.md) |
| 7 | ✅ [Notiz über die Spectrallinien des Wasserstoffs](https://doi.org/10.1002/andp.18852610506) — Balmer | 1885 | research | paper | [The hydrogen spectrum and the Rydberg formula](hydrogen-spectrum.md) |
| 8 | ✅ [Cathode Rays](https://doi.org/10.1080/14786449708621070) — Thomson | 1897 | research | paper | [Discovery of the electron](electron-discovery.md) |
| 9 | ✅ [The Effect of Magnetisation on the Nature of Light Emitted by a Substance](https://doi.org/10.1038/055347a0) — Zeeman | 1897 | research | paper | [Zeeman effect](zeeman-effect.md) |
| 10 | ✅ [On a diffuse reflection of the α-particles](https://doi.org/10.1098/rspa.1909.0054) — Geiger and Marsden | 1909 | research | paper | [The nuclear atom (Rutherford scattering)](nuclear-atom.md) |
| 11 | ✅ [The scattering of alpha and beta particles by matter and the structure of the atom](https://doi.org/10.1080/14786440508637080) — Rutherford | 1911 | research | paper | [The nuclear atom (Rutherford scattering)](nuclear-atom.md) |
| 12 | ✅ [On the Elementary Electrical Charge and the Avogadro Constant](https://doi.org/10.1103/PhysRev.2.109) — Millikan | 1913 | research | experiment | [Discovery of the electron](electron-discovery.md) |
| 13 | ✅ [On the constitution of atoms and molecules (Part I)](https://doi.org/10.1080/14786441308634955) — Bohr | 1913 | research | paper | [The hydrogen spectrum and the Rydberg formula](hydrogen-spectrum.md), [The quantum atom (atomic structure)](atomic-structure.md) |
| 14 | ✅ [The high-frequency spectra of the elements](https://doi.org/10.1080/14786441308635052) — Moseley | 1913 | research | paper | [Atomic number and Moseley's law](atomic-number.md) |
| 15 | ✅ [Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld](https://doi.org/10.1007/BF01326983) — Gerlach and Stern | 1922 | research | paper | [Stern-Gerlach experiment](stern-gerlach-experiment.md), [Electron spin](electron-spin.md) |
| 16 | ✅ [Ersetzung der Hypothese vom unmechanischen Zwang durch eine Forderung bezüglich des inneren Verhaltens jedes einzelnen Elektrons](https://doi.org/10.1007/BF01558878) — Uhlenbeck and Goudsmit | 1925 | research | paper | [Electron spin](electron-spin.md) |
| 17 | ✅ [Über den Zusammenhang des Abschlusses der Elektronengruppen im Atom mit der Komplexstruktur der Spektren](https://doi.org/10.1007/BF02980631) — Pauli | 1925 | research | paper | [Pauli exclusion principle and the shell structure of atoms](pauli-exclusion-periodic-table.md) |
| 18 | ✅ [Zur Quantentheorie der Molekeln](https://doi.org/10.1002/andp.19273892002) — Born and Oppenheimer | 1927 | research | paper | [The quantum chemical bond and molecules](chemical-bond-molecules.md) |
| 19 | ✅ [The Wave Mechanics of an Atom with a Non-Coulomb Central Field. Part I. Theory and Methods](https://doi.org/10.1017/S0305004100011919) — Hartree | 1928 | research | paper | [Many-electron atoms and the self-consistent field](many-electron-atoms.md) |
| 20 | ✅ [The quantum theory of the electron](https://doi.org/10.1098/rspa.1928.0023) — Dirac | 1928 | research | paper | [Fine structure and spin-orbit coupling](fine-structure-and-spin-orbit.md) |
| 21 | ✅ [Fine Structure of the Hydrogen Atom by a Microwave Method](https://doi.org/10.1103/PhysRev.72.241) — Lamb and Retherford | 1947 | research | experiment | [Lamb shift](lamb-shift.md) |
| 22 | ✅ [The Electromagnetic Shift of Energy Levels](https://doi.org/10.1103/PhysRev.72.339) — Bethe | 1947 | research | paper | [Lamb shift](lamb-shift.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Dalton's atomic theory](atomic-theory-dalton.md) | theory | 1808 | ★☆☆☆☆ | settled | 2 | 1 |
| [Spectroscopy and spectral lines](spectroscopy.md) | technique | 1860 | ★☆☆☆☆ | settled | 2 | 4 |
| [The hydrogen spectrum and the Rydberg formula](hydrogen-spectrum.md) | law | 1885 | ★★☆☆☆ | settled | 3 | 5 |
| [Discovery of the electron](electron-discovery.md) | discovery | 1897 | ★★☆☆☆ | settled | 3 | 3 |
| [Zeeman effect](zeeman-effect.md) | discovery | 1897 | ★★☆☆☆ | settled | 2 | 2 |
| [The nuclear atom (Rutherford scattering)](nuclear-atom.md) | discovery | 1911 | ★☆☆☆☆ | settled | 2 | 5 |
| [Atomic number and Moseley's law](atomic-number.md) | law | 1913 | ★★☆☆☆ | settled | 1 | 2 |
| [The quantum atom (atomic structure)](atomic-structure.md) | theory | 1913 | ★★☆☆☆ | settled | 3 | 16 |
| [Stern-Gerlach experiment](stern-gerlach-experiment.md) | experiment | 1922 | ★★☆☆☆ | settled | 1 | 2 |
| [Electron spin](electron-spin.md) | discovery | 1925 | ★★☆☆☆ | settled | 3 | 2 |
| [Pauli exclusion principle and the shell structure of atoms](pauli-exclusion-periodic-table.md) | law | 1925 | ★★☆☆☆ | settled | 2 | 2 |
| [The quantum chemical bond and molecules](chemical-bond-molecules.md) | theory | 1927 | ★★★☆☆ | settled | 3 | 1 |
| [Fine structure and spin-orbit coupling](fine-structure-and-spin-orbit.md) | law | 1928 | ★★★☆☆ | settled | 2 | 3 |
| [Many-electron atoms and the self-consistent field](many-electron-atoms.md) | technique | 1928 | ★★★☆☆ | settled | 2 | 4 |
| [Lamb shift](lamb-shift.md) | discovery | 1947 | ★★★☆☆ | settled | 2 | 3 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
