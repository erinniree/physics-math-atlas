#!/usr/bin/env python3
"""Measure how complete the atlas is, instead of asserting it.

Reads data/merged/{resources,concepts,verification}.json and tools/taxonomy.json.
Writes data/merged/coverage.md (for people) and data/merged/coverage.json (for tools):
  - per meta-theme and topic: concepts, MUST and SHOULD works, share of concepts with a historical origin work,
    share with a modern learning resource, share of linked works confirmed by the researcher and verified by
    tools/verify.py;
  - concepts that lack an origin work, lack a learning resource, or have fewer than two linked works;
  - anchor concept ids that no researcher defined;
  - which centuries, decades and civilisations the works come from (pre-1700 coverage).

Standard library only.  Run:  python3 tools/coverage.py [--merged-dir DIR]
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
LEARN_LEVELS = {"popular", "intro", "undergrad"}
LEARN_ROLES = {"learning", "textbook"}
LEARN_TYPES = {"textbook", "course", "lecture-notes", "video", "popular-book"}
CIVILISATIONS = [
    ("Babylonian / Mesopotamian", r"babylon|mesopotam|plimpton|ybc ?7289|cuneiform|sumer"),
    ("Egyptian", r"egypt|rhind|ahmes|moscow (mathematical )?papyrus"),
    ("Greek and Hellenistic", r"\bgreek|euclid|archimed|apollonius|ptolem|aristot|plato|pythagor|diophant|eudox|hipparch|eratosthen|\bzeno\b|thales|hypatia|pappus|\bheron\b|alexandria"),
    ("Chinese", r"chines|china|nine chapters|jiuzhang|liu hui|zu chongzhi|sunzi|qin jiushao|zhoubi|yang hui|zhu shijie"),
    ("Indian", r"\bindia|sulba|sulva|pingala|aryabhat|brahmagupta|bhaskara|madhava|kerala|lilavati|sanskrit|vedic"),
    ("Islamic world (Arabic and Persian)", r"\bal-[a-z]|khwarizmi|khayyam|tusi|haytham|alhazen|biruni|kashi|thabit|islam|\barab|persian|baghdad"),
    ("Medieval Europe", r"fibonacci|liber abaci|oresme|merton|buridan|bradwardine|medieval|grosseteste"),
    ("Renaissance and early-modern Europe", r"copernic|kepler|galile|tycho|brahe|descartes|fermat|pascal|napier|viete|vieta|stevin|cardano|bombelli|regiomontanus|huygens|wallis|barrow|tartaglia|ferrari|gilbert|harriot|torricelli"),
    ("Japanese", r"japan|seki takakazu|seki kowa|wasan"),
    ("Mesoamerican", r"\bmaya|mayan|aztec|inca|quipu"),
]


def load(path, default):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else default


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "–"


def is_learning(r):
    return (r.get("level") in LEARN_LEVELS) and (r.get("role") in LEARN_ROLES or r.get("type") in LEARN_TYPES)


def period(y):
    if y is None:
        return None
    if y < 0:
        return f"{(-y - 1) // 100 + 1}th century BCE".replace("1th", "1st").replace("2th", "2nd").replace("3th", "3rd")
    if y < 1700:
        c = y // 100 + 1
        suf = {1: "st", 2: "nd", 3: "rd"}.get(c % 10 if c not in (11, 12, 13) else 0, "th")
        return f"{c}{suf} century"
    return f"{y // 10 * 10}s"


def period_key(p):
    m = re.match(r"(\d+)", p)
    n = int(m.group(1))
    if "BCE" in p:
        return -n * 100
    if "century" in p:
        return (n - 1) * 100
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--merged-dir", default=os.path.join(ROOT, "data", "merged"))
    args = ap.parse_args()
    tax = json.load(open(os.path.join(TOOLS, "taxonomy.json"), encoding="utf-8"))
    res = {r["id"]: r for r in load(os.path.join(args.merged_dir, "resources.json"), [])}
    concepts = load(os.path.join(args.merged_dir, "concepts.json"), [])
    ver = load(os.path.join(args.merged_dir, "verification.json"), {})
    by_topic = defaultdict(list)
    for c in concepts:
        by_topic[c["topic"]].append(c)

    def linked(c):
        ids = list(dict.fromkeys(c.get("must", []) + c.get("should", []) + c.get("could", []) + ([c["origin"]] if c.get("origin") else [])))
        return [res[i] for i in ids if i in res]

    def has_origin(c):
        return bool(c.get("origin")) or any(r.get("role") == "origin" for r in linked(c))

    def has_learning(c):
        return any(is_learning(r) for r in linked(c))

    def stats(cs):
        must = {i for c in cs for i in c.get("must", []) if i in res}
        should = {i for c in cs for i in c.get("should", []) if i in res} - must
        works = {r["id"] for c in cs for r in linked(c)}
        return {
            "concepts": len(cs), "must": len(must), "should": len(should), "works": len(works),
            "with_origin": sum(1 for c in cs if has_origin(c)), "with_learning": sum(1 for c in cs if has_learning(c)),
            "confirmed": sum(1 for i in works if res[i].get("confirmed")),
            "verified": sum(1 for i in works if (ver.get(i) or {}).get("status") == "verified"),
            "checked": sum(1 for i in works if i in ver),
        }

    out = {"meta_themes": {}, "topics": {}}
    t = ["# Coverage report", "",
         "Generated by `tools/coverage.py` from the merged catalogue. *Origin* = the concept has its historical origin work "
         "linked. *Learning* = it has a popular, intro or undergraduate textbook, course, lecture notes, video or popular book. "
         "*Confirmed* = the researcher saw the item in a database or on its page. *Verified* = `tools/verify.py` matched the "
         "title against an outside source (" + (f"{len(ver)} of {len(res)} works checked so far" if ver else "not run yet") + ").", "",
         f"Totals: {len(concepts)} concepts, {len(res)} works.", "",
         "## By meta-theme and topic", "",
         "| Meta-theme / topic | Concepts | MUST | SHOULD | Origin | Learning | Confirmed | Verified |", "|---|---|---|---|---|---|---|---|"]

    def row(label, s):
        return (f"| {label} | {s['concepts']} | {s['must']} | {s['should']} | {pct(s['with_origin'], s['concepts'])} | "
                f"{pct(s['with_learning'], s['concepts'])} | {pct(s['confirmed'], s['works'])} | {pct(s['verified'], s['works'])} |")

    for m in tax["meta_themes"]:
        tids = [tid for tid, tp in tax["topics"].items() if tp["meta_theme"] == m["id"]]
        cs = [c for tid in tids for c in by_topic.get(tid, [])]
        s = stats(cs)
        out["meta_themes"][m["id"]] = s
        t.append(row(f"**{m['name']}**", s))
        for tid in tids:
            st = stats(by_topic.get(tid, []))
            out["topics"][tid] = st
            t.append(row(f"&nbsp;&nbsp;{tax['topics'][tid]['title']}" + (" ⚠️ empty" if not st["concepts"] else ""), st))
    empty = [tid for tid in tax["topics"] if not by_topic.get(tid) and tid != tax.get("prize_topic")]
    no_origin = sorted(c["id"] for c in concepts if not has_origin(c))
    no_learning = sorted(c["id"] for c in concepts if not has_learning(c))
    thin = sorted(c["id"] for c in concepts if len(linked(c)) < 2)
    no_must = sorted(c["id"] for c in concepts if not c.get("must"))
    defined = {c["id"] for c in concepts}
    missing_anchors = [a for a in tax["anchors"] if a not in defined]
    out.update({"empty_topics": empty, "concepts_without_origin": no_origin, "concepts_without_learning": no_learning,
                "concepts_with_fewer_than_2_works": thin, "concepts_without_must": no_must, "anchors_not_defined": missing_anchors})

    def idlist(ids):
        return ", ".join(f"`{i}`" for i in ids) if ids else "_none_"

    t += ["", "## Gaps", "",
          f"- **Topics with no concepts yet ({len(empty)}):** {idlist(empty)}",
          f"- **Anchor concept ids no researcher defined ({len(missing_anchors)} of {len(tax['anchors'])}):** {idlist(missing_anchors)}",
          f"- **Concepts without a MUST work ({len(no_must)}):** {idlist(no_must)}",
          f"- **Concepts without a historical origin work ({len(no_origin)}):** {idlist(no_origin)}",
          f"- **Concepts without a learning resource ({len(no_learning)}):** {idlist(no_learning)}",
          f"- **Concepts with fewer than two linked works ({len(thin)}):** {idlist(thin)}", ""]

    # time and place
    periods = Counter()
    for r in res.values():
        p = period(r.get("year"))
        if p:
            periods[p] += 1
    concept_periods = Counter(period(c.get("origin_year")) for c in concepts if c.get("origin_year") is not None)
    civ = defaultdict(lambda: {"works": 0, "pre1700_works": 0, "concepts": 0, "examples": []})
    for r in res.values():
        hay = " ".join(str(x) for x in (r.get("title"), r.get("summary"), r.get("venue"), " ".join(r.get("authors") or []),
                                        " ".join(r.get("found_via") or []))).lower()
        for name, pat in CIVILISATIONS:
            if re.search(pat, hay):
                civ[name]["works"] += 1
                if r.get("year") is not None and r["year"] < 1700:
                    civ[name]["pre1700_works"] += 1
                    if len(civ[name]["examples"]) < 4:
                        civ[name]["examples"].append(r["title"][:60])
    for c in concepts:
        hay = " ".join(str(x) for x in (c.get("name"), c.get("definition"), c.get("big_picture"), " ".join(c.get("people") or []))).lower()
        for name, pat in CIVILISATIONS:
            if re.search(pat, hay):
                civ[name]["concepts"] += 1
    out["periods"] = dict(sorted(periods.items(), key=lambda kv: period_key(kv[0])))
    out["civilisations"] = {n: civ[n] for n, _ in CIVILISATIONS}
    pre = sum(v for k, v in periods.items() if "century" in k)
    t += ["## When: works by period", "",
          f"{pre} works ({pct(pre, len(res))}) date from before 1700; {sum(concept_periods[k] for k in concept_periods if 'century' in k)} "
          "concepts have a pre-1700 origin year. Centuries before 1700, decades after.", "",
          "| Period | Works | Concepts originating |", "|---|---|---|"]
    for p in sorted(set(periods) | set(concept_periods), key=period_key):
        t.append(f"| {p} | {periods.get(p, 0)} | {concept_periods.get(p, 0)} |")
    undated = sum(1 for r in res.values() if r.get("year") is None)
    t += ["", f"Undated works: {undated}.", "",
          "## Where: civilisations represented", "",
          "Matched by keywords (people, places and text names) in titles, summaries, venues and concept texts, so counts are "
          "approximate. A civilisation with no pre-1700 work is a gap to fill.", "",
          "| Civilisation | Works mentioning it | Of them before 1700 | Concepts mentioning it | Examples |", "|---|---|---|---|---|"]
    for n, _ in CIVILISATIONS:
        v = civ[n]
        ex = "; ".join(e.replace("|", "/") for e in v["examples"])
        t.append(f"| {n}{' ⚠️' if not v['pre1700_works'] else ''} | {v['works']} | {v['pre1700_works']} | {v['concepts']} | {ex} |")
    json.dump(out, open(os.path.join(args.merged_dir, "coverage.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(args.merged_dir, "coverage.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(t) + "\n")
    print(f"coverage: {len(concepts)} concepts, {len(empty)} empty topics, {len(missing_anchors)} anchors undefined, "
          f"{len(no_origin)} without origin, {len(no_learning)} without learning resource, {pre} pre-1700 works")


if __name__ == "__main__":
    sys.exit(main())
