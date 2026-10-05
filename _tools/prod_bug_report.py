#!/usr/bin/env python3
"""Generate a quarterly Prod Bugs wiki page from project 8's Found by, Found in and Bug type fields.

Usage (from the wiki checkout):
    python3 _tools/prod_bug_report.py .                          # last finished fiscal quarter
    python3 _tools/prod_bug_report.py . --quarter "FY2026-27 Q2"  # redo a specific quarter

Writes Prod-Bugs-<quarter>.md and adds or replaces that quarter's row in the
"Prod Bug Reports" table on Home.md. Commit and push the wiki afterwards.
Needs `gh` authenticated with read:org and project scopes.

Every count on the page links to the Bug Report view filtered to the same issues, so it can be checked on the board.
"""
import argparse, json, statistics, subprocess
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from urllib.parse import quote

ORG, PROJECT, VIEW, REPO = "GCTC-NTGC", 8, 49, "GCTC-NTGC/gc-digital-talent"
SOURCES = ["Help desk", "Client to dev lead", "Prod monitoring", "HackerOne", "Smoke testing", "Accessibility audit"]
TYPES = ["Functional failure", "Performance", "Noisy logs", "Sign-in and availability", "Security", "Config", "UI polish", "Accessibility"]
EXTERNAL = ["HackerOne", "Accessibility audit"]  # outside reports, kept out of the leakage numbers
NOT_H1 = [s for s in SOURCES if s not in EXTERNAL]


def gh_graphql(query, **vars):
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in vars.items():
        args += ["-F", f"{k}={v}"]
    return json.loads(subprocess.run(args, capture_output=True, text=True, check=True).stdout)["data"]


def fetch_items():
    """Board items with Found in = Prod and a Bug type other than Feature request."""
    sel = lambda f: '%s:fieldValueByName(name:"%s"){... on ProjectV2ItemFieldSingleSelectValue{name}}' % f
    q = """query($cursor:String){organization(login:"%s"){projectV2(number:%d){items(first:100,after:$cursor){
      pageInfo{hasNextPage endCursor}
      nodes{%s %s %s content{... on Issue{number title state stateReason createdAt closedAt}}}}}}}""" % (
        ORG, PROJECT, sel(("src", "Found by")), sel(("where", "Found in")), sel(("type", "Bug type")))
    rows, cursor = [], None
    while True:
        page = gh_graphql(q, **({"cursor": cursor} if cursor else {}))["organization"]["projectV2"]["items"]
        for n in page["nodes"]:
            c = n.get("content") or {}
            if c.get("number") and n["src"] and (n["where"] or {}).get("name") == "Prod":
                kind = (n["type"] or {}).get("name", "Unclassified")
                if kind != "Feature request":
                    rows.append(dict(src=n["src"]["name"], kind=kind, **c))
        if not page["pageInfo"]["hasNextPage"]:
            return rows
        cursor = page["pageInfo"]["endCursor"]


def releases():
    out = subprocess.run(["gh", "release", "list", "-R", REPO, "--limit", "300", "--json", "tagName,publishedAt"],
                         capture_output=True, text=True, check=True).stdout
    return [r["publishedAt"][:10] for r in json.loads(out) if r["tagName"].startswith("v") and "-" not in r["tagName"]]


def quarter(d):
    """Government of Canada fiscal quarter (fiscal year starts April 1), e.g. 2026-08-24 -> FY2026-27 Q2."""
    y, m = int(d[:4]), int(d[5:7])
    fy = y if m >= 4 else y - 1
    return f"FY{fy}-{(fy + 1) % 100:02d} Q{(m - 4) % 12 // 3 + 1}"


def bounds(q):
    """First and last day of a fiscal quarter."""
    fy, n = int(q[2:6]), int(q[-1])
    y, m = (fy + 1, 1) if n == 4 else (fy, 4 + 3 * (n - 1))
    end = (date(y + (m + 3 > 12), (m + 2) % 12 + 1, 1) - timedelta(days=1))
    return date(y, m, 1).isoformat(), end.isoformat()


