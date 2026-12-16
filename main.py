o=open
from os import*
n=listdir('/input')[0];L=o('/input/'+n).read().split();r='';i=1
while i<len(L):
 R=int(L[i]);w=len(L[i+2])+1;g='#'.join(L[i+2:(i:=i+R+2)])
 a={j for j,c in enumerate(g)if c!='#'};f=s={g.find('S')};e=g.find('E');d=0
 while f and e not in f:f=({p+q for p in f for q in(1,-1,w,-w)}&a)-s;s|=f;d+=1
 r+=str(d*(e in f)or-1)+'\n'
o('/output/'+n[:-2]+'out','w').write(r)
