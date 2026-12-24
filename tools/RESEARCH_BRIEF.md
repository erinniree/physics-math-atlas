# Brief for every atlas researcher

Read this whole file, then your own entry in `tools/briefs.json` (found by its `slug`). A sub-domain entry has
`title`, `meta_theme`, `topics` (the big-topic ids you must file your concepts under), `scope` and `seeds`
(known starting points: a floor, not a ceiling; confirm each like any other item and go beyond them). A sweep
entry has `title` and `task`.

All paths below are under `/Users/truc.ht/E-Project/physics-math-atlas`.

## Operating rules (these win over everything below)

1. **Write early, write often.** Output files are append-only checkpoints. After each discovery stage append
   what you have confirmed (about 20 to 25 resource lines per tool call, about 8 concepts per tool call).
   Never hold more than about 25 unwritten items: a usage limit can kill you and lose what is not on disk.
2. **Continue, do not restart.** If your output file already exists, read it first and extend it.
3. **Budget.** Roughly 30 to 50 web or API calls. Keep reasoning short; spend effort on searching,
   confirming and writing. Targets: a sub-domain 70 to 120 resources and 22 to 35 concepts; a sweep as many
   as the sources support (concepts optional).
4. **Output paths.** `data/raw/<slug>.resources.jsonl` and `data/raw/<slug>.concepts.jsonl`. Write no other files.
5. **Rate limits / privacy.** Crossref is often rate-limited (HTTP 429); OpenAlex
   (`https://api.openalex.org/works/doi:<doi>`, `https://api.openalex.org/works?search=<title>&per-page=3`)
   is a good alternative. Never send any name, email address or contact detail to any service, also when a
   service asks for one (no `mailto=` parameter).
6. **Final answer.** At most 8 lines: counts of resources, confirmed resources and concepts, and main gaps.

## The project

We are building an exhaustive, citation-checked **knowledge graph of the significant literature of PHYSICS and
MATHEMATICS across their entire history** (Babylon and Euclid to December 2026): the ideas (concepts), the works
that created them (papers, books, historical texts), and the best ways to learn them today (textbooks,
lecture notes, courses, videos, popular books). The reader is a smart non-PhD adult who wants the BIG PICTURE:
what each idea is, why it mattered, what it leads to, and what to read first. Other researchers own the
neighbouring sub-domains; a later step merges and de-duplicates, so include boundary items.

### The graph's three levels
- **Meta-themes** (8, fixed): `MT1-number-structure-proof`, `MT2-space-shape`, `MT3-change-continuity`,
  `MT4-chance-information-computation`, `MT5-motion-fields-forces`, `MT6-energy-heat-many-bodies`,
  `MT7-quantum-world`, `MT8-spacetime-cosmos`.
