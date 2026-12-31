"""pool.py <file> : old (checked) + new rows -> review/<file>-all.txt"""
import os,sys,json,glob,re
V=os.environ.get('ATLAS_WORK','work')+'/'; f=sys.argv[1]
rd=lambda p:[x.rstrip('\n') for x in open(V+p,encoding='utf-8') if x.strip()]
cur=dict(x.split('\t') for x in rd(f'in/{f}.txt')); L=sorted(re.search(r'-([A-D])\.txt$',p).group(1) for p in glob.glob(V+f'new/{f}-?.txt'))
out=[];k=fx=dr=0
for l in L:
    for x in rd(f'old/{f}-{l}.txt'):
        c=x.split('\t')
        if c[1]=='KEEP': out.append((c[0],cur[c[0]]+'|'+c[2].replace(' ','')));k+=1
        elif c[1]=='FIX': out.append((c[0],c[2]));fx+=1
        else: dr+=1
n0=len(out)
for l in L: out+=[('',x) for x in rd(f'new/{f}-{l}.txt')]
out.sort(key=lambda z:(z[1].split('|')[2].lower(),int(z[1].split('|')[0])))
open(V+f'review/{f}-all.txt','w',encoding='utf-8').write('\n'.join(f'{i}\t{r}' for i,(_,r) in enumerate(out,1))+'\n')
json.dump([i for i,_ in out],open(V+f'tmp/{f}-meta.json','w'))
print(f,L,'old kept',k,'fixed',fx,'dropped',dr,'new',len(out)-n0,'total',len(out))
