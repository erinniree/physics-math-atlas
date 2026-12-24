#!/usr/bin/env python3
"""Render the merged catalogue into the browsable knowledge graph.

Reads : data/merged/resources.json, data/merged/concepts.json, data/merged/verification.json (optional),
        tools/taxonomy.json
Writes: atlas/README.md, atlas/READING-LIST.md, atlas/<MT>/README.md, atlas/<MT>/<topic>/README.md,
        atlas/<MT>/<topic>/<concept>.md, docs/index.html, data/graph.json, data/graph.graphml,
        data/resources.csv, data/concepts.csv
The repository's root README.md is not touched.

Standard library only; rerunnable (stale generated .md files under atlas/ are removed).
Run:  python3 tools/render.py [--merged-dir DIR] [--site-dir DIR]
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from xml.sax.saxutils import escape as xml_escape

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
LEVEL_RANK = {"popular": 0, "intro": 1, "undergrad": 2, "grad": 3, "research": 4}
BADGE = {"verified": "✅", "reachable": "🔗", "blocked": "🔒", "mismatch": "⚠️", "dead": "⚠️", "unverified": "⚠️"}
BADGE_WORD = {"verified": "verified", "reachable": "reachable", "blocked": "site blocks checkers", "mismatch": "unverified",
              "dead": "unverified", "unverified": "unverified", "error": "unverified"}
LEGEND = ("**Badges.** ✅ verified: an outside database (Crossref, OpenAlex, arXiv, Open Library, YouTube) or the page itself "
          "confirmed the title · 🔗 reachable: the link opens but the title was not machine-confirmed · 🔒 the site refuses "
          "automated checks, open it yourself · ⚠️ unverified: treat as a lead, not a citation · no badge: not checked yet (or the check services did not answer; rerun `tools/verify.py --retry-failed`).")
COLORS = ["#8c6d31", "#1f77b4", "#2ca02c", "#d62728", "#9467bd", "#ff7f0e", "#e377c2", "#17becf", "#bcbd22", "#7f7f7f"]
MAX_NODES = 40
MAX_EDGES = 110


# ---------------------------------------------------------------- helpers

def load(path, default):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else default


def year_str(y):
    if y is None:
        return ""
    return f"{-y} BCE" if y < 0 else str(y)


def stars(d):
    try:
        d = max(0, min(5, int(d)))
    except (TypeError, ValueError):
        return ""
    return "★" * d + "☆" * (5 - d)


def md(s):
    """Plain text made safe for Markdown body text (no raw HTML, no accidental links)."""
    s = " ".join(str(s or "").split())
    return s.replace("<", "&lt;").replace(">", "&gt;").replace("[", "\\[").replace("]", "\\]")


def cell(s):
    return md(s).replace("|", "\\|")


def url_safe(u):
    u = str(u or "").strip()
    if not re.match(r"^https?://", u):
        return ""
    return u.replace(" ", "%20").replace("(", "%28").replace(")", "%29").replace("<", "%3C").replace(">", "%3E")


def authors_str(a, n=3):
    a = [str(x).strip() for x in (a or []) if str(x).strip()]
    if not a:
        return ""
    shown = a[:n]
    return "; ".join(shown) + (" et al." if len(a) > n else "")


def authors_short(a):
    a = [str(x) for x in (a or []) if x]
    fam = [x.split(",")[0].strip() if "," in x else x.split()[-1] for x in a]
    if not fam:
        return ""
    if len(fam) == 1:
        return fam[0]
    if len(fam) == 2:
        return f"{fam[0]} and {fam[1]}"
    return f"{fam[0]} et al."


def primary_link(r):
    if url_safe(r.get("url")):
        return url_safe(r["url"])
    if r.get("doi"):
        return doi_url(r["doi"])
    if r.get("arxiv"):
        return "https://arxiv.org/abs/" + r["arxiv"]
    if r.get("isbn") and re.fullmatch(r"\d{13}", str(r["isbn"])):
        return "https://openlibrary.org/isbn/" + r["isbn"]
    return ""


def doi_url(doi):
    return url_safe("https://doi.org/" + str(doi).strip())


def tint(hex_color, keep=0.16):
    """A pale 6-digit tint of a colour (Mermaid styles are safest without alpha)."""
    h = hex_color.lstrip("#")
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(255 - (255 - v) * keep):02x}" for v in rgb)


def all_links(r):
    out = []
    u = url_safe(r.get("url"))
    same_as_doi = r.get("doi") and re.sub(r"^https?://(dx\.)?doi\.org/", "", u.lower()).rstrip("/") == str(r["doi"]).lower()
    if u and not same_as_doi:
        out.append(f"[link]({u})")
    if r.get("doi"):
        out.append(f"[DOI {md(r['doi'])}]({doi_url(r['doi'])})")
    if r.get("arxiv"):
        out.append(f"[arXiv:{r['arxiv']}](https://arxiv.org/abs/{r['arxiv']})")
    if r.get("isbn"):
        isbn = str(r["isbn"])
        out.append(f"ISBN [{isbn}](https://openlibrary.org/isbn/{isbn})" if re.fullmatch(r"\d{13}", isbn) else f"ISBN {md(isbn)}")
    return " · ".join(out)


def mm_id(prefix, s):
    return prefix + re.sub(r"[^A-Za-z0-9]", "_", str(s))


def mm_label(s, n=42):
    s = str(s or "").replace("'", "\u2019")
    s = re.sub(r"[\"`#;:|<>\[\]{}()&\\]", " ", s)
    s = " ".join(s.split())
    if len(s) > n:
        s = s[: n - 1].rstrip() + "…"
    return s or "?"


def rel(from_file, to_file):
    return os.path.relpath(to_file, os.path.dirname(from_file)).replace(os.sep, "/")


class Writer:
    def __init__(self, site):
        self.site = site
        self.written = set()

    def write(self, relpath, text):
        path = os.path.join(self.site, relpath)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text.rstrip() + "\n")
        self.written.add(os.path.normpath(path))

    def prune(self, sub):
        base = os.path.join(self.site, sub)
        for d, dirs, files in os.walk(base, topdown=False):
            for f in files:
                p = os.path.normpath(os.path.join(d, f))
                if f.endswith(".md") and p not in self.written:
                    os.remove(p)
            if d != base and not os.listdir(d):
                os.rmdir(d)


# ---------------------------------------------------------------- model

class Atlas:
    def __init__(self, resources, concepts, verification, taxonomy):
        self.tax = taxonomy
        self.mts = taxonomy["meta_themes"]
        self.mt_by_id = {m["id"]: m for m in self.mts}
        self.mt_color = {m["id"]: COLORS[i % len(COLORS)] for i, m in enumerate(self.mts)}
        self.topics = taxonomy["topics"]
        self.res = {r["id"]: r for r in resources}
        self.resources = resources
        self.ver = verification
        self.concepts = {c["id"]: c for c in concepts}
        self.clist = concepts
        self.by_topic = defaultdict(list)
        for c in concepts:
            self.by_topic[c["topic"]].append(c)
        for t in self.by_topic:
            self.by_topic[t].sort(key=lambda c: (c.get("origin_year") if c.get("origin_year") is not None else 9999, c["name"].lower()))
        self.topics_of_mt = defaultdict(list)
        for tid, t in self.topics.items():
            if self.by_topic.get(tid):
                self.topics_of_mt[t["meta_theme"]].append(tid)
        # concept edges: (a, b) means a comes before b (a is a prerequisite of b, or a led to b)
        self.edges = set()
        self.dangling = defaultdict(set)
        for c in concepts:
            for p in c.get("prereqs", []):
                if p in self.concepts:
                    self.edges.add((p, c["id"]))
                else:
                    self.dangling[c["id"]].add(p)
            for l in c.get("leads_to", []):
                if l in self.concepts:
                    self.edges.add((c["id"], l))
                else:
                    self.dangling[c["id"]].add(l)
        self.edges = {e for e in self.edges if e[0] != e[1]}
        self.before = defaultdict(set)
        self.after = defaultdict(set)
        for a, b in self.edges:
            self.after[a].add(b)
            self.before[b].add(a)
        self.degree = Counter()
        for a, b in self.edges:
            self.degree[a] += 1
            self.degree[b] += 1

    # paths are relative to the site root
    def mt_dir(self, mt):
        return f"atlas/{mt}"

    def topic_path(self, tid):
        return f"atlas/{self.topics[tid]['meta_theme']}/{tid}/README.md"

    def concept_path(self, cid):
        c = self.concepts[cid]
        return f"atlas/{c['meta_theme']}/{c['topic']}/{cid}.md"

    def badge(self, rid):
        v = self.ver.get(rid) or {}
        b = BADGE.get(v.get("status"))
        return f"{b} " if b else ""

    def citation(self, r, with_summary=True, indent="   "):
        parts = [f"{self.badge(r['id'])}**{md(r['title'])}**"]
        who = authors_str(r.get("authors"))
        meta = ", ".join(x for x in (md(who), year_str(r.get("year"))) if x)
        line = parts[0] + (f". {meta}" if meta else "")
        if r.get("venue"):
            line += f". _{md(r['venue'])}_"
        tags = " · ".join(x for x in (r.get("level"), r.get("type"), r.get("role")) if x)
        if tags:
            line += f". `{tags}`"
        lk = all_links(r)
        if lk:
            line += f". {lk}"
        if with_summary and r.get("summary"):
            line += f"\n{indent}{md(r['summary'])}"
        return line

    def must_of_topic(self, tid):
        seen, out = set(), []
        for c in self.by_topic.get(tid, []):
            for rid in c.get("must", []):
                if rid in self.res and rid not in seen:
                    seen.add(rid)
                    out.append((self.res[rid], [x["id"] for x in self.by_topic[tid] if rid in x.get("must", [])]))
        out.sort(key=lambda x: (LEVEL_RANK.get(x[0].get("level"), 5), x[0].get("year") if x[0].get("year") is not None else 9999, x[0]["title"]))
        return out


def level_key(r):
    return (LEVEL_RANK.get(r.get("level"), 5), r.get("year") if r.get("year") is not None else 9999, r["title"].lower())


# ---------------------------------------------------------------- markdown pages

def mermaid(lines):
    return "```mermaid\n" + "\n".join(lines) + "\n```"


def page_index(A, W):
    cross = Counter()
    for a, b in A.edges:
        ma, mb = A.concepts[a]["meta_theme"], A.concepts[b]["meta_theme"]
        if ma != mb:
            cross[(ma, mb)] += 1
    pair = Counter()
    for (x, y), n in cross.items():
        k = tuple(sorted((x, y)))
        pair[k] += n
    lines = ["flowchart LR"]
    for m in A.mts:
        n = sum(len(A.by_topic[t]) for t in A.topics_of_mt.get(m["id"], []))
        lines.append(f'  {mm_id("m_", m["id"])}["{mm_label(m["name"], 48)}<br/>{n} concepts"]')
    for (x, y), n in sorted(pair.items(), key=lambda kv: -kv[1])[:MAX_EDGES]:
        a, b = (x, y) if cross[(x, y)] >= cross[(y, x)] else (y, x)
        lines.append(f"  {mm_id('m_', a)} ---|{n}| {mm_id('m_', b)}")
    for m in A.mts:
        lines.append(f"  style {mm_id('m_', m['id'])} fill:{tint(A.mt_color[m['id']])},stroke:{A.mt_color[m['id']]},stroke-width:2px")
    n_must = len({rid for c in A.clist for rid in c.get("must", [])})
    t = ["# The Physics and Mathematics Atlas: index", "",
         f"{len(A.clist)} concepts in {sum(len(v) for v in A.topics_of_mt.values())} topics and {len(A.mts)} meta-themes · "
         f"{len(A.resources)} works (papers, books, courses, videos), {n_must} of them marked MUST.", "",
         "**How to read the atlas.** It has three levels. A **meta-theme** is one of the big questions (for example "
         "*What is space?*). Each meta-theme holds **topics** (for example *Non-Euclidean geometry*), and each topic holds "
         "**concepts**: single ideas, theorems or discoveries, each with a plain explanation, why it matters, what it builds on, "
         "what it leads to, and what to read or watch (MUST first, then SHOULD).", "",
         "- [Reading list: every MUST item, easiest first](READING-LIST.md)",
         "- [Interactive graph (open in a browser; works offline)](../docs/index.html)",
         "- Data for your own tools: [graph.json](../data/graph.json), [graph.graphml](../data/graph.graphml), "
         "[concepts.csv](../data/concepts.csv), [resources.csv](../data/resources.csv)", "",
         "## Map of the meta-themes", "",
         "Each line joins two meta-themes; its number counts the prerequisite or leads-to links between their concepts. "
         "Thick bundles show where the big questions depend on each other.", "",
         mermaid(lines), "",
         "## Meta-themes", "", "| Meta-theme | The question it answers | Topics | Concepts | MUST works |", "|---|---|---|---|---|"]
    for m in A.mts:
        tids = A.topics_of_mt.get(m["id"], [])
        cs = [c for tid in tids for c in A.by_topic[tid]]
        must = {rid for c in cs for rid in c.get("must", [])}
        link = f"[{cell(m['name'])}]({m['id']}/README.md)"
        t.append(f"| {link} | {cell(m['question'])} | {len(tids)} | {len(cs)} | {len(must)} |")
    t += ["", LEGEND]
    W.write("atlas/README.md", "\n".join(t))


def page_meta_theme(A, W, m):
    mid = m["id"]
    tids = A.topics_of_mt.get(mid, [])
    order = list(A.topics)
    tids.sort(key=order.index)
    tw = Counter()
    ext = Counter()      # (direction, other meta-theme) -> links
    ext_t = Counter()    # (direction, other meta-theme, topic here) -> links
    for a, b in A.edges:
        ca, cb = A.concepts[a], A.concepts[b]
        if ca["meta_theme"] == mid and cb["meta_theme"] == mid and ca["topic"] != cb["topic"]:
            tw[(ca["topic"], cb["topic"])] += 1
        elif ca["meta_theme"] == mid and cb["meta_theme"] != mid:
            ext[("out", cb["meta_theme"])] += 1
            ext_t[("out", cb["meta_theme"], ca["topic"])] += 1
        elif cb["meta_theme"] == mid and ca["meta_theme"] != mid:
            ext[("in", ca["meta_theme"])] += 1
            ext_t[("in", ca["meta_theme"], cb["topic"])] += 1
    lines = ["flowchart TD"]
    for tid in tids:
        lines.append(f'  {mm_id("t_", tid)}["{mm_label(A.topics[tid]["title"], 44)}<br/>{len(A.by_topic[tid])} concepts"]')
    budget = MAX_EDGES
    for (a, b), n in sorted(tw.items(), key=lambda kv: (-kv[1], kv))[: budget]:
        lines.append(f"  {mm_id('t_', a)} -->|{n}| {mm_id('t_', b)}")
    budget -= min(len(tw), budget)
    others = Counter()
    for (d, om), n in ext.items():
        others[om] += n
    top_others = [om for om, _ in others.most_common(6)]
    for om in top_others:
        lines.append(f'  {mm_id("x_", om)}(["{mm_label(A.mt_by_id[om]["name"], 40)}"])')
        lines.append(f"  style {mm_id('x_', om)} fill:#f6f6f6,stroke:{A.mt_color[om]},stroke-dasharray:4 3")
    ext_edges = sorted(((k, n) for k, n in ext_t.items() if k[1] in top_others), key=lambda kv: (-kv[1], kv[0]))
    for (d, om, tid), n in ext_edges[: min(budget, 30)]:
        if d == "in":
            lines.append(f"  {mm_id('x_', om)} -.->|{n}| {mm_id('t_', tid)}")
        else:
            lines.append(f"  {mm_id('t_', tid)} -.->|{n}| {mm_id('x_', om)}")
    for tid in tids:
        lines.append(f"  style {mm_id('t_', tid)} fill:{tint(A.mt_color[mid])},stroke:{A.mt_color[mid]}")
    cs = [c for tid in tids for c in A.by_topic[tid]]
    must = {rid for c in cs for rid in c.get("must", [])}
    should = {rid for c in cs for rid in c.get("should", [])} - must
    t = [f"# {md(m['name'])}", "", f"[Atlas index](../README.md) › {md(m['name'])}", "",
         f"> **The question:** {md(m['question'])}", "", md(m.get("description", "")), "",
         f"{len(tids)} topics · {len(cs)} concepts · {len(must)} MUST works · {len(should)} SHOULD works", ""]
    if tids:
        t += ["## How its topics connect", "",
              "An arrow from topic A to topic B means concepts in A are prerequisites of (or led to) concepts in B; the number "
              "counts those links. Dashed rounded boxes are other meta-themes (the six most linked), joined to the topics they feed or draw on.", "",
              mermaid(lines), "",
              "## Topics", "", "| Topic | What it covers | Concepts | MUST works |", "|---|---|---|---|"]
        for tid in tids:
            tm = {rid for c in A.by_topic[tid] for rid in c.get("must", [])}
            desc = A.topics[tid]["description"]
            t.append(f"| [{cell(A.topics[tid]['title'])}]({tid}/README.md) | {cell(desc)} | {len(A.by_topic[tid])} | {len(tm)} |")
    else:
        t += ["_No concepts have been filed under this meta-theme yet._"]
    if others:
        t += ["", "## Links to other meta-themes", "", "| Other meta-theme | Links from there into here | Links from here to there |", "|---|---|---|"]
        for om, _ in others.most_common():
            t.append(f"| [{cell(A.mt_by_id[om]['name'])}](../{om}/README.md) | {ext[('in', om)]} | {ext[('out', om)]} |")
    t += ["", LEGEND]
    W.write(f"atlas/{mid}/README.md", "\n".join(t))


def page_topic(A, W, tid):
    tp = A.topics[tid]
    mid = tp["meta_theme"]
    m = A.mt_by_id[mid]
    cs = A.by_topic[tid]
    path = A.topic_path(tid)
    ids = {c["id"] for c in cs}
    shown = sorted(cs, key=lambda c: (-A.degree[c["id"]], c["id"]))[:MAX_NODES]
    shown_ids = {c["id"] for c in shown}
    rest = [c for c in cs if c["id"] not in shown_ids]
    ext = Counter()
    for a, b in A.edges:
        if a in shown_ids and b not in ids:
            ext[b] += 1
        elif b in shown_ids and a not in ids:
            ext[a] += 1
    room = max(0, min(12, MAX_NODES + 10 - len(shown)))
    ext_ids = {x for x, _ in sorted(ext.items(), key=lambda kv: (-kv[1], kv[0]))[:room]}
    lines = ["flowchart LR"]
    for c in shown:
        lines.append(f'  {mm_id("c_", c["id"])}["{mm_label(c["name"])}"]')
    for x in sorted(ext_ids):
        lines.append(f'  {mm_id("c_", x)}(["{mm_label(A.concepts[x]["name"], 34)}"])')
    vis = shown_ids | ext_ids
    edges = sorted((a, b) for a, b in A.edges if a in vis and b in vis and (a in shown_ids or b in shown_ids))
    edges.sort(key=lambda e: (not (e[0] in shown_ids and e[1] in shown_ids), e))
    for a, b in edges[:MAX_EDGES]:
        lines.append(f"  {mm_id('c_', a)} --> {mm_id('c_', b)}")
    lines.append(f"  classDef here fill:{tint(A.mt_color[mid])},stroke:{A.mt_color[mid]}")
    lines.append("  classDef ext fill:#f6f6f6,stroke:#999,stroke-dasharray:4 3")
    if shown_ids:
        lines.append("  class " + ",".join(mm_id("c_", x) for x in sorted(shown_ids)) + " here")
    if ext_ids:
        lines.append("  class " + ",".join(mm_id("c_", x) for x in sorted(ext_ids)) + " ext")
    must = A.must_of_topic(tid)
    t = [f"# {md(tp['title'])}", "",
         f"[Atlas index](../../README.md) › [{md(m['name'])}](../README.md) › {md(tp['title'])}", "",
         md(tp["description"]), "",
         f"{len(cs)} concepts · {len(must)} MUST works", "",
         "## How the ideas connect", "",
         "An arrow from A to B means A comes first: B builds on A, or A led to B. Dashed rounded boxes are concepts from other "
         "topics." + (f" The {len(shown)} most connected concepts are drawn; the rest are listed below the diagram." if rest else ""), "",
         mermaid(lines), ""]
    if rest:
        t += ["Not drawn: " + ", ".join(f"[{md(c['name'])}]({c['id']}.md)" for c in rest) + ".", ""]
    t += ["## Start here: the MUST reading path", "",
          "Ordered from the most accessible (popular, intro) to the most advanced (grad, research), then by year.", ""]
    if must:
        t += ["| # | Work | Year | Level | Type | For |", "|---|---|---|---|---|---|"]
        for i, (r, for_ids) in enumerate(must, 1):
            link = primary_link(r)
            title = f"[{cell(r['title'])}]({link})" if link else cell(r["title"])
            who = cell(authors_short(r.get("authors")))
            fors = ", ".join(f"[{cell(A.concepts[x]['name'])}]({x}.md)" for x in for_ids[:3])
            t.append(f"| {i} | {A.badge(r['id'])}{title}{' — ' + who if who else ''} | {year_str(r.get('year'))} | "
                     f"{cell(r.get('level'))} | {cell(r.get('type'))} | {fors} |")
    else:
        t.append("_No MUST works yet._")
    t += ["", "## Concepts", "", "| Concept | Kind | Since | Difficulty | Status | MUST | SHOULD |", "|---|---|---|---|---|---|---|"]
    for c in cs:
        t.append(f"| [{cell(c['name'])}]({c['id']}.md) | {cell(c.get('kind'))} | {year_str(c.get('origin_year'))} | "
                 f"{stars(c.get('difficulty'))} | {cell(c.get('status'))} | {len(c.get('must', []))} | {len(c.get('should', []))} |")
    t += ["", LEGEND]
    W.write(path, "\n".join(t))


def concept_link(A, from_path, cid):
    c = A.concepts[cid]
    where = ""
    src = A.concepts.get(os.path.splitext(os.path.basename(from_path))[0])
    if src and src["topic"] != c["topic"]:
        where = f" _({md(A.topics[c['topic']]['title'])}"
        where += f", {md(A.mt_by_id[c['meta_theme']]['name'])})_" if src["meta_theme"] != c["meta_theme"] else ")_"
    return f"[{md(c['name'])}]({rel(from_path, A.concept_path(cid))}){where}"


def page_concept(A, W, c):
    cid = c["id"]
    path = A.concept_path(cid)
    tp = A.topics[c["topic"]]
    m = A.mt_by_id[c["meta_theme"]]
    t = [f"# {md(c['name'])}", "",
         f"[Atlas index](../../README.md) › [{md(m['name'])}](../README.md) › [{md(tp['title'])}](README.md) › {md(c['name'])}", ""]
    if c.get("aka"):
        t += [f"_Also known as:_ {md(', '.join(c['aka']))}", ""]
    origin = A.res.get(c.get("origin") or "")
    people = "; ".join(c.get("people") or [])
    t += ["| Kind | Status | Difficulty | Since | People |", "|---|---|---|---|---|",
          f"| {cell(c.get('kind'))} | {cell(c.get('status'))} | {stars(c.get('difficulty'))} | {year_str(c.get('origin_year'))} | {cell(people)} |", ""]
    if origin:
        link = primary_link(origin)
        ot = f"[{md(origin['title'])}]({link})" if link else md(origin["title"])
        t += [f"**Origin work:** {A.badge(origin['id'])}{ot} ({md(authors_short(origin.get('authors')))}, {year_str(origin.get('year'))})", ""]
    t += ["## What it is", "", md(c.get("definition")) or "_No definition yet._", "",
          "## Why it matters in the big picture", "", md(c.get("big_picture")) or "_Not written yet._", ""]
    before = sorted(A.before[cid], key=lambda x: A.concepts[x]["name"].lower())
    after = sorted(A.after[cid], key=lambda x: A.concepts[x]["name"].lower())
    missing = sorted(A.dangling.get(cid, ()))
    t += ["## Builds on", ""]
    t += [f"- {concept_link(A, path, x)}" for x in before] or ["_Nothing listed: a starting point._"]
    t += ["", "## Leads to", ""]
    t += [f"- {concept_link(A, path, x)}" for x in after] or ["_Nothing listed yet._"]
    if missing:
        t += ["", "_Also linked, but not yet in the atlas:_ " + ", ".join(f"`{md(x)}`" for x in missing)]
    for label, field in (("MUST read/watch", "must"), ("SHOULD read/watch", "should")):
        items = [A.res[r] for r in c.get(field, []) if r in A.res]
        t += ["", f"## {label}", ""]
        if not items:
            t.append("_None listed yet._")
        for i, r in enumerate(items, 1):
            t.append(f"{i}. {A.citation(r)}")
    could = [A.res[r] for r in c.get("could", []) if r in A.res]
    if could:
        t += ["", "<details><summary>Also worth a look (COULD)</summary>", ""]
        t += [f"- {A.citation(r, with_summary=False)}" for r in sorted(could, key=level_key)]
        t += ["", "</details>"]
    srcs = ", ".join(c.get("sources") or [])
    t += ["", "---", "", f"_Filed by: {md(srcs)}._" + (" _Moved here from Prize-winning ideas._" if c.get("filed_from") else ""), "", LEGEND]
    W.write(path, "\n".join(t))


def page_reading_list(A, W):
    t = ["# Reading list: every MUST item", "", "[Atlas index](README.md)", "",
         "Grouped by meta-theme, then topic. Inside each topic the list starts with the most accessible works "
         "(popular, intro) and ends with the most advanced (grad, research); ties go by year.", "", LEGEND, ""]
    listed = set()
    for m in A.mts:
        tids = sorted(A.topics_of_mt.get(m["id"], []), key=list(A.topics).index)
        if not tids:
            continue
        t += [f"## {md(m['name'])}", "", f"_{md(m['question'])}_ · [meta-theme page]({m['id']}/README.md)", ""]
        for tid in tids:
            items = A.must_of_topic(tid)
            if not items:
                continue
            t += [f"### [{md(A.topics[tid]['title'])}]({m['id']}/{tid}/README.md)", ""]
            for r, for_ids in items:
                listed.add(r["id"])
                fors = ", ".join(f"[{md(A.concepts[x]['name'])}]({m['id']}/{tid}/{x}.md)" for x in for_ids[:3])
                t.append(f"- {A.citation(r, with_summary=False)} — for {fors}")
            t.append("")
    other = sorted((r for r in A.resources if r["priority"] == "MUST" and r["id"] not in listed), key=level_key)
    if other:
        t += ["## Other works marked MUST", "",
              "A researcher marked these MUST, but no concept lists them as a MUST reading yet.", ""]
        t += [f"- {A.citation(r, with_summary=False)}" for r in other]
    W.write("atlas/READING-LIST.md", "\n".join(t))


# ---------------------------------------------------------------- data exports

def export_data(A, W, site):
    nodes, edges = [], []
    for m in A.mts:
        nodes.append({"id": "mt:" + m["id"], "type": "meta-theme", "label": m["name"], "question": m["question"]})
    for tid, tp in A.topics.items():
        if A.by_topic.get(tid):
            nodes.append({"id": "topic:" + tid, "type": "topic", "label": tp["title"], "meta_theme": tp["meta_theme"]})
            edges.append({"source": "mt:" + tp["meta_theme"], "target": "topic:" + tid, "type": "contains"})
    for c in A.clist:
        nodes.append({"id": "concept:" + c["id"], "type": "concept", "label": c["name"], "meta_theme": c["meta_theme"],
                      "topic": c["topic"], "kind": c.get("kind", ""), "origin_year": c.get("origin_year"),
                      "difficulty": c.get("difficulty"), "status": c.get("status", ""), "page": A.concept_path(c["id"])})
        edges.append({"source": "topic:" + c["topic"], "target": "concept:" + c["id"], "type": "contains"})
    for a, b in sorted(A.edges):
        edges.append({"source": "concept:" + a, "target": "concept:" + b, "type": "prereq"})
    cited = set()
    for c in A.clist:
        for role in ("must", "should", "could"):
            for rid in c.get(role, []):
                if rid in A.res:
                    cited.add(rid)
                    edges.append({"source": "concept:" + c["id"], "target": "resource:" + rid, "type": "cited-by", "role": role})
        if c.get("origin") in A.res:
            cited.add(c["origin"])
            edges.append({"source": "concept:" + c["id"], "target": "resource:" + c["origin"], "type": "cited-by", "role": "origin"})
    for r in A.resources:
        nodes.append({"id": "resource:" + r["id"], "type": "resource", "label": r["title"], "year": r.get("year"),
                      "resource_type": r.get("type", ""), "priority": r.get("priority", ""), "level": r.get("level", ""),
                      "link": primary_link(r), "verification": (A.ver.get(r["id"]) or {}).get("status", "")})
    os.makedirs(os.path.join(site, "data"), exist_ok=True)
    json.dump({"about": "Physics and mathematics atlas graph. Edge types: contains (meta-theme->topic->concept), "
                        "prereq (source comes before target), cited-by (concept -> resource that teaches or originated it; role must/should/could/origin).",
               "nodes": nodes, "edges": edges},
              open(os.path.join(site, "data", "graph.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    keys = [("type", "node"), ("label", "node"), ("meta_theme", "node"), ("topic", "node"), ("year", "node"),
            ("level", "node"), ("priority", "node"), ("link", "node"), ("etype", "edge"), ("role", "edge")]
    g = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">']
    for k, dom in keys:
        g.append(f'  <key id="{k}" for="{dom}" attr.name="{"type" if k == "etype" else k}" attr.type="string"/>')
    g.append('  <graph id="atlas" edgedefault="directed">')
    for n in nodes:
        g.append(f'    <node id="{xml_escape(n["id"], {chr(34): "&quot;"})}">')
        for k, dom in keys:
            if dom != "node":
                continue
            v = n.get(k if k != "year" else "year", n.get("origin_year") if k == "year" else None)
            if v not in (None, ""):
                g.append(f'      <data key="{k}">{xml_escape(str(v))}</data>')
        g.append("    </node>")
    for i, e in enumerate(edges):
        g.append(f'    <edge id="e{i}" source="{xml_escape(e["source"], {chr(34): "&quot;"})}" target="{xml_escape(e["target"], {chr(34): "&quot;"})}">'
                 f'<data key="etype">{e["type"]}</data>' + (f'<data key="role">{e["role"]}</data>' if e.get("role") else "") + "</edge>")
    g += ["  </graph>", "</graphml>"]
    with open(os.path.join(site, "data", "graph.graphml"), "w", encoding="utf-8") as f:
        f.write("\n".join(g) + "\n")
    with open(os.path.join(site, "data", "resources.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        cols = ["id", "type", "title", "authors", "year", "venue", "doi", "arxiv", "isbn", "url", "priority", "level", "role",
                "concepts", "meta_themes", "sources", "researcher_confirmed", "verification", "summary"]
        w.writerow(cols)
        for r in A.resources:
            w.writerow([r["id"], r.get("type"), r["title"], "; ".join(r.get("authors") or []), r.get("year"), r.get("venue"),
                        r.get("doi"), r.get("arxiv"), r.get("isbn"), r.get("url"), r.get("priority"), r.get("level"), r.get("role"),
                        "; ".join(r.get("concepts") or []), "; ".join(r.get("meta_themes") or []), "; ".join(r.get("sources") or []),
                        r.get("confirmed"), (A.ver.get(r["id"]) or {}).get("status", ""), r.get("summary")])
    with open(os.path.join(site, "data", "concepts.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        cols = ["id", "name", "meta_theme", "topic", "kind", "status", "difficulty", "origin_year", "people", "definition",
                "big_picture", "must", "should", "prereqs", "leads_to", "sources", "page"]
        w.writerow(cols)
        for c in A.clist:
            w.writerow([c["id"], c["name"], c["meta_theme"], c["topic"], c.get("kind"), c.get("status"), c.get("difficulty"),
                        c.get("origin_year"), "; ".join(c.get("people") or []), c.get("definition"), c.get("big_picture"),
                        "; ".join(c.get("must") or []), "; ".join(c.get("should") or []), "; ".join(c.get("prereqs") or []),
                        "; ".join(c.get("leads_to") or []), "; ".join(c.get("sources") or []), A.concept_path(c["id"])])


# ---------------------------------------------------------------- interactive viewer

def viewer_data(A):
    res_index, res_list = {}, []

    def ridx(rid):
        if rid not in res_index:
            r = A.res[rid]
            res_index[rid] = len(res_list)
            res_list.append({"t": r["title"], "a": authors_short(r.get("authors")), "y": year_str(r.get("year")),
                             "v": r.get("venue") or "", "u": primary_link(r), "l": r.get("level") or "", "ty": r.get("type") or "",
                             "s": r.get("summary") or "", "vb": (A.ver.get(rid) or {}).get("status", "")})
        return res_index[rid]

    mts = [{"id": m["id"], "n": m["name"], "q": m["question"], "d": m.get("description", ""), "c": A.mt_color[m["id"]]} for m in A.mts]
    topics = [{"id": tid, "n": tp["title"], "mt": tp["meta_theme"], "d": tp["description"]}
              for tid, tp in A.topics.items() if A.by_topic.get(tid)]
    concepts = []
    for c in A.clist:
        concepts.append({"id": c["id"], "n": c["name"], "t": c["topic"], "mt": c["meta_theme"], "aka": c.get("aka", [])[:4],
                         "d": c.get("definition", ""), "b": c.get("big_picture", ""), "y": year_str(c.get("origin_year")),
                         "k": c.get("kind", ""), "s": c.get("status", ""), "df": c.get("difficulty") or 0,
                         "p": (c.get("people") or [])[:5],
                         "m": [ridx(r) for r in c.get("must", []) if r in A.res],
                         "sh": [ridx(r) for r in c.get("should", []) if r in A.res][:15],
                         "page": "../" + A.concept_path(c["id"])})
    return {"mts": mts, "topics": topics, "concepts": concepts, "res": res_list, "edges": sorted([a, b] for a, b in A.edges)}


def write_viewer(A, site):
    data = json.dumps(viewer_data(A), ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/").replace("<!--", "<\\!--")
    html = VIEWER_HTML.replace("__DATA__", data).replace("__SCRIPT__", VIEWER_JS)
    os.makedirs(os.path.join(site, "docs"), exist_ok=True)
    with open(os.path.join(site, "docs", "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


VIEWER_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Physics and Mathematics Atlas: interactive graph</title>
<style>
  :root { --bg:#fbfaf7; --fg:#1d1d1f; --mute:#6b6b70; --line:#e3e1dc; --panel:#ffffff; }
  * { box-sizing: border-box; }
  html, body { margin:0; height:100%; font:14px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; color:var(--fg); background:var(--bg); }
  #app { display:flex; height:100%; }
  #stage { position:relative; flex:1; min-width:0; }
  canvas { display:block; width:100%; height:100%; cursor:grab; }
  canvas.drag { cursor:grabbing; }
  #bar { position:absolute; top:10px; left:10px; right:10px; display:flex; gap:8px; flex-wrap:wrap; align-items:flex-start; pointer-events:none; }
  #bar > * { pointer-events:auto; }
  #searchbox { position:relative; }
  input, select, button { font:inherit; padding:6px 9px; border:1px solid var(--line); border-radius:7px; background:#fff; }
  input#q { width:260px; }
  button { cursor:pointer; }
  #hits { position:absolute; top:36px; left:0; width:340px; max-height:340px; overflow:auto; background:#fff; border:1px solid var(--line); border-radius:7px; display:none; box-shadow:0 6px 20px rgba(0,0,0,.08); }
  #hits div { padding:6px 10px; cursor:pointer; border-bottom:1px solid #f1f0ec; }
  #hits div:hover, #hits div.on { background:#f3f1ec; }
  #hits small { color:var(--mute); }
  #status { position:absolute; bottom:10px; left:10px; color:var(--mute); font-size:12px; background:rgba(251,250,247,.85); padding:3px 7px; border-radius:6px; }
  #legend { position:absolute; bottom:10px; right:10px; background:rgba(255,255,255,.92); border:1px solid var(--line); border-radius:8px; padding:8px 10px; font-size:12px; max-width:290px; }
  #legend div { display:flex; align-items:center; gap:6px; cursor:pointer; }
  #legend span.dot { width:10px; height:10px; border-radius:50%; display:inline-block; flex:none; }
  #panel { width:420px; max-width:45vw; border-left:1px solid var(--line); background:var(--panel); overflow:auto; padding:18px 20px 40px; }
  #panel h1 { font-size:20px; margin:0 0 4px; }
  #panel h2 { font-size:13px; text-transform:uppercase; letter-spacing:.04em; color:var(--mute); margin:18px 0 6px; }
  #panel .crumb { color:var(--mute); font-size:12px; margin-bottom:8px; }
  #panel .crumb a, #panel a.cl { color:inherit; text-decoration:underline; cursor:pointer; }
  #panel .meta { font-size:12px; color:var(--mute); margin:6px 0; }
  #panel ol, #panel ul { padding-left:20px; margin:4px 0; }
  #panel li { margin:5px 0; }
  #panel li .sum { color:#3c3c41; font-size:12.5px; display:block; margin-top:2px; }
  #panel .chip { display:inline-block; padding:1px 7px; margin:2px 3px 2px 0; border-radius:10px; background:#f1efe9; font-size:12px; cursor:pointer; }
  #panel .chip:hover { background:#e6e2d8; }
  #panel a { color:#1a5fb4; }
  .help { color:var(--mute); font-size:12.5px; }
  @media (max-width: 760px) { #app { flex-direction:column; } #panel { width:100%; max-width:none; height:45%; border-left:none; border-top:1px solid var(--line); } input#q { width:180px; } #legend { display:none; } }
</style>
</head>
<body>
<div id="app">
  <div id="stage">
    <canvas id="cv" aria-label="Knowledge graph"></canvas>
    <div id="bar">
      <div id="searchbox"><input id="q" type="search" placeholder="Search concepts, topics…" autocomplete="off"><div id="hits"></div></div>
      <select id="mt"><option value="">All meta-themes</option></select>
      <label style="background:#fff;border:1px solid var(--line);border-radius:7px;padding:5px 9px"><input id="showp" type="checkbox" checked style="padding:0;margin:0 4px 0 0;vertical-align:-1px">prerequisite links</label>
      <button id="fit" title="Fit the whole graph in view">Fit</button>
    </div>
    <div id="legend"></div>
    <div id="status">laying out…</div>
  </div>
  <aside id="panel"></aside>
</div>
<script id="atlas-data" type="application/json">__DATA__</script>
<script>
__SCRIPT__
</script>
</body>
</html>
"""

