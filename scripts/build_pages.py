"""Write the browsable pages in specialties/, the chart in assets/, and the generated parts of README.md."""
import collections, csv, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import CLINICAL, ROOT, SCAFFOLDS, clinical, STAGES, load
rows, errs = load()
if errs: sys.exit("\n".join(errs))
GROUPS = [("🚪", "First contact", ["Primary care and prevention", "Emergency medicine", "Pediatrics and newborn care", "Geriatrics and palliative care", "Public health, travel and occupational medicine", "Toxicology and poisoning"]),
 ("🫀", "Organs and systems", ["Cardiology", "Pulmonology and sleep", "Gastroenterology and liver", "Nephrology", "Endocrinology and diabetes", "Hematology and transfusion", "Rheumatology", "Allergy and immunology", "Infectious disease", "Oncology", "Dermatology"]),
 ("🔪", "Surgery and procedures", ["General surgery and trauma", "Orthopedics and sports medicine", "Heart, chest and vascular surgery", "Neurosurgery and spine", "Plastic surgery and burns", "Urology", "Obstetrics and gynecology", "Anesthesia and pain", "Critical care"]),
 ("🧠", "Brain, mind and senses", ["Neurology and stroke", "Psychiatry and addiction", "Ophthalmology", "Ear, nose and throat", "Dental and oral health", "Rehabilitation medicine"]),
 ("🔬", "Behind the diagnosis", ["Radiology", "Pathology and laboratory", "Genetics and rare disease", "Medication safety and care transitions", "Nutrition and obesity medicine"]),
 ("🧭", "Running care", ["Hospital flow and scheduling", "Nursing and bedside care", "Ambulance and prehospital care", "Infection prevention", "Clinic, records and messages"])]
by = collections.defaultdict(list)
for r in rows: by[r["specialty"]].append(r)
listed = [s for g in GROUPS for s in g[2]]
if sorted(listed) != sorted(by): sys.exit(f"GROUPS doesn't match the data: {set(listed) ^ set(by)}")
MARK = {"A": "🟦", "B": "🟡", "C": "🔺"}; WHO = {"A": "AI acts, clinician checks", "B": "AI recommends, clinician decides", "C": "AI informs, clinician decides"}
READY = ["Human judgment", "Early research", "Validated tools", "Authorized product"]
CHECK = {"draft": "draft", "challenged": "challenged by a second AI", "specialist": "reviewed by an AI specialist", "sourced": "sourced", "reviewed": "reviewed by a clinician"}
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|").replace("*", "\\*").replace("_", "\\_")
also = collections.defaultdict(list); here = collections.defaultdict(list)
for r in csv.DictReader(open(ROOT/"data/shared.csv", encoding="utf-8")):
    also[r["specialty"], r["question"]].append(r["also_specialty"]); here[r["also_specialty"]].append((r["specialty"], r["question"]))
G = {g["id"]: g for g in csv.DictReader(open(ROOT/"data/guidelines.csv", encoding="utf-8"))}
def doc(i, cut=0):
    g = G[i]; t = g["title"]; t = t if not cut or len(t) <= cut else t[:cut].rsplit(" ", 1)[0] + "…"
    return f"[{esc(t).replace('[', '(').replace(']', ')')}]({g['link'].replace(' ', '%20').replace('(', '%28').replace(')', '%29')})" + (f" ({g['year']})" if g["year"] else "") + (f" ⚠️ {g['flag']}" if g["flag"] else "")
