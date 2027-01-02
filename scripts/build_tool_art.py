"""Draw the small picture for each tool, assets/tools/<name>.svg. `python scripts/build_tool_art.py`

One picture, one idea: what the decision turns on. Ink lines on night, drawn to scale from a few numbers.
The single gold dot marks what the tool suggests. Gold means "AI recommends, a clinician decides", here and everywhere else.
"""
import math, pathlib, random
OUT = pathlib.Path(__file__).resolve().parent.parent/"assets/tools"; OUT.mkdir(parents=True, exist_ok=True)
INK, GOLD, BLUE, RED = "#f3f0e9", "#e0ae3a", "#5b9df0", "#f0616d"; n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
L = lambda x1, y1, x2, y2, o=1, w=1.5, d="": f'<path d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}" stroke-opacity="{o}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
P = lambda d, o=1, w=1.5, f="none", fo=1, da="": f'<path d="{d}" stroke-opacity="{o}" stroke-width="{w}"' + (f' fill="{f}" fill-opacity="{fo}"' if f != "none" else "") + (f' stroke-dasharray="{da}"' if da else "") + "/>"
C = lambda x, y, r, o=1, w=1.5: f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" stroke-opacity="{o}" stroke-width="{w}"/>'
D = lambda x, y, r, o=1, c=INK: f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{c}" fill-opacity="{o}" stroke="none"/>'
R = lambda x, y, w, h, r=4, o=1, f=0, sw=1.5: f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}" stroke-opacity="{o}" stroke-width="{sw}"' + (f' fill="{INK}" fill-opacity="{f}"' if f else "") + "/>"
def gold(x, y, r=6): return f'<circle class="g" cx="{n(x)}" cy="{n(y)}" r="{r+7}" stroke="{GOLD}" stroke-opacity=".45" stroke-width="1.5"/>' + D(x, y, r, 1, GOLD)
line = lambda q: "M" + "L".join(f"{n(x)} {n(y)}" for x, y in q)
def curve(q):
    s = f"M{n(q[0][0])} {n(q[0][1])}"
    for i in range(len(q) - 1):
        a, b, c, d = q[max(0, i-1)], q[i], q[i+1], q[min(len(q)-1, i+2)]; s += f"C{n(b[0]+(c[0]-a[0])/6)} {n(b[1]+(c[1]-a[1])/6)} {n(c[0]-(d[0]-b[0])/6)} {n(c[1]-(d[1]-b[1])/6)} {n(c[0])} {n(c[1])}"
    return s
bed = lambda x, y, w, h, o: R(x, y, w, h, 6, o) + R(x + 6, y + 6, w - 12, h * .2, 3, o) + L(x, y + h * .36, x + w, y + h * .36, o)
house = lambda x, y, s, o=1: P(f"M{n(x-s)} {n(y)}L{n(x)} {n(y-s*.9)}L{n(x+s)} {n(y)}M{n(x-s*.76)} {n(y-s*.2)}V{n(y+s*.8)}H{n(x+s*.76)}V{n(y-s*.2)}", o)
ward = lambda x, y, s, o=1: R(x - s * .8, y - s * .9, s * 1.6, s * 1.7, 3, o) + L(x, y - s * .55, x, y + s * .05, o) + L(x - s * .3, y - s * .25, x + s * .3, y - s * .25, o)
A = {}

def iv():     # temperature settles into its usual band, and the tablet takes over
    s = f'<rect x="24" y="138" width="272" height="40" fill="{INK}" fill-opacity=".07" stroke="none"/>' + L(24, 138, 296, 138, .3, 1, "2 4") + L(24, 178, 296, 178, .3, 1, "2 4")
    q = [(24, 92), (44, 118), (62, 86), (82, 112), (102, 90), (122, 124), (142, 120), (162, 148), (182, 153), (206, 160), (230, 156), (254, 161), (276, 157), (296, 160)]
    s += P(curve(q), .95, 2) + L(162, 74, 162, 204, .28, 1) + "".join(L(162 + i * 5.6, 200, 162 + i * 5.6, 204 if i % 6 else 208, .5, 1) for i in range(25)) + L(296.4, 74, 296.4, 204, .28, 1)
    s += P("M46 26h28a4 4 0 0 1 4 4v24a8 8 0 0 1-8 8H50a8 8 0 0 1-8-8V30a4 4 0 0 1 4-4z", .9) + L(42, 44, 78, 44, .5) + L(60, 62, 60, 70, .9) + "".join(D(60, 76 + i * 6, 1.3, .8 - i * .25) for i in range(3))
    return s + '<g transform="rotate(-35 268 44)">' + R(244, 34, 48, 20, 10) + L(268, 34, 268, 54) + "</g>" + P("M96 44H224", .4, 1, da="2 5") + gold(296, 160)
