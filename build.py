#!/usr/bin/env python3
"""Build index.html from template.html and data/*.json.

  python3 build.py          check the data, then write index.html
  python3 build.py --check  check only
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
UPDATED = "23 December 2026"  # date of the last data review
FILES = ["markets", "companies", "links", "unnamed", "money", "sources"]


def load():
    return {n: json.loads((HERE / "data" / f"{n}.json").read_text()) for n in FILES}


def check(d):
    """Return a list of problems. An empty list means the data is consistent."""
    bad, co, src = [], d["companies"], d["sources"]

    def ref(where, *ids):
        bad.extend(f"{where}: unknown company {i}" for i in ids if i not in co)

    def proof(where, row):
        if row["evidence"] not in ("f", "s", "p", "n"):
            bad.append(f"{where}: evidence must be f, s, p or n")
        if row["source"] and row["source"] not in src and not row["source"].startswith("https://"):
            bad.append(f"{where}: unknown source {row['source']}")
        if row["evidence"] != "n" and not row["source"]:
            bad.append(f"{where}: a figure needs a source")

    pairs, shares = Counter(), defaultdict(float)
    for r in d["links"]:
        w = f"link {r['seller']} > {r['buyer']}"
        ref(w, r["seller"], r["buyer"])
        proof(w, r)
        pairs[r["seller"], r["buyer"]] += 1
        if r["seller"] == r["buyer"]:
            bad.append(f"{w}: sells to itself")
        if r["share"] is not None:
            if not 0 < r["share"] <= 100:
                bad.append(f"{w}: share out of range")
            if f"{r['share']:g}%" not in r["size"]:
                bad.append(f"{w}: share and size text disagree")
            shares[r["seller"]] += r["share"]
        if r["evidence"] == "n" and r["size"]:
            bad.append(f"{w}: 'no figure' but a size is given")
    bad.extend(f"link {a} > {b}: listed {n} times" for (a, b), n in pairs.items() if n > 1)
    bad.extend(f"{k}: named shares add up to {v:g}%" for k, v in shares.items() if v > 100)
    for r in d["unnamed"]:
        ref("unnamed", r["seller"])
        proof(f"unnamed {r['seller']}", r)
    for r in d["money"]:
        ref("money", r["supplier"], r["customer"])
        proof(f"money {r['supplier']} > {r['customer']}", r)
    for k, c in co.items():
        if c.get("facts") and c["source"] not in src and not c["source"].startswith("https://"):
            bad.append(f"{k}: facts without a source")
    for m in d["markets"]:
        ids = [k for col in m["columns"] for _, ks in col for k in ks]
        ref(f"market {m['id']}", *ids)
        bad.extend(f"market {m['id']}: {k} appears twice" for k, n in Counter(ids).items() if n > 1)
        if m["start"] not in ids:
            bad.append(f"market {m['id']}: start company is not on the map")
    used = {r["source"] for n in ("links", "unnamed", "money") for r in d[n]}
    used |= {c.get("source") for c in co.values()}
    bad.extend(f"source {s} is never used" for s in src if s not in used)
    return bad


def main():
    d = load()
    problems = check(d)
    if problems:
        sys.exit("\n".join(problems))
    ev = Counter(r["evidence"] for r in d["links"])
    print(f"{len(d['companies'])} companies, {len(d['links'])} links: {ev['f']} filing, "
          f"{ev['s']} second-hand, {ev['p']} press, {ev['n']} without a figure, "
          f"{sum(r['share'] is not None for r in d['links'])} with a revenue share")
    if "--check" in sys.argv:
        return
    data = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (HERE / "template.html").read_text()
    page = page.replace("/*DATA*/null", data).replace("<!--DATE-->", UPDATED)
    (HERE / "index.html").write_text(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
