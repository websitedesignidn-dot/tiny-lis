from bisect import*
import os
i=os.listdir('/input')[0]
g=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
n=next
for _ in[0]*n(g):
 d=[]
 for _ in[0]*n(g):j=bisect_left(d,x:=n(g));d[j:j+1]=x,
 print(len(d),file=f)