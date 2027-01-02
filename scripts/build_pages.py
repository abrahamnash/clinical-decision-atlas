"""Write the browsable pages in specialties/, the charts in assets/, and the generated parts of README.md and docs/.

Charts use the ink and greys of brand.py in ai-cdss-toolkit. Blue, gold and red mean only how far AI should go, and a page shows that with a shape and words.
"""
import collections, csv, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import ROOT, SCAFFOLDS, load
rows, errs = load()
if errs: sys.exit("\n".join(errs))
GROUPS = [("First contact", ["Primary care and prevention", "Emergency medicine", "Pediatrics and newborn care", "Geriatrics and palliative care", "Public health, travel and occupational medicine", "Toxicology and poisoning"]),
 ("Organs and systems", ["Cardiology", "Pulmonology and sleep", "Gastroenterology and liver", "Nephrology", "Endocrinology and diabetes", "Hematology and transfusion", "Rheumatology", "Allergy and immunology", "Infectious disease", "Oncology", "Dermatology"]),
 ("Surgery and procedures", ["General surgery and trauma", "Orthopedics and sports medicine", "Heart, chest and vascular surgery", "Neurosurgery and spine", "Plastic surgery and burns", "Urology", "Obstetrics and gynecology", "Anesthesia and pain", "Critical care"]),
 ("Brain, mind and senses", ["Neurology and stroke", "Psychiatry and addiction", "Ophthalmology", "Ear, nose and throat", "Dental and oral health", "Rehabilitation medicine"]),
 ("Behind the diagnosis", ["Radiology", "Pathology and laboratory", "Genetics and rare disease", "Medication safety and care transitions", "Nutrition and obesity medicine"]),
 ("Running care", ["Hospital flow and scheduling", "Nursing and bedside care", "Ambulance and prehospital care", "Infection prevention", "Clinic, records and messages"])]
by = collections.defaultdict(list)
for r in rows: by[r["specialty"]].append(r)
listed = [s for g in GROUPS for s in g[1]]
if sorted(listed) != sorted(by): sys.exit(f"GROUPS doesn't match the data: {set(listed) ^ set(by)}")
TASK = {"estimate": "Risk and prognosis", "test": "Investigation", "read": "Diagnosis", "choose": "Treatment", "time": "Start, stop or wait", "dose": "Dose", "check": "Safety and eligibility", "agree": "Consent and goals of care", "allocate": "Beds and waiting lists", "watch": "Getting worse", "chase": "Follow-up"}   # one name for each clinical task, in the order a patient meets them
if set(TASK) != set(SCAFFOLDS): sys.exit(f"TASK doesn't match SCAFFOLDS: {set(TASK) ^ set(SCAFFOLDS)}")
MARK = {"A": "■", "B": "●", "C": "▲"}; GO = {"A": "acts", "B": "recommends", "C": "informs"}; WHO = {"A": "AI acts, a clinician checks samples", "B": "AI recommends, the clinician decides", "C": "AI informs, the clinician decides"}
STATUS = "Research only. No clinician has reviewed it. Never use it for patient care."
READY = ["Human judgment", "Early research", "Validated tools", "Authorized product"]
CHECK = {"draft": "draft", "challenged": "questioned by a second AI", "specialist": "checked by an AI acting as a specialist", "sourced": "sourced", "reviewed": "reviewed by a clinician"}
slug = lambda s: re.sub(r"[^a-z]+", "-", s.lower()).strip("-")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|").replace("*", "\\*").replace("_", "\\_")
also = collections.defaultdict(list); here = collections.defaultdict(list)
for r in csv.DictReader(open(ROOT/"data/shared.csv", encoding="utf-8")):
    also[r["specialty"], r["question"]].append(r["also_specialty"]); here[r["also_specialty"]].append((r["specialty"], r["question"]))
G = {g["id"]: g for g in csv.DictReader(open(ROOT/"data/guidelines.csv", encoding="utf-8"))}
def doc(i, cut=0):
    g = G[i]; t = g["title"]; t = t if not cut or len(t) <= cut else t[:cut].rsplit(" ", 1)[0] + "…"
    return f"[{esc(t).replace('[', '(').replace(']', ')')}]({g['link'].replace(' ', '%20').replace('(', '%28').replace(')', '%29')})" + (f" ({g['year']})" if g["year"] else "") + (f". **Caution:** {g['flag']}" if g["flag"] else "")
