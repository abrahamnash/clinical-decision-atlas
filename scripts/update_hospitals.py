"""Copy the hospital map from the ai-cdss-toolkit repo, and pull out the few numbers the landing page needs.

    python scripts/update_hospitals.py ../ai-cdss-toolkit

Run it after the toolkit's landscape changes. Writes map/hospitals.html and data/hospital_dots.json.
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
page = (pathlib.Path(sys.argv[1])/"library/landscape/map.html").read_text(encoding="utf-8")
D = json.JSONDecoder().raw_decode(page[page.index("const D=")+8:])[0]
run = {i for i, t in enumerate(D["t"]) if t[2]}
cities, seen = [], set()
for lat, lon, name, country, sites in D["c"]:
    s = {t for h in sites for t in h[1]} & run
    seen |= s
    if s: cities.append([lat, lon, len(s), name])
land = [[round(v, 1) for v in ring] for ring in D["land"] if len(ring) > 16]
out = {"studies": len(seen), "countries": len({c[3] for c in D["c"] if any(t in run for h in c[4] for t in h[1])}), "cities": sorted(cities, key=lambda c: (-c[2], c[3])), "land": land}
(ROOT/"data/hospital_dots.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"))+"\n", encoding="utf-8")
(ROOT/"map/hospitals.html").write_text(page, encoding="utf-8")
print(out["studies"], "running studies with a place,", len(cities), "cities,", out["countries"], "countries")
