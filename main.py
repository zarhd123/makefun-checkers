import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
bc=int.bit_count;bl=int.bit_length
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
NM="a1 c1 e1 g1 b2 d2 f2 h2 a3 c3 e3 g3 b4 d4 f4 h4 a5 c5 e5 g5 b6 d6 f6 h6 a7 c7 e7 g7 b8 d8 f8 h8".split()
SQ={n:i for i,n in enumerate(NM)}
KV=150;ND=12000;MA=100000;CL=1<<20;DR=((0,1),(2,3),(0,1,2,3))
class G:
 def __init__(s):
  s.tt={};s.kl=[0]*256;s.kc=[0]*256;s.hi=[0]*2048
  s.mv=[[0]*256 for _ in range(129)];s.cp=[r[:] for r in s.mv]
  s.st=[];s.nd=0;s.lm=0;s.ab=False;s.p0=0
 def ev(s):
  B=s.B;W=s.W;K=s.K;m=0;p=0;w=B
  while w:
   l=w&-w;q=bl(l)-1;w^=l
   if K>>q&1:m+=KV;p+=KP[q]
   else:m+=100;p+=MP[q]
  w=W
  while w:
   l=w&-w;q=bl(l)-1;w^=l;t=31-q
   if K>>q&1:m-=KV;p-=KP[t]
   else:m-=100;p-=MP[t]
  c=bc(B)+bc(W)
  return m+p+int(m*(24-c)/96)
 def gn(s,pl):
  sd=s.sd;us=s.B if sd==0 else s.W;th=s.W if sd==0 else s.B;K=s.K;oc=us|th
  cr=7 if sd==0 else 0;M=s.mv[pl];Cp=s.cp[pl];n=0
  def jp(q,kg,pa,cp,o2,t2):
   nonlocal n
   Jr=J[q];Sr=S[q];an=False
   for d in DR[2 if kg else sd]:
    l=Jr[d]
    if l>=0 and not o2>>l&1:
     m2=Sr[d]
     if t2>>m2&1:
      an=True;cc=cp|1<<m2;p2=pa|l<<5*bc(cc)
      if not kg and (l>>2)==cr:M[n]=p2;Cp[n]=cc;n+=1
      else:jp(l,kg,p2,cc,o2&~(1<<m2),t2&~(1<<m2))
   if not an and cp:M[n]=pa;Cp[n]=cp;n+=1
  w=us
  while w:
   l=w&-w;q=bl(l)-1;w^=l
   jp(q,K>>q&1,q,0,oc&~(1<<q),th)
  if n:return n
  w=us
  while w:
   l=w&-w;q=bl(l)-1;w^=l;kg=K>>q&1;Sr=S[q]
   for d in DR[2 if kg else sd]:
    t=Sr[d]
    if t>=0 and not oc>>t&1:M[n]=q|t<<5;Cp[n]=0;n+=1
  return n
 def mk(s,p,c):
  s.st.append((s.B,s.W,s.K,s.sd,s.qu))
  f=p&31;j=bc(c) or 1;t=p>>5*j&31;wk=s.K>>f&1
  nk=wk or (t>>2)==(7 if s.sd==0 else 0)
  if s.sd==0:s.B=s.B^(1<<f)|(1<<t);s.W&=~c
  else:s.W=s.W^(1<<f)|(1<<t);s.B&=~c
  K=s.K&~c
  if wk:K^=(1<<f)|(1<<t)
  elif nk:K|=1<<t
  s.K=K;s.qu=0 if c else s.qu+1;s.sd^=1
 def um(s):s.B,s.W,s.K,s.sd,s.qu=s.st.pop()
 def nm(s,d,a,b,pl):
  s.nd+=1
  if s.lm and s.nd>s.lm:s.ab=True;return 0
  if s.qu>=40:return 0
  n=s.gn(pl)
  if n==0:return -MA+pl
  if s.p0+pl>=400:return 0
  if pl>=128 or d<=0 and not s.cp[pl][0]:
   e=s.ev();return e if s.sd==0 else -e
  if d<0:d=0
  cl=400-s.p0-pl;k=cl<<103 if cl<129 else 0
  key=s.B|s.W<<32|s.K<<64|s.sd<<96|s.qu<<97|k
  ttm=-1;ttc=0;tt=s.tt.get(key)
  if tt:
   ttm=tt[3];ttc=tt[4]
   if tt[0]>=d:
    v=tt[2]
    if v>MA-128:v-=pl
    elif v<-MA+128:v+=pl
    fl=tt[1]
    if fl==1 or fl==2 and v>=b or fl==3 and v<=a:return v
  M=s.mv[pl];Cc=s.cp[pl];K=s.K;sd=s.sd;cr=7 if sd==0 else 0;ks=[]
  for i in range(n):
   p=M[i];c=Cc[i]
   if p==ttm and c==ttc:ks.append(6*CL)
   elif c:
    j=bc(c);t=p>>5*j&31
    ks.append(5*CL+(j*4+bc(c&K))*2+(1 if (t>>2)==cr else 0))
   elif (p>>5&31)>>2==cr:ks.append(4*CL)
   elif p==s.kl[pl*2] and c==s.kc[pl*2]:ks.append(3*CL+1)
   elif p==s.kl[pl*2+1] and c==s.kc[pl*2+1]:ks.append(3*CL)
   else:ks.append(min(s.hi[sd*1024+(p&1023)],CL-1))
  best=-MA-1;bm=M[0];bc2=Cc[0];a0=a
  for _,p,c in sorted(zip(ks,M[:n],Cc[:n]),reverse=True):
   s.mk(p,c);v=-s.nm(d-1,-b,-a,pl+1);s.um()
   if s.ab:return 0
   if v>best:best=v;bm=p;bc2=c
   if v>a:a=v
   if a>=b:
    if c==0 and (p>>5&31)>>2!=cr:
     if not(s.kl[pl*2]==p and s.kc[pl*2]==0):
      s.kl[pl*2+1]=s.kl[pl*2];s.kc[pl*2+1]=s.kc[pl*2];s.kl[pl*2]=p;s.kc[pl*2]=0
     s.hi[sd*1024+(p&1023)]+=d*d+1
    break
  if len(s.tt)>200000:s.tt.clear()
  v=best
  if v>MA-128:v+=pl
  elif v<-MA+128:v-=pl
  s.tt[key]=(d,1 if best>a0 and best<b else 2 if best>=b else 3,v,bm,bc2)
  return best
 def rt(s,ms):
  if len(ms)==1:return ms[0]
  o=[(0,p,c) for p,c in ms];s.nd=0;s.ab=False;best=o[0]
  pc=bc(s.B)+bc(s.W);nb=ND*2 if pc<13 else ND
  for d in range(1,65):
   s.lm=0 if d==1 else nb;a=-MA-1
   for i in range(len(o)):
    _,p,c=o[i];s.mk(p,c);v=-s.nm(d-1,-MA-1,-a,1);s.um()
    if s.ab:break
    o[i]=(v,p,c)
    if v>a:a=v
   if s.ab:break
   o.sort(reverse=True);best=o[0]
   if best[0]>=MA-128:break
  return best[1],best[2]