def right_bed():
    s = ""
    for i, (x, o, k) in enumerate(((38, .45, 3), (126, 1, 2), (214, .45, 0))):
        s += bed(x, 92, 68, 96, o) + "".join(L(x + 10 + j * 16, 78, x + 10 + j * 16, 70 - 5 * k * (j % 2 + 1) / 2, o) for j in range(4) if k == 2)
        if k == 3: s += P(line([(x + 4 + t * 2, 56 - (16 if t % 10 == 5 else 0) + (6 if t % 10 == 6 else 0)) for t in range(31)]), o)
        if k == 2: s += P(curve([(x + 2, 52), (x + 18, 46), (x + 34, 54), (x + 50, 47), (x + 66, 51)]), o)
    return s + P("M160 228V200", .5, 1, da="2 4") + gold(160, 148) + P("M248 42l16-14 16 14v16h-32z", .45) 
def blood():
    q = [(28, 62), (68, 78), (108, 96), (148, 118), (188, 127), (228, 130)]; s = L(28, 172, 292, 172, .55, 1.5, "5 5")
    for i in range(7): s += L(28 + 40 * i, 204, 28 + 40 * i, 210, .5, 1)
    s += L(28, 204, 292, 204, .3, 1) + P(line(q), .95, 2) + "".join(D(x, y, 3.4) for x, y in q[:-1]) + P("M228 130L268 131", .45, 1.5, da="3 4")
    for y0 in range(10): s += L(20, 50 + y0 * 14, 24, 50 + y0 * 14, .35, 1)
    return s + '<g opacity=".5">' + P("M248 24h30a5 5 0 0 1 5 5v30a9 9 0 0 1-9 9h-22a9 9 0 0 1-9-9V29a5 5 0 0 1 5-5z") + P("M263 34c5 7 8 10 8 14a8 8 0 0 1-16 0c0-4 3-7 8-14z") + "</g>" + L(228, 130, 228, 172, .5, 1) + gold(228, 130)
def leaving():
    s = ward(48, 104, 24) + house(272, 104, 24); x0, x1 = 88, 232
    for i in range(31):
        x = x0 + (x1 - x0) * i / 30; y = 104 - 34 * math.sin(math.pi * i / 30); s += D(x, y, 2.6 if i % 7 == 0 else 1.7, 1 if i % 7 == 0 else .55)
    for j, (h, o) in enumerate(((34, 1), (22, .7), (14, .5), (10, .4))): s += R(88 + j * 38, 200 - h, 24, h, 2, o, .9 * o)
    return s + L(80, 200, 240, 200, .4, 1) + gold(x0 + (x1 - x0) * 3 / 30, 104 - 34 * math.sin(math.pi * .1))
def ward_watch():
    rnd = random.Random(4); s = ""
    for r in range(6):
        y = 40 + r * 32; hot = r == 2; q = [(64 + i * 11, y + rnd.uniform(-3, 3) - (22 * (i / 18) ** 3 if hot else 0)) for i in range(19)]
        s += C(36, y, 9, 1 if hot else .4) + P(curve(q), 1 if hot else .38, 2 if hot else 1.3) + L(64, y + 12, 286, y + 12, .12, 1)
        if hot: e = q[-1]
        else: s += D(q[-1][0], q[-1][1], 2.2, .5)
    return s + gold(*e)
