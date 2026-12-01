import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F=[(i%4)*2+(i//4)%2 for i in range(32)];R=[i//4 for i in range(32)]
N=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
def q(f,r):
 return -1 if f<0 or f>7 or r<0 or r>7 or (f+r)%2 else r*4+(f-(r&1))//2
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(a,b) in enumerate([(1,1),(-1,1),(1,-1),(-1,-1)]):S[i][d]=q(F[i]+a,R[i]+b);J[i][d]=q(F[i]+2*a,R[i]+2*b)
P=[0]*32;K=[0]*32
for i in range(32):
 P[i]=[0,1,3,6,10,16,24,40][R[i]]+[0,1,2,2,2,2,1,0][F[i]]*2;K[i]=[0,2,4,6,6,6,4,2][F[i]]+[0,1,2,3,3,2,1,0][R[i]]
BUD=15000
T={};C=[0]
def cp(b,s):
 o=[];u=(1,2) if s==0 else (3,4)
 for t in range(32):
  p=b[t]
  if p not in u:continue
  k=p in (2,4);a,z=(0,3) if k else ((0,1) if s==0 else (2,3))
  def d(c,h,w):
   y=0
   for e in range(a,z+1):
    l=J[c][e]
    if l<0 or b[l]:continue
    m=S[c][e];v=b[m]
    if not v or v in u:continue
    y=1;b[m]=0;b[c]=0
    g=not k and ((s==0 and R[l]==7) or (s==1 and R[l]==0))
    if g:o.append((h+(l,),(w+(m,)),1))
    else:b[l]=p;d(l,h+(l,),w+(m,));b[l]=0
    b[m]=v;b[c]=p
   if not y and w:o.append((h,w,0))
  b[t]=0;d(t,(t,),());b[t]=p
 return o
def gn(b,s):
 c=cp(b,s)
 if c:return c
 o=[];u=(1,2) if s==0 else (3,4)
 for t in range(32):
  p=b[t]
  if p not in u:continue
  k=p in (2,4);a,z=(0,3) if k else ((0,1) if s==0 else (2,3))
  for e in range(a,z+1):
   v=S[t][e]
   if v>=0 and not b[v]:o.append(((t,v),(),not k and ((s==0 and R[v]==7) or (s==1 and R[v]==0))))
 return o
def ev(b):
 e=0
 for i,p in enumerate(b):
  if p==1:e+=100+P[i]
  elif p==2:e+=300+K[i]
  elif p==3:e-=100+P[31-i]
  elif p==4:e-=300+K[31-i]
 return e
def ap(b,m,s):
 h,w,g=m;p=b[h[0]];t=[b[c] for c in w]
 for c in w:b[c]=0
 b[h[0]]=0;b[h[-1]]=2 if g and s==0 else 4 if g and s==1 else p
 return (h[0],h[-1],p,t,w)
def un(b,u):
 f,t,p,k,w=u;b[t]=0;b[f]=p
 for c,v in zip(w,k):b[c]=v
def od(ms,b):
 def k(m):
  h,w,g=m;v=0
  if w:v+=sum(300 if b[c] in (2,4) else 100 for c in w)*10
  if g:v+=500
  return -v
 ms.sort(key=k)
def qs(b,s,a,y,p):
 C[0]+=1
 if C[0]>BUD:raise TimeoutError
 v=ev(b) if s==0 else -ev(b)
 if v>=y:return y
 if v>a:a=v
 c=cp(b,s)
 if not c:return a
 od(c,b)
 for m in c:
  u=ap(b,m,s)
  try:r=-qs(b,1-s,-y,-a,p+1)
  except TimeoutError:un(b,u);raise
  un(b,u)
  if r>a:a=r
  if a>=y:break
 return a
def sr(b,s,d,a,y,p):
 C[0]+=1
 if C[0]>BUD:raise TimeoutError
 if d<=0:return qs(b,s,a,y,p)
 k=(tuple(b),s,d);t=T.get(k)
 if t:
  f,v=t
  if f==0:return v
  if f==1 and v>=y:return v
  if f==2 and v<=a:return v
 m=gn(b,s)
 if not m:return -100000+p
 od(m,b);be=-10**9;fl=2
 for x in m:
  u=ap(b,x,s)
  try:r=-sr(b,1-s,d-1,-y,-a,p+1)
  except TimeoutError:un(b,u);raise
  un(b,u)
  if r>be:be=r
  if be>a:a=be;fl=0
  if a>=y:fl=1;break
 T[k]=(fl,be)
 return be
def best(b,s):
 m=gn(b,s)
 if len(m)==1:return m[0]
 bm=m[0];d=1
 while d<100:
  C[0]=0
  try:
   a=-10**9;y=10**9;bv=-10**9;w=m[0]
   o=list(m);od(o,b)
   for x in o:
    u=ap(b,x,s)
    try:r=-sr(b,1-s,d-1,-y,-a,0)
    except TimeoutError:un(b,u);raise
    un(b,u)
    if r>bv:bv=r;w=x
    if r>a:a=r
   m=o;bm=w
  except TimeoutError:break
  d+=1
 return bm
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as z:return json.load(z)
 except Exception as e:sys.exit(str(e))
def run():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  T.clear()
  while g["status"]=="your_move":
   t=g["position"].split();b=[0]*32
   for i,c in enumerate(t[0]):b[i]="..bBwW".index(c)
   s=0 if t[1]=="b" else 1
   mv=best(b,s);tx="".join(N[x] for x in mv[0])
   if tx not in g["legal_moves"]:tx=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":tx})
if __name__=="__main__":run()
