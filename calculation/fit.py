from sato_data import *
import math
def ols(X,y):
    n=len(X[0]);A=[[sum(r[i]*r[j] for r in X) for j in range(n)]+[sum(r[i]*t for r,t in zip(X,y))] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(A[k][i]));A[i],A[p]=A[p],A[i]
        for k in range(n):
            if k!=i:
                f=A[k][i]/A[i][i];A[k]=[a-f*b for a,b in zip(A[k],A[i])]
    return [A[i][n]/A[i][i] for i in range(n)]
def data(keys,lo,hi):
    o=[]
    for k in keys:
        W,p,r=S[k]
        for v,dt,dm,do,dw,df,ds in r:
            F=v/math.sqrt(G*LC)
            if df is not None and lo<=F<=hi:o.append((F,p/LC,(dt-df)/W,k))
    return o
M={'cubic':lambda F,l:[1,F,F*F,F**3],
'quad':lambda F,l:[1,F,F*F],
'quart':lambda F,l:[1,F,F*F,F**3,F**4],
'a+F2/l':lambda F,l:[1,F*F/l],
'a+F2/l+F-2':lambda F,l:[1,F*F/l,1/F**2],
'a+F2/l+l/F2':lambda F,l:[1,F*F/l,l/F**2],
'F,F2/l,l/F2,F':lambda F,l:[1,F*F/l,l/F**2,F],
'1,F2/l,l':lambda F,l:[1,F*F/l,l],
'1,F2/l,l,l/F':lambda F,l:[1,F*F/l,l,l/F],
'1,F2,F2/l,l/F2':lambda F,l:[1,F*F,F*F/l,l/F**2],
}
if __name__=='__main__':
  for keys in (['A.1','A.2','A.3','A.4'],['A.2','A.3','A.4'],['A.3','A.4']):
   for lo in (.3,.48):
    d=data(keys,lo,2);y=[t[2] for t in d];m=sum(y)/len(y)
    print(keys,lo,len(d))
    for nme,f in M.items():
      X=[f(a,b) for a,b,_,_ in d]
      try:
        b=ols(X,y);e=[t-sum(p*q for p,q in zip(b,x)) for x,t in zip(X,y)]
        st=sum((t-m)**2 for t in y);r2=1-sum(i*i for i in e)/st
        pr=0
        for i in range(len(X)):
            bb=ols(X[:i]+X[i+1:],y[:i]+y[i+1:]);pr+=(y[i]-sum(p*q for p,q in zip(bb,X[i])))**2
        P=[sum(p*q for p,q in zip(b,f(F,30.5)))*860*9.81 for F in(.4213,.8426,1.264,1.685)]
        print('  %-16s R2 %.3f Q2 %.3f MAPE %.1f'%(nme,r2,1-pr/st,100*sum(abs(i/t) for i,t in zip(e,y))/len(y)),[round(q) for q in P])
      except ZeroDivisionError:print(nme,'sing')
