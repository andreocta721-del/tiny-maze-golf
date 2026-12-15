from glob import*
a=open(f:=glob('/input/*')[0]);b=open(f.replace('in','out'),'w')
for _ in[0]*int(next(a)):
 r,w=map(int,next(a).split());w+=1;g=a.read(r*w)+'#'*w;V=F={g.index('S')};e=g.index('E');d=0
 while F and e not in F:
  F={x+q for x in F for q in(1,-1,w,-w)if g[x+q]>'#'}-V;V|=F;d+=1
 b.write(f'{d*(e in F)or-1}\n')
