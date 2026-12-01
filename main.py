import json,os,sys,urllib.request as R,urllib.error as E
U=(os.environ.get("MAKEFUN_ENV_URL") or sys.exit("!")).rstrip("/")
F="abcdefgh"
N=[F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
def X(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (f+r)%2==0 else -1
S=[];J=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);a=[];b=[]
 for dr,df in D:
  a.append(X(r+dr,f+df));b.append(X(r+2*dr,f+2*df))
 S.append(tuple(a));J.append(tuple(b))
def C(b,s,p,pa,ca,ms):
 v=b[p];ds=range(4) if v in(2,4) else (0,1) if s==0 else (2,3)
 for d in ds:
  q=S[p][d];t=J[p][d]
  if q<0 or t<0 or b[t] or not b[q] or (b[q]<3)==(s==0):continue
  w=b[q];b[q]=0;b[p]=0;b[t]=v;n=len(ms)
  if (s==0 and t>=28) or (s==1 and t<4):ms.append((pa+(t,),ca+(q,)))
  else:
   C(b,s,t,pa+(t,),ca+(q,),ms)
   if len(ms)==n:ms.append((pa+(t,),ca+(q,)))
  b[q]=w;b[p]=v;b[t]=0
def G(b,s):
 ms=[]
 for p in range(32):
  v=b[p]
  if v and (v<3)==(s==0):C(b,s,p,(p,),(),ms)
 if ms:return ms
 for p in range(32):
  v=b[p]
  if not v or (v<3)!=(s==0):continue
  for d in (range(4) if v in(2,4) else (0,1) if s==0 else (2,3)):
   t=S[p][d]
   if t>=0 and not b[t]:ms.append(((p,t),()))
 return ms
W=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i>>2;c=4 if (i&3) in(1,2) else 0
 W[1][i]=100+r*7+c+(4 if r==0 else 0);W[2][i]=168+(6 if 12<=i<20 else 0)
for i in range(32):W[3][i]=-W[1][31-i];W[4][i]=-W[2][31-i]
def V(b):
 t=0
 for i,p in enumerate(b):t+=W[p][i]
 return t
def AP(b,m):
 pa,ca=m;v=b[pa[0]];b[pa[0]]=0;sv=[]
 for q in ca:sv.append(b[q]);b[q]=0
 w=2 if v==1 and pa[-1]>=28 else 4 if v==3 and pa[-1]<4 else v
 b[pa[-1]]=w;return(v,sv)
def UN(b,m,u):
 pa,ca=m;v,sv=u;b[pa[-1]]=0;b[pa[0]]=v
 for q,x in zip(ca,sv):b[q]=x
T={};H=[0]*1024;CNT=[0];LIM=30000
class A(Exception):pass
def O(b,ms,tm):
 if len(ms)<2:return ms
 def k(m):
  pa,ca=m;v=0
  for q in ca:v+=100 if b[q] in(1,3) else 170
  if (b[pa[0]]==1 and pa[-1]>=28) or (b[pa[0]]==3 and pa[-1]<4):v+=60
  return v*16+H[pa[0]*32+pa[-1]]+(99999 if m==tm else 0)
 return sorted(ms,key=k,reverse=True)
def Q(b,s,a,be):
 CNT[0]+=1
 if CNT[0]>LIM:raise A
 v=V(b) if s==0 else -V(b)
 if v>=be:return v
 if v>a:a=v
 ms=[]
 for p in range(32):
  x=b[p]
  if x and (x<3)==(s==0):C(b,s,p,(p,),(),ms)
 if not ms:return v
 for m in O(b,ms,None):
  u=AP(b,m);w=-Q(b,1-s,-be,-a);UN(b,m,u)
  if w>=be:return w
  if w>a:a=w
 return a
def Sr(b,s,d,a,be,pl):
 CNT[0]+=1
 if CNT[0]>LIM:raise A
 k=(bytes(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=G(b,s)
 if not ms:return-9999+pl
 if d<=0:return Q(b,s,a,be)
 tm=e[3] if e else None
 bs=-99999;bm=None;al=a
 for m in O(b,ms,tm):
  u=AP(b,m);w=-Sr(b,1-s,d-1,-be,-al,pl+1);UN(b,m,u)
  if w>bs:bs=w;bm=m
  if w>al:al=w
  if al>=be:
   H[m[0][0]*32+m[0][-1]]+=d*d;break
 T[k]=(d,0 if bs<be and bs> a else 1 if bs>=be else 2,bs,bm)
 return bs
def Rt(b,s,ms):
 if len(ms)==1:return ms[0]
 CNT[0]=0;best=ms[0];tm=None
 for d in range(1,12):
  try:
   a=-99999;cur=None
   for m in O(b,ms,tm):
    u=AP(b,m);w=-Sr(b,1-s,d-1,-99999,-a,1);UN(b,m,u)
    if w>a:a=w;cur=m
   best=cur;tm=cur
  except A:break
 return best
def P(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except E.HTTPError as x:return{"_e":x.code}
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"].split();b=[0]*32
  for i,ch in enumerate(ps[0]):b[i]=".bBwW".index(ch)
  s=0 if ps[1]=="b" else 1;lg=g["legal_moves"]
  try:
   mv=Rt(b,s,G(b,s));st="".join(N[x] for x in mv[0])
   if st not in lg:raise ValueError(st)
  except Exception as ex:
   print("fallback",ex,file=sys.stderr);st=lg[0]
  h=P("/move",{"game":g["game"],"move":st})
  if "_e" in h:h=P("/move",{"game":g["game"],"move":lg[0]})
  g=h
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
