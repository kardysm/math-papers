import sys
from model163 import r_exact
N0=int(sys.argv[1]) if len(sys.argv)>1 else 40
R={}
def r(s,t):
    if s>t: s,t=t,s
    if (s,t) not in R: R[s,t]=r_exact(s,t)
    return R[s,t]
print("small model values:", {(s,t):r(s,t) for s in range(3,6) for t in range(s,8)})
v=[]
for s1 in range(1,N0):
  for s2 in range(1,N0):
    if s1*s2+1>N0: break
    for t1 in range(1,N0):
      for t2 in range(1,N0):
        if t1*t2+1>N0: break
        if r(s1*s2+1,t1*t2+1)-1 < (r(s1+1,t1+1)-1)*(r(s2+1,t2+1)-1): v.append(('X1',s1,s2,t1,t2))
for k in range(3,N0+1):
  for p in range(2,N0+1):
    for q in range(p,N0+1):
      if p+q-1>N0: break
      if r(k,p+q-1) < r(k,p)+r(k,q)+k-3: v.append(('X2xx',k,p,q))
for k in range(3,N0+1):
  for l in range(3,N0+1):
    if r(k,l) < r(k,l-1)+2*k-3: v.append(('X3',k,l))
for k in range(2,(N0+1)//2+1):
  for l in range(5,N0+1):
    if r(2*k-1,l) < 4*r(k,l-1)-3: v.append(('X4',k,l))
for x in v: print(x)