OPEN = {"full": "AI opened the full text", "abstract": "AI read the summary", "no": "AI saw it only in search results"}
out = ROOT/"specialties"; out.mkdir(exist_ok=True)
for f in out.glob("*.md"): f.unlink()
for n, s in enumerate(listed):
    R = by[s]; P = collections.defaultdict(list)
    for r in R: P[r["problem"]].append(r)
    prev, nxt = listed[n-1], listed[(n+1) % len(listed)]
    L = [f"# {s}", "", f"[← {prev}]({slug(prev)}.md) · [All specialties](../README.md#specialties) · [{nxt} →]({slug(nxt)}.md)", "",
         f"[Who is working on this: hospitals, code and data](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/{slug(s)}.md)" if s not in GROUPS[-1][2] else "[What already exists for these decisions](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)", "",
         f"**{len(R)} decisions across {len(P)} clinical problems.** Open a problem to see its decisions, in order of care.", "",
         " · ".join(f"{MARK[k]} {WHO[k]}: {sum(r['oversight'] == k for r in R)}" for k in "ABC"), "",
         f"AI could help a physician with {sum(r['maturity'] > 0 for r in R)} of these. The other {sum(r['maturity'] == 0 for r in R)} rest on human judgment.", "",
         "> Drafted and checked by AI agents. No clinician has reviewed this page. Don't use it for patient care.", ""]
    for p in sorted(P, key=str.lower):
        L += ["<details>", f"<summary><b>{esc(p)}</b> ({len(P[p])})</summary>", ""]
        for r in sorted(P[p], key=lambda r: r["stage"]):
            src = "; ".join((x["key"] + ": " if x["key"] else "") + x["topic"] for x in r["sources"])
            L += [f"**{MARK[r['oversight']]} {esc(r['question'])}**", "", f"- *When:* {r['stage_name']} · *Kind:* [{CLINICAL[clinical(r)][0].lower()}](../docs/SCAFFOLDS.md#{r['scaffold']})", f"- *Options:* {esc(' / '.join(r['options']))}", f"- *It depends on:* {esc(', '.join(r['inputs']))}",
                  f"- *AI today:* {READY[r['maturity']]}" + (f", such as {esc(r['fda_example'])}" if r["fda_example"] else ""), f"- *Guidance to check:* {esc(src)}"]
            if r["guidelines"]: L.append("- *Documents:* " + "; ".join(doc(i, 95) for i in r["guidelines"]))
            if also[s, r["question"]]: L.append("- *Also faced in:* " + ", ".join(f"[{a}]({slug(a)}.md)" for a in sorted(set(also[s, r["question"]]))))
            L += [f"- <sub>`{r['id']}`, {CHECK[r['status']]}</sub>", ""]
        L += ["</details>", ""]
    use = collections.Counter(i for r in R for i in r["guidelines"])
    if use:
        L += ["## Documents behind this page", "", f"{sum(bool(r['guidelines']) for r in R)} of {len(R)} decisions name a document. When one of these changes, the decisions that use it need another look.", "", "<details>", f"<summary>See all {len(use)} documents</summary>", "", "| Document | From | Decisions | How far AI read it |", "| :--- | :--- | ---: | :--- |"]
        L += [f"| {doc(i)} | {esc(G[i]['body'])} | {n} | {OPEN.get(G[i]['opened'], '')} |" for i, n in sorted(use.items(), key=lambda x: (-x[1], G[x[0]]["title"]))] + ["", "</details>", ""]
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
B = {"numbers": f"| **{N:,}** | **{len(by)}** | **{np:,}** | **{len(SCAFFOLDS)}** |\n| :---: | :---: | :---: | :---: |\n| decisions so far | fields of medicine | clinical problems | scaffolds that fit them |"}
g = []
for icon, name, ss in GROUPS:
    g += ["<details open>" if name == GROUPS[0][1] else "<details>", f"<summary><b>{name}</b> ({sum(len(by[s]) for s in ss):,} decisions)</summary>", "", "| Specialty | Decisions | AI acts | AI recommends | AI informs |", "| :--- | ---: | ---: | ---: | ---: |"]
    g += [f"| [{s}](specialties/{slug(s)}.md) | {len(by[s])} | " + " | ".join(str(sum(r["oversight"] == k for r in by[s]) or "") for k in "ABC") + " |" for s in ss] + ["", "</details>", ""]
B["specialties"] = "\n".join(g).strip()
ng = sum(bool(r["guidelines"]) for r in rows); nd = len({i for r in rows for i in r["guidelines"]})
B["status"] = "| Checking so far | Decisions |\n| :--- | ---: |\n" + "\n".join(f"| {a} | {n:,} |" for a, n in [("Reviewed by an AI acting as a senior specialist", st["specialist"]), (f"Tied to a named document, mostly guidelines ({nd:,} documents)", ng), ("Draft or challenged only", st["draft"] + st["challenged"]), ("**Reviewed by a clinician**", st["reviewed"])] if n or "clinician" in a)
HOME = {"status": "docs/METHODS.md"}            # every other block sits in README.md
for k, v in B.items():
    f = ROOT/HOME.get(k, "README.md"); R = f.read_text(encoding="utf-8"); a, b = f"<!-- auto:{k} -->", f"<!-- /auto:{k} -->"
    if R.count(a) != 1 or R.count(b) != 1: sys.exit(f"{f.name} needs one {a} … {b}")
    f.write_text(R[:R.index(a)+len(a)] + "\n" + v + "\n" + R[R.index(b):], encoding="utf-8")
