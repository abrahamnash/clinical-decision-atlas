"""Write index.html, the landing page, from site/template.html and the data. It opens map/index.html and map/hospitals.html inside itself."""
import collections, itertools, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import ROOT, SHORT, load
rows, errs = load()
if errs: sys.exit("\n".join(errs))
QUIZ = ["emerge-025", "genera-008", "ophtha-015", "cardio-211", "pathol-052", "neurol-003", "allerg-157"]
b36 = "0123456789abcdefghijklmnopqrstuvwxyz"
rows.sort(key=lambda r: (r["specialty"], r["problem"].lower()))
names = sorted({r["specialty"] for r in rows}); at = {s: i for i, s in enumerate(names)}
pack = "".join(b36[at[r["specialty"]]//36] + b36[at[r["specialty"]] % 36] + str(r["stage"]) + b36[r["maturity"]*3+"ABC".index(r["oversight"])] for r in rows)
runs = [len(list(g)) for _, g in itertools.groupby(rows, key=lambda r: (r["specialty"], r["problem"].lower()))]
by = {r["id"]: r for r in rows}; lost = [i for i in QUIZ if i not in by]
if lost: sys.exit(f"The quiz names decisions that no longer exist: {lost}")
quiz = [[r["question"], r["oversight"], " / ".join(r["options"]), ", ".join(r["inputs"]), r["maturity"], r["fda_example"]] for r in (by[i] for i in QUIZ)]
hosp = json.load(open(ROOT/"data/hospital_dots.json", encoding="utf-8"))
site = {"s": [[s, SHORT.get(s, s)] for s in names], "p": pack, "r": runs, "q": quiz, "h": hosp}
o = collections.Counter(r["oversight"] for r in rows); f = lambda n: f"{n:,}"
t = (ROOT/"site/template.html").read_text(encoding="utf-8")
for k, v in {"N": f(len(rows)), "NC": f(o["C"]), "NB": f(o["B"]), "NH": f(sum(r["maturity"] > 0 for r in rows)), "NA": f(o["A"]), "NS": f(hosp["studies"]), "NCITY": f(len(hosp["cities"])), "PCH": str(round(100*sum(r["ai_task"] in ("recommend", "optimise") for r in rows)/len(rows)))}.items(): t = t.replace(f"<!--{k}-->", v)
(ROOT/"index.html").write_text(t.replace("/*SITE*/null", json.dumps(site, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
print("index.html written")
