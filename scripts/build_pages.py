"""Write the browsable pages in specialties/, the chart in assets/, and the generated parts of README.md."""
import collections, csv, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import ROOT, STAGES, load
rows, errs = load()
if errs: sys.exit("\n".join(errs))
GROUPS = [("🚪", "First contact", ["Primary care and prevention", "Emergency medicine", "Pediatrics and newborn care", "Geriatrics and palliative care", "Public health, travel and occupational medicine", "Toxicology and poisoning"]),
 ("🫀", "Organs and systems", ["Cardiology", "Pulmonology and sleep", "Gastroenterology and liver", "Nephrology", "Endocrinology and diabetes", "Hematology and transfusion", "Rheumatology", "Allergy and immunology", "Infectious disease", "Oncology", "Dermatology"]),
 ("🔪", "Surgery and procedures", ["General surgery and trauma", "Orthopedics and sports medicine", "Heart, chest and vascular surgery", "Neurosurgery and spine", "Plastic surgery and burns", "Urology", "Obstetrics and gynecology", "Anesthesia and pain", "Critical care"]),
 ("🧠", "Brain, mind and senses", ["Neurology and stroke", "Psychiatry and addiction", "Ophthalmology", "Ear, nose and throat", "Dental and oral health", "Rehabilitation medicine"]),
 ("🔬", "Behind the diagnosis", ["Radiology", "Pathology and laboratory", "Genetics and rare disease", "Medication safety and care transitions", "Nutrition and obesity medicine"])]
by = collections.defaultdict(list)
for r in rows: by[r["specialty"]].append(r)
listed = [s for g in GROUPS for s in g[2]]
if sorted(listed) != sorted(by): sys.exit(f"GROUPS doesn't match the data: {set(listed) ^ set(by)}")
MARK = {"A": "🟦", "B": "🟡", "C": "🔺"}; WHO = {"A": "AI acts, clinician audits", "B": "AI suggests, clinician confirms", "C": "Clinician decides"}
READY = ["Human judgment", "Early research", "Validated tools", "Authorized product"]
CHECK = {"draft": "draft", "challenged": "challenged by a second AI", "specialist": "reviewed by an AI specialist", "sourced": "sourced", "reviewed": "reviewed by a clinician"}
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|").replace("*", "\\*").replace("_", "\\_")
also = collections.defaultdict(list); here = collections.defaultdict(list)
for r in csv.DictReader(open(ROOT/"data/shared.csv", encoding="utf-8")):
    also[r["specialty"], r["question"]].append(r["also_specialty"]); here[r["also_specialty"]].append((r["specialty"], r["question"]))
out = ROOT/"specialties"; out.mkdir(exist_ok=True)
for f in out.glob("*.md"): f.unlink()
for n, s in enumerate(listed):
    R = by[s]; P = collections.defaultdict(list)
    for r in R: P[r["problem"]].append(r)
    prev, nxt = listed[n-1], listed[(n+1) % len(listed)]
    L = [f"# {s}", "", f"[← {prev}]({slug(prev)}.md) · [All specialties](../README.md#explore-the-37-specialties) · [{nxt} →]({slug(nxt)}.md)", "",
         f"[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/landscape/specialties/{slug(s)}.md)", "",
         f"**{len(R)} decisions across {len(P)} clinical problems.** Open a problem to see its decisions, in order of care.", "",
         " · ".join(f"{MARK[k]} {WHO[k]}: {sum(r['oversight'] == k for r in R)}" for k in "ABC"), "",
         "> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.", ""]
    for p in sorted(P, key=str.lower):
        L += ["<details>", f"<summary><b>{esc(p)}</b> ({len(P[p])})</summary>", ""]
        for r in sorted(P[p], key=lambda r: r["stage"]):
            src = "; ".join((x["key"] + ": " if x["key"] else "") + x["topic"] for x in r["sources"])
            L += [f"**{MARK[r['oversight']]} {esc(r['question'])}**", "", f"- *When:* {r['stage_name']}", f"- *Options:* {esc(' / '.join(r['options']))}", f"- *It depends on:* {esc(', '.join(r['inputs']))}",
                  f"- *AI today:* {READY[r['maturity']]}" + (f", such as {esc(r['fda_example'])}" if r["fda_example"] else ""), f"- *Guidance to check:* {esc(src)}"]
            if also[s, r["question"]]: L.append("- *Also faced in:* " + ", ".join(f"[{a}]({slug(a)}.md)" for a in sorted(set(also[s, r["question"]]))))
            L += [f"- <sub>`{r['id']}`, {CHECK[r['status']]}</sub>", ""]
        L += ["</details>", ""]
    if here[s]:
        L += ["## Shared with other specialties", "", "These decisions come up here too. Each is kept once, on the page of the specialty that usually makes it.", ""]
        L += [f"- {esc(q)} ([{o}]({slug(o)}.md))" for o, q in sorted(set(here[s]))] + [""]
    (out/f"{slug(s)}.md").write_text("\n".join(L), encoding="utf-8")
