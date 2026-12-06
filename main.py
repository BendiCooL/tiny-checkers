import os,json,http.client as H,urllib.parse as U
NM=['']*32;NB=[[] for _ in range(32)]
for i in range(32):
 r=i>>2;k=i&3;f=2*k+(1 if r&1 else 0);NM[i]='abcdefgh'[f]+str(r+1)
 for df,dr in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=f+df,r+dr
  if 0<=a<8 and 0<=b<8 and not (a+b)&1:
   j=b*4+((a-(1 if b&1 else 0))//2);c,d=f+2*df,r+2*dr;e=-1
   if 0<=c<8 and 0<=d<8 and not (c+d)&1:e=d*4+((c-(1 if d&1 else 0))//2)
   NB[i].append((j,e,dr))
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def caps(B,s,i,p,w,o):
 f=False;t=B[i]
 for j,k,dr in NB[i]:
  if k>=0 and B[j]*s<0 and B[k]==0 and (abs(t)==2 or dr==s):
   f=True;q=B[j];B[j]=0;B[i]=0;B[k]=t
   if abs(t)==1 and (k>=28 if s>0 else k<4):o.append((p+(k,),w+(j,)))
   else:caps(B,s,k,p+(k,),w+(j,),o)
   B[i]=t;B[k]=0;B[j]=q
 if not f and len(p)>1:o.append((p,w))
def gen(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:caps(B,s,i,(i,),(),o)
 if o:return o
 for i,p in enumerate(B):
  if p*s>0:
   for j,k,dr in NB[i]:
    if B[j]==0 and (abs(p)==2 or dr==s):o.append(((i,j),()))
 return o
def do(B,m,s):
 p,w=m;t=B[p[0]];B[p[0]]=0;c=[]
 for j in w:c.append(B[j]);B[j]=0
 n=abs(t)==1 and (p[-1]>=28 if s>0 else p[-1]<4)
 B[p[-1]]=2*s if n else t
 return (p[0],t,p[-1],w,c,n)
def un(B,u):
 a,t,b,w,c,n=u;B[b]=0
 for j,q in zip(w,c):B[j]=q
 B[a]=t
def ev(B):
 t=0
 for i,p in enumerate(B):
  if p:
   a=abs(p);v=100 if a==1 else 300
   if a==1:
    r=i>>2;v+=r*6 if p>0 else (7-r)*6
    if (p>0 and r==0) or (p<0 and r==7):v+=10
    f=2*(i&3)+(r&1)
    if 2<=f<=5:v+=4
   t+=v if p>0 else -v
 return t
class A(Exception):pass
ND=[0];BG=20000;TT={};HH={}
def sr(B,s,d,a,b,pl):
 ND[0]+=1
 if ND[0]>BG:raise A
 K=(tuple(B),s);e=TT.get(K)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gen(B,s)
 if not ms:return -99999+pl
 cp=len(ms[0][1])>0
 if d<=0 and not cp:return s*ev(B)
 tm=e[3] if e else None
 ms.sort(key=lambda m:(20000 if m==tm else 0)+(10000+sum(abs(B[j]) for j in m[1])*10 if m[1] else (HH.get((m[0][0],m[0][-1]),0)+(5000 if abs(B[m[0][0]])==1 and (m[0][-1]>=28 if s>0 else m[0][-1]<4) else 0))),reverse=True)
 ao=a;bs=-10**9;bm=None
 for m in ms:
  u=do(B,m,s)
  try:v=-sr(B,-s,d-1,-b,-a,pl+1)
  finally:un(B,u)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=b:
   if not m[1]:HH[(m[0][0],m[0][-1])]=HH.get((m[0][0],m[0][-1]),0)+d*d
   break
 fl=1 if a>=b else (2 if bs<=ao else 0)
 if len(TT)>150000:TT.clear()
 TT[K]=(d,fl,bs,bm)
 return bs
def think(B,s,ms):
 ND[0]=0;TT.clear();HH.clear();bs=ms[0]
 try:
  for d in range(1,64):
   bv=-10**9
   for m in ms:
    u=do(B,m,s)
    try:v=-sr(B,-s,d-1,-10**9,10**9,1)
    finally:un(B,u)
    if v>bv:bv=v;bs=m
   ms.sort(key=lambda m:0 if m==bs else 1)
 except A:pass
 return bs
u=U.urlparse(os.environ['MAKEFUN_ENV_URL'])
C=H.HTTPConnection(u.hostname,u.port or 80,timeout=30)
def post(p,o):
 global C
 try:
  C.request('POST',p,json.dumps(o),{'Content-Type':'application/json'});r=C.getresponse();return r.status,json.loads(r.read())
 except Exception:
  C=H.HTTPConnection(u.hostname,u.port or 80,timeout=30)
  C.request('POST',p,json.dumps(o),{'Content-Type':'application/json'});r=C.getresponse();return r.status,json.loads(r.read())
while True:
 st,g=post('/game',{})
 if st!=200 or g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 B=[M[c] for c in g['position'][:32]]
 s=1 if g['colour']=='black' else -1
 ms=gen(B,s);mv=None
 if ms:mv=ms[0] if len(ms)==1 else think(B,s,ms)
 if mv is None:
  lm=g.get('legal_moves') or []
  if not lm:break
  mv=lm[0]
  st2,r=post('/move',{'game':g['game'],'move':mv})
  continue
 mv=''.join(NM[x] for x in mv[0])
 st2,r=post('/move',{'game':g['game'],'move':mv})
 if st2!=200:
  for lm in g.get('legal_moves') or []:
   st2,r=post('/move',{'game':g['game'],'move':lm})
   if st2==200:break