def parse(t):
 f=t.split();b=f[0];B=W=K=0
 for i,ch in enumerate(b):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if f[1]=='b' else 1,int(f[2])
def mparse(mv):
 q=[SQ[mv[i:i+2]] for i in range(0,len(mv),2)];p=0
 for i,x in enumerate(q):p|=x<<5*i
 c=0
 for a,b in zip(q,q[1:]):
  if abs((b>>2)-(a>>2))==2:
   ra=a>>2;fa=(a&3)*2+(ra&1);rb=b>>2;fb=(b&3)*2+(rb&1)
   c|=1<<((ra+rb)//2*4+((fa+fb)//2>>1))
 return p,c
def mstr(p,c):
 n=bc(c)+1 if c else 2
 return ''.join(NM[p>>5*i&31] for i in range(n))
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 for _ in range(2):
  try:
   with R.urlopen(q,timeout=60) as x:return json.load(x)
  except E.HTTPError as e:sys.exit(f"{p} {e.code}")
  except Exception:pass
 sys.exit("env")
def main():
 e=G()
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   B,W,K,sd,qu=parse(g["position"]);e.B,e.W,e.K,e.sd,e.qu=B,W,K,sd,qu;e.p0=g["plies"]
   p,c=e.rt([mparse(x) for x in g["legal_moves"]]);mv=mstr(p,c)
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
main()