def what_matters():
    s = L(28, 190, 292, 190, .4, 1) + "".join(L(28 + i * 22, 190, 28 + i * 22, 195, .4, 1) for i in range(13))
    for x, w in ((46, 8), (132, 10), (182, 14), (214, 16), (244, 22)): s += R(x, 160, w, 30, 2, .8, .25)
    return s + P("M150 44h108a14 14 0 0 1 14 14v42a14 14 0 0 1-14 14h-6v22l-22-22h-80a14 14 0 0 1-14-14V58a14 14 0 0 1 14-14z") + P("M60 64h46a11 11 0 0 1 11 11v24a11 11 0 0 1-11 11H92l-16 16v-16H60a11 11 0 0 1-11-11V75a11 11 0 0 1 11-11z", .45) + "".join(D(68 + i * 15, 87, 2.4, .5) for i in range(3)) + gold(204, 79)
def asthma_injection():
    s = C(160, 120, 78, .28, 1); rad = lambda a, r: (160 + r * math.sin(a), 120 - r * math.cos(a))
    for i in range(52): a = i / 52 * 2 * math.pi; x, y = rad(a, 84); X, Y = rad(a, 88); s += L(x, y, X, Y, .35, 1)
    for i in range(1, 9): a = i / 13 * 2 * math.pi * 1.0; s += D(*rad(a, 78), 5)
    for k in (9.6, 11.3): s += C(*rad(k / 13 * 2 * math.pi, 78), 5, .9)
    for i in range(40):
        a0, a1 = i / 40 * 2 * math.pi, (i + 1) / 40 * 2 * math.pi; r0, r1 = 30 + 18 * math.exp(-i / 9) + 1.5 * math.sin(i * 1.9), 30 + 18 * math.exp(-(i + 1) / 9) + 1.5 * math.sin((i + 1) * 1.9); s += L(*rad(a0, r0), *rad(a1, r1), .75, 1.6)
    return s + L(160, 120, 160, 50, .4, 1) + gold(160, 42)
lungL = "M138 52C116 50 92 78 84 118C78 150 82 172 96 176C114 180 138 170 142 152C146 132 146 104 144 76C143 62 142 53 138 52Z"
def lung_nodule():
    s = ""
    for k, o in ((1, .95), (.84, .3), (.68, .22), (.52, .16)):
        s += f'<g transform="translate({n(114*(1-k))} {n(118*(1-k))}) scale({k})">{P(lungL, o, 1.5/k)}</g><g transform="translate({n(320-114*(1-k))} {n(118*(1-k))}) scale({-k} {k})">{P(lungL, o, 1.5/k)}</g>'
    s += P("M160 30V70M160 70C160 82 146 84 138 94M160 70C160 82 174 84 182 94", .6) + "".join(L(152, y, 168, y, .4, 1) for y in range(36, 70, 7))
    s += L(70, 208, 250, 208, .4, 1) + "".join(L(70 + i * 30, 204, 70 + i * 30, 212, .5, 1) for i in range(7)) + D(70, 208, 3.6) + C(250, 208, 4.5, .9) + P("M78 208H242", .0)
    return s + gold(208, 104, 5)
def referrals():
    s = ""
    for c, (x, k) in enumerate(((40, 2), (132, 4), (224, 7))):
        for i in range(k): y = 176 - i * 13; top = c == 0 and i == k - 1; yy = 96 if top else y; s += f'<rect x="{x}" y="{yy}" width="56" height="{40 if top else 9}" rx="2" fill="{INK}" fill-opacity="{.1 if top else .05}" stroke-opacity="{1 if top else .5}" stroke-width="1.5"/>' + ("".join(L(x + 8, yy + 9 + j * 7, x + (48 if j < 3 else 30), yy + 9 + j * 7, .55, 1.2) for j in range(4)) if top else "")
        s += L(x - 6, 190, x + 62, 190, .5, 1)
        for j in range(3 - c): s += D(x + 24 + j * 8 - (2 - c) * 4 + 4, 204, 1.8, .8)
    return s + P("M68 90V62", .5, 1, da="2 4") + gold(68, 46)
