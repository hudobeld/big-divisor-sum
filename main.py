import os,math
P=[2,3,5,7,11,13,17,19,23,29,31,37]
for i in range(41,1000,2):
 if all(i%p for p in P if p*p<=i):P.append(i)
def prime(n):
 if n<2:return 0
 for p in P:
  if n%p==0:return n==p
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 if n%2==0:return 2
 c=1;G=math.gcd
 while 1:
  y=x=2;r=1;q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    z=y;m=min(256,r-k)
    for _ in range(m):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=G(q,n);k+=256
   r*=2
  if g==n:
   g=1
   while g==1:
    z=(z*z+c)%n;g=G(abs(x-z),n)
  if g<n:return g
  c+=1
def fac(n,d):
 if n==1:return
 if prime(n):d[n]=d.get(n,0)+1;return
 r=math.isqrt(n)
 if r*r==n:fac(r,d);fac(r,d);return
 g=rho(n);fac(g,d);fac(n//g,d)
def sigma(n):
 d={}
 for p in P:
  if p*p>n:break
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
 fac(n,d)
 s=1
 for p,e in d.items():s*=(p**(e+1)-1)//(p-1)
 return s
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
a=list(map(int,open(I+'/'+f).read().split()))
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(str(sigma(x)) for x in a[1:a[0]+1])+'\n')
