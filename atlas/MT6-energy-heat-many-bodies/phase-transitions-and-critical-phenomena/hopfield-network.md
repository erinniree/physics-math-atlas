# Hopfield networks and Boltzmann machines

[Atlas index](../../README.md) › [Energy, heat and many bodies](../README.md) › [Phase transitions and the renormalisation group](README.md) › Hopfield networks and Boltzmann machines

_Also known as:_ associative memory networks, physics of neural networks

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| framework | active-research | ★★★☆☆ | 1982 | Hopfield, John J.; Hinton, Geoffrey |

**Origin work:** ✅ [Neural networks and physical systems with emergent collective computational abilities](https://doi.org/10.1073/pnas.79.8.2554) (Hopfield, 1982)

## What it is

Networks of simple on/off units that store patterns as low-energy states, so a damaged input "rolls downhill" to the stored memory. The Boltzmann machine adds randomness and learns patterns using statistical physics.

## Why it matters in the big picture

These models brought the energy landscapes of spin physics into computing and paved the way, with backpropagation, to modern deep learning. They won the 2024 Nobel Prize in Physics.

## Builds on

- [Spin glasses](spin-glasses.md)
- [Statistical mechanics](../kinetic-theory-and-statistical-mechanics/statistical-mechanics.md) _(Statistical mechanics)_

## Leads to

_Nothing listed yet._

## MUST read/watch

1. ✅ **Neural networks and physical systems with emergent collective computational abilities**. Hopfield, J. J., 1982. _PNAS 79, 2554_. `research · paper · origin`. [DOI 10.1073/pnas.79.8.2554](https://doi.org/10.1073/pnas.79.8.2554)
   A memory network built like a spin system, whose stored memories are low-energy states; a bridge from statistical physics to neural networks, cited for the 2024 Nobel Prize.
2. ✅ **A Learning Algorithm for Boltzmann Machines**. Ackley, David H.; Hinton, Geoffrey E.; Sejnowski, Terrence J., 1985. _Cognitive Science_. `research · paper · origin`. [DOI 10.1207/s15516709cog0901_7](https://doi.org/10.1207/s15516709cog0901_7)
   The Boltzmann machine learns patterns using statistical physics (Boltzmann distribution), a forerunner of modern generative AI.

## SHOULD read/watch

1. ✅ **Learning representations by back-propagating errors**. Rumelhart, David E.; Hinton, Geoffrey E.; Williams, Ronald J., 1986. _Nature 323_. `research · paper · origin`. [DOI 10.1038/323533a0](https://doi.org/10.1038/323533a0)
   Showed that computing gradients by the chain rule backwards through a layered network lets it learn useful internal features; the training method of modern deep learning (Hinton: Turing Award 2018, Nobel Physics 2024).
2. ✅ **A Brain-Inspired Algorithm For Memory**. Artem Kirsanov, 2024. _YouTube (Artem Kirsanov)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=1WPJdAW-sFo)
   Visual explanation of Hopfield networks: memories as minima of an energy landscape, recalled by sliding downhill.
3. **Hopfield network: How are memories stored in neural networks? #SoME2**. Layerwise Lectures, 2022. _YouTube (Layerwise Lectures)_. `intro · video · learning`. [link](https://www.youtube.com/watch?v=piF6D6CQxUw)
   Intro-level explanation of how Hopfield networks store and retrieve patterns, linked to the 2024 physics Nobel.
4. ✅ **The Nobel Prize in Physics 2024 - Popular science background (machine learning with artificial neural networks)**. Royal Swedish Academy of Sciences, 2024. _NobelPrize.org_. `popular · survey · learning`. [link](https://www.nobelprize.org/prizes/physics/2024/popular-information/)
   Explains Hopfield's associative-memory network built like a spin system and Hinton's Boltzmann machine, the physics roots of modern machine learning.

---

_Filed by: s1-prizes._ _Moved here from Prize-winning ideas._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