OPEN = {"full": "AI opened the full text", "abstract": "AI read the summary", "no": "AI saw it only in search results"}
out = ROOT/"specialties"; out.mkdir(exist_ok=True)
for f in out.glob("*.md"): f.unlink()
for n, s in enumerate(listed):
    R = by[s]; P = collections.defaultdict(list)
    for r in R: P[r["problem"]].append(r)
    prev, nxt = listed[n-1], listed[(n+1) % len(listed)]
    L = [f"# {s}", "", f"[← {prev}]({slug(prev)}.md) · [All specialties](README.md) · [{nxt} →]({slug(nxt)}.md)", "",
         f"[Studies, code and data for this specialty](https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/landscape/specialties/{slug(s)}.md)" if s not in GROUPS[-1][1] else "[Existing tools and studies](https://abrahamnash.github.io/ai-cdss-toolkit/matches/)", "",
         f"**{len(R)} decisions across {len(P)} clinical problems.** Open a problem to see its decisions, in order of care.", "",
         " · ".join(f"{MARK[k]} {WHO[k]}: {sum(r['oversight'] == k for r in R)}" for k in "ABC"), "",
         f"AI might help with {sum(r['maturity'] > 0 for r in R)} of these. The other {sum(r['maturity'] == 0 for r in R)} rest on human judgment.", "",
         f"> **{STATUS}** AI wrote it. Each decision says how far it has been checked.", ""]
    for p in sorted(P, key=str.lower):
        L += ["<details>", f"<summary><b>{esc(p)}</b> ({len(P[p])})</summary>", ""]
        for r in sorted(P[p], key=lambda r: r["stage"]):
            src = "; ".join((x["key"] + ": " if x["key"] else "") + x["topic"] for x in r["sources"])
            L += [f"**{esc(r['question'])}**", "", f"- *When:* {r['stage_name']} · *Clinical task:* [{TASK[r['scaffold']].lower()}](../docs/SCAFFOLDS.md#{r['scaffold']})", f"- *Options:* {esc(' / '.join(r['options']))}", f"- *It depends on:* {esc(', '.join(r['inputs']))}",
                  f"- *AI:* {MARK[r['oversight']]} {GO[r['oversight']]}. Today: {READY[r['maturity']].lower()}" + (f", such as {esc(r['fda_example'])}" if r["fda_example"] else ""), f"- *Guidance to check:* {esc(src)}"]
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
FONT = '"Hanken Grotesk",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif'; LIGHT, DARK = ("#111315", "#5b6168"), ("#f3f0e9", "#a7adb4")   # ink, soft
def chart(ink, soft, col):
    x, W, o, lab = 0, 840, [], []
    for k in range(4):
        w = W*m[k]/N; o.append(f'<rect x="{x+1:.1f}" y="64" width="{max(w-2, 3):.1f}" height="38" rx="3" fill="{col[k]}"/>'); x += w
    for k in range(4):
        X = k*212; lab.append(f'<rect x="{X}" y="126" width="14" height="14" rx="3" fill="{col[k]}"/><text x="{X+22}" y="138" class="a">{READY[k]}</text><text x="{X+22}" y="160" class="b">{m[k]:,} ({100*m[k]/N:.0f}%)</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 172" role="img" aria-label="How ready AI is for each decision: {', '.join(f'{READY[k]} {m[k]:,}' for k in range(4))}">
<style>text{{font-family:{FONT};fill:{ink}}}.t{{font-size:20px;font-weight:600}}.s,.b{{font-size:15px;fill:{soft}}}.a{{font-size:15px;font-weight:600}}</style>
<text x="0" y="20" class="t">For {100*m[3]/N:.0f}% of decisions, we could name an FDA-authorized AI product</text><text x="0" y="44" class="s">{N:,} decisions, by how ready AI is today</text>
{"".join(o)}{"".join(lab)}</svg>'''
(ROOT/"assets").mkdir(exist_ok=True)
(ROOT/"assets/readiness-light.svg").write_text(chart(*LIGHT, ["#dfe2e5", "#a7adb4", "#6f767e", "#111315"]), encoding="utf-8")
(ROOT/"assets/readiness-dark.svg").write_text(chart(*DARK, ["#2a3038", "#5b6168", "#a7adb4", "#f3f0e9"]), encoding="utf-8")
# README blocks
np = len({(r["specialty"], r["problem"]) for r in rows}); st = collections.Counter(r["status"] for r in rows)
B = {"numbers": f"**{N:,} decisions, {len(by)} specialties, {np:,} clinical problems.** AI wrote all of them, and other AI agents checked {st['specialist'] + st['sourced']:,}."}
g = ["# Specialties", "", "[← Back to the Atlas](../README.md)", "", f"**{N:,} decisions in {len(by)} specialties.** Each page lists its clinical problems, and each problem opens into its decisions. Some pages are long: the [map](https://abrahamnash.github.io/clinical-decision-atlas/map/) is quicker to look around.", "", "How far AI should go: " + ". ".join(f"{MARK[k]} {WHO[k]}" for k in "ABC") + ".", "", f"> **{STATUS}**", ""]
for name, ss in GROUPS:
    g += [f"## {name}", "", "| Specialty | Decisions | ■ AI acts | ● AI recommends | ▲ AI informs |", "| :--- | ---: | ---: | ---: | ---: |"]
    g += [f"| [{s}]({slug(s)}.md) | {len(by[s])} | " + " | ".join(str(sum(r["oversight"] == k for r in by[s]) or 0) for k in "ABC") + " |" for s in ss] + [""]
(out/"README.md").write_text("\n".join(g), encoding="utf-8")
ng = sum(bool(r["guidelines"]) for r in rows); nd = len({i for r in rows for i in r["guidelines"]})
B["status"] = "| Checking so far | Decisions |\n| :--- | ---: |\n" + "\n".join(f"| {a} | {n:,} |" for a, n in [("Checked by an AI acting as a senior specialist", st["specialist"]), (f"Tied to a named document, mostly guidelines ({nd:,} documents)", ng), ("Not checked yet", st["draft"] + st["challenged"]), ("**Reviewed by a clinician**", st["reviewed"])] if n or "clinician" in a)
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
<style>text{{font-family:{FONT};fill:{ink};font-size:15px}}.t{{font-size:20px;font-weight:600}}.b{{fill:{soft}}}</style>
<text x="0" y="20" class="t">{N:,} decisions, in the order a patient meets them</text>{"".join(o)}</svg>'''
(ROOT/"assets/kinds-light.svg").write_text(kinds(*LIGHT, "#6f767e"), encoding="utf-8"); (ROOT/"assets/kinds-dark.svg").write_text(kinds(*DARK, "#a7adb4"), encoding="utf-8")
# the eleven clinical tasks: chart and table
sc = collections.Counter(r["scaffold"] for r in rows); fd = collections.Counter(r["scaffold"] for r in rows if r["maturity"] == 3)
def scaf(ink, soft, bar):
    o = []
    for k, a in enumerate(TASK):
        y = 84+36*k; w1 = 250*sc[a]/max(sc.values()); w2 = 130*fd[a]/max(fd.values())
        o.append(f'<text x="0" y="{y+17}" class="a">{TASK[a]}</text><rect x="240" y="{y}" width="{max(w1, 2):.1f}" height="24" rx="4" fill="{bar}"/><text x="{248+w1:.1f}" y="{y+17}" class="b">{sc[a]:,}</text><rect x="600" y="{y}" width="{max(w2, 2) if fd[a] else 0:.1f}" height="24" rx="4" fill="{ink}"/><text x="{608+w2 if fd[a] else 600:.1f}" y="{y+17}" class="b">{fd[a] or "none"}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {88+36*len(TASK)}" role="img" aria-label="Decisions for each clinical task: {', '.join(f'{TASK[a]} {sc[a]:,}' for a in TASK)}. With a named FDA-authorized product: {', '.join(f'{TASK[a]} {fd[a]}' for a in TASK)}">
<style>text{{font-family:{FONT};fill:{ink};font-size:15px}}.t{{font-size:20px;font-weight:600}}.a{{font-weight:600}}.b{{fill:{soft}}}</style>
<text x="0" y="20" class="t">Medicine mostly treats. AI products mostly diagnose.</text><text x="240" y="62" class="b">Decisions</text><text x="600" y="62" class="b">With an FDA-authorized product</text>{"".join(o)}</svg>'''
(ROOT/"assets/scaffolds-light.svg").write_text(scaf(*LIGHT, "#a7adb4"), encoding="utf-8"); (ROOT/"assets/scaffolds-dark.svg").write_text(scaf(*DARK, "#5b6168"), encoding="utf-8")
CH = list(csv.DictReader(open(ROOT/"data/choices.csv", encoding="utf-8"))); KIT = "https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/"
B2 = "\n".join(["| Clinical task | It asks | For example | Decisions | Open |", "| :--- | :--- | :--- | ---: | :--- |"] + [f'| <a name="{a}"></a>**{TASK[a]}** | {SCAFFOLDS[a]} | {next(c["example"] for c in CH if c["scaffold"] == a)} | {sc[a]:,} | [Map](https://abrahamnash.github.io/clinical-decision-atlas/map/#{a}), [code]({KIT}scaffolds/{a}/README.md), [research]({KIT}library/by-task/{a}.md) |' for a in TASK])
f = ROOT/"docs/SCAFFOLDS.md"; R = f.read_text(encoding="utf-8"); a, b = "<!-- auto:scaffolds -->", "<!-- /auto:scaffolds -->"; f.write_text(R[:R.index(a)+len(a)]+"\n"+B2+"\n"+R[R.index(b):], encoding="utf-8")
# docs/COVERAGE.md: stages by specialty, and the specialist critics' ratings
KIND = ["prevent and screen", "triage and urgency", "choose a test", "interpret an unclear result", "diagnose", "risk and prognosis", "choose a treatment", "dose, deliver and time", "monitor", "stop or step down", "place of care", "hand over and follow up", "who qualifies", "goals of care"]
cov = collections.defaultdict(dict)
for r in csv.DictReader(open(ROOT/"data/coverage.csv", encoding="utf-8")): cov[r["specialty"]][r["kind"]] = r
T = ["# Coverage", "", "[← Back to the Atlas](../README.md)", "", "## Decisions by stage of care", "", "<picture>", '  <source media="(prefers-color-scheme: dark)" srcset="../assets/kinds-dark.svg">', '  <img src="../assets/kinds-light.svg" alt="Decisions in the Atlas by stage of care" width="840">', "</picture>", "", "| Specialty | " + " | ".join(LAB) + " | All |", "| :--- |" + " ---: |"*10]
for s in listed: T.append(f"| [{s}](../specialties/{slug(s)}.md) | " + " | ".join(str(sum(r["stage"] == k for r in by[s]) or "–") for k in range(1, 10)) + f" | **{len(by[s])}** |")
T += ["| **All** | " + " | ".join(f"**{n:,}**" for n in c) + f" | **{N:,}** |", "", "A low number isn't always a gap. Some specialties rarely meet that stage.", ""]
if cov:
    gap = lambda s: [k for k in KIND if cov[s].get(k, {}).get("rating") in ("thin", "missing")]
    T += ["## Gaps found in January 2027", "", "One AI critic per specialty, acting as a senior specialist, rated 14 kinds of decision and then added what was missing. These are the ratings **before** the additions. They are not a clinician's review.", "", "| Kind of decision | Covered | Thin | Missing |", "| :--- | ---: | ---: | ---: |"]
    T += [f"| {k[0].upper()+k[1:]} | " + " | ".join(str(sum(cov[s].get(k, {}).get("rating") == z for s in listed if cov[s]) or "–") for z in ("covered", "thin", "missing")) + " |" for k in KIND]
    T += ["", "<details>", "<summary><b>What each critic found</b></summary>", "", "| Specialty | Thin or missing before |", "| :--- | :--- |"] + [f"| {s} | {'; '.join(k + (' (missing)' if cov[s][k]['rating'] == 'missing' else '') for k in gap(s)) or 'Nothing'} |" for s in listed if cov[s]] + ["", "</details>", "", "The reasons are in [`data/coverage.csv`](../data/coverage.csv).", ""]
(ROOT/"docs/COVERAGE.md").write_text("\n".join(T), encoding="utf-8")
print(len(listed), "specialty pages, their index, charts and docs written")
