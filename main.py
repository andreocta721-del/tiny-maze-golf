import re,glob
f,=glob.glob('/input/*')
w=open(f'/output/{f[7:-2]}out','w').write
for g in re.split('.* .*',open(f).read()+'\n')[1:]:
 h=g.find;c=h('\n',1);g+='#'*c;d={h('S'):0};q=[*d]
 for p in q:
  for x in 1,-1,c,-c:
   if g[n:=p+x]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 w(f'{d.get(h("E"),-1)}\n')