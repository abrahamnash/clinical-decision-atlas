"""blind.py <seed> <n per file> <out prefix> files... : random rows split over two sheets"""
import os,sys,random,json
V=os.environ.get('ATLAS_WORK','work')+'/';S=json.load(open(V+'files.json'));NM={v:k for k,v in S.items()}
random.seed(int(sys.argv[1])); n=int(sys.argv[2]); pre=sys.argv[3]; R=[]
for f in sys.argv[4:]:
    L=[x.rstrip('\n').split('\t')[1] for x in open(V+f'final/{f}.txt',encoding='utf-8')]
    for r in random.sample(L,n):
        p=r.split('|'); R.append((NM[f],p))
random.shuffle(R); k=-(-len(R)//max(1,-(-len(R)//26)))
for s,part in enumerate([R[i:i+k] for i in range(0,len(R),k)],1):
    open(V+f'blind/{pre}{s}.txt','w',encoding='utf-8').write('\n'.join('|'.join([f'{pre}{s}-{i:02d}',sp]+p[:10]) for i,(sp,p) in enumerate(part,1))+'\n'); print(pre,s,len(part))
