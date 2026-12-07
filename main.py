import os,json,urllib.request as U
R=[i//4 for i in range(32)]
C=[i%4*2+(i//4&1) for i in range(32)]
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
K=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,c=R[i],C[i]
 for d,(a,b) in enumerate(D):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   S[i][d]=x*4+y//2
   x2,y2=r+2*a,c+2*b
   if 0<=x2<8 and 0<=y2<8:J[i][d]=x2*4+y2//2;K[i][d]=x*4+y//2
def G(b,s,i,p,t,o):
 f=0
 for d in (0,1,2,3) if abs(p)==2 else (2,3) if p>0 else (0,1):
  j=K[i][d];l=J[i][d]
  if l>=0:
   q=b[j]
   if q and (q>0)!=(s>0) and not b[l]:
    f=1;b[i]=0;b[l]=p;b[j]=0
    if (p==1 and R[l]==7) or (p==-1 and R[l]==0):o.append(tuple(t+[l]))
    else:G(b,s,l,p,t+[l],o)
    b[i]=p;b[l]=0;b[j]=q
 if not f and len(t)>1:o.append(tuple(t))
def M(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s>0):G(b,s,i,p,[i],o)
 if o:return o
 m=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s>0):
   for d in (0,1,2,3) if abs(p)==2 else (2,3) if p>0 else (0,1):
    l=S[i][d]
    if l>=0 and not b[l]:m.append((i,l))
 return m
def A(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(R[a]-R[c])==2:n[(R[a]+R[c])//2*4+(C[a]+C[c])//4]=0
 e=m[-1];n[e]=2 if p==1 and R[e]==7 else -2 if p==-1 and R[e]==0 else p
 return n
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p:
   r=R[i];t=4-abs(C[i]-3)
   if p==1:v+=100+r*8+t+(8 if r==0 else 0)+(20 if r==6 else 0)
   elif p==-1:v-=100+(7-r)*8+t+(8 if r==7 else 0)+(20 if r==1 else 0)
   elif p==2:v+=180+t*2
   else:v-=180+t*2
 return v if s>0 else -v
N=[0];L=[30000];T={}
def Q(b,s,a,z):
 N[0]+=1
 if N[0]>L[0]:raise TimeoutError
 e=E(b,s)
 if e>=z:return z
 if e>a:a=e
 o=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s>0):G(b,s,i,p,[i],o)
 if not o:return a
 o.sort(key=lambda m:-len(m))
 for m in o:
  x=-Q(A(b,m),-s,-z,-a)
  if x>=z:return z
  if x>a:a=x
 return a
def H(b,s,d,a,z,y=0):
 N[0]+=1
 if N[0]>L[0]:raise TimeoutError
 if d==0:return Q(b,s,a,z)
 k=(bytes([x+2 for x in b]),s,d);t=T.get(k)
 if t:
  c,f,g=t
  if f==0:return c
  if f==1 and c>a:a=c
  if f==2 and c<z:z=c
  if a>=z:return c
 v=M(b,s)
 if not v:return -10000+y
 if t and t[2] in v:v.remove(t[2]);v=[t[2]]+v
 else:v.sort(key=lambda m:(-len(m),-(1 if (b[m[0]]==1 and R[m[-1]]==7) or (b[m[0]]==-1 and R[m[-1]]==0) else 0)))
 w=-10**9;g=v[0];x=a
 for m in v:
  c=-H(A(b,m),-s,d-1,-z,-x,y+1)
  if c>w:w=c;g=m
  if c>x:x=c
  if x>=z:break
 T[k]=(w,2 if w<=a else 1 if w>=z else 0,g)
 return w
def B(b,s):
 N[0]=0;T.clear();L[0]=50000 if sum(1 for x in b if x)<=12 else 30000
 v=M(b,s)
 if not v:return None
 if len(v)==1:return v[0]
 w=v[0]
 for d in (2,4,6,8,10,12,14):
  try:
   o=[w]+[m for m in v if m!=w];u=None;e=-10**9;x=-10**9
   for m in o:
    c=-H(A(b,m),-s,d-1,-10**9,-x,1)
    if c>e:e=c;u=m
    if c>x:x=c
   w=u
  except TimeoutError:break
  if abs(e)>9000:break
 return w
def P(u,d):
 q=U.Request(u,json.dumps(d).encode(),{'Content-Type':'application/json'},method='POST')
 with U.urlopen(q) as r:return json.load(r)
def F(m):return ''.join(chr(97+C[i])+str(R[i]+1) for i in m)
def main():
 u=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
 if not u:return
 while 1:
  g=P(u+'/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   p=g['position'].split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2};b=[mp[ch] for ch in p[0]];s=1 if p[1]=='b' else -1
   m=B(b,s)
   if not m:
    P(u+'/resign',{'game':g['game']});break
   try:g=P(u+'/move',{'game':g['game'],'move':F(m)})
   except Exception:
    ok=0
    for mv in g.get('legal_moves') or []:
     if mv!=F(m):
      try:g=P(u+'/move',{'game':g['game'],'move':mv});ok=1;break
      except Exception:pass
    if not ok:
     try:P(u+'/resign',{'game':g['game']})
     except Exception:pass
     break
if __name__=='__main__':main()
