# Mathematical modelling

[Atlas index](../../README.md) › [Change and continuity](../README.md) › Mathematical modelling

Turning real problems in biology, engineering, control and learning into equations: predator and prey cycles, epidemics, pattern formation, feedback control and the mathematics behind neural networks.

13 concepts · 22 MUST works

## How the ideas connect

An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other topics.

```mermaid
flowchart LR
  c_data_driven_dynamics["Data-driven dynamics embedding, DMD, SIND…"]
  c_mathematical_modelling_method["Mathematical modelling how to build and j…"]
  c_numerical_weather_prediction["Numerical weather prediction"]
  c_network_models["Network models small worlds and scale-fre…"]
  c_kalman_filter["Kalman filter"]
  c_backpropagation["Backpropagation and gradient-based learni…"]
  c_dimensional_analysis["Dimensional analysis and scaling"]
  c_lotka_volterra["Lotka-Volterra predator-prey model"]
  c_sir_epidemic_model["SIR epidemic model and the reproduction n…"]
  c_turing_patterns["Turing patterns reaction-diffusion morpho…"]
  c_universal_approximation["Universal approximation theorem"]
  c_feedback_control["Feedback and optimal control theory"]
  c_hodgkin_huxley["Hodgkin-Huxley model of the nerve impulse"]
  c_bifurcation_theory(["Bifurcation theory"])
  c_calculus(["Calculus differential and integral"])
  c_chaos(["Deterministic chaos and the butte…"])
  c_compressed_sensing_randomized_numerics(["Compressed sensing and randomized…"])
  c_dynamical_systems(["Dynamical systems"])
  c_fluid_dynamics(["Fluid dynamics"])
  c_linear_algebra(["Linear algebra"])
  c_ordinary_differential_equations(["Ordinary differential equations O…"])
  c_phase_space_qualitative_theory(["Qualitative theory of differentia…"])
  c_probability_theory(["Probability theory on Kolmogorov’…"])
  c_scientific_computing(["Scientific computing and computer…"])
  c_synchronization(["Synchronization of coupled oscill…"])
  c_backpropagation --> c_data_driven_dynamics
  c_backpropagation --> c_universal_approximation
  c_data_driven_dynamics --> c_numerical_weather_prediction
  c_feedback_control --> c_kalman_filter
  c_kalman_filter --> c_data_driven_dynamics
  c_kalman_filter --> c_numerical_weather_prediction
  c_mathematical_modelling_method --> c_dimensional_analysis
  c_mathematical_modelling_method --> c_lotka_volterra
  c_mathematical_modelling_method --> c_sir_epidemic_model
  c_mathematical_modelling_method --> c_turing_patterns
  c_network_models --> c_sir_epidemic_model
  c_sir_epidemic_model --> c_network_models
  c_turing_patterns --> c_mathematical_modelling_method
  c_universal_approximation --> c_data_driven_dynamics
  c_bifurcation_theory --> c_turing_patterns
  c_calculus --> c_backpropagation
  c_calculus --> c_dimensional_analysis
  c_calculus --> c_mathematical_modelling_method
  c_chaos --> c_numerical_weather_prediction
  c_compressed_sensing_randomized_numerics --> c_data_driven_dynamics
  c_dimensional_analysis --> c_fluid_dynamics
  c_dynamical_systems --> c_data_driven_dynamics
  c_fluid_dynamics --> c_numerical_weather_prediction
  c_hodgkin_huxley --> c_synchronization
  c_linear_algebra --> c_backpropagation
  c_linear_algebra --> c_kalman_filter
  c_lotka_volterra --> c_phase_space_qualitative_theory
  c_network_models --> c_synchronization
  c_numerical_weather_prediction --> c_chaos
  c_ordinary_differential_equations --> c_feedback_control
  c_ordinary_differential_equations --> c_hodgkin_huxley
  c_ordinary_differential_equations --> c_lotka_volterra
  c_ordinary_differential_equations --> c_mathematical_modelling_method
  c_ordinary_differential_equations --> c_sir_epidemic_model
  c_phase_space_qualitative_theory --> c_hodgkin_huxley
  c_probability_theory --> c_kalman_filter
  c_probability_theory --> c_network_models
  c_scientific_computing --> c_data_driven_dynamics
  c_scientific_computing --> c_numerical_weather_prediction
  c_synchronization --> c_network_models
  classDef here fill:#f8dcdd,stroke:#d62728
  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3
  class c_backpropagation,c_data_driven_dynamics,c_dimensional_analysis,c_feedback_control,c_hodgkin_huxley,c_kalman_filter,c_lotka_volterra,c_mathematical_modelling_method,c_network_models,c_numerical_weather_prediction,c_sir_epidemic_model,c_turing_patterns,c_universal_approximation here
  class c_bifurcation_theory,c_calculus,c_chaos,c_compressed_sensing_randomized_numerics,c_dynamical_systems,c_fluid_dynamics,c_linear_algebra,c_ordinary_differential_equations,c_phase_space_qualitative_theory,c_probability_theory,c_scientific_computing,c_synchronization ext
```

