# Character theory of finite groups

[Atlas index](../../README.md) › [Number, structure and proof](../README.md) › [Lie theory and representations](README.md) › Character theory of finite groups

_Also known as:_ characters, character tables, Maschke's theorem

| Kind | Status | Difficulty | Since | People |
|---|---|---|---|---|
| technique | settled | ★★★★☆ | 1896 | Frobenius, Georg; Burnside, William; Maschke, Heinrich; Schur, Issai; Brauer, Richard |

**Origin work:** ⚠️ Über Gruppencharaktere (Frobenius, 1896)

## What it is

The character of a representation lists the trace (sum of diagonal entries) of each matrix; this short list of numbers determines the representation. A group's character table summarises all its irreducible representations at once.

## Why it matters in the big picture

Frobenius invented characters in 1896 answering a question of Dedekind; Maschke and Burnside soon showed their power, proving results about groups that pure group theory could not. Character tables were crucial in the classification of finite simple groups and fill the ATLAS of Finite Groups.

## Builds on

- [Artin-Wedderburn theorem (semisimple algebras)](../rings-fields-modules/artin-wedderburn-theorem.md) _(Rings, fields and modules)_
- [Group theory](../groups-and-symmetry/group-theory.md) _(Groups and symmetry)_
- [Linear algebra](../linear-algebra/linear-algebra.md) _(Linear algebra)_
- [Representation theory](representation-theory.md)

## Leads to

- [Classification of finite simple groups](../groups-and-symmetry/finite-simple-groups-classification.md) _(Groups and symmetry)_
- [Representation theory](representation-theory.md)
- [The Monster group and monstrous moonshine](../groups-and-symmetry/monster-group-and-moonshine.md) _(Groups and symmetry)_

## MUST read/watch

1. **Linear Representations of Finite Groups**. Serre, Jean-Pierre, 1977. _Springer (Graduate Texts in Mathematics 42; French 1967)_. `grad · textbook · textbook`. [link](https://openlibrary.org/works/OL37609132W) · ISBN [9781468494594](https://openlibrary.org/isbn/9781468494594)
   A short masterpiece: the complete character theory of finite groups in its first part, readable by any strong undergraduate.
2. **Representations and Characters of Groups**. James, Gordon; Liebeck, Martin, 1993. _Cambridge University Press (2nd ed. 2001)_. `undergrad · textbook · textbook`. [link](https://openlibrary.org/works/OL29345970W)
   The gentlest undergraduate route to representations and character tables of finite groups, with many worked examples.
3. ⚠️ **Über Gruppencharaktere**. Frobenius, Georg, 1896. _Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin_. `research · paper · origin`
   Frobenius defined group characters, answering Dedekind's question about factoring the 'group determinant'; with his follow-ups it created the representation theory of finite groups.

## SHOULD read/watch

1. ✅ **Beweis des Satzes, dass diejenigen endlichen linearen Substitutionsgruppen, in welchen einige durchgehends verschwindende Coefficienten auftreten, intransitiv sind**. Maschke, Heinrich, 1899. _Mathematische Annalen 52_. `research · paper · origin`. [DOI 10.1007/bf01476165](https://doi.org/10.1007/bf01476165)
   Maschke's theorem: every representation of a finite group (over the complex numbers) splits into irreducible pieces. This is why character tables can describe all representations.
2. ✅ **On Groups of Order p^α q^β**. Burnside, William, 1904. _Proceedings of the London Mathematical Society (2) 1_. `research · paper · milestone`. [DOI 10.1112/plms/s2-1.1.388](https://doi.org/10.1112/plms/s2-1.1.388)
   Using the new character theory, Burnside proved that a group whose order has only two prime factors is solvable, an early triumph showing representations can answer pure questions about groups.
3. **ATLAS of Finite Groups**. Conway, J. H.; Curtis, R. T.; Norton, S. P. et al., 1985. _Oxford University Press_. `research · dataset · survey`. [link](https://openlibrary.org/works/OL1914183W) · ISBN [9780198531999](https://openlibrary.org/isbn/9780198531999)
   The famous large-format atlas of the sporadic and other simple groups with their subgroups and character tables; the reference everyone uses to look up a finite simple group.
4. ✅ **GAP: Groups, Algorithms, Programming**. The GAP Group, 1986. _gap-system.org_. `grad · software · learning`. [link](https://www.gap-system.org/)
   Free computer algebra system for computational group theory: compute character tables, subgroups and examples to experiment with groups.
5. ✅ **Theory of Groups of Finite Order**. Burnside, William, 1897. _Cambridge University Press (2nd ed. 1911)_. `research · textbook · milestone`. [link](https://archive.org/details/cu31924086163726)
   The first English book on finite groups; its 1911 edition used the new character theory and posed what became the Burnside problem.

---

_Filed by: m03-algebra._

**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).
