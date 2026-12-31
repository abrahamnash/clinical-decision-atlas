import sys,re,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from check_rows import rows
r,e=rows(sys.argv[1]); n=[]
if len(r)>75: e.append(f"{len(r)} rows, 75 at most")
if len(r)<50: n.append(f"only {len(r)} rows")
for p,c in collections.Counter(x[2] for x in r).items():
    if c>8: e.append(f"problem '{p}' has {c} rows, 8 at most")
low=collections.defaultdict(set)
for x in r: low[x[2].lower()].add(x[2])
for v in low.values():
    if len(v)>1: e.append(f"same problem spelled differently: {v}")
OK="CT MRI ECG HIV ICU INR A1C EGFR DNA RNA IV US FDA HPV LDL HDL PET TB PSA BRCA CPAP".split()
for x in r:
    st,k,p,q,i,o,t,m,ov,s=x
    if ov=='A' and k in('drug','proc'): e.append(f"oversight A on a {k} row: {q}")
    if 'ICGG' in s or 'UpToDate' in s: e.append(f"source not allowed: {q}")
    if len(s.split('; '))>2: e.append(f"more than two sources: {q}")
    if len(o.split(' / '))>4: e.append(f"more than 4 options: {q}")
    if re.search(r'\b(19|20)\d\d\b',s.split('[')[0]): e.append(f"year in source: {q}")
    if t=='predict' and m in '01': n.append(f"'predict' with readiness {m}; is it 'recommend'? {q}")
    if k=='drug' and t=='predict': n.append(f"drug row marked predict: {q}")
    if re.search(r'\b(\d+ ?(mg|mcg|units|mL)(/kg)?)\b',o): e.append(f"dose in options: {q}")
    ab=[w for w in re.findall(r'\b[A-Z][A-Z0-9]{2,}\b',q+' '+o+' '+i) if w.upper() not in OK]
    if ab: n.append(f"abbreviation {sorted(set(ab))}: {q}")
W=lambda q:set(re.findall(r'[a-z]{4,}',q.lower()))-set("when with after that before patient child adult versus from this start give order which have should".split())
for a in range(len(r)):
    for b in range(a):
        A,B=W(r[a][3]),W(r[b][3])
        if A and B and len(A&B)/len(A|B)>.5: n.append(f"near duplicate: {r[b][3]} <> {r[a][3]}")
print("\n".join(["ERROR "+x for x in e]+["NOTE "+x for x in n]))
if not e: print(f"OK {len(r)} rows, {len(set(x[2] for x in r))} problems")
sys.exit(bool(e))
