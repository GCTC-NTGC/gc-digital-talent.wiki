#!/usr/bin/env python3
"""Refresh the data in prod-bug-report-artifact.html from the board, using prod_bug_report.py's fetch logic.

Usage (from the wiki checkout): python3 _tools/refresh_artifact.py
Then ask Claude to publish _tools/prod-bug-report-artifact.html to the existing artifact URL
https://claude.ai/artifact/UHv6gWWFYkyGDqABEVHAGE (publishing needs Claude's Artifact tool)."""
import importlib.util, json, re, statistics, sys
from collections import Counter, defaultdict
from datetime import date, datetime as D

here = sys.path[0]
spec = importlib.util.spec_from_file_location("g", f"{here}/prod_bug_report.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

qs = g.quarters("2025-04-01", date.today())
win = (g.bounds(qs[0])[0], g.bounds(qs[-1])[1])
rows = [r for r in g.fetch_items() if win[0] <= r["createdAt"][:10] <= win[1]]
K = {"Functional failure": "F", "Performance": "P", "Noisy logs": "N", "Sign-in and availability": "A",
     "Security": "S", "Config": "C", "UI polish": "U", "Accessibility": "Y"}
q, p = g.quarter, (lambda s: D.fromisoformat(s.replace("Z", "+00:00")))

SQ = {k: dict(Counter(x["src"] for x in rows if q(x["createdAt"]) == k)) for k in qs}
M = defaultdict(Counter)
for x in rows:
    M[x["src"]][K.get(x["kind"], "X")] += 1
ST = {}
for s in {x["src"] for x in rows}:
    rs = [x for x in rows if x["src"] == s]
    d = [(p(x["closedAt"]) - p(x["createdAt"])).days for x in rs if x["closedAt"]]
    ST[s] = dict(n=len(rs), median=statistics.median(d) if d else 0)
rel = Counter(q(d) for d in g.releases())
pat = Counter(q(d) for d in g.releases(patches=True))
noh = [x for x in rows if x["src"] not in ("HackerOne", "Accessibility audit")]
L = [dict(q=k, opened=sum(q(x["createdAt"]) == k for x in rows), noH1=sum(q(x["createdAt"]) == k for x in noh),
          closed=sum(1 for x in rows if x["closedAt"] and q(x["closedAt"]) == k),
          open=sum(1 for x in rows if q(x["createdAt"]) <= k and not (x["closedAt"] and q(x["closedAt"]) <= k)),
          rel=rel[k], patch=pat[k]) for k in qs]
OPEN = [[x["number"], x["src"],
         "Security finding (details kept private)" if x["src"] == "HackerOne"
         else re.sub(r"^\W*(Prod\s*-\s*)?", "", x["title"].replace("🐛", "").strip()),
         D.fromisoformat(x["createdAt"][:10]).strftime("%-d %b %Y")]
        for x in sorted(rows, key=lambda x: x["createdAt"]) if x["state"] == "OPEN"]

j = lambda o: json.dumps(o, separators=(",", ":"), ensure_ascii=False)
f = f"{here}/prod-bug-report-artifact.html"
s = open(f).read()
for pat, new in [(r"const SQ=\{.*?\};\n", "const SQ=" + j(SQ) + ";\n"),
                 (r"const M=\{.*?\};\n", "const M=" + j({k: dict(v) for k, v in M.items()}) + ";\n"),
                 (r"const STATS=\{.*?\};\n", "const STATS=" + j(ST) + ";\n"),
                 (r"const LEAK=\[.*?\];\n", "const LEAK=" + j(L) + ";\n"),
                 (r"const OPEN=\[.*?\];\n", "const OPEN=" + j(OPEN) + ";\n"),
                 (r'const WIN=\[.*?\];', f'const WIN=["{win[0]}","{win[1]}"];'),
                 (r"\d+ prod bugs since April 2025", f"{len(rows)} prod bugs since April 2025"),
                 (r"AS OF \d+ \w+ \d{4}|as of \d+ \w+ \d{4}", "as of " + date.today().strftime("%-d %b %Y"))]:
    s, n = re.subn(pat, lambda m: new, s)
    assert n >= 1, pat
open(f, "w").write(s)
print(len(rows), "bugs;", {x["q"]: x["noH1"] for x in L}, {k: v["n"] for k, v in ST.items()})