def kidney_offer():
    k = "M84 40C48 38 30 76 34 116C38 160 62 186 88 180C106 176 104 156 94 142C86 130 86 108 96 94C110 76 110 42 84 40Z"; s = P(k) + f'<g transform="translate(13 20) scale(.82)">{P(k, .28)}</g>' + P("M92 118C112 118 118 126 122 190", .8) + P("M90 106H122M90 112H116", .55)
    a = [(150 + i * 14, 62 + 52 * (1 - math.exp(-i / 9)) + (10 * math.exp(-i) if i else 12)) for i in range(11)]; b = [(150 + i * 14, 62 + i * 11.5) for i in range(11)]
    return s + L(150, 40, 150, 196, .35, 1) + L(150, 196, 294, 196, .35, 1) + P(curve(a), 1, 2) + P(curve(b), .5, 1.5, da="4 4") + gold(*a[-1])
def test():
    s = C(44, 120, 9); E = [(150, 56), (150, 120), (150, 184)]
    for i, (x, y) in enumerate(E): o = 1 if i == 0 else .4; s += P(f"M53 120C100 120 96 {y} {x-9} {y}", o) + C(x, y, 9, o)
    for y, o in ((32, 1), (80, .6)): s += P(f"M159 56C214 56 206 {y} 262 {y}", o) + R(262, y - 9, 30, 18, 3, o)
    for y in (120, 184): s += P(f"M159 {y}H262", .3, 1.5, da="3 5") + R(262, y - 9, 30, 18, 3, .3)
    return s + gold(150, 56, 5)
def choose():
    def beat(x, y, h): return [(x, y), (x + 3, y - h * .14), (x + 6, y), (x + 9, y + h * .12), (x + 12, y - h), (x + 15, y + h * .28), (x + 18, y), (x + 26, y - h * .22), (x + 32, y)]
    s = ""; q = [(24, 84)]
    for x in (34, 66, 116, 150, 210, 244): q += beat(x, 84, 44)
    s += P(line(q + [(296, 84)]), .5); q = [(24, 172)]
    for x in (34, 88, 142, 196, 250): q += beat(x, 172, 44)
    return s + P(line(q + [(290, 172)]), 1, 2) + "".join(L(46 + i * 54, 196, 46 + i * 54, 204, .6, 1) for i in range(5)) + L(46, 200, 262, 200, .35, 1) + gold(290, 172)
def read():
    s = P("M160 34V206", .35, 6)
    for i in range(8):
        y = 54 + i * 17; w = 62 + 26 * math.sin((i + 1) / 9 * math.pi * .9); s += P(f"M160 {y}C{160-w*.7:.0f} {y-16} {160-w*1.25:.0f} {y+4} {160-w:.0f} {y+26}", .6 - i * .03) + P(f"M160 {y}C{160+w*.7:.0f} {y-16} {160+w*1.25:.0f} {y+4} {160+w:.0f} {y+26}", .6 - i * .03)
    return s + P("M152 46C120 34 92 38 72 50M168 46C200 34 228 38 248 50", .8) + P("M78 204C100 184 136 182 156 200M164 200C184 182 220 184 242 204", .8) + P("M150 128C132 148 130 176 150 188", .5) + P("M214 68C236 82 244 110 243 136", 1, 2) + gold(226, 76, 5)
def dose():
    s = f'<rect x="28" y="92" width="232" height="52" fill="{INK}" fill-opacity=".07" stroke="none"/>' + L(28, 92, 260, 92, .35, 1, "2 4") + L(28, 144, 260, 144, .35, 1, "2 4"); ys = [66, 78, 98, 104, 118, 112, 122]
    q = [(40 + i * 34, y) for i, y in enumerate(ys)]; s += P(line(q), .5) + "".join(D(x, y, 4.2) for x, y in q) + "".join(L(x, 196, x, 202, .5, 1) for x, _ in q) + L(28, 196, 260, 196, .3, 1)
    return s + P("M288 72l-8 10M288 72l8 10M288 72v22", .35) + P("M288 164l-8-10M288 164l8-10M288 164v-22", .35) + gold(288, 118)
