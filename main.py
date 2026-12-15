from glob import*
a, = glob('/input/*')
n=open(a)
s=open(a.replace('in','out'),'w')
for of in range(int(next(n))):
  b,i=map(int, next(n).split());i+=1;e=n.read(b*i)+i*'#';y=e.find('E');g=f={e.find('S')};x=0
  while y not in f and f:f={d+of for d in f for of in(1,-1,-i,i)if e[d+of]>'#'}-g;x+=1;g|=f
  print(x if f else-1,file=s)