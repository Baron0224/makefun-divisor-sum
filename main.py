import os
from math import gcd,isqrt
P=[p for p in range(2,1000)if all(p%q for q in range(2,int(p**.5)+1))]
def ip(n):
 for p in P:
  if p*p>n:return 1
  if n%p<1:return n==p
 d=n-1;s=0
 while d%2<1:d//=2;s+=1
 for a in P[:12]:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=2;r=1;q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(64,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=64
   r*=2
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def fc(n,f):
 if ip(n):f[n]=f.get(n,0)+1;return
 if(r:=isqrt(n))**2==n:fc(r,f);fc(r,f);return
 d=rho(n);fc(d,f);fc(n//d,f)
def sg(x):
 f={}
 for p in P:
  if p*p>x:break
  while x%p<1:f[p]=f.get(p,0)+1;x//=p
 if x>1:fc(x,f)
 t=1
 for p,e in f.items():t*=(p**-~e-1)//(p-1)
 return t
def solve(d):
 v=[*map(int,d.split())];C={}
 return'\n'.join(str(C.get(x)or C.setdefault(x,sg(x)))for x in v[1:1+v[0]])+'\n'if v else''
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=[x for x in os.listdir(d)if x.endswith('.in')][0];p=o+'/'+n[:-3]+'.out'
open(p,'w').write(solve(open(d+'/'+n,'rb').read()))
try:os.chmod(p,420)
except:pass