def check():
    s = ""
    for i in range(21):
        x, y = 40 + (i % 7) * 30, 62 + (i // 7) * 36; s += C(x, y, 9, .9) if i in (11, 16) else D(x, y, 9, .85)
        if i in (11, 16): s += L(x - 4, y - 4, x + 4, y + 4, .9) + L(x + 4, y - 4, x - 4, y + 4, .9)
    return s + P("M276 46L256 98H274L262 150L296 84H276L288 46Z", .4) + L(34, 184, 286, 184, .35, 1) + L(226, 172, 226, 196, .9, 2) + P("M34 184H218", 1, 2) + gold(226, 184)
def agree():
    s = house(60, 76, 26) + ward(260, 76, 26, .45)
    for i, (a, b) in enumerate(((.24, 1), (.4, .8), (.7, .6), (.16, 1))):
        y = 128 + i * 20; x = 60 + 200 * a; s += L(60, y, 260, y, .25, 1) + D(x, y, 4.2, b)
    return s + P("M60 110V196M260 110V196", .3, 1) + gold(60 + 200 * .34, 212) + L(60, 212, 260, 212, .6)
def allocate():
    s = ""; rooms = ([(0, 52), (56, 84), (144, 60)], [(0, 90), (150, 78)], [(0, 40), (44, 66), (114, 40), (158, 66)], [(0, 72), (76, 110)])
    for r, B in enumerate(rooms):
        y = 50 + r * 38; s += L(36, y + 28, 290, y + 28, .15, 1)
        for i, (x, w) in enumerate(B): s += R(40 + x, y, w, 24, 3, .75, .14 + .06 * (i % 3))
    for i in range(10): s += L(40 + i * 27, 208, 40 + i * 27, 214 if i % 3 == 0 else 211, .5, 1)
    return s + f'<rect x="134" y="88" width="52" height="24" rx="3" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="4 3"/>' + gold(160, 100, 4)
def bone():
    k = "M118 46C94 42 74 62 78 86C82 106 102 112 118 104C130 98 138 100 146 110C156 122 150 150 146 176L140 212H190L194 170C196 140 204 122 210 104C214 90 204 78 192 82C180 86 172 92 164 84C154 72 142 50 118 46Z"; s = P(k, 1, 1.8)
    for t, o in ((.86, .4), (.72, .3), (.58, .22)): s += f'<g transform="translate({n(140*(1-t))} {n(116*(1-t))}) scale({t})">{P(k, o, 1.3/t)}</g>'
    for i in range(7): s += P(f"M{86+i*4} {72+i*3}C{100+i*8} {60+i*6} {120+i*8} {70+i*8} {148+i*5} {112+i*12}", .16, 1)
    return s + C(106, 74, 16, .9) + gold(106, 74, 5) + L(238, 60, 290, 60, .5, 1) + "".join(L(238 + i * 13, 56, 238 + i * 13, 64, .5, 1) for i in range(5)) + P(curve([(238, 168), (251, 160), (264, 142), (277, 118), (290, 104)]), .9, 2) + L(238, 184, 290, 184, .35, 1)
def build(): return "".join(D(160 + i * 13, 120, 3.4, 1 - abs(i) * .11) + (D(160, 120 + i * 13, 3.4, 1 - abs(i) * .11) if i else "") for i in range(-6, 7)) + C(160, 120, 92, .2, 1)
def map_():
    s, N = "", 900
    for i in range(N):
        y = 1 - 2 * (i + .5) / N; t = i * 2.39996; q = math.sqrt(1 - y * y); x, z = math.cos(t) * q, math.sin(t) * q
        if z > -.25: c = (BLUE, GOLD, RED)[0 if i % 61 == 0 else 1 + (math.sin(x * 5 + y * 7) > .1)]; s += D(160 + x * 92, 120 + y * 92, 1 + .7 * (z + .3), .35 + .6 * max(0, z), c)
    return s
for name, f in {"iv": iv, "right-bed": right_bed, "blood": blood, "leaving": leaving, "ward-watch": ward_watch, "what-matters": what_matters, "asthma-injection": asthma_injection, "lung-nodule": lung_nodule, "referrals": referrals, "kidney-offer": kidney_offer, "test": test, "choose": choose, "read": read, "dose": dose, "check": check, "agree": agree, "allocate": allocate, "bone": bone, "build": build, "map": map_}.items():
    A[name] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 240" fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round"><rect width="320" height="240" fill="#0b0e12" stroke="none"/>{f()}</svg>'; (OUT/f"{name}.svg").write_text(A[name] + "\n", encoding="utf-8")
print(len(A), "tool pictures,", sum(map(len, A.values())) // 1024, "KB")
