from bisect import*
from glob import*
f=glob('/input/*')[0]
a=map(int,open(f).read().split())
w=open('/output/'+f[7:-2]+'out','w').write
for _ in range(next(a)):
 d=[]
 for x in[next(a)for _ in range(next(a))]:d[(j:=bisect(d,x-1)):j+1]=x,
 w(f'{len(d)}\n')
