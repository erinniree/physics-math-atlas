# Sheaf cohomology and coherent sheaves

[Atlas index](../../README.md) › [Space and shape](../README.md) › [Schemes, sheaves and Grothendieck's revolution](README.md) › Sheaf cohomology and coherent sheaves

_Also known as:_ coherent sheaves, derived functors, Čech cohomology

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1955 | Serre, Jean-Pierre; Grothendieck, Alexander; Cartan, Henri |

**Origin work:** ✅ [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) (Serre, 1955)

## What it is

Sheaf cohomology measures the failure of local data to glue into global data, packaged as a sequence of vector spaces. Coherent sheaves are the well-behaved, finitely described sheaves for which these spaces are finite-dimensional.

## Why it matters in the big picture

Serre's FAC (1955) brought this tool into algebraic geometry and Grothendieck's Tôhoku paper (1957) made it a general machine. It explains Riemann-Roch, vanishing theorems and dimension counts, and is now the everyday toolkit of the field.

## Builds on

- [Linear algebra](../../MT1-number-structure-proof/linear-algebra/linear-algebra.md) _(Linear algebra, Number, structure and proof)_
- [Riemann-Roch theorem](../classical-algebraic-geometry/riemann-roch-theorem.md) _(Classical algebraic geometry)_
- [Sheaves](sheaves.md)

## Leads to

- [GAGA (algebraic = analytic for projective varieties)](gaga.md)
- [Hirzebruch-Riemann-Roch and Grothendieck-Riemann-Roch](grothendieck-riemann-roch.md)
- [Schemes](schemes.md)
- [Étale cohomology](etale-cohomology.md)

## MUST read/watch

1. ✅ **Faisceaux algébriques cohérents**. Serre, Jean-Pierre, 1955. _Annals of Mathematics 61, 197-278_. `research · paper · origin`. [DOI 10.2307/1969915](https://doi.org/10.2307/1969915)
   'FAC' brought sheaves and their cohomology from complex analysis into abstract algebraic geometry, giving a uniform algebraic tool for counting and comparing functions on varieties. It is the direct ancestor of Grothendieck's schemes.
2. ✅ **Sur quelques points d'algèbre homologique**. Grothendieck, Alexander, 1957. _Tôhoku Mathematical Journal (2) 9, 119-221_. `research · paper · origin`. [link](https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_article) · [DOI 10.2748/tmj/1178244839](https://doi.org/10.2748/tmj/1178244839)
   The 'Tôhoku paper' recasts cohomology as derived functors on abelian categories, so that sheaf cohomology becomes a special case of a general machine. This categorical style became the language of modern algebraic geometry.
3. ⚠️ **Algebraic Geometry (Graduate Texts in Mathematics 52)**. Hartshorne, Robin, 1977. _Springer-Verlag_. `grad · textbook · textbook`. [link](https://link.springer.com/978-0-387-90244-9) · ISBN [9780387902449](https://openlibrary.org/isbn/9780387902449)
   The classic graduate text that made Grothendieck's schemes and sheaf cohomology learnable, followed by curves and surfaces; its appendix outlines the Weil conjectures. Nearly every algebraic geometer of the last 45 years learned from it.

## SHOULD read/watch

1. ⚠️ **The Rising Sea: Foundations of Algebraic Geometry**. Vakil, Ravi, 2025. _Princeton University Press (free drafts online since 2010)_. `grad · textbook · textbook`. [link](https://press.princeton.edu/books/hardcover/9780691268668/the-rising-sea) · ISBN [9780691268668](https://openlibrary.org/isbn/9780691268668)
   The modern standard path into schemes, starting from category theory and sheaves and reaching cohomology, with many exercises and pictures. Its title quotes Grothendieck's image of a rising sea that dissolves hard problems.
2. **Schemes 1: Introduction**. Borcherds, Richard E., 2020. _Richard E Borcherds (YouTube)_. `grad · video · learning`. [link](https://www.youtube.com/watch?v=BX3jiLdehA4)
   First lecture of a free course on schemes, covering sheaves, coherent sheaves and their cohomology, and the comparison between algebraic and analytic geometry.
3. **Sheaf Theory through Examples**. Rosiak, Daniel, 2022. _MIT Press (open access)_. `undergrad · textbook · textbook`. [link](https://mitpress.mit.edu/9780262542159/sheaf-theory-through-examples/)
   An open-access introduction to sheaves for readers without algebraic geometry, built on many concrete examples of gluing local data into global data.
4. **Algebraic geometry lecture series (YouTube channel of Richard E. Borcherds)**. Borcherds, Richard E., 2020. _YouTube_. `grad · video · learning`. [link](https://www.youtube.com/@richarde.borcherds7998)
   A Fields medallist's recorded Berkeley courses on algebraic geometry (varieties, then schemes), used by learning seminars alongside Hartshorne; clear and free.

---

_Filed by: m05-algebraic-geometry._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
