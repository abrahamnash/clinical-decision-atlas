"""apply.py <file> : apply the reviewer's changes -> final/<file>.txt (id TAB row)"""
import os,sys,json
V=os.environ.get('ATLAS_WORK','work')+'/'; f=sys.argv[1]
rd=lambda p:[x.rstrip('\n') for x in open(V+p,encoding='utf-8') if x.strip()]
meta=json.load(open(V+f'tmp/{f}-meta.json')); R=[[i,x.split('\t',1)[1]] for i,x in zip(meta,rd(f'review/{f}-all.txt'))]; add=[];c=dict(F=0,D=0,A=0)
for x in rd(f'review/{f}.txt'):
    p=x.split('\t'); c[p[0]]+=1
    if p[0]=='F': R[int(p[1])-1][1]=p[2]
    elif p[0]=='D': R[int(p[1])-1]=None
    else: add.append(['',p[1]])
R=[r for r in R if r]+add
open(V+f'final/{f}.txt','w',encoding='utf-8').write('\n'.join('\t'.join(r) for r in R)+'\n'); print(f,c,'final',len(R))
