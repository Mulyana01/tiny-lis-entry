import os;from bisect import*
g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];a=map(int,open(i+'/'+f).read().split());r=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(t,x)
  if j<len(t):t[j]=x
  else:t+=x,
 r+=f'{len(t)}\n'
open(o+'/'+f[:-3]+'.out','w').write(r)