def span(q):
    fy, n = int(q[2:6]), int(q[-1])
    return ["Apr–Jun", "Jul–Sep", "Oct–Dec", "Jan–Mar"][n - 1] + f" {fy + 1 if n == 4 else fy}"


days = lambda a, b: (datetime.fromisoformat(b[:19]) - datetime.fromisoformat(a[:19])).days


def quarters(start, today):
    """Fiscal quarters from `start` up to, but not including, the current unfinished quarter."""
    last, out = quarter(today.isoformat()), []
    y, m = int(start[:4]), int(start[5:7])
    while True:
        k = quarter(f"{y}-{m:02d}-01")
        if k == last:
            return out
        out.append(k)
        y, m = (y + 1, m - 9) if m > 9 else (y, m + 3)


def board_url(start, end, sources=SOURCES, types=TYPES):
    """Bug Report view filtered to Prod bugs created in [start, end] with the given sources and types."""
    f = (f"found-in:Prod created:{start}..{end} "
         f"found-by:{','.join(chr(34) + s + chr(34) for s in sources)} "
         f"bug-type:{','.join(chr(34) + t + chr(34) for t in types)}")
    return f"https://github.com/orgs/{ORG}/projects/{PROJECT}/views/{VIEW}?filterQuery={quote(f)}"


def cell(n, start, end, bold=False, **kw):
    if not n:
        return "–"
    t = f"**{n}**" if bold else str(n)
    return f"[{t}]({board_url(start, end, **kw)})"


SRC_COLORS = {"Help desk": "#2a78d6", "Client to dev lead": "#eb6834", "Prod monitoring": "#1baf7a",
              "HackerOne": "#eda100", "Smoke testing": "#e87ba4", "Accessibility audit": "#008300"}
TYPE_COLORS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#4a3aa7", "#9085e9", "#848b94"]


def xy(title, labels, series, ylabel, colors, top=None, fmt="{:g}"):
    """series: list of ("bar"|"line", values). Colors apply in series order."""
    top = top or max(max(v) for _, v in series)
    init = '%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "' + ", ".join(colors) + '"}}}}%%'
    out = ["```mermaid", init, "xychart-beta", f'    title "{title}"',
           "    x-axis [" + ", ".join(f'"{l}"' for l in labels) + "]",
           f'    y-axis "{ylabel}" 0 --> {top}']
    out += [f"    {kind} [" + ", ".join(fmt.format(round(v, 2)) for v in vals) + "]" for kind, vals in series]
    return "\n".join(out + ["```"])


def pie(title, items, colors):
    items = [(k, v) for k, v in items if v]
    vars_ = ", ".join(f'"pie{i + 1}": "{colors[i]}"' for i in range(len(items)))
    out = ["```mermaid", '%%{init: {"themeVariables": {' + vars_ + ', "pieStrokeColor": "#ffffff", "pieOuterStrokeWidth": "0px", "pieOpacity": "1"}, "pie": {"textPosition": 0.8}}}%%',
           f'pie showData title {title}']
    out += [f'    "{k}" : {v}' for k, v in items]
    return "\n".join(out + ["```"])


