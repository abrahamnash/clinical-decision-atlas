"""check2.py <file>: checks second/<file>-out.txt"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import tempfile,os
from check_rows import rows
V=os.environ.get('ATLAS_WORK','work')+'/second/'; f=sys.argv[1]
O={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open(V+f+'.txt',encoding='utf-8')}; docs={l.split('\t')[0] for l in open(V+f+'-docs.txt',encoding='utf-8')}
e=[];b=[];seen=set();Q={r.split('|')[3].lower():i for i,r in O.items()}
for n,l in enumerate(open(V+f+'-out.txt',encoding='utf-8'),1):
    p=l.rstrip('\n').split('\t')
    if len(p)!=3: e.append(f'line {n}: need id TAB row TAB reason'); continue
    if p[0] not in O or p[0] in seen: e.append(f'line {n}: id {p[0]} unknown or twice'); continue
    seen.add(p[0]); r=[x.strip() for x in p[1].split('|')]
    if len(r)!=11: e.append(f'line {n}: {len(r)} fields, need 11'); continue
    for g in r[10].split(','):
        if g.strip()!='-' and g.strip() not in docs: e.append(f'line {n}: {g} is not in the docs file')
    if Q.get(r[3].lower(),p[0])!=p[0]: e.append(f'line {n}: question already used by {Q[r[3].lower()]}')
    if '|'.join(r)==O[p[0]]: e.append(f'line {n}: nothing changed')
    b.append('|'.join(r[:10]))
t=tempfile.NamedTemporaryFile('w',delete=False,suffix='.txt',encoding='utf-8'); t.write('\n'.join(b)); t.close(); _,x=rows(t.name); os.unlink(t.name)
print('\n'.join(e+x) if e+x else f'OK {len(b)} changed of {len(O)}')
