import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F=[(i%4)*2+(i//4)%2 for i in range(32)];R=[i//4 for i in range(32)]
N=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
def q(f,r):
 return -1 if f<0 or f>7 or r<0 or r>7 or (f+r)%2 else r*4+(f-(r&1))//2
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(a,b) in enumerate([(1,1),(-1,1),(1,-1),(-1,-1)]):S[i][d]=q(F[i]+a,R[i]+b);J[i][d]=q(F[i]+2*a,R[i]+2*b)
MP=[0]*32;KP=[0]*32
for i in range(32):
 MP[i]=[0,1,3,6,10,16,24,40][R[i]]+[0,1,2,2,2,2,1,0][F[i]]*2;KP[i]=[0,2,4,6,6,6,4,2][F[i]]+[0,1,2,3,3,2,1,0][R[i]]
BUD=15000
def caps(b,s):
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
    else:
     b[l]=p;d(l,h+(l,),w+(m,));b[l]=0
    b[m]=v;b[c]=p
   if not y and w:o.append((h,w,0))
  b[t]=0;d(t,(t,),());b[t]=p
 return o
def gen(b,s):
 c=caps(b,s)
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
  if p==1:e+=100+MP[i]
  elif p==2:e+=300+KP[i]
  elif p==3:e-=100+MP[31-i]
  elif p==4:e-=300+KP[31-i]
 return e
def ap(b,m,s):
 h,w,g=m;p=b[h[0]];t=[b[c] for c in w]
 for c in w:b[c]=0
 b[h[0]]=0;b[h[-1]]=2 if g and s==0 else 4 if g and s==1 else p
 return (h[0],h[-1],p,t,w)
def un(b,u):
 f,t,p,k,w=u;b[t]=0;b[f]=p
 for c,v in zip(w,k):b[c]=v
T={};C=[0];K={}
def qs(b,s,a,y):
 C[0]+=1
 if C[0]>BUD:raise TimeoutError
 v=ev(b) if s==0 else -ev(b)
 if v>=y:return y
 if v>a:a=v
 for m in caps(b,s):
  u=ap(b,m,s)
  try:r=-qs(b,1-s,-y,-a)
  except TimeoutError:un(b,u);raise
  un(b,u)
  if r>a:a=r
  if a>=y:break
 return a
def sr(b,s,d,a,y):
 C[0]+=1
 if C[0]>BUD:raise TimeoutError
 if d<=0:return qs(b,s,a,y)
 k=(tuple(b),s,d);t=T.get(k)
 if t:
  f,v=t
  if f==0:return v
  if f==1 and v>=y:return v
  if f==2 and v<=a:return v
 m=gen(b,s)
 if not m:return -100000
 def o(x):
  h,w,g=x;v=0
  if w:v+=sum(300 if b[c] in (2,4) else 100 for c in w)*10
  if g:v+=500
  return -v-K.get((h[0],h[-1]),0)
 m.sort(key=o);be=-10**9;fl=2
 for x in m:
  u=ap(b,x,s)
  try:r=-sr(b,1-s,d-1,-y,-a)
  except TimeoutError:un(b,u);raise
  un(b,u)
  if r>be:be=r
  if be>a:a=be;fl=0
  if a>=y:fl=1;K[(x[0][0],x[0][-1])]=K.get((x[0][0],x[0][-1]),0)+1;break
 T[k]=(fl,be)
 return be
def best(b,s):
 m=gen(b,s)
 if len(m)==1:return m[0]
 T.clear();K.clear()
 bm=m[0];d=1
 while d<64:
  C[0]=0
  try:
   a=-10**9;z=10**9;bv=-10**9
   m.sort(key=lambda x:(x!=bm,-sum(300 if b[c] in (2,4) else 100 for c in x[1])*10-(500 if x[2] else 0)))
   for x in m:
    u=ap(b,x,s)
    try:r=-sr(b,1-s,d-1,-z,-a)
    except TimeoutError:un(b,u);raise
    un(b,u)
    if r>bv:bv=r;bm=x
    if r>a:a=r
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
  while g["status"]=="your_move":
   t=g["position"].split();b=[0]*32
   for i,c in enumerate(t[0]):b[i]="..bBwW".index(c)
   s=0 if t[1]=="b" else 1
   mv=best(b,s);tx="".join(N[x] for x in mv[0])
   g=post("/move",{"game":g["game"],"move":tx})
if __name__=="__main__":run()
