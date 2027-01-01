"""Apply the specialist critics' changes (January 2027) to data/. Run once per round, from a folder holding out/<specialty>.tsv files:

    python scripts/deep/merge_critics.py <folder>

A adds a decision (marked draft), F corrects one, D retires one, G adds a document, C records coverage. P and J lines are left alone: they aren't part of the Atlas.
"""
import csv, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; W = pathlib.Path(sys.argv[1]); D = ROOT/"data"
rd = lambda f: list(csv.DictReader(open(D/f, encoding="utf-8")))
def wr(f, R, cols): 
    with open(D/f, "w", newline="", encoding="utf-8") as o: w = csv.DictWriter(o, cols, lineterminator="\n"); w.writeheader(); w.writerows(R)
ids, docs, shared, retired = rd("ids.csv"), rd("guidelines.csv"), rd("shared.csv"), rd("retired_ids.csv"); byid = {r["id"]: r for r in ids}; link = {g["link"].lower(): g["id"] for g in docs}; top = max(int(g["id"][4:]) for g in docs); cov = []; n = dict.fromkeys("AFDGC", 0); gone = {}
outs = sorted((W/"out").glob("*.tsv")); drops = {l.split("\t")[1] for f in outs for l in f.read_text(encoding="utf-8").splitlines() if l.startswith("D\t")}
for f in outs:
    path = D/"deep"/f"{f.stem}.txt"; L = path.read_text(encoding="utf-8").splitlines(); spec = L[0][2:].strip(); at = {l.split("|")[3].strip(): i for i, l in enumerate(L) if l.count("|") >= 9}; T = [l.split("\t") for l in f.read_text(encoding="utf-8").splitlines()]; new = {}; kill = set(); add = []
    for c in T:
        if c[0] == "G":
            k = c[5].lower()
            if k not in link: top += 1; link[k] = f"doc-{top:04d}"; docs.append({"id": link[k], "body": c[2], "title": c[3], "year": c[4], "link": c[5], "opened": "abstract", "covers": c[7], "checked": "", "flag": ""}); n["G"] += 1
            new[c[1]] = link[k]
    def row(r): p = [x.strip() for x in r.split("|")]; p[10] = ",".join(dict.fromkeys(new.get(g.strip(), g.strip()) for g in p[10].split(",") if g.strip())) or "-"; return p
    for c in T:
        if c[0] == "C": cov.append({"specialty": spec, "kind": c[1], "rating": c[2], "why": c[3]}); n["C"] += 1
        if c[0] == "F":
            old = byid[c[1]]["question"]; p = row(c[2]); L[at[old]] = "|".join(p); at[p[3]] = at[old]; n["F"] += 1
            if p[3] != old:
                byid[c[1]]["question"] = p[3]
                for s in shared:
                    if s["specialty"] == spec and s["question"] == old: s["question"] = p[3]
        if c[0] == "D":
            to = next((m for m in re.findall(r"[a-z]+-\d{3,4}", c[2]) if m in byid and m not in drops), ""); q = byid[c[1]]["question"]
            if re.search(r"[a-z]+-\d{3}", c[2]) and not to: print("KEPT", c[1], "because what it repeats is also being dropped"); continue
            kill.add(at[q]); gone[c[1]] = (spec, q, to, c[2]); n["D"] += 1
        if c[0] == "A": add.append("|".join(row(c[1]))); n["A"] += 1
    L = [l for i, l in enumerate(L) if i not in kill]; path.write_text("\n".join(L + (["! draft"] + add if add else [])) + "\n", encoding="utf-8")
for i, (s, q, to, why) in gone.items():
    retired.append({k: {"id": i, "specialty": s, "question": q}.get(k, to) for k in retired[0]}); shared = [r for r in shared if not (r["specialty"] == s and r["question"] == q)]
    if to and byid[to]["specialty"] != s: shared.append({"specialty": byid[to]["specialty"], "question": byid[to]["question"], "also_specialty": s, "also_problem": ""})
S = W/"share.json"                 # new decisions two specialties both wrote: kept once, and linked
for f, s, q in json.load(open(S, encoding="utf-8")) if S.exists() else []: shared.append({"specialty": s, "question": q, "also_specialty": (D/"deep"/f"{f}.txt").read_text(encoding="utf-8").splitlines()[0][2:], "also_problem": ""})
wr("ids.csv", [r for r in ids if r["id"] not in gone], list(ids[0])); wr("guidelines.csv", docs, list(docs[0])); wr("shared.csv", shared, list(shared[0])); wr("retired_ids.csv", retired, list(retired[0])); wr("coverage.csv", cov, ["specialty", "kind", "rating", "why"]); print(n)
