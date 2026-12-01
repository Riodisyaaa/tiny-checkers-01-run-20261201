import os,json,urllib.request
U=os.environ['MAKEFUN_ENV_URL']
N=20000
TT={};K={}
ND=[0]
PM=(0,0,0,0,2,2,2,2,4,4,4,4,6,6,6,6,8,8,8,8,10,10,10,10,14,14,14,14,20,20,20,20)
PK=(0,0,0,0,1,1,1,1,2,2,2,2,4,4,4,4,4,4,4,4,2,2,2,2,1,1,1,1,0,0,0,0)
A=[];B=[]
for s in range(32):
 r=s>>2;f=s%4*2+r%2;A.append([]);B.append([])
 for x,y in((1,1),(1,-1),(-1,1),(-1,-1)):
  t=-1;u=-1
  if 0<=r+x<8 and 0<=f+y<8:t=(r+x)*4+(f+y)//2
  if 0<=r+2*x<8 and 0<=f+2*y<8:u=(r+2*x)*4+(f+2*y)//2
  A[s].append(t);B[s].append(u)
class E(Exception):pass
def j(b,s,p,h,k,m):
 c=(p-1)//2
 for d in((0,1) if p&1 and c==0 else (2,3) if p&1 else (0,1,2,3)):
  t=A[s][d];u=B[s][d]
  if t>=0 and b[t] and (b[t]-1)//2!=c and u>=0 and not b[u]:
   q=bytearray(b);q[t]=0;q[s]=0;q[u]=p
   if p&1 and(p==1 and u>27 or p==3 and u<4):
    q[u]=p+1;m.append((h+(u,),k+(t,)))
   else:
    n=len(m);j(bytes(q),u,p,h+(u,),k+(t,),m)
    if len(m)==n:m.append((h+(u,),k+(t,)))
def gen(b,c):
 m=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==c:j(b,s,p,(s,),(),m)
 if m:return m
 for s,p in enumerate(b):
  if p and(p-1)//2==c:
   for d in((0,1) if p&1 and c==0 else (2,3) if p&1 else (0,1,2,3)):
    t=A[s][d]
    if t>=0 and not b[t]:m.append(((s,t),()))
 return m
def app(b,m):
 q=bytearray(b);p=q[m[0][0]]
 for x in m[1]:q[x]=0
 q[m[0][0]]=0;u=m[0][-1]
 if p&1 and(p==1 and u>27 or p==3 and u<4):p+=1
 q[u]=p
 return bytes(q)
def ev(b,c):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i]
  elif p==2:s+=175+PK[i]
  elif p==3:s-=100+PM[31-i]
  elif p==4:s-=175+PK[31-i]
 return s if c==0 else -s
def ok(m,b,e,y):
 p=b[m[0][0]];u=m[0][-1]
 return ((m==e[3]) if e else 0,sum(175-(b[x]&1)*75 for x in m[1])+(300 if p&1 and(p==1 and u>27 or p==3 and u<4) else 0),K.get(y)==m)
def qs(b,c,a,be):
 ND[0]+=1
 if ND[0]>N:raise E
 ms=gen(b,c)
 if not ms:return -9999
 s=ev(b,c)
 if s>=be:return be
 if s>a:a=s
 ms.sort(key=lambda m:sum(175-(b[x]&1)*75 for x in m[1]),reverse=True)
 for m in ms:
  if not m[1]:continue
  v=-qs(app(b,m),1-c,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,c,d,a,be,y):
 ND[0]+=1
 if ND[0]>N:raise E
 if d<1:return qs(b,c,a,be)
 e=TT.get((b,c))
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,c)
 if not ms:return -9999+y
 ms.sort(key=lambda m:ok(m,b,e,y),reverse=True)
 bv=-99999;bm=ms[0];ao=a
 for m in ms:
  v=-sr(app(b,m),1-c,d-1,-be,-a,y+1)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=be:
   K[y]=m
   if len(TT)>150000:TT.clear()
   TT[(b,c)]=(d,bv,1,bm);return bv
 if len(TT)>150000:TT.clear()
 TT[(b,c)]=(d,bv,0 if bv>ao else 2,bm)
 return bv
def root(b,c,ms):
 ND[0]=0;bm=ms[0]
 try:
  for d in range(1,40):
   a=-99999;bv=-99999
   ms.sort(key=lambda m:ok(m,b,(0,0,0,bm),0),reverse=True)
   for m in ms:
    v=-sr(app(b,m),1-c,d-1,-99999,-a,1)
    if v>bv:bv=v;bm=m
    if bv>a:a=bv
 except E:pass
 return bm
def call(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=30) as r:return json.load(r)
def nm(m):
 return ''.join(chr(97+(x&3)*2+((x>>2)&1))+str((x>>2)+1) for x in m[0])
M={'.':0,'b':1,'B':2,'w':3,'W':4}
def main():
 while 1:
  g=call('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   lm=g.get('legal_moves') or []
   if len(lm)==1:mv=lm[0]
   else:
    s=g['position'];b=bytes(M[ch] for ch in s[:32]);c=0 if s[33]=='b' else 1
    ms=gen(b,c)
    mv=nm(root(b,c,ms)) if len(ms)>1 else nm(ms[0])
    if mv not in lm:mv=lm[0]
   try:g=call('/move',{'game':g['game'],'move':mv})
   except Exception:
    try:g=call('/move',{'game':g['game'],'move':lm[0]})
    except Exception:g=call('/game',{})
if __name__=='__main__':main()
