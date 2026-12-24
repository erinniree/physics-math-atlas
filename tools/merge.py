#!/usr/bin/env python3
"""Merge the researchers' JSON Lines files into one de-duplicated catalogue and concept graph.

Input : data/raw/<slug>.resources.jsonl, data/raw/<slug>.concepts.jsonl, tools/taxonomy.json
Output: data/merged/resources.json, data/merged/concepts.json, data/merged/merge_report.json

Resources are de-duplicated by DOI, arXiv id, ISBN, then by normalised title + first-author family name + year
(any year for books, which come in editions). Concepts are merged by id, then near-duplicate ids or names are
folded into one (anchor ids win). Every reference (concept -> resource key, concept -> concept id,
resource -> concept id) is rewritten through the alias maps.

Standard library only; safe to rerun on partial files.
Run:  python3 tools/merge.py [--raw-dir DIR] [--out-dir DIR]
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
PRIORITY_RANK = {"MUST": 0, "SHOULD": 1, "COULD": 2}
LEVEL_RANK = {"popular": 0, "intro": 1, "undergrad": 2, "grad": 3, "research": 4}
BOOKISH = {"book", "textbook", "popular-book", "historical-text", "lecture-notes", "course", "encyclopedia", "survey"}
STOP = {"a", "an", "the", "of", "and", "for", "in", "on", "to", "with", "is", "by", "from", "at", "as", "its", "their"}
EDITION = re.compile(r"\b(\d+(st|nd|rd|th)|first|second|third|fourth|fifth|sixth|revised|new|anniversary|expanded)\s+ed(ition|\.)?\b|\bed(ition|\.)\b")
PART = re.compile(r"^(i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii|\d{1,2})$")


def load_taxonomy():
    return json.load(open(os.path.join(TOOLS, "taxonomy.json"), encoding="utf-8"))


def ascii_fold(s):
    return unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()


def norm_title(t):
    t = ascii_fold(t).lower().replace("&", " and ")
    t = EDITION.sub(" ", t)
    t = re.sub(r"[^a-z0-9]+", " ", t)
    words = [w for w in t.split() if w not in STOP]
    return " ".join(words)


def family(authors):
    """Family name of the first author, folded. Accepts 'Family, Given' or 'Given Family'."""
    if not authors:
        return ""
    a = authors[0] if isinstance(authors, list) else str(authors)
    a = ascii_fold(str(a)).strip()
    if not a:
        return ""
    fam = a.split(",")[0] if "," in a else a.split()[-1]
    return re.sub(r"[^a-z]", "", fam.lower())


def norm_doi(d):
    d = str(d or "").strip().lower()
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", d)
    return d.rstrip(".") if d.startswith("10.") else ""


def norm_arxiv(a):
    a = str(a or "").strip().lower()
    a = re.sub(r"^(https?://arxiv\.org/(abs|pdf)/|arxiv:)", "", a)
    a = re.sub(r"(v\d+)?(\.pdf)?$", "", a)
    return a if re.match(r"^(\d{4}\.\d{4,5}|[a-z\-]+(\.[a-z]{2})?/\d{7})$", a) else ""


def isbn13(raw):
    """Every ISBN in a field, as ISBN-13 strings."""
    out = []
    for part in re.split(r"[,;/]| or ", str(raw or "")):
        s = re.sub(r"[^0-9Xx]", "", part).upper()
        if len(s) == 10:
            core = "978" + s[:9]
            s = core + str((10 - sum((1 if i % 2 == 0 else 3) * int(c) for i, c in enumerate(core)) % 10) % 10)
        if len(s) == 13 and s.isdigit():
            out.append(s)
    return out


def parse_year(y):
    """1687 -> 1687, '-300' or 'c. 300 BC' -> -300, 'c.820' -> 820, '1831-1855' -> 1831."""
    if isinstance(y, bool) or y is None:
        return None
    if isinstance(y, (int, float)):
        return int(y)
    s = str(y)
    m = re.search(r"(\d{1,4})\s*(bc|bce|b\.c)", s, re.I)
    if m:
        return -int(m.group(1))
    m = re.search(r"-?\d{1,4}", s)
    if not m:
        return None
    v = int(m.group(0))
    return v


def slugify(s):
    s = ascii_fold(s).strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def concept_key(s):
    """Loose form of a concept id or name, for near-duplicate detection."""
    s = ascii_fold(s).lower().replace("'s", "").replace("&", " and ")
    s = s.replace("fibre", "fiber").replace("centre", "center").replace("schroedinger", "schrodinger")
    toks = []
    for w in re.split(r"[^a-z0-9]+", s):
        if not w or w in STOP:
            continue
        w = re.sub(r"is(ation|e|ed|ing)$", r"iz\1", w)
        if len(w) > 3 and w.endswith("s") and not w.endswith("ss") and not w.endswith("ics"):
            w = w[:-1]
        toks.append(w)
    return "-".join(toks)


def read_jsonl(path, bad):
    rows = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            line = line.strip().rstrip(",")
            if not line or line.startswith("```") or line.startswith("//"):
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                bad.append({"file": os.path.basename(path), "line": n, "error": str(e)[:120]})
                continue
            if isinstance(obj, dict):
                obj["_line"] = n
                rows.append(obj)
            else:
                bad.append({"file": os.path.basename(path), "line": n, "error": "not a JSON object"})
    return rows


def as_list(v):
    if v is None or v == "":
        return []
    if isinstance(v, list):
        return [x for x in v if x not in (None, "")]
    if isinstance(v, str):
        return [x.strip() for x in re.split(r";|\|", v) if x.strip()]
    return [v]


def slug_of(path):
    return os.path.basename(path).split(".")[0]


class UnionFind:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, i):
        while self.p[i] != i:
            self.p[i] = self.p[self.p[i]]
            i = self.p[i]
        return i

    def union(self, i, j):
        a, b = self.find(i), self.find(j)
        if a != b:
            self.p[max(a, b)] = min(a, b)


# ---------------------------------------------------------------- resources

def prep_resource(r, slug):
    if isinstance(r.get("authors"), str):
        r["authors"] = [x.strip() for x in re.split(r";| and ", r["authors"]) if x.strip()]
    r["authors"] = [str(a) for a in (r.get("authors") or []) if a]
    r["_src"] = slug
    r["_nt"] = norm_title(r.get("title"))
    r["_tok"] = set(r["_nt"].split())
    r["_fam"] = family(r.get("authors"))
    r["_y"] = parse_year(r.get("year"))
    r["_doi"] = norm_doi(r.get("doi"))
    r["_arxiv"] = norm_arxiv(r.get("arxiv"))
    r["_isbn"] = isbn13(r.get("isbn"))
    r["_key"] = str(r.get("key") or "").strip()
    p = str(r.get("priority") or "").upper().strip()
    r["priority"] = p if p in PRIORITY_RANK else "COULD"
    return r


def years_ok(a, b):
    if a["_y"] is None or b["_y"] is None or abs(a["_y"] - b["_y"]) <= 1:
        return True
    return (a.get("type") in BOOKISH) and (b.get("type") in BOOKISH)


def same_work(a, b, conflicts=None):
    if a["_doi"] and a["_doi"] == b["_doi"]:
        return True
    same_parts = {w for w in a["_tok"] if PART.match(w)} == {w for w in b["_tok"] if PART.match(w)}
    # Different DOIs mean different works (e.g. two papers with the same title, author and year), even when one
    # DOI may be a researcher's mistake: never fold them, report the pair for a human to check.
    if a["_doi"] and b["_doi"]:
        if conflicts is not None and a["_nt"] == b["_nt"] and a["_fam"] == b["_fam"]:
            conflicts.append({"title": a.get("title"), "dois": sorted({a["_doi"], b["_doi"]}),
                              "sources": sorted({a["_src"], b["_src"]}), "resolution": "kept apart; check whether both DOIs are right"})
        return False
    if a["_arxiv"] and b["_arxiv"] and a["_arxiv"] != b["_arxiv"]:
        return False
    old_book = {"historical-text", "book"}
    if (a.get("type") in old_book and b.get("type") in old_book and a["_fam"] and a["_fam"] == b["_fam"]
            and a["_y"] is not None and a["_y"] == b["_y"] and a["_y"] < 1800):
        return True  # one early-modern book per author and year: original title and translation title
    if not same_parts:
        return False  # part I and part II, volume 1 and volume 2
    fam_ok = not a["_fam"] or not b["_fam"] or a["_fam"] == b["_fam"]
    if a["_key"] and a["_key"] == b["_key"] and a["_fam"] == b["_fam"] and a["_y"] == b["_y"]:
        return True
    if a["_nt"] and a["_nt"] == b["_nt"]:
        return fam_ok and years_ok(a, b)
    if not (a["_fam"] and a["_fam"] == b["_fam"] and years_ok(a, b)):
        return False
    ta, tb = a["_tok"], b["_tok"]
    if len(ta) < 2 or len(tb) < 2:
        return False
    if len(ta & tb) / len(ta | tb) >= 0.85:
        return True
    # one title is the other plus a subtitle
    sa, sb = a["_nt"], b["_nt"]
    short = min(len(ta), len(tb))
    return short >= 2 and (sa.startswith(sb + " ") or sb.startswith(sa + " "))


def richness(r):
    fields = ("doi", "arxiv", "isbn", "url", "venue", "summary", "level", "role", "year")
    return (sum(1 for f in fields if r.get(f)) + (2 if r.get("confirmed") is True else 0)
            + len(r.get("authors") or []) * 0.1 + min(len(str(r.get("summary") or "")), 600) / 200)


def merge_resources(raw, report):
    uf = UnionFind(len(raw))
    blocks = defaultdict(list)
    conflicts = []
    for i, r in enumerate(raw):
        keys = set()
        if r["_doi"]:
            keys.add("d:" + r["_doi"])
        if r["_arxiv"]:
            keys.add("x:" + r["_arxiv"])
        for s in r["_isbn"]:
            keys.add("i:" + s)
        if r["_nt"]:
            keys.add("t:" + r["_nt"])
        if r["_key"]:
            keys.add("k:" + r["_key"].lower())
        if r["_fam"]:
            keys.add("f:" + r["_fam"])
        for k in keys:
            blocks[k].append(i)
    for k, idx in blocks.items():
        if len(idx) < 2 or len(idx) > 600:
            continue
        for a in range(len(idx)):
            for b in range(a + 1, len(idx)):
                i, j = idx[a], idx[b]
                if uf.find(i) != uf.find(j) and same_work(raw[i], raw[j], conflicts):
                    uf.union(i, j)
    groups = defaultdict(list)
    for i in range(len(raw)):
        groups[uf.find(i)].append(raw[i])

    merged, used = [], set()
    slug_key = {}                  # (slug, key) -> merged id
    global_key = defaultdict(set)  # key -> merged ids
    for members in sorted(groups.values(), key=lambda m: min(x["_src"] + str(x["_line"]) for x in m)):
        members.sort(key=richness, reverse=True)
        best = members[0]

        def first(field, members=members):
            for m in members:
                v = m.get(field)
                if v not in (None, "", []):
                    return v
            return ""

        dois = sorted({m["_doi"] for m in members if m["_doi"]})
        if len(dois) > 1:
            conflicts.append({"title": best.get("title"), "dois": dois, "sources": sorted({m["_src"] for m in members}),
                              "resolution": "merged (same title, first author and year); check which DOI is right"})
        years = [m["_y"] for m in members if m["_y"] is not None]
        year = best["_y"] if best["_y"] is not None else (min(years) if years else None)
        key_votes = Counter(m["_key"] for m in members if m["_key"])
        if key_votes:
            top = max(key_votes.values())
            base = best["_key"] if key_votes.get(best["_key"]) == top else sorted(k for k, v in key_votes.items() if v == top)[0]
        else:
            word = next((w for w in best["_nt"].split() if len(w) > 2), "x")
            base = f"{best['_fam'] or 'anon'}{year if year is not None else 'nd'}{word}"
        base = re.sub(r"[^a-z0-9\-]+", "", ascii_fold(base).lower()) or "item"
        rid, n = base, 1
        while rid in used:
            n += 1
            rid = f"{base}-{n}"
        used.add(rid)
        prio = min((m["priority"] for m in members), key=PRIORITY_RANK.get)
        summaries = sorted((str(m.get("summary") or "").strip() for m in members), key=len, reverse=True)
        url = first("url")
        rec = {
            "id": rid,
            "type": first("type") or "book",
            "title": str(best.get("title") or "").strip(),
            "authors": first("authors") or [],
            "year": year,
            "other_years": sorted(set(years) - {year}),
            "venue": first("venue"),
            "doi": (best["_doi"] or dois[0]) if dois else "",
            "alt_dois": [d for d in dois if d != (best["_doi"] or dois[0])],
            "arxiv": next((m["_arxiv"] for m in members if m["_arxiv"]), ""),
            "isbn": next((m["_isbn"][0] for m in members if m["_isbn"]), "") or first("isbn"),
            "url": url,
            "alt_urls": sorted({str(m.get("url")) for m in members if m.get("url")} - {url}),
            "priority": prio,
            "priority_votes": "".join(sorted((m["priority"][0] for m in members), key="MSC".index)),
            "level": first("level"),
            "role": first("role"),
            "concepts": [],
            "_raw_concepts": [(m["_src"], slugify(c)) for m in members for c in as_list(m.get("concepts")) if isinstance(c, str) and slugify(c)],
            "summary": summaries[0] if summaries else "",
            "found_via": sorted({str(v) for m in members for v in as_list(m.get("found_via"))}),
            "confirmed": any(m.get("confirmed") is True for m in members),
            "confirm_notes": sorted({str(m.get("confirm_note")) for m in members if m.get("confirm_note")})[:4],
            "sources": sorted({m["_src"] for m in members}),
            "keys": sorted({m["_key"] for m in members if m["_key"]}),
        }
        rec["n_sources"] = len(rec["sources"])
        merged.append(rec)
        for m in members:
            if m["_key"]:
                slug_key[(m["_src"], m["_key"])] = rid
                slug_key[(m["_src"], m["_key"].lower())] = rid
                global_key[m["_key"].lower()].add(rid)
    seen = set()
    report["doi_conflicts"] = [c for c in conflicts if not (tuple(c["dois"]) in seen or seen.add(tuple(c["dois"])))]
    report["resource_duplicates_folded"] = len(raw) - len(merged)
    return merged, slug_key, global_key


# ---------------------------------------------------------------- concepts

def concept_richness(c):
    return (len(str(c.get("definition") or "")) + len(str(c.get("big_picture") or ""))
            + 50 * len(as_list(c.get("must"))) + 20 * len(as_list(c.get("should"))))


def is_domain(slug):
    return bool(re.match(r"^[mp]\d", slug))


def merge_concepts(rows, taxonomy, resolve_key, report):
    anchors = set(taxonomy["anchors"])
    topics = taxonomy["topics"]
    default_topic = taxonomy["slug_default_topic"]
    # 1. group rows by normalised id
    by_id = defaultdict(list)
    for c in rows:
        by_id[slugify(c["id"])].append(c)
    ids = sorted(by_id)
    # 2. near-duplicate detection
    uf = UnionFind(len(ids))
    pos = {cid: i for i, cid in enumerate(ids)}
    sig = defaultdict(set)
    for cid in ids:
        sig["k:" + concept_key(cid)].add(cid)
        for c in by_id[cid]:
            if c.get("name"):
                sig["k:" + concept_key(c["name"])].add(cid)
    for s, members in sig.items():
        if s == "k:" or len(members) < 2:
            continue
        members = sorted(members)
        for m in members[1:]:
            uf.union(pos[members[0]], pos[m])
    clusters = defaultdict(list)
    for cid in ids:
        clusters[uf.find(pos[cid])].append(cid)
    alias = {}
    near_dups = []
    canon_rows = {}
    for members in clusters.values():
        def rank(cid):
            return (cid not in anchors, -len(by_id[cid]), len(cid), cid)
        canon = sorted(members, key=rank)[0]
        if len(members) > 1:
            near_dups.append({"kept": canon, "folded": sorted(m for m in members if m != canon)})
        for m in members:
            alias[m] = canon
        canon_rows[canon] = [r for m in members for r in by_id[m]]
    report["concept_near_duplicates"] = near_dups

    def resolve_cid(x):
        s = slugify(x)
        if s in alias:
            return alias[s]
        members = sig.get("k:" + concept_key(s))
        return alias[sorted(members)[0]] if members else s

    unknown_topics, dangling_keys = [], []
    concepts = {}
    for canon, crow in canon_rows.items():
        crow.sort(key=lambda c: (not is_domain(c["_src"]), -concept_richness(c)))
        best = crow[0]
        # topic: first valid topic, preferring domain researchers whose own list holds it
        topic = None
        for c in crow:
            t = str(c.get("topic") or "").strip()
            if t in topics:
                topic = t
                break
        if topic is None:
            topic = default_topic.get(best["_src"], "philosophy-and-method")
            unknown_topics.append({"concept": canon, "given": sorted({str(c.get("topic") or "") for c in crow}),
                                   "sources": sorted({c["_src"] for c in crow}), "placed_in": topic})
        def longest(field):
            vals = sorted((str(c.get(field) or "").strip() for c in crow), key=len, reverse=True)
            return vals[0] if vals else ""

        def res_ids(field):
            out = []
            for c in crow:
                for k in as_list(c.get(field)):
                    rid = resolve_key(c["_src"], str(k))
                    if rid:
                        if rid not in out:
                            out.append(rid)
                    else:
                        dangling_keys.append({"concept": canon, "source": c["_src"], "field": field, "key": k})
            return out

        def cid_list(field):
            out = []
            for c in crow:
                for x in as_list(c.get(field)):
                    if isinstance(x, str) and slugify(x):
                        r = resolve_cid(x)
                        if r != canon and r not in out:
                            out.append(r)
            return out

        origin = ""
        for c in crow:
            if c.get("origin_key"):
                origin = resolve_key(c["_src"], str(c["origin_key"])) or ""
                if origin:
                    break
                dangling_keys.append({"concept": canon, "source": c["_src"], "field": "origin_key", "key": c["origin_key"]})
        must = res_ids("must")
        should = [x for x in res_ids("should") if x not in must]
        names = [str(c.get("name") or "").strip() for c in crow if c.get("name")]
        name = str(best.get("name") or "").strip() or canon.replace("-", " ").capitalize()
        aka = []
        for a in [n for n in names if n != name] + [a for c in crow for a in as_list(c.get("aka"))]:
            a = str(a).strip()
            if a and a != name and a not in aka:
                aka.append(a)
        oy = next((parse_year(c.get("origin_year")) for c in crow if parse_year(c.get("origin_year")) is not None), None)
        diffs = [int(c["difficulty"]) for c in crow if str(c.get("difficulty") or "").strip().isdigit()]
        people = []
        for c in crow:
            for p in as_list(c.get("people")):
                if str(p) not in people:
                    people.append(str(p))
        concepts[canon] = {
            "id": canon,
            "name": name,
            "aka": aka[:8],
            "topic": topic,
            "meta_theme": topics[topic]["meta_theme"],
            "filed_from": "",
            "kind": next((str(c["kind"]) for c in crow if c.get("kind")), ""),
            "definition": longest("definition"),
            "big_picture": longest("big_picture"),
            "origin_year": oy,
            "origin": origin,
            "people": people[:10],
            "must": must,
            "should": should,
            "could": [],
            "prereqs": cid_list("prereqs"),
            "leads_to": cid_list("leads_to"),
            "status": next((str(c["status"]) for c in crow if c.get("status")), ""),
            "difficulty": sorted(diffs)[len(diffs) // 2] if diffs else None,
            "sources": sorted({c["_src"] for c in crow}),
            "aliases": sorted({slugify(c["id"]) for c in crow} - {canon}),
            "anchor": canon in anchors,
            "must_promoted": False,
        }
    report["unknown_topics"] = unknown_topics
    report["dangling_resource_keys"] = dangling_keys
    return concepts, alias, resolve_cid


def place_prize_concepts(concepts, taxonomy, resources, report):
    prize = taxonomy.get("prize_topic", "prize-winning-ideas")
    topics = taxonomy["topics"]
    neighbours = defaultdict(Counter)
    for c in concepts.values():
        for x in c["prereqs"] + c["leads_to"]:
            if x in concepts:
                neighbours[c["id"]][x] += 2
                neighbours[x][c["id"]] += 2
    for r in resources:
        cs = [x for x in r["concepts"] if x in concepts]
        for a in cs:
            for b in cs:
                if a != b:
                    neighbours[a][b] += 1
    moved = []
    for _ in range(5):
        changed = False
        for c in concepts.values():
            if c["topic"] != prize:
                continue
            votes = Counter()
            for n, w in neighbours[c["id"]].items():
                t = concepts[n]["topic"]
                if t != prize:
                    votes[t] += w
            if votes:
                t = sorted(votes.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
                c["filed_from"], c["topic"], c["meta_theme"] = prize, t, topics[t]["meta_theme"]
                moved.append({"concept": c["id"], "to": t})
                changed = True
        if not changed:
            break
    report["prize_concepts_moved"] = moved
    report["prize_concepts_left_in_MT9"] = sorted(c["id"] for c in concepts.values() if c["topic"] == prize)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--raw-dir", default=os.path.join(ROOT, "data", "raw"))
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "data", "merged"))
    args = ap.parse_args()
    taxonomy = load_taxonomy()
    os.makedirs(args.out_dir, exist_ok=True)
    report = {"raw_dir": os.path.relpath(args.raw_dir, ROOT) if args.raw_dir.startswith(ROOT) else "external"}
    bad = []
    per_source = defaultdict(lambda: {"resources": 0, "concepts": 0})
    raw = []
    for path in sorted(glob.glob(os.path.join(args.raw_dir, "*.resources.jsonl"))):
        slug = slug_of(path)
        for r in read_jsonl(path, bad):
            if not str(r.get("title") or "").strip():
                bad.append({"file": os.path.basename(path), "line": r["_line"], "error": "resource without title"})
                continue
            raw.append(prep_resource(r, slug))
            per_source[slug]["resources"] += 1
    resources, slug_key, global_key = merge_resources(raw, report)
    res_by_id = {r["id"]: r for r in resources}

    def resolve_key(slug, key):
        key = str(key).strip()
        if not key:
            return None
        for k in (key, key.lower()):
            if (slug, k) in slug_key:
                return slug_key[(slug, k)]
        ids = global_key.get(key.lower())
        if ids and len(ids) == 1:
            return next(iter(ids))
        if key.lower() in res_by_id:
            return key.lower()
        return None

    crow = []
    for path in sorted(glob.glob(os.path.join(args.raw_dir, "*.concepts.jsonl"))):
        slug = slug_of(path)
        for c in read_jsonl(path, bad):
            if not slugify(c.get("id") or ""):
                bad.append({"file": os.path.basename(path), "line": c["_line"], "error": "concept without id"})
                continue
            c["_src"] = slug
            crow.append(c)
            per_source[slug]["concepts"] += 1
    concepts, alias, resolve_cid = merge_concepts(crow, taxonomy, resolve_key, report)

    # resource -> concept links, rewritten through the alias map
    undefined_refs = Counter()
    for r in resources:
        out = []
        for _src, cid in r.pop("_raw_concepts"):
            c = resolve_cid(cid)
            if c not in out:
                out.append(c)
            if c not in concepts:
                undefined_refs[c] += 1
        r["concepts"] = out
    # a concept's must/should resources also list that concept
    for c in concepts.values():
        for rid in c["must"] + c["should"]:
            if c["id"] not in res_by_id[rid]["concepts"]:
                res_by_id[rid]["concepts"].append(c["id"])
    # resources naming a concept count as its SHOULD/COULD reading even when the concept omits them
    added = 0
    for r in resources:
        for cid in r["concepts"]:
            c = concepts.get(cid)
            if not c or r["id"] in c["must"] or r["id"] in c["should"] or r["id"] in c["could"]:
                continue
            (c["could"] if r["priority"] == "COULD" else c["should"]).append(r["id"])
            added += 1
    report["links_added_from_resource_concepts"] = added
    promoted = []
    for c in concepts.values():
        if not c["must"]:
            cand = [rid for rid in c["should"] if res_by_id[rid]["priority"] == "MUST"]
            if cand:
                c["must"] = cand
                c["should"] = [x for x in c["should"] if x not in cand]
                c["must_promoted"] = True
                promoted.append(c["id"])
    report["concepts_with_must_promoted_from_resources"] = promoted
    place_prize_concepts(concepts, taxonomy, resources, report)
    # resource meta-themes (through the concepts that cite it)
    for r in resources:
        r["meta_themes"] = sorted({concepts[c]["meta_theme"] for c in r["concepts"] if c in concepts})

    # order: resources by year, concepts by meta-theme order then topic then id
    mt_order = {m["id"]: i for i, m in enumerate(taxonomy["meta_themes"])}
    topic_order = {t: i for i, t in enumerate(taxonomy["topics"])}
    resources.sort(key=lambda r: (r["year"] if r["year"] is not None else 9999, r["title"].lower()))
    clist = sorted(concepts.values(), key=lambda c: (mt_order.get(c["meta_theme"], 99), topic_order.get(c["topic"], 999), c["id"]))
    json.dump(resources, open(os.path.join(args.out_dir, "resources.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(clist, open(os.path.join(args.out_dir, "concepts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    referenced = {rid for c in clist for rid in c["must"] + c["should"] + c["could"] + ([c["origin"]] if c["origin"] else [])}
    dangling_concepts = []
    for c in clist:
        for f in ("prereqs", "leads_to"):
            for x in c[f]:
                if x not in concepts:
                    dangling_concepts.append({"concept": c["id"], "field": f, "missing": x})
    mt_count = defaultdict(lambda: {"concepts": 0, "topics": 0, "resources": 0})
    for c in clist:
        mt_count[c["meta_theme"]]["concepts"] += 1
    for t in {c["topic"] for c in clist}:
        mt_count[taxonomy["topics"][t]["meta_theme"]]["topics"] += 1
    for r in resources:
        for m in r["meta_themes"]:
            mt_count[m]["resources"] += 1
    report.update({
        "raw_resource_lines": len(raw),
        "resources": len(resources),
        "concept_rows": len(crow),
        "concepts": len(clist),
        "per_source": dict(sorted(per_source.items())),
        "by_priority": dict(Counter(r["priority"] for r in resources)),
        "by_type": dict(sorted(Counter(r["type"] for r in resources).items())),
        "by_level": dict(sorted(Counter(r["level"] or "unknown" for r in resources).items())),
        "by_meta_theme": {m["id"]: mt_count[m["id"]] for m in taxonomy["meta_themes"]},
        "confirmed_resources": sum(1 for r in resources if r["confirmed"]),
        "dangling_concept_refs": dangling_concepts,
        "dangling_concept_targets": dict(Counter(d["missing"] for d in dangling_concepts).most_common()),
        "concepts_without_must": [c["id"] for c in clist if not c["must"]],
        "resources_referenced_by_no_concept": sorted(r["id"] for r in resources if r["id"] not in referenced),
        "resource_concept_refs_undefined": dict(undefined_refs.most_common()),
        "concept_aliases": {k: v for k, v in sorted(alias.items()) if k != v},
        "bad_lines": bad,
    })
    json.dump(report, open(os.path.join(args.out_dir, "merge_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    summary = {k: report[k] for k in ("raw_resource_lines", "resources", "concept_rows", "concepts", "by_priority", "confirmed_resources")}
    print(json.dumps(summary))
    print("bad lines %d | doi conflicts %d | dangling concept refs %d | concepts without MUST %d | unreferenced resources %d | "
          "unknown topics %d | concept near-duplicates folded %d | dangling resource keys %d" % (
              len(bad), len(report["doi_conflicts"]), len(dangling_concepts), len(report["concepts_without_must"]),
              len(report["resources_referenced_by_no_concept"]), len(report["unknown_topics"]),
              len(report["concept_near_duplicates"]), len(report["dangling_resource_keys"])))


if __name__ == "__main__":
    sys.exit(main())
