"""Check every decision and write decision_points.json and .csv.

Source files are data/deep/*.txt, one per specialty, one decision per line, 11 fields split by |
    stage|kind|problem|question|inputs|options|ai_task|maturity|oversight|source|guidelines
The last field holds ids from data/guidelines.csv, split by commas, or - when none was found. It may be left out.
IDs are permanent: data/ids.csv ties each one to its question. If you reword a question, reword it there too.
A line starting with "# " names the specialty for the lines below it. A line starting with "! " gives
the checking so far for the lines below it: draft, challenged (a second AI agent tried to prove it wrong)
or specialist (an AI acting as a senior specialist reviewed it). None of these is a clinician's review.
"""
import csv, json, pathlib, re, sys, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGES = ["Prevent and screen","Triage","Choose tests","Diagnose","Risk and prognosis","Choose treatment","Dose and deliver","Monitor","Hand over and follow up"]
KINDS = {"info":"Gathering additional information","eval":"Evaluating test result","prob":"Defining problem","drug":"Drug related","proc":"Therapeutic procedure related","legal":"Legal and insurance related","contact":"Contact related","advice":"Advice and precaution","goal":"Treatment goal","defer":"Deferment"}
TASKS = {"recommend","predict","classify","detect","segment","optimise","extract","retrieve"}
SHORT = {"Primary care and prevention": "Primary care", "Emergency medicine": "Emergency", "Neurology and stroke": "Neurology", "Pulmonology and sleep": "Lungs and sleep", "Endocrinology and diabetes": "Endocrine", "Nephrology": "Kidney", "Gastroenterology and liver": "Gut and liver", "Infectious disease": "Infection", "Hematology and transfusion": "Hematology", "Genetics and rare disease": "Rare disease", "Obstetrics and gynecology": "Ob-gyn", "Pediatrics and newborn care": "Pediatrics", "Psychiatry and addiction": "Psychiatry", "General surgery and trauma": "Surgery", "Anesthesia and pain": "Anesthesia", "Orthopedics and sports medicine": "Orthopedics", "Ear, nose and throat": "Ear, nose, throat", "Pathology and laboratory": "Pathology", "Geriatrics and palliative care": "Older adults", "Medication safety and care transitions": "Medication safety", "Allergy and immunology": "Allergy", "Neurosurgery and spine": "Neurosurgery", "Heart, chest and vascular surgery": "Heart surgery", "Plastic surgery and burns": "Plastics, burns", "Rehabilitation medicine": "Rehab", "Toxicology and poisoning": "Poisoning", "Dental and oral health": "Dental", "Public health, travel and occupational medicine": "Public health", "Nutrition and obesity medicine": "Nutrition", "Hospital flow and scheduling": "Hospital flow", "Nursing and bedside care": "Nursing", "Ambulance and prehospital care": "Ambulance", "Clinic, records and messages": "Clinic and records"}
# the scaffolds: each kind of choice is handled by one piece of ready-made code in ai-cdss-toolkit
SCAFFOLDS = {"estimate": "How likely is it?", "choose": "This or that?", "time": "Start, wait, stop, or check again when?", "dose": "How much, and when to adjust?", "test": "Would one more test change the plan?", "read": "What does this scan, trace or note show?", "allocate": "Who goes next, and who gets the bed?", "check": "Is it safe, and do they qualify?", "watch": "Is it time to call for help?", "chase": "Who follows this up, and has it been lost?", "agree": "What does this person want?"}
# what a clinician would call it, in the order a patient meets it: key -> (name, short name, scaffold). "Choose" is split in three, by the kind of decision
CLINICAL = {"estimate": ("Risk and prognosis", "estimate"), "test": ("Investigation", "test"), "read": ("Diagnosis", "read"), "medicine": ("Choice of medicine", "choose"), "procedure": ("Surgery, procedure or other care", "choose"), "time": ("Start, stop or wait", "time"), "dose": ("Dose", "dose"), "check": ("Safety and eligibility", "check"), "agree": ("Consent and goals of care", "agree"), "place": ("Admit, refer or discharge", "choose"), "allocate": ("Beds and waiting lists", "allocate"), "watch": ("Getting worse", "watch"), "chase": ("Follow-up", "chase")}
def clinical(r): return r["scaffold"] if r["scaffold"] != "choose" else {"drug": "medicine", "contact": "place"}.get(r["kind"], "procedure")
def load():
    rows, errs, n = [], [], collections.Counter()
    ids = {(r["specialty"], r["question"]): r["id"] for r in csv.DictReader(open(ROOT/"data/ids.csv", encoding="utf-8"))}
    gl = ROOT/"data/guidelines.csv"; G = {r["id"]: r for r in csv.DictReader(open(gl, encoding="utf-8"))} if gl.exists() else {}
    for i in list(ids.values()):
        k, m = i.rsplit("-", 1); n[k] = max(n[k], int(m))
    files = sorted((ROOT/"data/deep").glob("*.txt"))
    for path in files:
        spec, deep, status = None, path.parent.name == "deep", "draft"
        for ln, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.strip()
            if not line: continue
            if line.startswith("# "): spec = line[2:]; continue
            if line.startswith("! "): status = line[2:]; continue
            at = f"{path.name} line {ln}"
            p = [x.strip() for x in line.split("|")]
            gd = [g.strip() for g in p.pop().split(",") if g.strip() not in ("", "-")] if deep and len(p) == 11 else []
            for g in gd:
                if g not in G: errs.append(f"{at}: guideline {g} is not in data/guidelines.csv")
            if len(p) != (10 if deep else 8): errs.append(f"{at}: {len(p)} fields"); continue
            if deep: st, kind, prob, q, inp, opt, task, mat, ov, src = p
            else: (st, kind, q, inp, task, mat, ov, src), prob, opt = p, "", ""
            m = re.search(r"\s*\[FDA: (.+?)\]\s*$", src); fda = m.group(1) if m else None
            if m: src = src[:m.start()]
            srcs = []
            for s in src.split("; "):
                k, _, topic = s.partition(": ")
                srcs.append({"key": k, "topic": topic} if topic else {"key": None, "topic": k})
            if kind not in KINDS: errs.append(f"{at}: kind {kind}")
            if task not in TASKS: errs.append(f"{at}: task {task}")
            if ov not in "ABC" or mat not in "0123" or not 1 <= int(st) <= 9: errs.append(f"{at}: code out of range")
            if not q.endswith("?"): errs.append(f"{at}: question must end with ?")
            if deep and mat == "3" and not fda: errs.append(f"{at}: readiness 3 needs a named FDA product")
            slug = re.sub(r"[^a-z]+", "-", spec.lower()).strip("-").split("-")[0][:6]
            if (spec, q) not in ids: n[slug] += 1; ids[spec, q] = f"{slug}-{n[slug]:03d}"
            rows.append({"id": ids[spec, q], "specialty": spec, "problem": prob, "stage": int(st), "stage_name": STAGES[int(st)-1], "kind": kind, "kind_name": KINDS[kind], "question": q, "inputs": [i.strip() for i in inp.split(",")], "options": [o.strip() for o in opt.split(" / ")] if opt else [], "ai_task": task, "maturity": int(mat), "oversight": ov, "sources": srcs, "guidelines": gd, "fda_example": fda, "jurisdiction": ["US"], "status": status, "reviewed_by": None})
    tag = {r["id"]: r for r in csv.DictReader(open(ROOT/"data/scaffolds.csv", encoding="utf-8"))}
    for r in rows:
        t = tag.get(r["id"], {}); r["scaffold"] = t.get("scaffold"); r["scaffold_by"] = t.get("tagged_by")
        if r["scaffold"] in SCAFFOLDS: r["clinical_task"] = CLINICAL[clinical(r)][0]
        else: errs.append(f"{r['id']}: no scaffold. Run python scripts/tag_scaffold.py")
    dup = [k for k, c in collections.Counter(r["question"].lower() for r in rows).items() if c > 1]
    if dup: errs.append(f"duplicate questions: {dup}")
    return rows, errs
