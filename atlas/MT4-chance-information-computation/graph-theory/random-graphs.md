# Random graphs (Erdős-Rényi)

[Atlas index](../../README.md) › [Chance, information and computation](../README.md) › [Graph theory](README.md) › Random graphs (Erdős-Rényi)

_Also known as:_ Erdős-Rényi model, giant component, G(n,p)

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| theory | settled | ★★★☆☆ | 1959 | Erdős, Paul; Rényi, Alfréd; Bollobás, Béla |

**Origin work:** 🔗 [On the evolution of random graphs](https://static.renyi.hu/~p_erdos/1960-10.pdf) (Erdős and Rényi, 1960)

## What it is

A random graph is built by connecting each pair of n points independently with probability p. Erdős and Rényi showed such graphs change abruptly: as p grows past a critical value, a single giant connected cluster suddenly appears.

## Why it matters in the big picture

The 1959 to 1960 papers created random graph theory, a meeting point of combinatorics and probability whose sudden transitions mirror phase transitions in physics (percolation). Random graphs became the null model for real networks and a testing ground for algorithms.

## Builds on

- [Graph theory and the Königsberg bridges](graph-theory.md)
- [Probability theory on Kolmogorov's axioms](../measure-theoretic-probability/probability-theory.md) _(Modern probability theory)_
- [The probabilistic method](../combinatorics/probabilistic-method.md) _(Combinatorics)_

## Leads to

- [Complex networks: small worlds and scale-free graphs](complex-networks.md)
- [Expander graphs](expander-graphs.md)
- [Phase transitions](../../MT6-energy-heat-many-bodies/phase-transitions-and-critical-phenomena/phase-transitions.md) _(Phase transitions and the renormalisation group, Energy, heat and many bodies)_
- [Thresholds and the Kahn-Kalai conjecture](threshold-phenomena.md)

## MUST read/watch

1. 🔗 **On the evolution of random graphs**. Erdős, Paul; Rényi, Alfréd, 1960. _Publications of the Mathematical Institute of the Hungarian Academy of Sciences_. `research · paper · origin`. [link](https://static.renyi.hu/~p_erdos/1960-10.pdf)
   Shows that as random links are added, a network passes through sudden transitions, most famously the abrupt birth of a giant connected component. The founding paper of random graph theory.
2. **Random Graphs (2nd ed.)**. Bollobás, Béla, 2001. _Cambridge University Press_. `grad · textbook · textbook`
   The standard monograph on random graph theory (first edition 1985), covering thresholds, the giant component and colouring.

## SHOULD read/watch

1. 🔗 **On random graphs I**. Erdős, Paul; Rényi, Alfréd, 1959. _Publicationes Mathematicae Debrecen_. `research · paper · origin`. [link](https://static.renyi.hu/~p_erdos/1959-11.pdf)
   The first Erdős-Rényi paper, studying when a randomly built network becomes connected.
2. **The Probabilistic Method**. Alon, Noga; Spencer, Joel H., 1992. _Wiley_. `grad · textbook · textbook`
   The standard textbook on proving existence by randomness, including the Lovász local lemma, concentration inequalities and random graphs, with short "Erdős magic" vignettes.
3. **Random Graphs**. Janson, Svante; Łuczak, Tomasz; Ruciński, Andrzej, 2000. _Wiley_. `grad · textbook · textbook`
   A second standard text on random graphs, strong on probabilistic tools.
4. ✅ **The Nature of Computation**. Moore, Cristopher; Mertens, Stephan, 2011. _Oxford University Press_. `undergrad · textbook · learning`. [link](https://nature-of-computation.org/)
   A witty, physics-friendly tour of complexity theory, phase transitions in random problems and quantum computing.
5. **The Man Who Loved Only Numbers: The Story of Paul Erdős**. Hoffman, Paul, 1998. _Hyperion_. `popular · popular-book · learning`
   A lively biography of Erdős and his world of collaborators, problems and prizes, a good human door into combinatorics.
6. ✅ **A proof of the Kahn-Kalai conjecture**. Park, Jinyoung; Pham, Huy Tuan, 2024. _Journal of the American Mathematical Society_. `research · paper · milestone`. [DOI 10.1090/jams/1028](https://doi.org/10.1090/jams/1028) · [arXiv:2203.17207](https://arxiv.org/abs/2203.17207)
   Proves that the point where a random network suddenly acquires a property is always close to a simple "expectation" prediction. It explains sharp tipping points in random structures in general.

---

_Filed by: m08-discrete-combinatorics-complexity._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
