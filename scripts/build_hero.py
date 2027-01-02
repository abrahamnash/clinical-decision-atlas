"""Draw assets/hero.svg, the moving picture at the top of README.md.

GitHub runs no scripts in a readme, but it does play CSS animation inside an SVG image. About one decision in five is drawn,
and each dot flies between four pictures. On the left, one real decision is joined to its choices by a thin line.
The colours and type are those of brand.py in ai-cdss-toolkit. GitHub blocks web fonts in pictures, so most people see their own system font.
"""
import itertools, json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import ROOT, SHORT, load
rows, errs = load()
if errs: sys.exit("\n".join(errs))
rows.sort(key=lambda r: (r["specialty"], r["problem"].lower()))
W, H, X, Y, w, h = 1280, 720, 560, 20, 700, 640
sp = sorted({r["specialty"] for r in rows}); S = len(sp); COL = {"A": "#5b9df0", "B": "#e0ae3a", "C": "#f0616d"}; INK, SOFT, LINE = "#f3f0e9", "#a7adb4", "#2a3038"; SHOWN = "orthop-050"
def fib(i, n):
    y = 1-2*(i+.5)/n; t = i*2.39996; q = math.sqrt(1-y*y); return [math.cos(t)*q, y, math.sin(t)*q]
seed = 7
def rnd():
    global seed; seed = seed*16807 % 2147483647; return seed/2147483647
hub = [[v*.76 for v in fib(i, S)] for i in range(S)]; yaw = .62
def net(p):
    c, s = math.cos(yaw), math.sin(yaw); x = p[0]*c+p[2]*s; z = -p[0]*s+p[2]*c; y = p[1]*.97+z*.24; d = z*.97-p[1]*.24; f = 4/(4-d); return X+w/2+x*h*.46*f, Y+h/2+y*h*.46*f, d
RAD = [1, .77, .54, .31]
def lay(a, q, y):
    x, z = math.sin(a)*q, math.cos(a)*q; f = 6/(6-z); return X+w*.6+x*w*.35*f, Y+h*.47+(y*.93+z*.27)*h*.34*f, z
probs = [(k, list(g)) for k, g in itertools.groupby(rows, key=lambda r: (r["specialty"], r["problem"].lower()))]
np = {s: sum(k[0] == s for k, _ in probs) for s in sp}; seen = {s: 0 for s in sp}; dots, hubs2 = [], []; n = 0
for (s, _), g in probs:
    i = sp.index(s); k = seen[s]; seen[s] += 1; e = fib(k, np[s]); L = (.3+.022*math.sqrt(np[s]))*1.35/3.35; m = 1 if k % 2 else .74
    c = [v+(e[a]*m+v/.76*.25)*L for a, v in enumerate(hub[i])]; hubs2.append((i, c))
    for j, r in enumerate(g):
        n += 1
        if r["oversight"] != "A" and n % 5: continue
        q = fib(j, len(g)); dots.append((r, i, [c[a]+q[a]*(.02+.0045*math.sqrt(len(g))) for a in range(3)]))
hosp = json.load(open(ROOT/"data/hospital_dots.json", encoding="utf-8"))
mer = lambda y: math.log(math.tan(math.pi/4+max(-56, min(76, y))*math.pi/360))*180/math.pi
M0, M1 = mer(-56), mer(76); gs = min(w/350, h*.94/(M1-M0)); gx = X+(w-350*gs)/2; gy = Y+(h-(M1-M0)*gs)/2
gp = lambda lat, lon: (gx+(lon+170)*gs, gy+(M1-mer(lat))*gs)
pins = [(c, j) for c in hosp["cities"] for j in range(c[2])][::2]
tot = {o: sum(r["oversight"] == o for r in rows) for o in "ABC"}; R = {o: math.sqrt(tot[o]) for o in "ABC"}; gap = 26
ds = (w-gap*2-20)/(2*sum(R.values())); x0 = X+10; cen = {"A": x0+R["A"]*ds, "B": x0+2*R["A"]*ds+gap+R["B"]*ds, "C": x0+2*(R["A"]+R["B"])*ds+gap*2+R["C"]*ds}; cy = Y+h*.44
shown = {o: max(1, sum(d[0]["oversight"] == o for d in dots)) for o in "ABC"}; cnt = {o: 0 for o in "ABC"}
order = sorted(range(len(dots)), key=lambda i: (i*7919) % len(dots)); pin = {d: pins[k] for k, d in enumerate(order[:len(pins)])}
f = lambda x, y: f"{x:.0f}px,{y:.0f}px"; out = []
for i, (r, s, p) in enumerate(dots):
    o = r["oversight"]; ax, ay, d = net(p); u = math.sqrt(rnd()); t = rnd()*6.2832
    bx, by, bz = lay((s+.42*u*math.cos(t))/S*6.2832-.4, RAD[r["maturity"]]+.09*u*math.sin(t), (r["stage"]-5)/4+.085*math.sin(t*3))
    k = cnt[o]; cnt[o] += 1; q = math.sqrt((k+.5)/shown[o])*R[o]*ds; t = k*2.39996; c = f(cen[o]+math.cos(t)*q, cy+math.sin(t)*q)
    if i in pin: city, j = pin[i]; gx1, gy1 = gp(city[0], city[1]); g = f(gx1+math.cos(j*2.4)*math.sqrt(j)*1.5, gy1+math.sin(j*2.4)*math.sqrt(j)*1.5)
    else: g = c
    out.append(f'<i:{o} class="{o}{" p" if i in pin else " x"}" style="--a:{f(ax, ay)};--b:{f(bx, by)};--c:{c};--d:{g};--t:-{rnd()*.7:.2f}s;--o:{max(.35, min(1, .4+.6*(d+1)/2)):.1f}"/>'.replace("<i:A ", '<path d="M-2.4-2.4h4.8v4.8h-4.8z" ').replace("<i:B ", '<circle r="2.2" ').replace("<i:C ", '<path d="M0-2.7 2.5 1.9h-5z" '))
