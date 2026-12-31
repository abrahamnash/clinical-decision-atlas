import sys,collections
K="info eval prob drug proc legal contact advice goal defer".split();T="recommend predict classify detect segment optimise extract retrieve".split()
def rows(p):
    out,err=[],[]
    for n,l in enumerate(open(p,encoding="utf-8"),1):
        l=l.rstrip("\n")
        if not l.strip(): continue
        f=[x.strip() for x in l.split("|")]
        if len(f)!=10: err.append(f"line {n}: {len(f)} fields, need 10"); continue
        st,k,pr,q,i,o,t,m,ov,s=f
        if st not in list("123456789"): err.append(f"line {n}: stage {st}")
        if k not in K: err.append(f"line {n}: kind {k}")
        if t not in T: err.append(f"line {n}: ai_task {t}")
        if m not in list("0123"): err.append(f"line {n}: maturity {m}")
        if ov not in list("ABC"): err.append(f"line {n}: oversight {ov}")
        if not q.endswith("?") or len(q)>125: err.append(f"line {n}: question must end with ? and be under 125 characters ({len(q)})")
        if len(pr)>45: err.append(f"line {n}: problem too long")
        if not 2<=len(i.split(","))<=8: err.append(f"line {n}: inputs")
        if not 2<=len(o.split(" / "))<=5: err.append(f"line {n}: options need 2 to 4 separated by ' / '")
        if (m=="3")!=("[FDA:" in s): err.append(f"line {n}: maturity 3 needs [FDA: product], and only then")
        if "NICE" in s.split(": ")[0]: err.append(f"line {n}: NICE not allowed")
        out.append(f)
    d=[q for q,c in collections.Counter(r[3].lower() for r in out).items() if c>1]
    if d: err.append(f"duplicate questions: {d}")
    return out,err
if __name__=="__main__":
    r,e=rows(sys.argv[1])
    if len(r)>60 and "/gap/" not in sys.argv[1]: e.append(f"{len(r)} rows, cap is 60")
    print("\n".join(e) if e else f"OK {len(r)} rows")
