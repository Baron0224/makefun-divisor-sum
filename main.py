import os
from math import gcd,isqrt
P=[2]+[p for p in range(3,1000,2)if all(p%q for q in range(3,int(p**.5)+1,2))]
def ip(n):
 for p in P:
  if p*p>n:return True
  if n%p==0:return n==p
 s=0;d=n-1
 while d%2==0:d//=2;s+=1
 for a in P[:12]:
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=pow(x,2,n)
   if x+1==n:break
  else:return False
 return True
def rho(n):
 c=1
 while 1:
  g=q=r=1;y=2
  while g==1:
   x=y
   for _ in range(r):y=(y**2+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(96,r-k)):
     y=(y**2+c)%n;q=q*(x-y)%n
    k+=96;g=gcd(q,n)
   r+=r
  if g==n:
   g=1
   while g==1:
    ys=(ys**2+c)%n;g=gcd(x-ys,n)
  if g!=n:return g
  c+=1
def fc(n,f):
 if ip(n):f[n]=-~f.get(n,0);return
 if(r:=isqrt(n))**2==n:fc(r,f);fc(r,f);return
 d=rho(n);fc(n//d,f);fc(d,f)
def sg(x):
 f={}
 for p in P:
  if x<p*p:break
  while x%p==0:f[p]=-~f.get(p,0);x//=p
 if x>1:fc(x,f)
 t=1
 for p,e in f.items():t*=sum(p**i for i in range(-~e))
 return t
def solve(d):
 v=[*map(int,d.split())];C={}
 return'\n'.join(str(C.get(x)or C.setdefault(x,sg(x)))for x in v[1:1+v[0]])+'\n'if v else''
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=[x for x in os.listdir(d)if x[-3:]=='.in'][0];p=o+'/'+n[:-3]+'.out'
s=solve(open(d+'/'+n,'rb').read());open(p,'w').write(s)
try:os.chmod(p,420)
except:pass
