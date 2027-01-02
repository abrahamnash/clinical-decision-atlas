"""Write index.html (the home page), tools/index.html and trust/index.html from the templates in site/ and the data.

TOOLS is the one list of tools. The home page shows the first four, and the Tools page shows four and opens the rest.
"""
import collections, itertools, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import CLINICAL, ROOT, SHORT, clinical, load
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
cc = collections.Counter(clinical(r) for r in rows); fd = collections.Counter(clinical(r) for r in rows if r["maturity"] == 3); top = max(cc.values()); KIT = "https://github.com/abrahamnash/ai-cdss-toolkit/blob/main/library/by-task/"
tasks = "".join(f'<a href="{KIT}{v[1]}.md"><b>{v[0]}</b><span class="n"><i style="width:{max(1, 74*cc[k]/top):.1f}%"></i>{cc[k]:,}</span><u>{fd[k] or "none"}</u></a>' for k, v in CLINICAL.items())
fill = {"N": f(len(rows)), "NC": f(o["C"]), "NB": f(o["B"]), "NA": f(o["A"]), "NS": f(hosp["studies"]), "TASKS": tasks, "SP": str(len(names)), "PR": f(len(runs))}; js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
IO = "https://abrahamnash.github.io/"; EX = IO + "ai-cdss-toolkit/scaffolds/"; TEN = IO + "ai-cdss-toolkit/prototypes/"
# what kind of decision, the decision itself, its status, its page, its picture (drawn by build_tool_art.py)
TOOLS = [
    ("Hospital antibiotics", "Switch from the IV to tablets today?", "Prototype", IO + "iv-to-oral-cdss/app/", "iv"),
    ("The right bed", "Pneumonia at 2 am: intensive care, ward or home?", "Prototype", TEN + "right-bed/", "right-bed"),
    ("Blood and tests", "Hemoglobin is falling: give blood, or wait?", "Prototype", TEN + "blood/", "blood"),
    ("Leaving hospital", "Going home tomorrow: who needs extra help?", "Prototype", TEN + "leaving/", "leaving"),
    ("Spotting decline", "4 am on the ward: who to see first?", "Prototype", TEN + "ward-watch/", "ward-watch"),
    ("Goals of care", "Is it time to ask what matters most?", "Prototype", TEN + "what-matters/", "what-matters"),
    ("High-cost drugs", "Well for a year on injections: keep, space out or stop?", "Prototype", TEN + "asthma-injection/", "asthma-injection"),
    ("Missed follow-up", "A spot on the lung, and no scan booked. Who acts?", "Prototype", TEN + "lung-nodule/", "lung-nodule"),
    ("Who is seen first", "Same week, this month, or written advice?", "Prototype", TEN + "referrals/", "referrals"),
    ("Organ offers", "A kidney offer at night: accept, or wait?", "Prototype", TEN + "kidney-offer/", "kidney-offer"),
    ("Investigation", "A possible lung clot: which test first, if any?", "Example", EX + "test/example/", "test"),
    ("Treatment", "New atrial fibrillation: restore the rhythm, or slow the rate?", "Example", EX + "choose/example/", "choose"),
    ("Diagnosis", "Which chest X-ray should be read first?", "Example", EX + "read/example/", "read"),
    ("Dose", "A week of sugar readings: raise, hold or lower the insulin?", "Example", EX + "dose/example/", "dose"),
    ("Safety", "Missed blood thinner doses: go ahead with the heart shock?", "Example", EX + "check/example/", "check"),
    ("Consent", "Starting dialysis: at home, or at a center?", "Example", EX + "agree/example/", "agree"),
    ("Operating rooms", "A slot is free: who goes next?", "Example", EX + "allocate/example/", "allocate"),
    ("Rare disease", "Is this hip bone changing on MRI?", "Prototype", IO + "gaucher-cdss/tool/", "bone"),
    ("Your own", "Build one for a decision you know", "How it works", IO + "ai-cdss-toolkit/explore/", "build"),
    ("The whole map", "Find a decision that needs a tool", "12,810 to choose from", "map/", "map")]
CARDCSS = (".hdg+.cards{margin-top:44px}.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px 24px}.cards>a{display:flex;flex-direction:column;text-decoration:none}"
    ".cards .th{position:relative;display:block;aspect-ratio:4/3;border-radius:14px;overflow:hidden;background:#0b0e12;margin-bottom:16px}.cards .th svg{display:block;width:100%;height:100%}.cards .th::after{content:'';position:absolute;inset:0;border-radius:14px;background:linear-gradient(165deg,rgb(255 255 255/.09),transparent 42%);box-shadow:inset 0 0 0 1px rgb(255 255 255/.1)}"
    ".cards small{font-size:15px;color:var(--soft);line-height:1.35}.cards b{font-weight:600;font-size:19px;line-height:1.28;margin:4px 0 8px;letter-spacing:-.01em;text-wrap:balance}.cards a:hover b{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}"
    ".cards .g{transform-box:fill-box;transform-origin:center}.cards a:hover .g,.cards a:focus-visible .g{animation:ping 1.1s ease-out infinite}@keyframes ping{to{transform:scale(1.9);stroke-opacity:0}}"
    "#cards:not(.all)>:nth-child(n+5){display:none}@media(max-width:1000px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}"
    "@media(max-width:560px){.cards{grid-template-columns:minmax(0,1fr);gap:0}.cards>a{display:grid;grid-template-columns:128px minmax(0,1fr);gap:0 16px;padding:16px 0;border-top:1px solid var(--line);align-content:start;grid-auto-rows:max-content}.cards .th{grid-row:1/5;margin:0;border-radius:10px;align-self:start}.cards .th::after{border-radius:10px}.cards b{font-size:18px;margin:2px 0 4px}}")
art = lambda i: (ROOT/f"assets/tools/{i}.svg").read_text(encoding="utf-8").strip().replace("<svg ", '<svg aria-hidden="true" ', 1)
def cards(T, up): return "".join(f'<a href="{up + u if "://" not in u else u}"><span class="th">{art(i)}</span><small>{t}</small><b>{q}</b><small>{k}</small></a>' for t, q, k, u, i in T)
fill |= {"CARDS4": cards(TOOLS[:4], ""), "CARDS": cards(TOOLS, "../"), "REST": str(len(TOOLS) - 4)}
def page(src, out, **data):
    t = (ROOT/src).read_text(encoding="utf-8")
    for k, v in fill.items(): t = t.replace(f"<!--{k}-->", v)
    t = t.replace("/*CARDCSS*/", CARDCSS)
    for k, v in data.items(): t = t.replace(f"/*{k}*/null", js(v)).replace(f"/*{k}*/[]", js(v))
    (ROOT/out).parent.mkdir(exist_ok=True); (ROOT/out).write_text(t, encoding="utf-8")
page("site/template.html", "index.html", SITE={k: v for k, v in site.items() if k != "q"})
if (ROOT/"site/trust.html").exists(): page("site/trust.html", "trust/index.html", QUIZ=quiz)
page("site/tools.html", "tools/index.html")
print("index.html, tools/index.html and trust/index.html written")