# chart: how ready AI is
m = [sum(r["maturity"] == k for r in rows) for k in range(4)]; N = len(rows)
def chart(ink, soft, bg, col):
    x, W, o, lab = 0, 840, [], []
    for k in range(4):
        w = W*m[k]/N; o.append(f'<rect x="{x+1:.1f}" y="64" width="{max(w-2, 3):.1f}" height="38" rx="3" fill="{col[k]}"/>'); x += w
    for k in range(4):
        X = k*212; lab.append(f'<rect x="{X}" y="126" width="14" height="14" rx="3" fill="{col[k]}"/><text x="{X+22}" y="138" class="a">{READY[k]}</text><text x="{X+22}" y="160" class="b">{m[k]:,} ({100*m[k]/N:.0f}%)</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 172" role="img" aria-label="How ready AI is for each decision: {', '.join(f'{READY[k]} {m[k]:,}' for k in range(4))}">
<style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{ink}}}.t{{font-size:20px;font-weight:600}}.s,.b{{font-size:15px;fill:{soft}}}.a{{font-size:15px;font-weight:600}}</style>
<text x="0" y="20" class="t">For {100*m[3]/N:.0f}% of decisions, we could name an FDA-authorized AI product</text><text x="0" y="44" class="s">{N:,} decisions, by how ready AI is today</text>
{"".join(o)}{"".join(lab)}</svg>'''
(ROOT/"assets").mkdir(exist_ok=True)
(ROOT/"assets/readiness-light.svg").write_text(chart("#1f2328", "#59636e", "#fff", ["#afb8c1", "#b6d3f2", "#4b8fd9", "#0b4a94"]), encoding="utf-8")
(ROOT/"assets/readiness-dark.svg").write_text(chart("#f0f6fc", "#9198a1", "#0d1117", ["#5b636d", "#1f4370", "#4b8fd9", "#b9d8fb"]), encoding="utf-8")
# README blocks
np = len({(r["specialty"], r["problem"]) for r in rows}); st = collections.Counter(r["status"] for r in rows)
B = {"numbers": f"| **{N:,}** | **{len(by)}** | **{np:,}** | **{len(STAGES)}** |\n| :---: | :---: | :---: | :---: |\n| decisions so far | specialties | clinical problems | stages of care |"}
g = []
for icon, name, ss in GROUPS:
    g += ["<details open>" if name == GROUPS[0][1] else "<details>", f"<summary>{icon} <b>{name}</b> ({sum(len(by[s]) for s in ss):,} decisions)</summary>", "", "| Specialty | Decisions | 🟦 | 🟡 | 🔺 |", "| :--- | ---: | ---: | ---: | ---: |"]
    g += [f"| [{s}](specialties/{slug(s)}.md) | {len(by[s])} | " + " | ".join(str(sum(r["oversight"] == k for r in by[s]) or "") for k in "ABC") + " |" for s in ss] + ["", "</details>", ""]
B["specialties"] = "\n".join(g).strip()
B["status"] = "| Checking so far | Decisions |\n| :--- | ---: |\n" + "\n".join(f"| {a} | {st[k]:,} |" for k, a in [("specialist", "An AI acting as a senior specialist reviewed it"), ("challenged", "A second AI challenged it (first three specialties)"), ("draft", "Draft only"), ("reviewed", "**A clinician reviewed it**")])
R = (ROOT/"README.md").read_text(encoding="utf-8")
for k, v in B.items():
    a, b = f"<!-- auto:{k} -->", f"<!-- /auto:{k} -->"
    if R.count(a) != 1 or R.count(b) != 1: sys.exit(f"README.md needs one {a} … {b}")
    R = R[:R.index(a)+len(a)] + "\n" + v + "\n" + R[R.index(b):]
(ROOT/"README.md").write_text(R, encoding="utf-8")
print(len(listed), "specialty pages, chart and README written")
