"""Write map/index.html from the template and the decision data."""
import csv, json, pathlib, re, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import CLINICAL, ROOT, SCAFFOLDS, clinical, STAGES, load, link
rows, errs = load()
if errs: sys.exit("\n".join(errs))
table = {r["key"]: [r["name"], r["url"]] for r in csv.DictReader(open(ROOT/"data/sources.csv", encoding="utf-8"))}
used = sorted({s["key"] for r in rows for s in r["sources"] if s["key"]})
src = {k: link(k, table) or [k, ""] for k in used}
nolink = [k for k in used if not src[k][1]]
also = {}
for r in csv.DictReader(open(ROOT/"data/shared.csv", encoding="utf-8")): also.setdefault((r["specialty"], r["question"]), []).append(r["also_specialty"])
lost = set(also) - {(r["specialty"], r["question"]) for r in rows}
if lost: sys.exit(f"shared.csv names a decision that does not exist: {sorted(lost)[:3]}")
data = [dict(id=r["id"], q=r["question"], sp=r["specialty"], pr=r["problem"], op=r["options"], st=r["stage"], m=r["maturity"], o=r["oversight"], t=r["ai_task"], sc=r["scaffold"], cl=clinical(r), k=r["kind_name"], inp=r["inputs"], src=[[s["key"], s["topic"]] for s in r["sources"]], c={"draft": 0, "challenged": 1}.get(r["status"], 2), fda=r["fda_example"], g=r["guidelines"], al=sorted(set(also.get((r["specialty"], r["question"]), [])))) for r in rows]
have = {(r["specialty"], r["problem"]) for r in rows}
links = [[r["specialty_a"], r["problem_a"], r["specialty_b"], r["problem_b"], r["why"]] for r in csv.DictReader(open(ROOT/"data/links.csv", encoding="utf-8"))]
bad = [l for l in links if (l[0], l[1]) not in have or (l[2], l[3]) not in have]
if bad: sys.exit(f"links.csv names a problem that does not exist: {bad}")
gl = ROOT/"data/guidelines.csv"
guides = {g["id"]: [g["body"], g["title"], g["year"], g["link"], g["opened"]] for g in csv.DictReader(open(gl, encoding="utf-8"))} if gl.exists() else {}
guides = {k: guides[k] for k in sorted({g for r in rows for g in r["guidelines"]})}
js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
one = "[\n" + ",\n".join(js(d) for d in data) + "]"
nspec = len({r["specialty"] for r in rows})
nchk = sum(r["status"] == "specialist" for r in rows)
note = f"Version 0.6, North America first. AI wrote every decision, and other AI agents checked {nchk:,} of them. In the newest blind check, AI judges called 251 of 300 right as written. 49 needed a change, and none was wrong. Our bar is 90 in 100, so there is more to do. No clinician has reviewed any of it. Never use it for patient care."
t = (ROOT/"map/template.html").read_text(encoding="utf-8")
(ROOT/"map/index.html").write_text(t.replace("/*DATA*/", one).replace("/*SRC*/", js(src)).replace("/*LINKS*/", js(links)).replace("/*GUIDES*/", js(guides)).replace("/*STAGES*/", js(STAGES)).replace("/*SCAFFOLDS*/", js(SCAFFOLDS)).replace("/*CLINICAL*/", js({k: v[0] for k, v in CLINICAL.items()})).replace("<!--DEPTH-->", note).replace("<!--NSPEC-->", str(nspec)), encoding="utf-8")
print("map/index.html written,", len(rows), "decisions"); print("bodies with no link yet:", nolink)
# ---- the search must keep finding what a clinician types. Runs the page's own search, where Node is installed
MUST = {"headache": (r"headache", 5), "IV fluids": (r"^Stop maintenance fluid by vein", 5), "intravenous to oral": (r"^Switch from intravenous to oral antibiotics", 1), "by mouth instead of a drip": (r"oral|mouth|tablet", 3),
        "blood thinner": (r"anticoagulant|blood thinner|heparin", 5), "clot": (r"clot", 5), "CT head": (r"head", 3), "MRI": (r"MRI", 5), "should I scan this headache?": (r"brain imaging", 3), "x-ray ankle": (r"X-ray for this twisted ankle", 1),
        "diarrhoea": (r"diarrhea", 3), "anitbiotics": (r"antibiotic", 3), "infect-027": (r"^Switch from intravenous", 1)}
if shutil.which("node"):
    code = t[t.index("/*search*/"):t.index("/*/search*/")] + "\nlet s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const[R,Q]=JSON.parse(s),f=makeSearch(R);console.log(JSON.stringify(Q.map(q=>[...f(q).hits].sort((a,b)=>b[1]-a[1]||a[0]-b[0]).slice(0,10).map(x=>R[x[0]].q))))})"
    got = json.loads(subprocess.run(["node", "-e", code], input=json.dumps([data, list(MUST)]), capture_output=True, text=True, check=True).stdout)
    miss = [q for (q, (rx, n)), g in zip(MUST.items(), got) if not any(re.search(rx, x) for x in g[:n])]
    if miss: sys.exit(f"The search no longer finds: {miss}")
    print("search checked with", len(MUST), "phrases")
