#!/usr/bin/env python3
"""Check the generated site: every relative Markdown link resolves, every Mermaid block is well formed, and the
viewer's embedded data parses (and, when node is installed, its script passes `node --check`).

Standard library only. Exit code 1 when a problem is found.
Run:  python3 tools/check_site.py [--site-dir DIR]
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = re.compile(r"(?<!\\)\[(?:[^\[\]\\]|\\.)*\]\(([^)\s]+)\)")
NODE = re.compile(r'^\s*([A-Za-z0-9_]+)(\["|\(\["|\("|\{")(.*?)("\]|"\]\)|"\)|"\})\s*$')
EDGE = re.compile(r"^\s*([A-Za-z0-9_]+)\s+(-->|---|-\.->|==>)(\|[^|\"\[\]()]*\|)?\s+([A-Za-z0-9_]+)\s*$")
OTHER = re.compile(r"^\s*(flowchart (LR|TD|TB|RL|BT)|graph (LR|TD)|style [A-Za-z0-9_]+ [^\"]+|classDef [A-Za-z0-9_]+ [^\"]+|class [A-Za-z0-9_,]+ [A-Za-z0-9_]+)\s*$")


def check_markdown(site, problems):
    n_files = n_links = n_mermaid = 0
    for d, _, files in os.walk(os.path.join(site, "atlas")):
        for f in files:
            if not f.endswith(".md"):
                continue
            path = os.path.join(d, f)
            n_files += 1
            text = open(path, encoding="utf-8").read()
            body = re.sub(r"```.*?```", "", text, flags=re.S)
            for m in LINK.finditer(body):
                target = m.group(1)
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                n_links += 1
                tp = urllib.parse.unquote(target.split("#")[0])
                if not os.path.exists(os.path.normpath(os.path.join(d, tp))):
                    problems.append(f"broken link in {os.path.relpath(path, site)}: {target}")
            for block in re.findall(r"```mermaid\n(.*?)```", text, flags=re.S):
                n_mermaid += 1
                lines = [l for l in block.split("\n") if l.strip()]
                edges = 0
                ids = set()
                for l in lines:
                    nm = NODE.match(l)
                    em = EDGE.match(l)
                    if nm:
                        label = nm.group(3)
                        if re.search(r"[\"\[\]{}()#;]", label):
                            problems.append(f"mermaid label with unsafe character in {os.path.relpath(path, site)}: {l.strip()}")
                        ids.add(nm.group(1))
                    elif em:
                        edges += 1
                        for x in (em.group(1), em.group(4)):
                            if x not in ids:
                                problems.append(f"mermaid edge to undeclared node {x} in {os.path.relpath(path, site)}")
                    elif not OTHER.match(l):
                        problems.append(f"mermaid line not recognised in {os.path.relpath(path, site)}: {l.strip()[:120]}")
                    if l.count('"') % 2:
                        problems.append(f"mermaid unbalanced quotes in {os.path.relpath(path, site)}: {l.strip()[:120]}")
                if edges > 120:
                    problems.append(f"mermaid block with {edges} edges (over 120) in {os.path.relpath(path, site)}")
    return n_files, n_links, n_mermaid


def check_viewer(site, problems):
    path = os.path.join(site, "docs", "index.html")
    if not os.path.exists(path):
        problems.append("docs/index.html missing")
        return
    html = open(path, encoding="utf-8").read()
    if re.search(r"<(script|link)[^>]+(src|href)=\"https?:", html):
        problems.append("docs/index.html loads something from the network")
    m = re.search(r'<script id="atlas-data" type="application/json">(.*?)</script>', html, re.S)
    if not m:
        problems.append("viewer data block missing")
        return
    data = json.loads(m.group(1))
    scripts = re.findall(r"<script>\n(.*?)</script>", html, re.S)
    node = shutil.which("node")
    if node and scripts:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(scripts[0])
        r = subprocess.run([node, "--check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        if r.returncode:
            problems.append("viewer script fails node --check: " + r.stderr[:400])
    print(f"viewer: {len(data['concepts'])} concepts, {len(data['topics'])} topics, {len(data['res'])} works, "
          f"{len(data['edges'])} prerequisite links; node --check {'ran' if node else 'skipped (no node)'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site-dir", default=ROOT)
    args = ap.parse_args()
    problems = []
    n_files, n_links, n_mermaid = check_markdown(args.site_dir, problems)
    check_viewer(args.site_dir, problems)
    print(f"markdown: {n_files} files, {n_links} relative links, {n_mermaid} mermaid diagrams checked")
    for p in problems[:60]:
        print("PROBLEM", p)
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