def link(key, table):
    """Body name and website. A joint body such as A/B falls back to the first part that is known."""
    if key in table: return table[key]
    for part in (key or "").split("/"):
        if part in table: return [key, table[part][1]]
    return None
if __name__ == "__main__":
    rows, errs = load()
    if errs: print("\n".join(errs)); sys.exit(1)
    with open(ROOT/"data/ids.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["id", "specialty", "question"]);
        w.writerows(sorted([r["id"], r["specialty"], r["question"]] for r in rows))
    json.dump(rows, open(ROOT/"data/decision_points.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    with open(ROOT/"data/decision_points.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow([k for k in rows[0]])
        for r in rows: w.writerow([" / ".join(v) if k == "options" else "; ".join(v) if k in ("inputs","jurisdiction","guidelines") else "; ".join((s["key"]+": " if s["key"] else "")+s["topic"] for s in v) if k == "sources" else v for k, v in r.items()])
    c = lambda k: dict(sorted(collections.Counter(r[k] for r in rows).items()))
    print(len(rows), "decision points in", len({r["specialty"] for r in rows}), "specialties;", len({(r["specialty"], r["problem"]) for r in rows if r["problem"]}), "clinical problems")
    for k in ("status","stage","scaffold","clinical_task","kind","ai_task","maturity","oversight"): print(k, c(k))