VIEWER_JS = r"""
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("atlas-data").textContent);
  var cv = document.getElementById("cv"), ctx = cv.getContext("2d");
  var panel = document.getElementById("panel"), statusEl = document.getElementById("status");

  // ---------- build nodes and links
  var nodes = [], byKey = {}, links = [];
  var mtColor = {}, mtIndex = {};
  D.mts.forEach(function (m, i) { mtColor[m.id] = m.c; mtIndex[m.id] = i; });
  function add(n) { n.i = nodes.length; n.deg = 0; n.vx = 0; n.vy = 0; nodes.push(n); byKey[n.key] = n; return n; }
  // meta-themes sit pinned on a ring; each gets room in proportion to the size of its cluster
  var nOf = {}, mtR = {};
  D.concepts.forEach(function (c) { nOf[c.mt] = (nOf[c.mt] || 0) + 1; });
  var ring = 0;
  D.mts.forEach(function (m) { mtR[m.id] = 140 + 34 * Math.sqrt(nOf[m.id] || 0); ring += 2 * mtR[m.id] + 120; });
  var R0 = Math.max(600, ring / (2 * Math.PI)), acc = 0;
  D.mts.forEach(function (m, i) {
    acc += mtR[m.id] + 60;
    var a = 2 * Math.PI * acc / ring - Math.PI / 2;
    acc += mtR[m.id] + 60;
    add({ key: "mt:" + m.id, kind: "mt", mt: m.id, label: m.n, data: m, x: R0 * Math.cos(a), y: R0 * Math.sin(a), pinned: true });
  });
  var topicsOf = {};
  D.topics.forEach(function (t) { (topicsOf[t.mt] = topicsOf[t.mt] || []).push(t); });
  Object.keys(topicsOf).forEach(function (mt) {
    var hub = byKey["mt:" + mt], ts = topicsOf[mt];
    ts.forEach(function (t, j) {
      var a = 2 * Math.PI * j / ts.length, r = 0.55 * mtR[mt];
      add({ key: "topic:" + t.id, kind: "topic", mt: mt, label: t.n, data: t, x: hub.x + r * Math.cos(a), y: hub.y + r * Math.sin(a) });
      links.push({ s: hub, t: byKey["topic:" + t.id], kind: "contains", len: r, k: 0.15 });
    });
  });
  var conceptsOf = {};
  D.concepts.forEach(function (c) { (conceptsOf[c.t] = conceptsOf[c.t] || []).push(c); });
  Object.keys(conceptsOf).forEach(function (tid) {
    var hub = byKey["topic:" + tid], cs = conceptsOf[tid];
    if (!hub) return;
    cs.forEach(function (c, j) {
      var a = 2 * Math.PI * j / cs.length, r = 60 + 8 * Math.sqrt(cs.length);
      var n = add({ key: "concept:" + c.id, kind: "concept", mt: c.mt, label: c.n, data: c, x: hub.x + r * Math.cos(a), y: hub.y + r * Math.sin(a) });
      links.push({ s: hub, t: n, kind: "contains", len: 30 + 6 * Math.sqrt(cs.length), k: 0.08 });
    });
  });
  D.edges.forEach(function (e) {
    var a = byKey["concept:" + e[0]], b = byKey["concept:" + e[1]];
    if (a && b) links.push({ s: a, t: b, kind: "prereq", len: 90, k: (a.data.t === b.data.t ? 0.015 : a.mt === b.mt ? 0.002 : 0.0003) });
  });
  links.forEach(function (l) { l.s.deg++; l.t.deg++; });
  nodes.forEach(function (n) {
    n.r = n.kind === "mt" ? 22 : n.kind === "topic" ? 11 : 3.2 + 1.3 * Math.sqrt(Math.max(0, n.deg - 1));
    n.label = n.label || "";
  });
  var nbr = nodes.map(function () { return []; });
  links.forEach(function (l) { nbr[l.s.i].push(l.t.i); nbr[l.t.i].push(l.s.i); });

  // ---------- force layout (springs, grid-local repulsion, exact repulsion between hubs)
  var alpha = 1, ticks = 0, MAXT = 420;
  var hubs = nodes.filter(function (n) { return n.kind !== "concept"; });
  function tick() {
    var i, j, n, m, dx, dy, d2, d, f, CELL = 90, grid = {};
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      var gx = Math.floor(n.x / CELL), gy = Math.floor(n.y / CELL), key = gx + "," + gy;
      (grid[key] = grid[key] || []).push(n);
      n.gx = gx; n.gy = gy;
    }
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      for (var ox = -1; ox <= 1; ox++) for (var oy = -1; oy <= 1; oy++) {
        var cell = grid[(n.gx + ox) + "," + (n.gy + oy)];
        if (!cell) continue;
        for (j = 0; j < cell.length; j++) {
          m = cell[j];
          if (m.i <= n.i) continue;
          dx = n.x - m.x; dy = n.y - m.y; d2 = dx * dx + dy * dy + 0.01;
          if (d2 > CELL * CELL) continue;
          d = Math.sqrt(d2);
          f = (900 + 40 * (n.r + m.r)) / d2 * alpha;
          dx /= d; dy /= d;
          n.vx += dx * f; n.vy += dy * f; m.vx -= dx * f; m.vy -= dy * f;
        }
      }
    }
    for (i = 0; i < hubs.length; i++) for (j = i + 1; j < hubs.length; j++) {
      n = hubs[i]; m = hubs[j];
      dx = n.x - m.x; dy = n.y - m.y; d2 = dx * dx + dy * dy + 1; d = Math.sqrt(d2);
      var q = (n.kind === "mt" && m.kind === "mt") ? 0 : (n.mt === m.mt ? 6e4 : 2e4);
      f = q / d2 * alpha; dx /= d; dy /= d;
      n.vx += dx * f; n.vy += dy * f; m.vx -= dx * f; m.vy -= dy * f;
    }
    for (i = 0; i < links.length; i++) {
      var l = links[i];
      dx = l.t.x - l.s.x; dy = l.t.y - l.s.y; d = Math.sqrt(dx * dx + dy * dy) + 0.01;
      f = (d - l.len) * l.k * alpha; dx /= d; dy /= d;
      l.s.vx += dx * f; l.s.vy += dy * f; l.t.vx -= dx * f; l.t.vy -= dy * f;
    }
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      if (n.pinned) { n.vx = 0; n.vy = 0; continue; }
      var sp = Math.sqrt(n.vx * n.vx + n.vy * n.vy), cap = 60;
      if (sp > cap) { n.vx *= cap / sp; n.vy *= cap / sp; }
      if (n !== dragNode) { n.x += n.vx; n.y += n.vy; }
      n.vx *= 0.55; n.vy *= 0.55;
    }
    ticks++; alpha = Math.max(0.02, 1 - ticks / MAXT);
  }

  // ---------- view
  var view = { x: 0, y: 0, s: 0.2 }, W = 0, H = 0, dpr = window.devicePixelRatio || 1;
  function resize() {
    var r = cv.getBoundingClientRect(); W = r.width; H = r.height;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    draw();
  }
  function fit() {
    var x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    nodes.forEach(function (n) { if (!visible(n)) return; x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x); y1 = Math.max(y1, n.y); });
    if (!isFinite(x0)) return;
    view.s = Math.min(W / (x1 - x0 + 200), H / (y1 - y0 + 200));
    view.x = (x0 + x1) / 2; view.y = (y0 + y1) / 2; draw();
  }
  function toScreen(x, y) { return [(x - view.x) * view.s + W / 2, (y - view.y) * view.s + H / 2]; }
  function toWorld(px, py) { return [(px - W / 2) / view.s + view.x, (py - H / 2) / view.s + view.y]; }

  var filterMt = "", showPrereq = true, selected = null, hover = null, hl = null;
  function visible(n) { return !filterMt || n.mt === filterMt; }
  function draw() {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    var i, l, a, b;
    ctx.lineWidth = 1;
    for (i = 0; i < links.length; i++) {
      l = links[i];
      if (l.kind === "prereq" && !showPrereq) continue;
      var on = visible(l.s) && visible(l.t);
      var lit = hl && (hl[l.s.i] && hl[l.t.i]) && (l.s === selected || l.t === selected);
      if (!on && !lit) continue;
      a = toScreen(l.s.x, l.s.y); b = toScreen(l.t.x, l.t.y);
      if (l.kind === "prereq") ctx.strokeStyle = lit ? "rgba(200,60,40,.9)" : (hl ? "rgba(120,120,120,.05)" : "rgba(120,120,120,.16)");
      else ctx.strokeStyle = lit ? "rgba(40,40,40,.6)" : (hl ? "rgba(0,0,0,.03)" : "rgba(0,0,0,.08)");
      ctx.lineWidth = lit ? 1.6 : 1;
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
      if (lit && l.kind === "prereq") arrow(a, b, l.t.r * view.s);
    }
    for (i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      var vis = visible(n), dim = (hl && !hl[n.i]) || !vis;
      a = toScreen(n.x, n.y);
      var r = Math.max(1.5, n.r * Math.min(0.9, Math.max(view.s, 0.25)) * (n.kind === "concept" ? 1.6 : 1.1));
      if (a[0] < -50 || a[1] < -50 || a[0] > W + 50 || a[1] > H + 50) continue;
      ctx.globalAlpha = dim ? (vis ? 0.12 : 0.04) : 1;
      ctx.fillStyle = mtColor[n.mt] || "#888";
      ctx.beginPath(); ctx.arc(a[0], a[1], r, 0, 2 * Math.PI); ctx.fill();
      if (n.kind !== "concept") { ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.stroke(); }
      if (n === selected || n === hover) { ctx.strokeStyle = "#111"; ctx.lineWidth = 2; ctx.stroke(); }
      var showLabel = n.kind === "mt" || (n.kind === "topic" && view.s > 0.5) || (n.kind === "concept" && view.s > 1.3) ||
                      n === selected || n === hover || (hl && hl[n.i] && n.kind === "concept");
      if (showLabel && !dim) {
        ctx.font = (n.kind === "mt" ? "700 15px " : n.kind === "topic" ? "600 12px " : "11px ") + "-apple-system, Segoe UI, sans-serif";
        ctx.fillStyle = "#1d1d1f"; ctx.strokeStyle = "rgba(251,250,247,.9)"; ctx.lineWidth = 3;
        var txt = n.label.length > 48 ? n.label.slice(0, 46) + "…" : n.label;
        ctx.strokeText(txt, a[0] + r + 3, a[1] + 4); ctx.fillText(txt, a[0] + r + 3, a[1] + 4);
      }
    }
    ctx.globalAlpha = 1;
  }
  function arrow(a, b, rr) {
    var dx = b[0] - a[0], dy = b[1] - a[1], d = Math.sqrt(dx * dx + dy * dy) || 1;
    var ux = dx / d, uy = dy / d, tx = b[0] - ux * (rr + 3), ty = b[1] - uy * (rr + 3);
    ctx.fillStyle = "rgba(200,60,40,.9)";
    ctx.beginPath(); ctx.moveTo(tx, ty); ctx.lineTo(tx - ux * 8 - uy * 4, ty - uy * 8 + ux * 4); ctx.lineTo(tx - ux * 8 + uy * 4, ty - uy * 8 - ux * 4); ctx.fill();
  }

  // ---------- interaction
  function pick(px, py) {
    var w = toWorld(px, py), best = null, bd = Infinity;
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (!visible(n)) continue;
      var dx = n.x - w[0], dy = n.y - w[1], d = Math.sqrt(dx * dx + dy * dy);
      var rr = Math.max(n.r * 1.6, 7 / view.s);
      if (d < rr && d < bd) { bd = d; best = n; }
    }
    return best;
  }
  var dragging = false, dragNode = null, last = null, moved = false;
  cv.addEventListener("mousedown", function (e) {
    var r = cv.getBoundingClientRect(); last = [e.clientX - r.left, e.clientY - r.top]; moved = false;
    dragNode = pick(last[0], last[1]); dragging = true; cv.classList.add("drag");
  });
  window.addEventListener("mousemove", function (e) {
    var r = cv.getBoundingClientRect(), p = [e.clientX - r.left, e.clientY - r.top];
    if (dragging) {
      var dx = p[0] - last[0], dy = p[1] - last[1];
      if (Math.abs(dx) + Math.abs(dy) > 2) moved = true;
      if (dragNode && moved) { dragNode.x += dx / view.s; dragNode.y += dy / view.s; }
      else if (!dragNode) { view.x -= dx / view.s; view.y -= dy / view.s; }
      last = p; draw();
    } else if (e.target === cv) {
      var h = pick(p[0], p[1]);
      if (h !== hover) { hover = h; cv.title = h ? h.label : ""; draw(); }
    }
  });
  window.addEventListener("mouseup", function () {
    if (dragging && !moved) select(dragNode, false);
    dragging = false; dragNode = null; cv.classList.remove("drag");
  });
  cv.addEventListener("wheel", function (e) {
    e.preventDefault();
    var r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    var before = toWorld(px, py);
    view.s *= Math.exp(-e.deltaY * 0.0015);
    view.s = Math.max(0.02, Math.min(8, view.s));
    var after = toWorld(px, py);
    view.x += before[0] - after[0]; view.y += before[1] - after[1];
    draw();
  }, { passive: false });
  // touch: one finger pans, two fingers zoom
  var touches = null;
  cv.addEventListener("touchstart", function (e) { touches = Array.prototype.map.call(e.touches, function (t) { return [t.clientX, t.clientY]; }); }, { passive: true });
  cv.addEventListener("touchmove", function (e) {
    e.preventDefault();
    var now = Array.prototype.map.call(e.touches, function (t) { return [t.clientX, t.clientY]; });
    if (touches && now.length === 1 && touches.length === 1) { view.x -= (now[0][0] - touches[0][0]) / view.s; view.y -= (now[0][1] - touches[0][1]) / view.s; }
    if (touches && now.length === 2 && touches.length === 2) {
      var d0 = Math.hypot(touches[0][0] - touches[1][0], touches[0][1] - touches[1][1]), d1 = Math.hypot(now[0][0] - now[1][0], now[0][1] - now[1][1]);
      if (d0 > 0) view.s = Math.max(0.02, Math.min(8, view.s * d1 / d0));
    }
    touches = now; draw();
  }, { passive: false });
  cv.addEventListener("touchend", function (e) {
    if (e.changedTouches.length === 1 && e.touches.length === 0) {
      var r = cv.getBoundingClientRect(), t = e.changedTouches[0], n = pick(t.clientX - r.left, t.clientY - r.top);
      if (n) select(n, false);
    }
  });

  function select(n, center) {
    selected = n;
    if (n) {
      hl = {}; hl[n.i] = true; nbr[n.i].forEach(function (j) { hl[j] = true; });
      if (center) { view.x = n.x; view.y = n.y; if (view.s < 0.9) view.s = n.kind === "concept" ? 1.2 : n.kind === "topic" ? 0.6 : 0.3; }
      try { history.replaceState(null, "", "#" + encodeURIComponent(n.key)); } catch (err) {}
    } else { hl = null; }
    showPanel(n); draw();
  }

  // ---------- side panel (built with DOM calls only: no HTML from the data is ever parsed)
  function el(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (k === "text") e.textContent = attrs[k]; else if (k === "cls") e.className = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (k) { if (k) e.appendChild(typeof k === "string" ? document.createTextNode(k) : k); });
    return e;
  }
  function safeUrl(u) { return /^https?:\/\//i.test(u || "") ? u : ""; }
  function nodeLink(key, text) {
    var a = el("a", { cls: "cl", text: text }); a.addEventListener("click", function () { select(byKey[key], true); }); return a;
  }
  function chip(key) {
    var n = byKey[key]; if (!n) return null;
    var s = el("span", { cls: "chip", text: n.label }); s.style.borderLeft = "3px solid " + (mtColor[n.mt] || "#999");
    s.addEventListener("click", function () { select(n, true); }); return s;
  }
  var BADGE = { verified: "✅ ", reachable: "🔗 ", blocked: "🔒 ", mismatch: "⚠️ ", dead: "⚠️ ", unverified: "⚠️ " };
  function resItem(ix) {
    var r = D.res[ix], u = safeUrl(r.u);
    var head = u ? el("a", { href: u, target: "_blank", rel: "noopener noreferrer", text: r.t }) : el("b", { text: r.t });
    var meta = [r.a, r.y, r.v].filter(Boolean).join(", ");
    var tags = [r.l, r.ty].filter(Boolean).join(" · ");
    return el("li", null, [BADGE[r.vb] || "", head, meta ? " — " + meta : "", tags ? el("span", { cls: "meta", text: "  [" + tags + "]" }) : null,
                           r.s ? el("span", { cls: "sum", text: r.s }) : null]);
  }
  function section(title, kids) { var f = document.createDocumentFragment(); f.appendChild(el("h2", { text: title })); kids.forEach(function (k) { if (k) f.appendChild(k); }); return f; }
  function showPanel(n) {
    panel.textContent = "";
    if (!n) { intro(); return; }
    var d = n.data, mt = byKey["mt:" + n.mt];
    if (n.kind === "mt") {
      panel.appendChild(el("div", { cls: "crumb", text: "Meta-theme" }));
      panel.appendChild(el("h1", { text: d.n }));
      panel.appendChild(el("p", null, [el("i", { text: d.q })]));
      panel.appendChild(el("p", { text: d.d }));
      var ts = (topicsOf[d.id] || []);
      panel.appendChild(section("Topics (" + ts.length + ")", [el("div", null, ts.map(function (t) { return chip("topic:" + t.id); }))]));
      return;
    }
    if (n.kind === "topic") {
      panel.appendChild(el("div", { cls: "crumb" }, [nodeLink(mt.key, mt.label)]));
      panel.appendChild(el("h1", { text: d.n }));
      panel.appendChild(el("p", { text: d.d }));
      var cs = conceptsOf[d.id] || [];
      panel.appendChild(section("Concepts (" + cs.length + ")", [el("div", null, cs.map(function (c) { return chip("concept:" + c.id); }))]));
      return;
    }
    var tp = byKey["topic:" + d.t];
    panel.appendChild(el("div", { cls: "crumb" }, [nodeLink(mt.key, mt.label), " › ", tp ? nodeLink(tp.key, tp.label) : ""]));
    panel.appendChild(el("h1", { text: d.n }));
    if (d.aka && d.aka.length) panel.appendChild(el("div", { cls: "meta", text: "Also known as: " + d.aka.join(", ") }));
    var stars = d.df ? "★★★★★".slice(0, d.df) + "☆☆☆☆☆".slice(0, 5 - d.df) : "";
    panel.appendChild(el("div", { cls: "meta", text: [d.k, d.s, stars, d.y, (d.p || []).join("; ")].filter(Boolean).join(" · ") }));
    if (d.d) panel.appendChild(section("What it is", [el("p", { text: d.d })]));
    if (d.b) panel.appendChild(section("Why it matters in the big picture", [el("p", { text: d.b })]));
    var pre = [], post = [];
    links.forEach(function (l) { if (l.kind !== "prereq") return; if (l.t === n) pre.push(l.s.key); if (l.s === n) post.push(l.t.key); });
    if (pre.length) panel.appendChild(section("Builds on", [el("div", null, pre.map(chip))]));
    if (post.length) panel.appendChild(section("Leads to", [el("div", null, post.map(chip))]));
    panel.appendChild(section("MUST read/watch", [d.m.length ? el("ol", null, d.m.map(resItem)) : el("p", { cls: "help", text: "None listed yet." })]));
    if (d.sh.length) panel.appendChild(section("SHOULD read/watch", [el("ol", null, d.sh.map(resItem))]));
    panel.appendChild(el("p", { cls: "help" }, [el("a", { href: d.page, text: "Open the atlas page for this concept" })]));
  }
  function intro() {
    panel.appendChild(el("h1", { text: "Physics and Mathematics Atlas" }));
    panel.appendChild(el("p", { text: D.concepts.length + " concepts in " + D.topics.length + " topics and " + D.mts.length + " meta-themes, with " + D.res.length + " linked works." }));
    panel.appendChild(el("p", { cls: "help", text: "Big dots are meta-themes, medium dots are topics, small dots are concepts (bigger = more connected). Click a dot to read about it. Scroll to zoom, drag the background to pan, drag a dot to move it. Use the search box or the meta-theme filter at the top. Red arrows on a selected concept point from what comes first to what builds on it." }));
    panel.appendChild(section("Meta-themes", D.mts.map(function (m) {
      var p = el("p", null, [chip("mt:" + m.id), el("br"), el("span", { cls: "help", text: m.q })]); return p;
    })));
  }

  // ---------- search, filter, legend
  var q = document.getElementById("q"), hits = document.getElementById("hits"), cur = -1, hitList = [];
  function norm(s) { return (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  q.addEventListener("input", function () {
    var s = norm(q.value.trim()); hits.textContent = ""; hitList = []; cur = -1;
    if (!s) { hits.style.display = "none"; return; }
    nodes.forEach(function (n) {
      var hay = norm(n.label + " " + ((n.data && n.data.aka) || []).join(" ") + " " + (n.kind === "concept" ? n.data.id : ""));
      var p = hay.indexOf(s);
      if (p >= 0) hitList.push([p === 0 ? 0 : 1, n.kind === "concept" ? 1 : 0, n.label.length, n]);
    });
    hitList.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1] || a[2] - b[2]; });
    hitList = hitList.slice(0, 30).map(function (h) { return h[3]; });
    hitList.forEach(function (n, k) {
      var where = n.kind === "concept" ? (byKey["topic:" + n.data.t] || {}).label : n.kind === "topic" ? "topic" : "meta-theme";
      var row = el("div", null, [n.label, " ", el("small", { text: where || "" })]);
      row.addEventListener("mousedown", function (e) { e.preventDefault(); choose(n); });
      hits.appendChild(row);
    });
    hits.style.display = hitList.length ? "block" : "none";
  });
  function choose(n) { hits.style.display = "none"; if (filterMt && n.mt !== filterMt) { filterMt = ""; mtSel.value = ""; } select(n, true); }
  q.addEventListener("keydown", function (e) {
    var rows = hits.children;
    if (e.key === "ArrowDown") { cur = Math.min(rows.length - 1, cur + 1); }
    else if (e.key === "ArrowUp") { cur = Math.max(0, cur - 1); }
    else if (e.key === "Enter") { if (hitList[cur < 0 ? 0 : cur]) choose(hitList[cur < 0 ? 0 : cur]); return; }
    else if (e.key === "Escape") { hits.style.display = "none"; return; }
    else return;
    e.preventDefault();
    Array.prototype.forEach.call(rows, function (r, k) { r.className = k === cur ? "on" : ""; });
  });
  q.addEventListener("blur", function () { setTimeout(function () { hits.style.display = "none"; }, 150); });
  var mtSel = document.getElementById("mt"), legend = document.getElementById("legend");
  D.mts.forEach(function (m) {
    mtSel.appendChild(el("option", { value: m.id, text: m.n }));
    var row = el("div", null, [el("span", { cls: "dot" }), m.n]);
    row.firstChild.style.background = m.c;
    row.addEventListener("click", function () { mtSel.value = filterMt === m.id ? "" : m.id; mtSel.dispatchEvent(new Event("change")); });
    legend.appendChild(row);
  });
  mtSel.addEventListener("change", function () { filterMt = mtSel.value; if (selected && !visible(selected)) select(null); fit(); });
  document.getElementById("showp").addEventListener("change", function (e) { showPrereq = e.target.checked; draw(); });
  document.getElementById("fit").addEventListener("click", fit);
  window.addEventListener("resize", resize);

  // ---------- run
  resize(); fit(); intro();
  function run() {
    var t0 = Date.now();
    while (ticks < MAXT && Date.now() - t0 < 30) tick();
    if (ticks % 40 < 3 || ticks >= MAXT) fit(); else draw();
    statusEl.textContent = ticks < MAXT ? "laying out… " + Math.round(100 * ticks / MAXT) + "%" :
      nodes.length + " nodes · " + links.length + " links · scroll to zoom, drag to pan, click a dot";
    if (ticks < MAXT) requestAnimationFrame(run);
    else if (location.hash) { var n = byKey[decodeURIComponent(location.hash.slice(1))] || byKey["concept:" + decodeURIComponent(location.hash.slice(1))]; if (n) select(n, true); }
  }
  requestAnimationFrame(run);
  window.__atlas = { nodes: nodes, links: links, select: select, byKey: byKey, done: function () { return ticks >= MAXT; } };
})();
"""


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--merged-dir", default=os.path.join(ROOT, "data", "merged"))
    ap.add_argument("--site-dir", default=ROOT)
    args = ap.parse_args()
    taxonomy = json.load(open(os.path.join(TOOLS, "taxonomy.json"), encoding="utf-8"))
    resources = load(os.path.join(args.merged_dir, "resources.json"), [])
    concepts = load(os.path.join(args.merged_dir, "concepts.json"), [])
    ver = load(os.path.join(args.merged_dir, "verification.json"), {})
    concepts = [c for c in concepts if c.get("topic") in taxonomy["topics"]]
    A = Atlas(resources, concepts, ver, taxonomy)
    W = Writer(args.site_dir)
    page_index(A, W)
    for m in A.mts:
        page_meta_theme(A, W, m)
    for tid in A.topics:
        if A.by_topic.get(tid):
            page_topic(A, W, tid)
    for c in A.clist:
        page_concept(A, W, c)
    page_reading_list(A, W)
    W.prune("atlas")
    export_data(A, W, args.site_dir)
    write_viewer(A, args.site_dir)
    print(f"rendered {len(A.mts)} meta-themes, {sum(1 for t in A.topics if A.by_topic.get(t))} topics, {len(A.clist)} concepts, "
          f"{len(A.resources)} resources ({len(ver)} with verification) into {args.site_dir}")


if __name__ == "__main__":
    sys.exit(main())
