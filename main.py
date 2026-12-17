import os,sys
from math import gcd,isqrt
S=bytearray(b'\1')*1000
S[0:2]=b'\0\0'
for i in range(2,32):
 if S[i]:S[i*i:1000:i]=b'\0'*((999-i*i)//i+1)
P=[i for i in range(1000) if S[i]]
B=(2,325,9375,28178,450775,9780504,1795265022)
M={}
def ip(n):
 if n in M:return M[n]
 r=ipc(n);M[n]=r;return r
def ipc(n):
 if n<2:return False
 for p in P:
  if p*p>n:return True
  if n%p==0:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  a%=n
  if a==0:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def br(n,c):
 y=2;r=1;q=1;g=1;x=ys=0
 while g==1:
  x=y
  for _ in range(r):y=(y*y+c)%n
  k=0
  while k<r and g==1:
   ys=y
   for _ in range(min(256,r-k)):
    y=(y*y+c)%n;q=q*(x-y)%n
   g=gcd(q,n);k+=256
  r<<=1
 if g==n:
  while True:
   ys=(ys*ys+c)%n;g=gcd(x-ys,n)
   if g>1:break
 return g
def sp(n):
 c=1
 while True:
  d=br(n,c)
  if 1<d<n:return d
  c+=1
def fc(n,o):
 if n==1:return
 if ip(n):o[n]=o.get(n,0)+1;return
 r=isqrt(n)
 if r*r==n:
  s={};fc(r,s)
  for p,e in s.items():o[p]=o.get(p,0)+2*e
  return
 d=sp(n);fc(d,o);fc(n//d,o)
def sg(x,C):
 if x in C:return C[x]
 n=x;f={}
 for p in P:
  if p*p>n:break
  while n%p==0:f[p]=f.get(p,0)+1;n//=p
 if n>1:fc(n,f)
 t=1
 for p,e in f.items():t*=(pow(p,e+1)-1)//(p-1)
 C[x]=t;return t
def solve(data):
 v=[int(t) for t in data.split()]
 if not v:return ''
 C={}
 return ''.join(str(sg(x,C))+'\n' for x in v[1:1+v[0]])
def main():
 a=sys.argv
 if len(a)>=3:
  open(a[2],'w').write(solve(open(a[1],'rb').read()));return
 ns=[n for n in os.listdir('/input') if n.endswith('.in')] if os.path.isdir('/input') else []
 if ns:
  n=sorted(ns)[0]
  p='/output/'+n[:-3]+'.out'
  open(p,'w').write(solve(open('/input/'+n,'rb').read()))
  try:os.chmod(p,0o644)
  except OSError:pass
 else:sys.stdout.write(solve(sys.stdin.buffer.read()))
if __name__=='__main__':main()
