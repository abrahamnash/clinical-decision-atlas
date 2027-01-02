"""Check data/world/*.csv and write world/places.json and world/dots.json, which world/index.html draws.

    python scripts/build_world.py

To add or correct a place, edit data/world/places.csv or departments.csv and run this. Every claim about a place's work with AI needs a source.
No person's name, email or phone number belongs here.
"""
import csv, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; W = ROOT/"data/world"
rd = lambda n: list(csv.DictReader(open(W/n, encoding="utf-8"))) if (W/n).exists() else []
TEN = [("Hospital antibiotics", "which drug, drip or tablet, when to stop"), ("Tests, blood and scans", "order it, or leave it"), ("The right bed", "intensive care, ward or home"), ("Leaving hospital safely", "who needs help after going home"), ("Spotting decline early", "is this ward patient getting worse"), ("Goals of care", "who needs a talk about what matters"), ("High-cost drugs", "start, space out, stop"), ("Missed follow-up", "the result came back, did anyone act"), ("Who is seen first", "same day, this month, or advice"), ("Organ offers", "accept this organ, or wait")]
AI = {"Using AI in care": "u", "Studying AI": "s", "None found": "n"}
SP = [r["specialty"] for r in csv.DictReader(open(ROOT/"data/coverage.csv", encoding="utf-8"))]
split = lambda s: [x.strip() for x in s.split(";") if x.strip()]
bad = []
def check(r, k, where):
    t = " ".join(str(v) for v in r.values())
    if re.search(r"[\w.+-]+@[\w-]+\.\w+", re.sub(r"https?://\S+", "", t)): bad.append(f"{where}: looks like an email: {k}")
places, deps, srcs = rd("places.csv"), rd("departments.csv"), rd("sources.csv"); ten = {n.lower(): i for i, (n, _) in enumerate(TEN)}; sp = {n.lower(): i for i, n in enumerate(SP)}; out, at = [], {}
for r in places:
    k = r["name"]; check(r, k, "places")
    if r["ai_status"] not in AI: bad.append(f"places: {k}: ai_status is {r['ai_status']!r}")
    elif r["ai_status"] != "None found" and not r["ai_source"].startswith("http"): bad.append(f"places: {k}: says it works with AI, with no source")
    for x in split(r["decisions"]):
        if x.lower() not in ten: bad.append(f"places: {k}: no such decision: {x}")
    for x in split(r["specialties"]):
        if x.lower() not in sp: bad.append(f"places: {k}: no such specialty: {x}")
    try: y, x = round(float(r["lat"]), 3), round(float(r["lon"]), 3)
    except ValueError: bad.append(f"places: {k}: no position"); continue
    key = (k.lower(), r["city"].lower())
    if key in at: bad.append(f"places: {k}, {r['city']} is listed twice"); continue
    at[key] = len(out); u = lambda s: s if s.startswith("http") else ""
    out.append([k, r["part_of"], r["kind"], r["city"], r["region"], r["country"], y, x, r["beds"], AI.get(r["ai_status"], "n"), r["ai_what"] if r["ai_status"] != "None found" else "", u(r["ai_source"]), [ten[d.lower()] for d in split(r["decisions"]) if d.lower() in ten], r["why_it_fits"], u(r["why_source"]), [sp[s.lower()] for s in split(r["specialties"]) if s.lower() in sp], r["record_system"], u(r["page"]), r["checked"]])
by = {}
for (n, c), i in at.items(): by.setdefault(n, i)
D, lost = {}, 0
for r in deps:
    check(r, r["department"], "departments"); i = at.get((r["place"].lower(), r.get("city", "").lower()), by.get(r["place"].lower()))
    if i is None: lost += 1; continue
    D.setdefault(i, []).append([r["department"], r["what_it_does"], r["ai_what"] if r["ai_status"] != "None found" else "", r["source"] if r["source"].startswith("http") else ""])
if bad: sys.exit("\n".join(bad[:60]) + f"\n{len(bad)} to fix")
hosp = rd("hospitals.csv"); dots = [v for p in sorted({(round(float(h["lat"]), 2), round(float(h["lon"]), 2)) for h in hosp if h["lat"]}) for v in p]
land = json.load(open(ROOT/"data/hospital_dots.json", encoding="utf-8"))["land"]; f = lambda n: f"{n:,}"; co = len({r[5] for r in out})
lead = f"{f(len(out))} hospitals and clinics looked at closely, in {co} countries, whether or not they work with AI." + (f" {f(len(hosp))} more as small dots." if hosp else "")
js = dict(lead=lead, dec=TEN, sp=SP, land=land, src=[[s["name"], s["link"], s["note"]] for s in srcs], f=["n", "po", "k", "c", "rg", "co", "y_", "x", "b", "a", "w", "ws", "d", "y2", "ys", "sp", "r", "u", "t"], p=out, dep=D)
(ROOT/"world/places.json").write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); (ROOT/"world/dots.json").write_text(json.dumps(dots, separators=(",", ":")), encoding="utf-8")
print(f"{len(out)} places in {co} countries, {sum(map(len, D.values()))} departments ({lost} with no place), {len(hosp)} hospitals as dots")