## Start here: the MUST reading path

Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.

| # | Work | Year | Level | Type | For |
|---|---|---|---|---|---|
| 1 | ✅ [The unreasonable effectiveness of mathematics in the natural sciences](https://doi.org/10.1002/cpa.3160130102) — Wigner | 1960 | popular | paper | [Mathematical modelling (how to build and judge models)](mathematical-modelling-method.md) |
| 2 | ✅ [Fluctuations in the Abundance of a Species considered Mathematically](https://doi.org/10.1038/118558a0) — Volterra | 1926 | intro | paper | [Lotka-Volterra predator-prey model](lotka-volterra.md) |
| 3 | ✅ [Neural Networks (video series)](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) — Sanderson | 2017 | intro | video | [Backpropagation and gradient-based learning](backpropagation.md) |
| 4 | ✅ [On Physically Similar Systems; Illustrations of the Use of Dimensional Equations](https://doi.org/10.1103/PhysRev.4.345) — Buckingham | 1914 | undergrad | paper | [Dimensional analysis and scaling](dimensional-analysis.md) |
| 5 | ✅ [A contribution to the mathematical theory of epidemics](https://doi.org/10.1098/rspa.1927.0118) — Kermack and McKendrick | 1927 | undergrad | paper | [SIR epidemic model and the reproduction number](sir-epidemic-model.md) |
| 6 | ✅ [Mathematics Applied to Deterministic Problems in the Natural Sciences](https://doi.org/10.1137/1.9781611971347) — Lin and Segel | 1974 | undergrad | textbook | [Dimensional analysis and scaling](dimensional-analysis.md), [Mathematical modelling (how to build and judge models)](mathematical-modelling-method.md) |
| 7 | ✅ Feedback Systems: An Introduction for Scientists and Engineers — Åström and Murray | 2008 | undergrad | textbook | [Feedback and optimal control theory](feedback-control.md), [Kalman filter](kalman-filter.md) |
| 8 | ✅ [The Princeton Companion to Applied Mathematics](https://doi.org/10.1515/9781400874477) — Higham and Dennis | 2015 | undergrad | encyclopedia | [Mathematical modelling (how to build and judge models)](mathematical-modelling-method.md) |
| 9 | Mathematical Biology I: An Introduction — Murray | 2002 | grad | textbook | [Lotka-Volterra predator-prey model](lotka-volterra.md), [SIR epidemic model and the reproduction number](sir-epidemic-model.md), [Hodgkin-Huxley model of the nerve impulse](hodgkin-huxley.md) |
| 10 | [Deep Learning](https://www.deeplearningbook.org/) — Goodfellow et al. | 2016 | grad | textbook | [Universal approximation theorem](universal-approximation.md) |
| 11 | ✅ [Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control](https://doi.org/10.1017/9781108380690) — Brunton and Kutz | 2019 | grad | textbook | [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md) |
| 12 | ✅ [On Governors](https://doi.org/10.1098/rspl.1867.0055) — Maxwell | 1868 | research | paper | [Feedback and optimal control theory](feedback-control.md) |
| 13 | ✅ Weather Prediction by Numerical Process — Richardson | 1922 | research | historical-text | [Numerical weather prediction](numerical-weather-prediction.md) |
| 14 | ✅ Numerical Integration of the Barotropic Vorticity Equation — Charney et al. | 1950 | research | paper | [Numerical weather prediction](numerical-weather-prediction.md) |
| 15 | ✅ [A quantitative description of membrane current and its application to conduction and excitation in nerve](https://doi.org/10.1113/jphysiol.1952.sp004764) — Hodgkin and Huxley | 1952 | research | paper | [Hodgkin-Huxley model of the nerve impulse](hodgkin-huxley.md) |
| 16 | ✅ [The chemical basis of morphogenesis](https://doi.org/10.1098/rstb.1952.0012) — Turing | 1952 | research | paper | [Turing patterns (reaction-diffusion morphogenesis)](turing-patterns.md) |
| 17 | ✅ [A New Approach to Linear Filtering and Prediction Problems](https://doi.org/10.1115/1.3662552) — Kalman | 1960 | research | paper | [Kalman filter](kalman-filter.md) |
| 18 | ✅ [Detecting strange attractors in turbulence](https://doi.org/10.1007/BFb0091924) — Takens | 1981 | research | paper | [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md) |
| 19 | ✅ [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0) — Rumelhart et al. | 1986 | research | paper | [Backpropagation and gradient-based learning](backpropagation.md) |
| 20 | ✅ [Approximation by superpositions of a sigmoidal function](https://doi.org/10.1007/BF02551274) — Cybenko | 1989 | research | paper | [Universal approximation theorem](universal-approximation.md) |
| 21 | ✅ [Collective dynamics of small-world networks](https://doi.org/10.1038/30918) — Watts and Strogatz | 1998 | research | paper | [Network models (small worlds and scale-free networks)](network-models.md) |
| 22 | ✅ [Emergence of Scaling in Random Networks](https://doi.org/10.1126/science.286.5439.509) — Barabási and Albert | 1999 | research | paper | [Network models (small worlds and scale-free networks)](network-models.md) |

## Concepts

| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |
|---|---|---|---|---|---|---|
| [Feedback and optimal control theory](feedback-control.md) | theory | 1868 | ★★★☆☆ | settled | 2 | 6 |
| [Dimensional analysis and scaling](dimensional-analysis.md) | technique | 1914 | ★☆☆☆☆ | settled | 2 | 1 |
| [Lotka-Volterra predator-prey model](lotka-volterra.md) | structure | 1926 | ★★☆☆☆ | settled | 2 | 2 |
| [SIR epidemic model and the reproduction number](sir-epidemic-model.md) | structure | 1927 | ★★☆☆☆ | settled | 2 | 5 |
| [Numerical weather prediction](numerical-weather-prediction.md) | discovery | 1950 | ★★★☆☆ | active-research | 2 | 6 |
| [Hodgkin-Huxley model of the nerve impulse](hodgkin-huxley.md) | structure | 1952 | ★★★☆☆ | settled | 2 | 2 |
| [Turing patterns (reaction-diffusion morphogenesis)](turing-patterns.md) | theory | 1952 | ★★★☆☆ | active-research | 2 | 6 |
| [Kalman filter](kalman-filter.md) | technique | 1960 | ★★★☆☆ | settled | 2 | 1 |
| [Mathematical modelling (how to build and judge models)](mathematical-modelling-method.md) | framework | 1960 | ★★☆☆☆ | active-research | 3 | 4 |
| [Data-driven dynamics (embedding, DMD, SINDy, scientific machine learning)](data-driven-dynamics.md) | technique | 1981 | ★★★★☆ | active-research | 2 | 5 |
| [Backpropagation and gradient-based learning](backpropagation.md) | technique | 1986 | ★★★☆☆ | active-research | 2 | 4 |
| [Universal approximation theorem](universal-approximation.md) | theorem | 1989 | ★★★★☆ | active-research | 2 | 2 |
| [Network models (small worlds and scale-free networks)](network-models.md) | structure | 1998 | ★★☆☆☆ | active-research | 2 | 1 |

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
