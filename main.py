import os,bisect as b
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):v=next(a);d[(j:=b.bisect_left(d,v)):j+1]=v,
 print(len(d),file=f)