# chart: what each stage of care holds
c = [sum(r["stage"] == k+1 for r in rows) for k in range(9)]; LAB = ["Prevent and screen", "Triage", "Choose tests", "Diagnose", "Risk and prognosis", "Choose treatment", "Dose and deliver", "Monitor", "Hand over and follow up"]
def kinds(ink, soft, bar):
    o = [f'<text x="0" y="{y+17}" class="a">{LAB[k]}</text><rect x="210" y="{y}" width="{540*c[k]/max(c):.1f}" height="24" rx="4" fill="{bar}"/><text x="{220+540*c[k]/max(c):.1f}" y="{y+17}" class="b">{c[k]:,}</text>' for k in range(9) for y in [44+34*k]]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 352" role="img" aria-label="Decisions by stage of care: {', '.join(f'{LAB[k]} {c[k]:,}' for k in range(9))}">
<style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{ink};font-size:15px}}.t{{font-size:20px;font-weight:600}}.b{{fill:{soft}}}</style>
<text x="0" y="20" class="t">{N:,} decisions, in the order a patient meets them</text>{"".join(o)}</svg>'''
(ROOT/"assets/kinds-light.svg").write_text(kinds("#1f2328", "#59636e", "#1f6fb8"), encoding="utf-8"); (ROOT/"assets/kinds-dark.svg").write_text(kinds("#f0f6fc", "#9198a1", "#4b8fd9"), encoding="utf-8")
# the scaffolds: chart, table and docs page
sc = collections.Counter(r["scaffold"] for r in rows); fd = collections.Counter(r["scaffold"] for r in rows if r["maturity"] == 3); SK = list(SCAFFOLDS); nf = sum(fd.values())
CK = list(CLINICAL); cc = collections.Counter(clinical(r) for r in rows); cf = collections.Counter(clinical(r) for r in rows if r["maturity"] == 3)
def scaf(ink, soft, bar, dot):
    o = []
    for k, a in enumerate(CK):
        y = 84+36*k; w1 = 220*cc[a]/max(cc.values()); w2 = 110*cf[a]/max(cf.values())
        o.append(f'<text x="0" y="{y+17}" class="a">{CLINICAL[a][0]}</text><rect x="300" y="{y}" width="{max(w1, 2):.1f}" height="24" rx="4" fill="{bar}"/><text x="{308+w1:.1f}" y="{y+17}" class="b">{cc[a]:,}</text><rect x="600" y="{y}" width="{max(w2, 2) if cf[a] else 0:.1f}" height="24" rx="4" fill="{dot}"/><text x="{608+w2 if cf[a] else 600:.1f}" y="{y+17}" class="b">{cf[a] or "none"}</text><text x="840" y="{y+17}" class="c" text-anchor="end">{CLINICAL[a][1]}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {88+36*len(CK)}" role="img" aria-label="Decisions of each clinical kind: {', '.join(f'{CLINICAL[a][0]} {cc[a]:,}' for a in CK)}. With a named FDA-authorized product: {', '.join(f'{CLINICAL[a][0]} {cf[a]}' for a in CK)}">
<style>text{{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{ink};font-size:15px}}.t{{font-size:20px;font-weight:600}}.a{{font-weight:600}}.b{{fill:{soft}}}.c{{fill:{soft};font-size:14px}}</style>
<text x="0" y="20" class="t">Medicine mostly treats. AI products mostly diagnose.</text><text x="300" y="62" class="b">Decisions</text><text x="600" y="62" class="b">With an FDA product</text><text x="840" y="62" class="c" text-anchor="end">Scaffold</text>{"".join(o)}</svg>'''
(ROOT/"assets/scaffolds-light.svg").write_text(scaf("#1f2328", "#59636e", "#1f6fb8", "#c89a1c"), encoding="utf-8"); (ROOT/"assets/scaffolds-dark.svg").write_text(scaf("#f0f6fc", "#9198a1", "#4b8fd9", "#d3a72f"), encoding="utf-8")
CH = list(csv.DictReader(open(ROOT/"data/choices.csv", encoding="utf-8"))); KIT = "https://github.com/abrahamnash/ai-cdss-toolkit/tree/main/scaffolds/"; nc = collections.Counter(r["choice"] for r in csv.DictReader(open(ROOT/"data/scaffolds.csv", encoding="utf-8")) if r["choice"])
T = []
for a in SK:
    top = collections.Counter(r["specialty"] for r in rows if r["scaffold"] == a).most_common(3); ex = [r for r in rows if r["scaffold"] == a and r["maturity"] == 3][:1]
    cl = [k for k in CK if CLINICAL[k][1] == a]
    T += [f'<a name="{a}"></a>', "", f"### {' · '.join(CLINICAL[k][0] for k in cl)}", "", f"**The `{a}` scaffold: {SCAFFOLDS[a]}** " + ("; ".join(f"{CLINICAL[k][0]}: {cc[k]:,}" for k in cl) + "." if len(cl) > 1 else f"{sc[a]:,} decisions.") + f" [Code]({KIT}{a}) · [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#{a})", "", "| Kind of choice | It asks | Example |", "| :--- | :--- | :--- |"] + [f"| {c['name']} | {c['asks']} | {c['example']} |" for c in CH if c["scaffold"] == a] + ["", "Most often in " + ", ".join(f"[{s.lower() if s != 'Ear, nose and throat' else s}](../specialties/{slug(s)}.md)" for s, _ in top) + "." + (f" In use today: {esc(ex[0]['fda_example'])}." if ex else ""), ""]
