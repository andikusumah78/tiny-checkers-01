import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r)as x:return json.load(x)
def sq(s):
 return(ord(s[1])-49)*4+(ord(s[0])-97-((ord(s[1])-49)&1))//2
def nm(i):
 r,f=i//4,(i%4)*2+(i//4&1)
 return chr(97+f)+str(r+1)
JU=[None]*5;ST=[None]*5
for k in range(5):
 JU[k]=[[]for _ in range(32)];ST[k]=[[]for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1)
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8 and(a+b)%2==0:
   j=a*4+(b-(a&1))//2
   for p in((1,2,4)if dr>0 else(3,2,4)):ST[p][i].append(j)
   c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:
    l=c*4+(d-(c&1))//2
    for p in((1,2,4)if dr>0 else(3,2,4)):JU[p][i].append((j,l))
FO=((),(3,4),(3,4),(1,2),(1,2))
def jp(b,i,p,pa,ca,o):
 f=0
 for v,l in JU[p][i]:
  if b[v]in FO[p]and not b[l]:
   f=1;q=list(b);q[i]=0;q[v]=0;q[l]=p
   if p==1 and l>27 or p==3 and l<4:o.append((pa[0],pa[1:]+(l,),ca+(v,)))
   else:jp(q,l,p,pa+(l,),ca+(v,),o)
 if not f and ca:o.append((pa[0],pa[1:],ca))
def gn(b,c):
 me=(1,2)if c==0 else(3,4);o=[]
 for i,p in enumerate(b):
  if p in me:jp(b,i,p,(i,),(),o)
 if o:
  o.sort(key=lambda m:-len(m[2]));return o
 s=[]
 for i,p in enumerate(b):
  if p in me:
   for l in ST[p][i]:
    if not b[l]:s.append((i,(l,),()))
 s.sort(key=lambda m:-m[1][-1]//4 if c==0 else m[1][-1]//4)
 return s
def ev(b,c):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+i//4*5+(4 if i<4 else 0)
  elif p==2:s+=140
  elif p==3:s-=100+(7-i//4)*5+(4 if i>27 else 0)
  elif p==4:s-=140
 return s if c==0 else -s
def ap(b,m):
 q=list(b);p=q[m[0]];q[m[0]]=0
 for v in m[2]:q[v]=0
 l=m[1][-1]
 if p==1 and l>27:p=2
 elif p==3 and l<4:p=4
 q[l]=p;return q
T={};N=[0];BUD=10000;K=[0]*64
class X(Exception):pass
def sr(b,c,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise X
 k=(bytes(b),c,d);v=T.get(k)
 if v is not None:return v
 mv=gn(b,c)
 if not mv:return-10000+pl
 if pl<64 and K[pl]in mv:mv.remove(K[pl]);mv.insert(0,K[pl])
 a0=a
 if d<=0:
  if not mv[0][2]:return ev(b,c)
  v=-10**9
  for m in mv:
   s=-sr(ap(b,m),1-c,0,-be,-a,pl+1)
   if s>v:v=s
   if v>a:a=v
   if a>=be:
    if pl<64:K[pl]=m
    return v
  if v>a0:T[k]=v
  return v
 v=-10**9
 for m in mv:
  s=-sr(ap(b,m),1-c,d-1,-be,-a,pl+1)
  if s>v:v=s
  if v>a:a=v
  if a>=be:
   if pl<64:K[pl]=m
   return v
 if v>a0:T[k]=v
 return v
def ch(b,c,ms):
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,13):
  N[0]=0;T.clear()
  try:
   a=-10**9;bb=ms[0]
   for m in ms:
    s=-sr(ap(b,m),1-c,d-1,-10**9,-a,1)
    if s>a:a=s;bb=m
   bm=bb
  except X:break
 return bm
def cv(s):
 pa=[sq(s[i:i+2])for i in range(0,len(s),2)];ca=[]
 for x,y in zip(pa,pa[1:]):
  if abs(x//4-y//4)==2:
   rx,fx=x//4,(x%4)*2+(x//4&1);ry,fy=y//4,(y%4)*2+(y//4&1)
   mr,mf=(rx+ry)//2,(fx+fy)//2
   ca.append(mr*4+(mf-(mr&1))//2)
 return(pa[0],tuple(pa[1:]),tuple(ca))
def bd(s):
 m={".":0,"b":1,"B":2,"w":3,"W":4}
 return[m[t]for t in s.split()[0]]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=bd(g["position"]);c=0 if g["position"].split()[1]=="b" else 1
  ms=[cv(x)for x in g["legal_moves"]]
  ms.sort(key=lambda m:(-len(m[2]),-(m[1][-1]//4)if c==0 else m[1][-1]//4))
  m=ch(b,c,ms)
  g=P("/move",{"game":g["game"],"move":nm(m[0])+"".join(nm(x)for x in m[1])})
  if g["status"]=="over":print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
