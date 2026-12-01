import json as J,os,sys,urllib.request as R
bc=int.bit_count;bl=int.bit_length
S=[[(lambda x,y:x*4+y//2 if 0<=x<8>y>=0 else -1)((q>>2)+1-d//2*2,(q&3)*2+(q>>2&1)+d%2*2-1)for d in range(4)]for q in range(32)]
V=b'!*&*"""!#\'\'$&))%(,,)-00,1222"""!'
T=b'"(+%(.+%(.1+.41++14.+1.(%+.(%+("'
A=[chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in range(32)]
MA=8192;CL=1<<8;D=((0,1),(2,3),range(4))
tt={};kk=[0]*512;hi=[0]*2048
mv=[[0]*256 for _ in[0]*129];cp=[r[:]for r in mv]
st=[];nd=lm=ab=p0=0
def ev():
 m=p=0
 for u,g in((B,1),(W,-1)):
  w=u
  while w:
   l=w&-w;q=bl(l)-1;w^=l;t=q^31*(g<0);k=K>>q&1;m+=g*(100+50*k);p+=g*((T[t]-40)if k else(V[t]-34))
 return m+p+int(m*(24-bc(B|W))/96)
def gn(pl):
 us,th=[(B,W),(W,B)][sd];oc=B|W
 cr=7-7*sd;M=mv[pl];Cp=cp[pl];n=0
 def jp(q,kg,pa,cp,o2,t2):
  nonlocal n
  an=False
  for d in D[2*kg or sd]:
   l=S[S[q][d]][d]if~S[q][d]else -1
   if l>=0 and not o2>>l&1:
    m2=S[q][d]
    if t2>>m2&1:
     an=True;cc=cp|1<<m2;p2=pa|l<<5*bc(cc)
     if not kg and l>>2==cr:M[n]=p2;Cp[n]=cc;n+=1
     else:jp(l,kg,p2,cc,o2^(1<<m2),t2^(1<<m2))
  if not an and cp:M[n]=pa;Cp[n]=cp;n+=1
 w=us
 while w:
  l=w&-w;q=bl(l)-1;w^=l
  jp(q,K>>q&1,q,0,oc^(1<<q),th)
 if n:return n
 w=us
 while w:
  l=w&-w;q=bl(l)-1;w^=l
  for d in D[2*(K>>q&1)or sd]:
   t=S[q][d]
   if t>=0 and not oc>>t&1:M[n]=q|t<<5;Cp[n]=0;n+=1
 return n
def mk(p,c):
 global B,W,K,sd,qu
 st.append((B,W,K,sd,qu))
 f=p&31;j=bc(c)or 1;t=p>>5*j&31;wk=K>>f&1
 nk=wk or t>>2==7-7*sd
 if not sd:B^=1<<f|1<<t;W&=~c
 else:W^=1<<f|1<<t;B&=~c
 K&=~c
 if wk:K^=1<<f|1<<t
 elif nk:K|=1<<t
 qu=(qu+1)*(not c);sd^=1
def um():
 global B,W,K,sd,qu
 B,W,K,sd,qu=st.pop()
def nm(d,a,b,pl):
 global nd,ab
 nd+=1
 if 0<lm<nd:ab=True;return 0
 if qu>39:return 0
 n=gn(pl)
 if n==0:return -MA+pl
 r=400-p0-pl
 if r<1:return 0
 if pl>127 or d<1 and not cp[pl][0]:
  return ev()*(1-2*sd)
 d=max(d,0)
 key=(B,W,K,sd,qu,r*(r<129))
 e=tt.get(key,(0,)*5)
 if e[0]>=d:
  v=e[2]-pl*(e[2]>8064)+pl*(e[2]<-8064)
  f=e[1]
  if f==1 or f==2 and v>=b or f==3 and v<=a:return v
 M=mv[pl];Cc=cp[pl];cr=7-7*sd;ks=[];A=ks.append;x=pl*4;H=kk
 for p,c in zip(M[:n],Cc[:n]):
  if p==e[3] and c==e[4]:A(6*CL)
  elif c:
   j=bc(c);t=p>>5*j&31
   A(5*CL+(j*4+bc(c&K))*2+(t>>2==cr))
  elif p>>7&7==cr:A(4*CL)
  elif(p,c)==(H[x],H[x+1]):A(3*CL+1)
  elif(p,c)==(H[x+2],H[x+3]):A(3*CL)
  else:A(min(hi[sd<<10|p&1023],CL-1))
 B2=-MA-1;a0=a
 for _,p,c in sorted(zip(ks,M,Cc),reverse=True):
  mk(p,c);v=-nm(d-1,-b,-a,pl+1);um()
  if ab:return 0
  if v>B2:B2=v;bm=p;D2=c
  a=max(a,v)
  if a>=b:
   if c==0 and p>>7&7!=cr:
    if(H[x],H[x+1])!=(p,0):
     H[x+2],H[x+3],H[x],H[x+1]=H[x],H[x+1],p,0
    hi[sd<<10|p&1023]+=d*d+1
   break
 if len(tt)>2e5:tt.clear()
 v=B2+pl*(B2>8064)-pl*(B2<-8064)
 tt[key]=(d,3-(B2>a0)*2+(B2>=b),v,bm,D2)
 return B2
def rt(ms):
 global nd,ab,lm
 if len(ms)==1:return ms[0]
 o=[(0,p,c)for p,c in ms];nd=0;ab=0
 pc=bc(B|W);nb=12000<<(pc<13)
 for d in range(1,65):
  lm=nb*(d>1);a=-MA-1
  for i,(_,p,c) in enumerate(o):
   mk(p,c);v=-nm(d-1,-MA-1,-a,1);um()
   if ab:break
   o[i]=(v,p,c)
   a=max(a,v)
  if ab:break
  o.sort(reverse=True)
  if o[0][0]>=8064:break
 return o[0][1],o[0][2]
def mparse(mv):
 q=[A.index(mv[i:i+2])for i in range(0,len(mv),2)];p=0
 for i,x in enumerate(q):p|=x<<5*i
 c=0
 for a,b in zip(q,q[1:]):
  if(b>>2)-(a>>2)in(2,-2):
   ra=a>>2;fa=(a&3)*2+ra%2;rb=b>>2;fb=(b&3)*2+rb%2
   c|=1<<((ra+rb)//2*4+(fa+fb)//4)
 return p,c
def post(p,b):
 q=R.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=J.dumps(b).encode())
 try:
  with R.urlopen(q)as x:return J.load(x)
 except Exception:sys.exit("env")
def main():
 global B,W,K,sd,qu,p0
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=f[0];B=W=K=0
   for i,ch in enumerate(b):
    if ch in'bB':B|=1<<i
    elif ch in'wW':W|=1<<i
    if ch in'BW':K|=1<<i
   sd=f[1]!='b';qu=int(f[2]);p0=g["plies"]
   L=g["legal_moves"];p,c=rt(list(map(mparse,L)));mv=''.join(A[p>>5*i&31]for i in range((bc(c)or 1)+1))
   if mv not in L:mv=L[0]
   g=post("/move",dict(game=g["game"],move=mv))
main()