B2 = "\n".join(T).strip(); WORD = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen"][len(SK)]
f = ROOT/"docs/SCAFFOLDS.md"; R = f.read_text(encoding="utf-8"); a, b = "<!-- auto:scaffolds -->", "<!-- /auto:scaffolds -->"; f.write_text(R[:R.index(a)+len(a)]+"\n"+B2+"\n"+R[R.index(b):], encoding="utf-8")
# docs/COVERAGE.md: stages by specialty, and the specialist critics' ratings
KIND = ["prevent and screen", "triage and urgency", "choose a test", "interpret an unclear result", "diagnose", "risk and prognosis", "choose a treatment", "dose, deliver and time", "monitor", "stop or step down", "place of care", "hand over and follow up", "who qualifies", "goals of care"]
cov = collections.defaultdict(dict)
for r in csv.DictReader(open(ROOT/"data/coverage.csv", encoding="utf-8")): cov[r["specialty"]][r["kind"]] = r
T = ["# Coverage", "", "[← Back to the Atlas](../README.md)", "", "## Decisions by stage of care", "", "| Specialty | " + " | ".join(LAB) + " | All |", "| :--- |" + " ---: |"*10]
for s in listed: T.append(f"| [{s}](../specialties/{slug(s)}.md) | " + " | ".join(str(sum(r["stage"] == k for r in by[s]) or "–") for k in range(1, 10)) + f" | **{len(by[s])}** |")
T += ["| **All** | " + " | ".join(f"**{n:,}**" for n in c) + f" | **{N:,}** |", "", "A low number isn't always a gap. Some specialties rarely meet that stage.", ""]
if cov:
    gap = lambda s: [k for k in KIND if cov[s].get(k, {}).get("rating") in ("thin", "missing")]
    T += ["## Gaps found in January 2027", "", "One AI critic per specialty, acting as a senior specialist, rated 14 kinds of decision and then added what was missing. These are the ratings **before** the additions. They are not a clinician's review.", "", "| Kind of decision | Covered | Thin | Missing |", "| :--- | ---: | ---: | ---: |"]
    T += [f"| {k[0].upper()+k[1:]} | " + " | ".join(str(sum(cov[s].get(k, {}).get("rating") == z for s in listed if cov[s]) or "–") for z in ("covered", "thin", "missing")) + " |" for k in KIND]
    T += ["", "<details>", "<summary><b>What each critic found</b></summary>", "", "| Specialty | Thin or missing before |", "| :--- | :--- |"] + [f"| {s} | {'; '.join(k + (' (missing)' if cov[s][k]['rating'] == 'missing' else '') for k in gap(s)) or 'Nothing'} |" for s in listed if cov[s]] + ["", "</details>", "", "The reasons are in [`data/coverage.csv`](../data/coverage.csv).", ""]
(ROOT/"docs/COVERAGE.md").write_text("\n".join(T), encoding="utf-8")
print(len(listed), "specialty pages, chart and README written")