- **Big topics** (fixed ids, listed in briefs.json under each sub-domain's `topics`).
- **Focal points** = your concepts. Each concept is filed under exactly one big topic id from YOUR list, and
  links to other concepts through `prereqs` (what you must know first) and `leads_to` (what it opened up).

### Shared anchor concept ids (use these EXACT ids when you link across sub-domains; define one only if it is in your scope)
`axiomatic-method`, `proof`, `set-theory`, `mathematical-logic`, `godel-incompleteness`, `computability`,
`category-theory`, `real-numbers`, `complex-numbers`, `prime-numbers`, `modular-arithmetic`, `group-theory`,
`linear-algebra`, `rings-and-fields`, `galois-theory`, `lie-groups-lie-algebras`, `representation-theory`,
`euclidean-geometry`, `non-euclidean-geometry`, `analytic-geometry`, `topology`, `manifolds`,
`differential-geometry`, `riemannian-geometry`, `fiber-bundles`, `algebraic-topology`, `algebraic-geometry`,
`calculus`, `limits-and-rigor`, `complex-analysis`, `measure-theory`, `fourier-analysis`, `functional-analysis`,
`hilbert-space`, `ordinary-differential-equations`, `partial-differential-equations`, `calculus-of-variations`,
`dynamical-systems`, `chaos`, `probability-theory`, `stochastic-processes`, `statistical-inference`,
`information-theory`, `graph-theory`, `computational-complexity`, `numerical-analysis`, `optimization`,
`newtonian-mechanics`, `lagrangian-mechanics`, `hamiltonian-mechanics`, `noether-theorem`, `symmetry`,
`conservation-laws`, `fluid-dynamics`, `maxwell-equations`, `electromagnetic-waves`, `wave-optics`,
`thermodynamics-laws`, `entropy`, `statistical-mechanics`, `phase-transitions`, `renormalization-group`,
`special-relativity`, `general-relativity`, `black-holes`, `gravitational-waves`, `big-bang-cosmology`,
`quantum-mechanics`, `schrodinger-equation`, `uncertainty-principle`, `quantum-entanglement`,
`quantum-measurement`, `quantum-information`, `quantum-field-theory`, `gauge-theory`, `standard-model`,
`higgs-mechanism`, `spontaneous-symmetry-breaking`, `quantum-electrodynamics`, `band-theory`,
`superconductivity`, `topological-phases`, `nuclear-physics`, `atomic-structure`, `lasers`,
`stellar-structure`, `dark-matter`, `dark-energy`, `string-theory`, `quantum-gravity`, `holography-ads-cft`.

## How to work
- Load the web search tool first: call ToolSearch with query "select:WebSearch" (and "select:WebFetch" if
  listed); otherwise read pages with curl -sL through Bash, piped through a text extractor such as
  `python3 -c "import sys,re,html;print(html.unescape(re.sub(r'<[^>]+>',' ',sys.stdin.read()))[:6000])"`.
- Keyless APIs through curl: OpenAlex (above), Crossref (`https://api.crossref.org/works?query.bibliographic=...&rows=3&select=title,DOI,issued,author,container-title`,
  `https://api.crossref.org/works/<doi>`), arXiv (`https://export.arxiv.org/api/query?search_query=ti:%22...%22&max_results=3`),
  Open Library (`https://openlibrary.org/search.json?title=...&fields=title,author_name,first_publish_year,isbn&limit=3`),
  zbMATH Open (`https://api.zbmath.org/v1/document/_search?search_string=...&results_per_page=3`),
  MacTutor history pages, the Nobel Prize site, Wikipedia (for leads only; confirm against a primary record).
- Discovery order: (1) the standard textbooks, encyclopedias (Princeton Companion to Mathematics, Stanford
  Encyclopedia, Encyclopaedia of Mathematics), survey articles and prize citations of your sub-domain;
  (2) backward snowballing: the works two or more of those cite as the ORIGIN of an idea (the original paper
  or book: Newton's Principia, Maxwell 1865, Einstein 1905, Riemann 1854, Gödel 1931 ...);
  (3) forward: what changed 1990 to 2026 (new proofs, discoveries, experiments, open problems);
  (4) the best modern ways to learn each idea: standard textbooks at undergrad and grad level, free lecture
  notes (e.g. David Tong, MIT OCW), courses, and high-quality videos (3Blue1Brown, PBS Space Time, recorded
  lecture series, Numberphile/Sixty Symbols when genuinely good); (5) the popular-level book that explains the
  idea well to a non-specialist; (6) famous critiques, controversies or negative results.
- Significance test. Include an item only if at least one holds: it originated a named concept, theorem,
  law or technique; it won a major prize (Nobel, Fields, Abel, Wolf, Breakthrough, Dirac, Steele, Shaw) or is
  cited in a prize citation; two or more textbooks or surveys treat it as a reference point; it is THE standard
  textbook, lecture series or survey for the topic; it is the experiment or observation that settled a
  question; it is the clearest accessible explanation of a central idea.
- Honesty rules. Do not invent or guess a DOI, arXiv id, ISBN, URL, year or author. Leave a locator empty
  when you did not see it in a search result, API response or fetched page during this run. Set "confirmed"
  true only when you saw the item's existence and its title, year and a locator in such a result during this
  run; otherwise false. An unconfirmed but real classic is still worth listing with confirmed false.
  Historical works (pre-1900) may have no DOI: a stable URL (archive.org, Wikisource, Gallica, Royal Society,
  a library record) or an English-translation ISBN is the locator.
- Plain language. `summary`, `definition`, `big_picture` are for a curious non-specialist: no unexplained
  jargon, no formulas unless one famous formula IS the point (then give it in words too).

## Output: two JSON Lines files (one object per line, no trailing commas, no markdown)

File 1 `<slug>.resources.jsonl`, one line per resource:
{"key":"firstauthorYEARword","type":"paper|book|textbook|historical-text|survey|lecture-notes|course|video|popular-book|encyclopedia|problem-list|experiment|software|dataset","title":"...","authors":["Family, Given"],"year":1905,"venue":"journal, publisher or site","doi":"","arxiv":"","isbn":"","url":"","priority":"MUST|SHOULD|COULD","level":"popular|intro|undergrad|grad|research","role":"origin|milestone|textbook|survey|learning|critique","concepts":["concept-id"],"summary":"one or two plain sentences: what it says or teaches, and how it moves the big story forward","found_via":"e.g. textbook:jackson1999, prize:nobel-1921, encyclopedia:PCM, course:MIT-8.04, citations, seed","confirmed":true,"confirm_note":"what you saw, e.g. OpenAlex DOI lookup, arXiv API, Open Library ISBN"}
- `priority`: MUST = canonical, anyone mapping this field should know it (the origin of a central idea, or
  the standard way to learn it); SHOULD = important next reading; COULD = specialist or supplementary.
  Every concept must have at least one MUST resource, and ideally both a historical origin and a modern
  learning resource.
- `key`: lower-case family name of first author + year + first significant title word, e.g. `einstein1905electrodynamics`.
  For a work without a clear author use the institution or title (`mitocw2016quantum`).
- Give a `url` for every item when you have a real one (prefer open access: arXiv, author page, archive.org,
  publisher landing page, DOI link, the video itself).

File 2 `<slug>.concepts.jsonl`, one line per focal point (named concept, theorem, law, theory, problem,
technique or discovery a learner should be able to explain):
{"id":"kebab-case-id","name":"...","aka":["..."],"topic":"one big-topic id from your list","kind":"theory|theorem|law|structure|technique|problem|discovery|experiment|framework","definition":"two plain sentences: what it is","big_picture":"two or three plain sentences: why it mattered, what problem it solved, what it unified or opened up, and where it sits in the meta-theme's story","origin_year":1865,"origin_key":"resource key of the origin work (or empty if unknowable)","people":["Maxwell, James Clerk"],"must":["resource keys, most important first"],"should":["resource keys"],"prereqs":["concept ids, anchor ids allowed"],"leads_to":["concept ids, anchor ids allowed"],"status":"settled|active-research|open-problem","difficulty":1}
- `difficulty`: 1 = high-school maths enough, 2 = first-year university, 3 = undergraduate major,
  4 = graduate, 5 = research frontier.
- If your scope defines an anchor concept, use the anchor id for it.

Before you finish, validate both files: every line must parse with python3 json.loads, every concept's
`topic` must be one of your topic ids, every key in `origin_key`, `must` and `should` must exist in your
resources file, and every concept must have at least one `must`. Fix what fails. Your final answer is a
short summary only: do not repeat the catalogue in it.
