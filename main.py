import glob
f,=glob.glob('/input/*')
L=open(f).read().splitlines();i=1;o=[]
while i<len(L):
 r,c=map(int,L[i].split());w=c+2
 g='#'*w+'#'+'##'.join(L[i+1:i+1+r])+'#'*w+'#';i+=r+1
 d=[-1]*len(g);q=[g.index('S')];d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]>'#'and d[y]<0:d[y]=d[x]+1;q+=y,
 o+=d[g.index('E')],
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,o)))
