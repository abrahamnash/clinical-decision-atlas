"""check.py <file> <letter|review|plan>"""
import os,sys,re,collections,csv
V=os.environ.get('ATLAS_WORK','work')+'/'; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import os,tempfile
from check_rows import rows
f,l=sys.argv[1:3]; E=[];N=[]
OK="CT MRI ECG HIV ICU INR A1C EGFR DNA RNA IV US FDA HPV LDL HDL PET TB PSA BRCA CPAP COVID ADHD BMI HER2".split()
def chk(lines,where):
    t=V+f'tmp/{f}-{l}-chk.txt'; ten=[]
    for n,x in enumerate(lines,1):
        p=x.split('|')
        if len(p)!=11: E.append(f'{where} row {n}: {len(p)} fields, need 11: {x[:70]}'); continue
        ten.append('|'.join(p[:10]))
        for g in p[10].split(','):
            g=g.strip()
            if g!='-' and g not in G: E.append(f'{where} row {n}: guideline id {g} not in guides')
    open(t,'w',encoding='utf-8').write('\n'.join(ten)+'\n'); r,e=rows(t); E.extend(where+' '+x for x in e)
    for x in r:
        st,k,p,q,i,o,ta,m,ov,s=x
        if ov=='A' and k in('drug','proc'): E.append(f'oversight A on a {k} row: {q}')
        if 'ICGG' in s or 'UpToDate' in s: E.append(f'source not allowed: {q}')
        if len(s.split('; '))>2: E.append(f'more than two sources: {q}')
        if len(o.split(' / '))>4: E.append(f'more than 4 options: {q}')
        if re.search(r'\b(19|20)\d\d\b',s.split('[')[0]): E.append(f'year in source: {q}')
        if re.search(r'\b(\d+ ?(mg|mcg|units|mL)(/kg)?)\b',o): E.append(f'dose in options: {q}')
        if ta=='predict' and m in '01': N.append(f"'predict' with readiness {m}; is it 'recommend'? {q}")
        ab=[w for w in re.findall(r'\b[A-Z][A-Z0-9]{2,}\b',q+' '+o+' '+i) if w.upper() not in OK]
        if ab: N.append(f'abbreviation {sorted(set(ab))}: {q}')
    return r
rd=lambda p:[x.rstrip('\n') for x in open(V+p,encoding='utf-8') if x.strip()] if os.path.exists(V+p) else []
cur=[x.split('\t') for x in rd(f'in/{f}.txt')]
import os,glob
G=set()
for g in glob.glob(V+f'guides/{f}-*.csv'):
    for x in open(g,encoding='utf-8'):
        c=x.rstrip('\n').split('\t')
        if not x.strip(): continue
        if len(c)!=7: E.append(f'{os.path.basename(g)}: {len(c)} columns, need 7: {x[:60]}'); continue
        G.add(c[0])
        if c[5] not in('full','abstract','no'): E.append(f'guides {c[0]}: opened must be full, abstract or no')
        if not c[4].startswith('http'): E.append(f'guides {c[0]}: link')
if l=='plan':
    t='\n'.join(rd(f'plan/{f}.txt')); have=[y.strip() for x in t.split('\n') if x.startswith('RECHECK') for y in x[8:].split(';')]
    want={c[1].split('|')[2] for c in cur}
    for m in want-set(have): E.append('no RECHECK for: '+m)
    for m in set(have)-want: E.append('RECHECK name not found: '+m)
    for m,n in collections.Counter(have).items():
        if n>1: E.append('RECHECK twice: '+m)
    print(len(re.findall(r'^## ',t,re.M)),'clusters',sum(int(re.findall(r'\d+',x.split('|')[-1])[0]) for x in t.split('\n') if x.startswith(('NEW','DEEPEN')) and re.findall(r'\d+',x.split('|')[-1])),'planned')
elif l=='review':
    tot=len(rd(f'review/{f}-all.txt')); rv=[x.split('\t') for x in rd(f'review/{f}.txt')]; new=[];seen=set()
    for x in rv:
        if x[0] in 'FD':
            if not x[1].isdigit() or not 1<=int(x[1])<=tot: E.append(f'bad number {x[1]}')
            if x[1] in seen: E.append(f'number {x[1]} twice')
            seen.add(x[1])
        if x[0]=='F': new.append(x[2])
        elif x[0]=='A': new.append(x[1])
        elif x[0]!='D': E.append(f'line must start F, D or A: {x[0][:20]}')
    chk(new,'review'); print(collections.Counter(x[0] for x in rv),'of',tot)
else:
    n=rd(f'new/{f}-{l}.txt'); r=chk(n,'new')
    allq={x.split('|')[2].lower() for x in open(V+'all.txt',encoding='utf-8').read().split('\n') if x.count('|')>=2}
    for x in r:
        if x[3].lower() in allq: E.append('already in the Atlas: '+x[3])
    for p,c in collections.Counter(x[2] for x in r).items():
        if c>14: E.append(f"problem '{p}' has {c} rows, 14 at most")
    plan='\n'.join(rd(f'plan/{f}.txt')); sec=re.search(rf'^## {l}:.*?(?=^## |\Z)',plan,re.M|re.S); sec=sec.group(0) if sec else ''
    pr={y.strip() for x in sec.split('\n') if x.startswith('RECHECK') for y in x[8:].split(';')}
    want={c[0] for c in cur if c[1].split('|')[2] in pr}; o=[x.split('\t') for x in rd(f'old/{f}-{l}.txt')]; have={x[0] for x in o}
    for i in sorted(want-have): E.append('old row not checked: '+i)
    for i in sorted(have-want): E.append('not your old row: '+i)
    for x in o:
        if x[1]=='KEEP':
            for g in x[2].split(','):
                if g.strip()!='-' and g.strip() not in G: E.append(f'old {x[0]}: guideline id {g}')
        elif x[1] not in('FIX','DROP'): E.append(f'old {x[0]}: {x[1]}')
    chk([x[2] for x in o if x[1]=='FIX'],'old fix')
    W=lambda q:set(re.findall(r'[a-z]{4,}',q.lower()))-set('when with after that before patient child adult versus from this start give order which have should'.split())
    for a in range(len(r)):
        for b in range(a):
            A,B=W(r[a][3]),W(r[b][3])
            if A and B and len(A&B)/len(A|B)>.5: N.append(f'near duplicate: {r[b][3]} <> {r[a][3]}')
    print(len(n),'new;',dict(collections.Counter(x[1] for x in o)),'old;',len(G),'guides in the specialty')
print('\n'.join(['ERROR '+x for x in E]+['NOTE '+x for x in N])); 
if not E: print('OK')
