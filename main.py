import os
from bisect import*
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(d)[0]
a=map(int,open(d+'/'+f).read().split());r=[]
for _ in range(next(a)):
 p=[]
 for x in[next(a)for _ in range(next(a))]:i=bisect_left(p,x);p[i:i+1]=[x]
 r+=str(len(p)),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r))
