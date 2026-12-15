from os import environ,listdir
from math import gcd,isqrt,prod
P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
def prime(n):
 if n<2:return 0
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in P[:12]:
  if a%n==0:continue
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
  y=2+c;r=1;q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g<n:return g
  while 1:
   z=(z*z+c)%n;g=gcd(abs(x-z),n)
   if g>1:break
  if g<n:return g
  c+=1
def fac(n,d):
 if n==1:return
 if prime(n):d[n]=d.get(n,0)+1;return
 s=isqrt(n)
 if s*s==n:fac(s,d);fac(s,d);return
 p=rho(n);fac(p,d);fac(n//p,d)
def sigma(x):
 d={}
 for p in P:
  while x%p==0:d[p]=d.get(p,0)+1;x//=p
 fac(x,d)
 return prod((p**(e+1)-1)//(p-1)for p,e in d.items())
g=environ.get;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(i)[0];a=list(map(int,open(i+'/'+f).read().split()))
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(str(sigma(x))for x in a[1:])+'\n')