ISSUE = "https://github.com/%s/issues/%%d" % REPO
link = lambda n: f"[#{n}]({ISSUE % n})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir", help="wiki checkout (or any folder) to write the page into")
    ap.add_argument("--start", default="2025-04-01", help="first day of the trend window (start of a fiscal quarter)")
    ap.add_argument("--review", help="JSON of archived and waiting-for-decision issues to list openly")
    ap.add_argument("--quarter", help="fiscal quarter to report on, e.g. 'FY2026-27 Q2' (default: last finished quarter)")
    a = ap.parse_args()
    today = date.today()
    qs = quarters(a.start, today)
    if a.quarter:
        qs = qs[: qs.index(a.quarter) + 1]
    cur, prev = qs[-1], (qs[-2] if len(qs) > 1 else None)
    win = (bounds(qs[0])[0], bounds(cur)[1])
    rows = [r for r in fetch_items() if win[0] <= r["createdAt"][:10] <= win[1]]
    rel = Counter(quarter(d) for d in releases())

    by_q = {k: [r for r in rows if quarter(r["createdAt"]) == k] for k in qs}
    leak = [sum(r["src"] not in EXTERNAL for r in by_q[k]) for k in qs]
    h1 = [sum(r["src"] == "HackerOne" for r in by_q[k]) for k in qs]
    a11y = [sum(r["src"] == "Accessibility audit" for r in by_q[k]) for k in qs]
    # Fixed, closed-not-fixed and open count every prod bug, HackerOne included, so a row adds up:
    # open last quarter + found + HackerOne - fixed - closed not fixed = open at quarter end.
    closed_in = lambda k: [r for r in rows if r["closedAt"] and quarter(r["closedAt"]) == k]
    fixed = [sum(r["stateReason"] == "COMPLETED" for r in closed_in(k)) for k in qs]
    not_fixed = [sum(r["stateReason"] != "COMPLETED" for r in closed_in(k)) for k in qs]
    not_fixed_list = sorted((r for r in rows if r["closedAt"] and r["stateReason"] != "COMPLETED"), key=lambda r: r["number"])
    still_open = [sum(1 for r in rows if quarter(r["createdAt"]) <= k and not (r["closedAt"] and quarter(r["closedAt"]) <= k)) for k in qs]
    found_all = [leak[i] + h1[i] + a11y[i] for i in range(len(qs))]
    per_rel = [leak[i] / rel[k] if rel[k] else 0 for i, k in enumerate(qs)]
    peak = max(range(len(qs)), key=lambda i: leak[i])
    short = [k[4:9] + k[-3:] for k in qs]  # "25-26 Q1"
    this_q = sorted(by_q[cur], key=lambda r: r["createdAt"])
    open_now = sorted((r for r in rows if r["state"] == "OPEN"), key=lambda r: r["createdAt"])
    unclassified = [r["number"] for r in this_q if r["kind"] == "Unclassified"]

    def trend(i):
        if i == 0:
            return ""
        d = leak[i] - leak[i - 1]
        return f" (↓ {-d} vs {qs[i-1]})" if d < 0 else f" (↑ {d} vs {qs[i-1]})" if d > 0 else f" (same as {qs[i-1]})"

    def title(r):
        return "Security finding (details kept private)" if r["src"] == "HackerOne" else r["title"].replace("🐛", "").strip().replace("|", "\\|")

    n = len(qs) - 1
    cb = bounds(cur)
    nice = lambda v: next(x for x in (4, 8, 12, 16, 20, 24, 28, 32, 40, 50, 60, 80, 100) if x >= v)
    src_cur = [(s, sum(r["src"] == s for r in by_q[cur])) for s in SOURCES]
    src_all = [(s, sum(r["src"] == s for r in rows)) for s in SOURCES]
    pb = bounds(prev) if prev else None
    m = defaultdict(Counter)
    for r in rows:
        m[r["src"]][r["kind"]] += 1
    cols = TYPES + (["Unclassified"] if any(r["kind"] == "Unclassified" for r in rows) else [])
    type_all = [(c, sum(m[s][c] for s in SOURCES)) for c in cols]

    L = [f"# Prod Bugs {cur}", "",
         f"**Fiscal quarter:** {cur} ({span(cur)})  ",
         f"**Generated:** {today.isoformat()} from the **Found by**, **Found in** and **Bug type** fields on [project {PROJECT}](https://github.com/orgs/{ORG}/projects/{PROJECT})  ",
         f"**Bugs found in prod:** {cell(leak[n], *cb, sources=NOT_H1)}{trend(n)}, plus {cell(h1[n], *cb, sources=['HackerOne'])} from HackerOne and {cell(a11y[n], *cb, sources=['Accessibility audit'])} from the accessibility audit  ",
         f"**Per release:** {per_rel[n]:.1f} ({leak[n]} bugs, {rel[cur]} releases)  ",
         f"**Open at quarter end:** {still_open[n]}", "",
         "> Every count links to the Bug Report board filtered to those exact issues. Fix a wrong value on the board and the next run picks it up.", "",
         "---", ""]
    L += [f"## 📈 Trend since {qs[0]}", "",
          "### Bugs reaching prod", "",
          "**Found in prod** and **Per release** leave out HackerOne and the accessibility audit, which are outside reports: they measure what releases let through. "
          "**Fixed**, **Closed, not fixed** and **Open** include everything, so each row adds up: "
          "open last quarter + found + HackerOne + accessibility audit − fixed − closed, not fixed = open at quarter end. "
          "They count issues closed that quarter, including ones found earlier. **Closed, not fixed** means closed as not planned or as a duplicate.", "",
          xy("All prod bugs found, incl. outside reports (bars) vs fixed (line)", short, [("bar", found_all), ("line", fixed)], "Bugs",
             ["#56606c", "#eb6834"], nice(max(found_all + fixed))), "",
          xy("Bugs per release (not counting outside reports)", short, [("line", per_rel)], "Bugs per release", ["#2a78d6"], 2.0), "",
          "| Quarter | Found in prod | HackerOne | Accessibility audit | Fixed | Closed, not fixed | Open at quarter end | Releases | Per release |",
          "|---------|--------------:|----------:|--------------------:|------:|------------------:|--------------------:|---------:|------------:|"]
    for i, k in enumerate(qs):
        b, qb = ("**" if k == cur else ""), bounds(k)
        L.append(f"| {b}{k}{b} | {cell(leak[i], *qb, bold=k == cur, sources=NOT_H1)} | {cell(h1[i], *qb, sources=['HackerOne'])} | {cell(a11y[i], *qb, sources=['Accessibility audit'])} | {fixed[i]} | {not_fixed[i] or '–'} | {still_open[i]} | {rel[k]} | {per_rel[i]:.1f} |")
    L.append(f"\nPeak: **{leak[peak]}** in {qs[peak]}.")

    L += ["", f"### Who found them since {qs[0]}", "",
          pie(f"Who found them since {qs[0]}", src_all, [SRC_COLORS[s] for s, v in src_all if v]), "",
          f"| Found by | Bugs | Median days to close (fixed or not) |", "|----------|-----:|------:|"]
    for s in SOURCES:
        rs = [r for r in rows if r["src"] == s]
        d = [days(r["createdAt"], r["closedAt"]) for r in rs if r["closedAt"]]
        L.append(f"| {s} | {cell(len(rs), *win, sources=[s])} | {f'{statistics.median(d):g}' if d else '–'} |")
    L.append(f"| **Total** | {cell(len(rows), *win, bold=True)} | |")

    L += ["", f"### Bug type since {qs[0]}", "",
          pie(f"Bug type since {qs[0]}", type_all, [TYPE_COLORS[i] for i, (c, v) in enumerate(type_all) if v]), "",
          "| Found by | " + " | ".join(cols) + " | Total |", "|----------|" + "------:|" * (len(cols) + 1)]
    for s in SOURCES:
        L.append(f"| {s} | " + " | ".join(cell(m[s][c], *win, sources=[s], types=[c]) if c != "Unclassified" else str(m[s][c] or "–") for c in cols)
                 + f" | {cell(sum(m[s].values()), *win, sources=[s])} |")
    L.append("| **Total** | " + " | ".join(cell(sum(m[s][c] for s in SOURCES), *win, bold=True, types=[c]) if c != "Unclassified" else f"**{sum(m[s][c] for s in SOURCES)}**" for c in cols)
             + f" | {cell(len(rows), *win, bold=True)} |")

    L += ["", "---", "", f"## 🗓️ {cur} at a glance", "",
         f"### Who found them in {cur}", "",
         pie(f"Who found them in {cur}", src_cur, [SRC_COLORS[s] for s, v in src_cur if v]), "",
         f"| Found by | {cur} | {prev or ''} |", "|----------|------:|------:|"]
    for s in SOURCES:
        c = sum(r["src"] == s for r in by_q[cur]); p = sum(r["src"] == s for r in by_q[prev]) if prev else 0
        L.append(f"| {s} | {cell(c, *cb, sources=[s])} | {cell(p, *pb, sources=[s]) if prev else ''} |")
    L.append(f"| **Total** | {cell(len(by_q[cur]), *cb, bold=True)} | {cell(len(by_q[prev]), *pb, bold=True) if prev else ''} |")

    L += ["", f"### Bugs found in {cur}", ""]
    if this_q:
        L += ["| Issue | Found by | Bug type | Status | Title |", "|-------|----------|----------|--------|-------|"]
        for r in this_q:
            st = "Open" if r["state"] == "OPEN" else f"Closed {r['closedAt'][:10]}"
            L.append(f"| {link(r['number'])} | {r['src']} | {r['kind']} | {st} | {title(r)} |")
    else:
        L.append("None.")

    L += ["", "---", "", "## 📂 Open right now", ""]
    L += [f"- {link(r['number'])} · {r['src']} · {title(r)} · open since {r['createdAt'][:10]}" for r in open_now] or ["None."]

    if a.review:
        rv = json.load(open(a.review))
        L += ["", "---", "", "## 🔍 Not counted yet", "",
              "These are prod bugs, or look like them, but aren't in the numbers above.", "",
              "**Archived on the board** (can't be tagged, so left out):", ""]
        L += [f"- {link(n)} · {note}" for n, note in rv["archived"]]
        if rv["review"]:
            L += ["", f"**Waiting for a decision** ({len(rv['review'])}):", ""]
            L += [f"- {link(n)} · {note}" for n, note in rv["review"]]
    if not_fixed_list:
        L += ["", "---", "", "## 🗂️ Closed without a fix", "",
              "Counted as found, and in the **Closed, not fixed** column.", ""]
        L += [f"- {link(r['number'])} · {'duplicate' if r['stateReason'] == 'DUPLICATE' else 'not planned'} · {title(r)}" for r in not_fixed_list]

    L += ["", "---", "",
          "## 📋 Notes", "",
          "- **Found by:** Help desk (issue has the `help desk` label, or was opened by help desk staff), Client to dev lead, Prod monitoring (prod logs or Azure Monitor), HackerOne, Smoke testing (a team member testing in prod), Accessibility audit (only findings that mention prod; audit findings in UAT have Found in = UAT).",
          "- **Found in:** Prod, UAT or Local. Only Prod is counted here; UAT and Local issues are tracked on the board.",
          "- **Bug type:** set by reading each issue. Feature requests are left out. HackerOne findings show without details.",
          "- **How prod bugs were found for this report:** the `help desk` label, \"Prod\" in the title, HackerOne and `security` issues, issues opened by the help desk, and a keyword search of every Bug for prod, production, talent.canada.ca, Azure, client and \"reported by\". A bug only counts once **Found by** is set on the board.",
          "- Releases include patch releases. Archived board items are left out.",
          "- Quarters are Government of Canada fiscal quarters (fiscal year starts April 1)."]

    page = "Prod-Bugs-" + cur.replace(" ", "-")
    open(f"{a.outdir}/{page}.md", "w").write("\n".join(L) + "\n")
    print(f"wrote {a.outdir}/{page}.md: {len(this_q)} bugs in {cur}, {len(rows)} since {qs[0]}")
    row = f"| [{cur}]({page}) | [{leak[n]}]({board_url(*cb, sources=NOT_H1)}) | {per_rel[n]:.1f} | {still_open[n]} | {h1[n]} |"
    update_home(f"{a.outdir}/Home.md", cur, row)


def update_home(path, cur, row):
    """Add or replace this quarter's row in the Prod Bug Reports table, newest first."""
    try:
        lines = open(path).read().split("\n")
    except FileNotFoundError:
        print("no Home.md here, skipped the Home row")
        return
    try:
        head = next(i for i, l in enumerate(lines) if l.startswith("| Fiscal quarter |"))
    except StopIteration:
        print("no Prod Bug Reports table on Home.md, skipped the Home row")
        return
    i, rows = head + 2, []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append(lines.pop(i))
    rows = sorted([r for r in rows if not r.startswith(f"| [{cur}]")] + [row], reverse=True)
    lines[head + 2:head + 2] = rows
    open(path, "w").write("\n".join(lines))
    print(f"updated the {cur} row on Home.md")


if __name__ == "__main__":
    main()
