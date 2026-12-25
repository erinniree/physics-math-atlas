#!/usr/bin/env python3
"""Check every merged resource against an outside source, independently of the researcher who listed it.

For each record in data/merged/resources.json, in this order:
  DOI     -> OpenAlex /works/doi:<doi> (fast), then Crossref /works/<doi>   (title must match)
  arXiv   -> arXiv API id_list                                            (title must match)
  ISBN    -> Open Library /isbn/<isbn>.json                               (title must match)
  YouTube -> oEmbed                                                       (video must exist)
  URL     -> HTTP GET (2xx/3xx = reachable, page showing the title = verified; 401/403/429 = blocked)
  none    -> OpenAlex title search for papers and books                   (records a suggested DOI)

Status per record: verified | reachable | blocked | mismatch | dead | unverified | error.
Writes data/merged/verification.json, which is also the cache: rerun to resume (records whose locators did not
change are skipped). No personal name, e-mail or contact detail is ever sent: requests carry a generic User-Agent
and no mailto parameter.

Standard library only.
Run:  python3 tools/verify.py [--limit N] [--retry-failed] [--workers N] [--merged-dir DIR]
"""
import argparse
import html
import json
import os
import re
import ssl
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "physics-math-atlas/1.0 (citation checker)"
CTX = ssl.create_default_context()


class Pace:
    """At most one request per `gap` seconds to one service, shared by all worker threads."""

    def __init__(self, gap):
        self.gap, self.lock, self.last = gap, Lock(), 0.0

    def wait(self):
        with self.lock:
            now = time.time()
            if now - self.last < self.gap:
                time.sleep(self.gap - (now - self.last))
            self.last = time.time()


PACE = {"crossref": Pace(1.0), "openalex": Pace(0.2), "arxiv": Pace(3.1), "openlibrary": Pace(0.5), "youtube": Pace(0.3)}