HP = [net(p) for p in hub]; core = (X+w/2, Y+h/2)
spokes = "".join(f"M{core[0]:.0f} {core[1]:.0f}L{p[0]:.0f} {p[1]:.0f}" for p in HP)+"".join(f"M{HP[i][0]:.0f} {HP[i][1]:.0f}L{net(c)[0]:.0f} {net(c)[1]:.0f}" for i, c in hubs2)
names, box = [], []
for i, p in sorted(enumerate(HP), key=lambda t: -t[1][2]):
    t = SHORT.get(sp[i], sp[i]); b = (p[0]+5, p[1]-13, p[0]+16+len(t)*9.2, p[1]+13)
    if p[2] < -.05 or b[2] > W-6 or len(box) > 11 or any(b[0] < q[2] and b[2] > q[0] and b[1] < q[3] and b[3] > q[1] for q in box): continue
    box.append(b); names.append(f'<text x="{p[0]+10:.0f}" y="{p[1]+6:.0f}">{t.replace("&", "&amp;")}</text>')
hubdots = "".join(f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{4+2*p[2]:.1f}" opacity="{.4+.55*(p[2]+1)/2:.2f}"/>' for p in HP)
STG = ["Prevent", "Triage", "Choose tests", "Diagnose", "Prognosis", "Treat", "Dose", "Monitor", "Follow up"]; rings, stages = "", ""
for k in range(9):
    P = [lay(a/48*6.2832, 1.06, (k-4)/4) for a in range(48)]; rings += "M"+"L".join(f"{x:.0f} {y:.0f}" for x, y, _ in P)+"z"; m = min(P); stages += f'<text x="{m[0]-10:.0f}" y="{m[1]+6:.0f}" text-anchor="end">{STG[k]}</text>'
land = "".join("M"+"L".join(f"{gp(r[i+1], r[i])[0]:.0f} {gp(r[i+1], r[i])[1]:.0f}" for i in range(0, len(r), 2))+"z" for r in hosp["land"])
cities, cb = "", []
for la, lo, k, nm in hosp["cities"]:
    x, y = gp(la, lo); x += math.sqrt(k)*1.6+6; b = (x, y-12, x+len(nm)*9.4, y+12)
    if b[2] > W-4 or len(cb) > 10 or any(b[0] < q[2] and b[2] > q[0] and b[1] < q[3] and b[3] > q[1] for q in cb): continue
    cb.append(b); cities += f'<text x="{x:.0f}" y="{y+6:.0f}">{nm}</text>'
who = "".join(f'<g transform="translate({max(cen[o], X+46):.0f} {cy+R["C"]*ds+46:.0f})" text-anchor="middle"><text class="n" style="fill:{COL[o]}">{tot[o]:,}</text><text y="30">{t}</text></g>' for o, t in [("A", "AI acts"), ("B", "AI recommends"), ("C", "AI informs")])
TOUR = [f"{len(rows):,} decisions in {S} specialties", "In the order a patient meets them", "By how far AI should go", f"{hosp['studies']:,} running studies of clinical AI, in {hosp.get('cities_n', len(hosp['cities'])):,} cities"]
tour = "".join(f'<text class="u s{i}" x="{X+w/2:.0f}" y="696" text-anchor="middle">{t}</text>' for i, t in enumerate(TOUR))
one = next(r for r in rows if r["id"] == SHOWN); q1, q2 = one["question"].split(", ", 1); opts = one["options"]; y0 = 404; ys = [y0+92+46*i for i in range(len(opts))]   # the lit chain: one decision, its choices, and how far AI should go
GO = {"A": ("M-7-7h14v14H-7z", "AI acts. A clinician checks samples."), "B": ("M7 0A7 7 0 1 1-7 0 7 7 0 1 1 7 0", "AI recommends. The clinician decides."), "C": ("M0-8 8 7H-8z", "AI informs. The clinician decides.")}[one["oversight"]]
paths = [f"M56 {y0+8}V{y-14}Q56 {y} 70 {y}H84" for y in ys]
chain = "".join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-opacity=".45" stroke-width="1.5"/><path class="lit" pathLength="100" d="{d}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" style="animation-delay:{i*2.2:.1f}s"/><circle cx="90" cy="{ys[i]}" r="5" fill="#0b0e12" stroke="{INK}" stroke-width="1.5"/><text class="u" x="108" y="{ys[i]+6}" style="fill:{INK}">{opts[i].replace("&", "&amp;")}</text>' for i, d in enumerate(paths))
chain = f'{chain}<circle cx="56" cy="{y0}" r="8" fill="{INK}"/><text class="t" x="80" y="{y0+1}">{q1},</text><text class="t" x="80" y="{y0+28}">{q2}</text><path d="{GO[0]}" fill="{COL[one["oversight"]]}" transform="translate(56 {ys[-1]+56})"/><text class="u" x="80" y="{ys[-1]+62}">{GO[1]}</text>'
show = "\n".join(f"@keyframes s{i}{{{z}}}.s{i}{{animation:s{i} 26s linear infinite;opacity:{int(i == 0)}}}" for i, z in enumerate(["0%,19%{opacity:1}22%,97%{opacity:0}100%{opacity:1}", "0%,23%{opacity:0}26%,44%{opacity:1}47%,100%{opacity:0}", "0%,48%{opacity:0}51%,69%{opacity:1}72%,100%{opacity:0}", "0%,73%{opacity:0}76%,94%{opacity:1}97%,100%{opacity:0}"]))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Clinical Decision Atlas. We start with the clinical decision. One decision, {one['question'].rstrip('?')}, is joined to its choices by a thin line. Thousands of dots, each a decision, move between four pictures: a network of specialties, layers of the patient's journey, three groups by how far AI should go, and a world map of studies of clinical AI.">
<style>text{{font-family:"Hanken Grotesk",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;font-size:17px;font-weight:600;fill:{INK};paint-order:stroke;stroke:#0b0e12;stroke-width:4px;stroke-linejoin:round}}
.h{{font-size:66px;letter-spacing:-2px}}.w{{font-size:23px;letter-spacing:-.3px}}.n{{font-size:40px;letter-spacing:-1px}}.t{{font-size:22px;letter-spacing:-.2px}}.u{{font-size:18.5px;font-weight:400;fill:{SOFT}}}
.lit{{stroke-dasharray:14 100;stroke-dashoffset:14;animation:l 6.6s linear infinite}}@keyframes l{{0%{{stroke-dashoffset:14}}30%,100%{{stroke-dashoffset:-100}}}}
.A,.B,.C{{transform:translate(var(--a));opacity:var(--o);animation:m 26s cubic-bezier(.6,0,.3,1) var(--t) infinite}}.A{{--f:{COL["A"]};fill:var(--f)}}.B{{--f:{COL["B"]};fill:var(--f)}}.C{{--f:{COL["C"]};fill:var(--f)}}
.x{{animation:m 26s cubic-bezier(.6,0,.3,1) var(--t) infinite,x 26s linear infinite}}
@keyframes m{{0%,19%,100%{{transform:translate(var(--a))}}25%,44%{{transform:translate(var(--b))}}50%,69%{{transform:translate(var(--c))}}75%,94%{{transform:translate(var(--d))}}}}
.p{{animation:m 26s cubic-bezier(.6,0,.3,1) var(--t) infinite,p 26s linear infinite}}@keyframes p{{0%,70%,98%,100%{{fill:var(--f)}}75%,95%{{fill:{INK}}}}}
@keyframes x{{0%,69%,98%,100%{{opacity:var(--o)}}73%,95%{{opacity:0}}}}
{show}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="{W}" height="{H}" rx="14" fill="#0b0e12"/>
<path class="s3" d="{land}" fill="#1f262f"/><g class="s0"><path d="{spokes}" stroke="#8d97a5" stroke-opacity=".28" fill="none"/></g><path class="s1" d="{rings}" stroke="#59606a" stroke-opacity=".6" fill="none"/>
<g>{"".join(out)}</g>
<g class="s0"><g fill="{INK}">{hubdots}</g>{"".join(names)}</g><g class="s1">{stages}</g><g class="s2">{who}</g><g class="s3">{cities}</g>
<g transform="translate(48 58)"><path d="M0-13h14v14H0z" fill="{COL["A"]}"/><circle cx="31" cy="-6" r="7.5" fill="{COL["B"]}"/><path d="M55-14 63 1H47z" fill="{COL["C"]}"/><text class="w" x="78" y="2">Clinical Decision Atlas</text></g>
<text class="h" x="45" y="176">We start with the</text><text class="h" x="45" y="246">clinical decision.</text>
<text class="u" x="48" y="302" style="font-size:20px">Clinical AI for the work physicians do. We map</text><text class="u" x="48" y="330" style="font-size:20px">each decision, then build one tool for it.</text>
{chain}{tour}</svg>
'''
(ROOT/"assets/hero.svg").write_text(svg, encoding="utf-8")
print("assets/hero.svg written,", len(dots), "dots,", len(svg)//1024, "KB")