def fold(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return set(re.sub(r"[^a-z0-9]+", " ", s).split()) - {"a", "an", "the", "of", "and", "for", "in", "on", "to", "with"}


def title_variants(t):
    """The listed title, and the same without brackets, subtitle or an 'ed./tr.' tail (translations list those)."""
    t = t or ""
    out = [t, re.sub(r"\([^)]*\)", " ", t), t.split(":")[0], re.split(r",?\s+\(?(ed|tr|trans|transl)\.\s", t)[0]]
    return [v for v in dict.fromkeys(x.strip() for x in out) if v]


def title_sim(a, b):
    best = 0.0
    tb = fold(b)
    for v in title_variants(a):
        ta = fold(v)
        if not ta or not tb:
            continue
        inter = len(ta & tb)
        # containment handles "Title" against "Title: subtitle", translations in brackets and edition suffixes
        best = max(best, inter / len(ta | tb), inter / min(len(ta), len(tb)) * 0.95)
    return best


def get(url, timeout=40, method="GET", max_bytes=400_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en"}, method=method)
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        return r.status, r.read(max_bytes), r.geturl()


def get_json(service, url, timeout=60, tries=4):
    for attempt in range(tries):
        PACE[service].wait()
        try:
            _, body, _ = get(url, timeout=timeout)
            return json.loads(body.decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ConnectionError):
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{service} gave no answer after {tries} tries")


def check_doi(rec):
    try:
        data = get_json("openalex", "https://api.openalex.org/works/doi:" + urllib.parse.quote(rec["doi"], safe="/")
                        + "?select=title,publication_year", timeout=30, tries=2)
    except Exception:
        data = None
    if data and data.get("title"):
        sim = title_sim(rec["title"], data["title"])
        if sim >= 0.6:
            return {"status": "verified", "via": "openalex", "found_title": data["title"][:200],
                    "found_year": data.get("publication_year"), "sim": round(sim, 2)}
    data = get_json("crossref", "https://api.crossref.org/works/" + urllib.parse.quote(rec["doi"], safe="/"))
    if data is None:
        # not every DOI is registered with Crossref (DataCite, mEDRA ...): ask the resolver itself
        try:
            _, _, final = get("https://doi.org/" + urllib.parse.quote(rec["doi"], safe="/"), max_bytes=2000)
            return {"status": "reachable", "via": "doi.org", "note": f"resolves to {final[:120]}"}
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):
                return {"status": "reachable", "via": "doi.org", "note": f"resolver redirected, publisher answered {e.code}"}
            return {"status": "dead", "via": "doi.org", "note": f"HTTP {e.code}"}
        except Exception as e:
            return {"status": "error", "via": "doi.org", "note": type(e).__name__}
    m = data.get("message", {})
    got = " ".join((m.get("title") or [""])[:1] + (m.get("subtitle") or [])[:1])
    sim = title_sim(rec["title"], got)
    year = None
    for k in ("published-print", "published-online", "issued", "created"):
        parts = (m.get(k) or {}).get("date-parts") or [[None]]
        if parts[0] and parts[0][0]:
            year = parts[0][0]
            break
    return {"status": "verified" if sim >= 0.6 else "mismatch", "via": "crossref", "found_title": got[:200],
            "found_year": year, "sim": round(sim, 2)}


def check_arxiv(rec):
    PACE["arxiv"].wait()
    _, body, _ = get("https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(rec["arxiv"]))
    # untrusted XML: read the two fields with a pattern, so no entity is ever expanded
    text = body.decode("utf-8", "replace")
    entry = re.search(r"<entry>(.*?)</entry>", text, re.S)
    if not entry or "/api/errors" in entry.group(1):
        return {"status": "dead", "via": "arxiv", "note": "no such id"}
    t = re.search(r"<title[^>]*>(.*?)</title>", entry.group(1), re.S)
    got = " ".join(html.unescape(t.group(1)).split()) if t else ""
    if not got or got.lower() == "error":
        return {"status": "dead", "via": "arxiv", "note": "arXiv reports an error for this id"}
    pub = re.search(r"<published>(\d{4})", entry.group(1))
    sim = title_sim(rec["title"], got)
    return {"status": "verified" if sim >= 0.6 else "mismatch", "via": "arxiv", "found_title": got[:200],
            "found_year": int(pub.group(1)) if pub else None, "sim": round(sim, 2)}


def check_isbn(rec):
    isbn = re.sub(r"[^0-9Xx]", "", re.split(r"[,;/]", str(rec["isbn"]))[0])
    if len(isbn) not in (10, 13):
        return None
    data = get_json("openlibrary", f"https://openlibrary.org/isbn/{isbn}.json", timeout=25, tries=2)
    if not data:
        return None  # Open Library is incomplete: absence proves nothing, fall through
    got = (data.get("title", "") + " " + (data.get("subtitle") or "")).strip()
    sim = title_sim(rec["title"], got)
    return {"status": "verified" if sim >= 0.5 else "mismatch", "via": "openlibrary", "found_title": got[:200], "sim": round(sim, 2)}


def check_youtube(url):
    try:
        data = get_json("youtube", "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe=""), tries=2)
    except urllib.error.HTTPError as e:
        return {"status": "dead" if e.code in (400, 401, 404) else "blocked", "via": "youtube-oembed", "note": f"HTTP {e.code}"}
    if not data:
        return {"status": "dead", "via": "youtube-oembed", "note": "no such video"}
    return {"status": "verified", "via": "youtube-oembed", "found_title": data.get("title", "")[:200], "note": data.get("author_name", "")[:80]}


def check_url(rec):
    url = rec["url"]
    if re.search(r"(youtube\.com/(watch|playlist)|youtu\.be/)", url):
        return check_youtube(url)
    try:
        status, body, _ = get(url, timeout=25)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 405, 406, 418, 429, 999):
            return {"status": "blocked", "via": "http", "note": f"HTTP {e.code} (site refuses automated clients)"}
        # only "not found" / "gone" prove a link is dead; server errors and odd redirects are worth a retry
        if e.code in (404, 410):
            return {"status": "dead", "via": "http", "note": f"HTTP {e.code}"}
        return {"status": "error", "via": "http", "note": f"HTTP {e.code} (server-side, retry later)"}
    except Exception as e:
        note = type(e).__name__ + ": " + str(e)[:80]
        # our side of the network (DNS failure, refused, reset, timed out, TLS quirks) proves nothing about the link: retry later
        transient = re.search(r"timed out|refused|reset|temporar|nodename|name or service|Errno [5-9]\b|Errno 5[0-9]|Errno 6[0-5]|SSL|CERTIFICATE", str(e), re.I)
        return {"status": "error" if transient else "dead", "via": "http", "note": note}
    text = body.decode("utf-8", "replace")
    tm = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
    page_title = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", tm.group(1))).split()) if tm else ""
    words = fold(rec["title"])
    hit = len(words & fold(html.unescape(text))) / len(words) if words else 0
    out = {"via": "http", "found_title": page_title[:200], "sim": round(hit, 2), "note": f"HTTP {status}"}
    out["status"] = "verified" if hit >= 0.8 and len(words) >= 2 else "reachable"
    return out


def search_openalex(rec):
    url = ("https://api.openalex.org/works?per-page=5&select=title,doi,publication_year&search="
           + urllib.parse.quote(rec["title"][:200]))
    data = get_json("openalex", url, tries=3)
    best = None
    for it in (data or {}).get("results", []):
        got = it.get("title") or ""
        sim = title_sim(rec["title"], got)
        year = it.get("publication_year")
        if sim >= 0.9 and (rec.get("year") is None or not year or abs(year - rec["year"]) <= 2 or rec.get("type") != "paper"):
            if not best or sim > best["sim"]:
                best = {"status": "verified", "via": "openalex-search", "found_title": got[:200], "found_year": year,
                        "sim": round(sim, 2), "suggested_doi": re.sub(r"^https?://doi\.org/", "", it.get("doi") or "")}
    return best or {"status": "unverified", "via": "openalex-search", "note": "no close match"}


def verify(rec):
    steps = []

    def step(fn, *a):
        try:
            r = fn(*a)
        except Exception as e:  # one failing service must not stop the other checks
            r = {"status": "error", "via": fn.__name__.replace("check_", ""), "note": type(e).__name__ + ": " + str(e)[:100]}
        if r:
            steps.append(r)
        return r

    if rec.get("doi"):
        r = step(check_doi, rec)
        if r["status"] == "verified":
            return r
    if rec.get("arxiv"):
        r = step(check_arxiv, rec)
        if r["status"] == "verified":
            return r
    if rec.get("isbn"):
        r = step(check_isbn, rec)
        if r and r["status"] == "verified":
            return r
    if rec.get("url"):
        r = step(check_url, rec)
        if r["status"] == "verified" or (r["status"] == "reachable" and not any(s["status"] == "mismatch" for s in steps)):
            return r
    if rec.get("type") in ("paper", "survey", "book", "textbook", "popular-book", "historical-text") and not any(
            s["status"] in ("reachable", "blocked") for s in steps):
        r = step(search_openalex, rec)
        if r["status"] == "verified":
            r["note"] = "found by title search; earlier checks: " + (", ".join(f"{s['via']}={s['status']}" for s in steps[:-1]) or "none")
            return r
    if not steps:
        return {"status": "unverified", "via": "none", "note": "no locator and not a searchable type"}
    order = ["mismatch", "reachable", "blocked", "dead", "error", "unverified"]
    steps.sort(key=lambda s: order.index(s["status"]) if s["status"] in order else 9)
    worst = dict(steps[0])
    worst["trail"] = ", ".join(f"{s['via']}={s['status']}" for s in steps)
    return worst


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--limit", type=int, default=None, help="check at most N records this run")
    ap.add_argument("--retry-failed", action="store_true", help="recheck records whose last status was not verified/reachable")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--merged-dir", default=os.path.join(ROOT, "data", "merged"))
    args = ap.parse_args()
    src = os.path.join(args.merged_dir, "resources.json")
    dst = os.path.join(args.merged_dir, "verification.json")
    recs = json.load(open(src, encoding="utf-8"))
    cache = json.load(open(dst, encoding="utf-8")) if os.path.exists(dst) else {}

    def sig(r):
        return "|".join(str(r.get(k) or "") for k in ("doi", "arxiv", "isbn", "url", "title"))

    # merged ids can change between merges; reuse a cached answer when the locators are identical
    by_sig = {v.get("sig"): v for v in cache.values() if v.get("sig")}
    todo = []
    for r in recs:
        c = cache.get(r["id"])
        if (not c or c.get("sig") != sig(r)) and sig(r) in by_sig:
            cache[r["id"]] = c = by_sig[sig(r)]
        if c and c.get("sig") == sig(r) and not (args.retry_failed and c["status"] in ("error", "dead", "unverified", "blocked", "mismatch")):
            continue
        todo.append(r)
    # MUST items first, so a short run checks what matters most
    todo.sort(key=lambda r: {"MUST": 0, "SHOULD": 1}.get(r.get("priority"), 2))
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(recs)} records, {len(todo)} to check", flush=True)
    done, lock = 0, Lock()

    def save():
        tmp = dst + ".tmp"
        json.dump(cache, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        os.replace(tmp, dst)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(verify, r): r for r in todo}
        for f in as_completed(futs):
            r = futs[f]
            res = f.result()
            res["sig"] = sig(r)
            res["checked"] = time.strftime("%Y-%m-%d")
            with lock:
                cache[r["id"]] = res
                done += 1
                if done % 10 == 0 or done == len(todo):
                    save()
                    print(f"PROGRESS {done}/{len(todo)}", flush=True)
    ids = {r["id"] for r in recs}
    cache = {k: v for k, v in cache.items() if k in ids}
    save()
    counts = {}
    for v in cache.values():
        counts[v["status"]] = counts.get(v["status"], 0) + 1
    print("DONE", json.dumps(counts, sort_keys=True), flush=True)


if __name__ == "__main__":
    sys.exit(main())
