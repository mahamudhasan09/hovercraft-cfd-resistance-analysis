"""All design calculations for the passenger hovercraft thesis. Run: python design.py"""
from sato_data import *
from fit import ols
from wave import Rw
import math,json
kn=1852/3600; rw=1000.; ra=1.225; mu=None
# --- geometry from Rhino
Ac,Pc,Lc=7.12316092,10.99226,3.8; Bc=Ac/Lc; Awp=7.8926991; Hh=.4; Bh=2.0
out={}
# --- regression: D/W = a + b x + c (Rw/W) + d/x ; x = Fn^2/lam = rho V^2/pc
def rows(keys):
    o=[]
    for k in keys:
        W,p,r=S[k]
        for i,(v,dt,dm,do,dw,df,ds) in enumerate(r):
            F=v/math.sqrt(G*LC)
            if df is None or F<.3: continue
            lam=p/(1000*LC); A=W/p
            w=Rw(p*G,v,LC,A/LC)/(W*G)
            o.append(dict(s=k,V=v,F=F,lam=lam,x=F*F/lam,w=w,y=(dt-df)/W,ys=ds/W))
    return o
D=rows(S)
forms={'M1':('1, x',lambda r:[1,r['x']]),'M2':('1, x, 1/x',lambda r:[1,r['x'],1/r['x']]),'M3':('1, x, w',lambda r:[1,r['x'],r['w']]),'M4':('1, x, w, 1/x',lambda r:[1,r['x'],r['w'],1/r['x']]),
 'M0':('1, Fn, Fn2, Fn3',lambda r:[1,r['F'],r['F']**2,r['F']**3])}
def stats(f,key,D=D):
    X=[f(r) for r in D];y=[r[key] for r in D];n=len(y);k=len(X[0]);b=ols(X,y);m=sum(y)/n
    p=[sum(q*z for q,z in zip(b,x)) for x in X];st=sum((t-m)**2 for t in y);ss=sum((t-q)**2 for t,q in zip(y,p));pr=0
    for i in range(n):
        bb=ols(X[:i]+X[i+1:],y[:i]+y[i+1:]);pr+=(y[i]-sum(q*z for q,z in zip(bb,X[i])))**2
    return dict(b=b,R2=1-ss/st,R2adj=1-ss/(n-k)/(st/(n-1)),Q2=1-pr/st,RMSE=math.sqrt(ss/(n-k)),MAPE=100*sum(abs(t-q)/t for t,q in zip(y,p))/n,n=n,pred=p)
REG={k:stats(f,'y') for k,(d,f) in forms.items()}
SK=stats(forms['M2'][1],'ys')
# hold-out of heaviest series
H=[r for r in D if r['s']!='A.4'];h4=[r for r in D if r['s']=='A.4']
hb=stats(forms['M4'][1],'y',H)['b'];ho=[(r['F'],r['y'],sum(q*z for q,z in zip(hb,forms['M4'][1](r)))) for r in h4]
out['holdout']=dict(rows=ho,MAPE=100*sum(abs(a-b)/a for _,a,b in ho)/len(ho))
out['reg']={k:{q:v for q,v in d.items() if q!='pred'} for k,d in REG.items()};out['sk']={q:v for q,v in SK.items() if q!='pred'}
out['data']=[dict(r,p=p,ps=ps) for r,p,ps in zip(D,REG['M4']['pred'],SK['pred'])]
# --- mass iteration
CFD={5:(7.28373108,.40787384),10:(29.5715898,1.3908223),15:(67.4818057,2.84294103),20:(119.6150882734,4.82184464243)}
Cd=.61;h=.025
def mass(fuel):
    return [ # name, kg, x,y,z mm, source
 ('Hull and deck laminate',155.14,1963,1000,200,'Rhino area 20.414 m2 x 4 mm x 1900 kg/m3'),
 ('Four internal members',30.40,2340,1000,325,'Rhino volume 0.016 m3 x 1900 kg/m3'),
 ('Local reinforcement',10.0,1963,1000,200,'Assumed'),
 ('Cabin laminate',56.95,2389,1000,1111,'Rhino area 14.239 m2 x 4 kg/m2'),
 ('Windows, doors, fittings',13.62,2389,1000,1111,'Assumed'),
 ('Skirt and attachments',5.0,2000,1000,-150,'Rhino area x 0.5 kg/m2 + fixings'),
 ('Lift engine',56.7,1000,1000,412,'Manufacturer'),
 ('Two lift fans, ducts and drive',25.0,800,1000,220,'Assumed'),
 ('Propulsion engine',56.7,503,1000,412,'Manufacturer'),
 ('Propeller, duct, guard and drive',25.0,125,1000,1120,'Assumed'),
 ('Rudders and linkage',5.0,-185,1000,1120,'Assumed'),
 ('Fuel and tank',round(fuel*.745+3,2),2350,1000,200,'Calculated'),
 ('Battery, electrical, bilge pump',16.2,1450,1000,200,'Assumed'),
 ('Seats and safety equipment',50.6,2500,1000,560,'Assumed'),
 ('Pilot and three passengers',330.0,2500,1000,800,'4 x 82.5 kg (CoP 24)'),
 ('Baggage',8.0,1400,1000,552,'Assumed')]
ETAF,ETAD,LOSS=.60,.90,.20; BSFC=6.7/13.0
def lift(m):
    W=m*G;p=W/Ac;u=math.sqrt(2*p/ra);Q=Cd*Pc*h*u;Pi=p*Q
    return W,p,Cd*u,Q,Pi,Pi*(1+LOSS)/(ETAF*ETAD)
def craft(m):
    W,p,u,Q,Pi,Ps=lift(m);lam=p/(rw*G*Lc);R=[]
    for s in [5,10,15,20]+[4+.25*i for i in range(75)]:
        V=s*kn;F=V/math.sqrt(G*Lc);x=F*F/lam;w=Rw(p,V,Lc,Bc)/W;r=dict(F=F,x=x,w=w)
        reg=sum(a*b for a,b in zip(REG['M4']['b'],forms['M4'][1](r)))*W
        sk=sum(a*b for a,b in zip(SK['b'],forms['M2'][1](r)))*W
        air=sum(CFD[s]) if s in CFD else 1.17549*V*V
        mom=ra*Q*V;num=air+mom+w*W+sk
        R.append(dict(kn=s,V=V,F=F,x=x,w=w,air=air,mom=mom,wave=w*W,skirt=sk,num=num,reg=reg,diff=100*(reg-num)/num))
    return R
Dp,hub=1.3,.2;Ap=math.pi/4*(Dp**2-hub**2);ETAP=.75
def prop(T,V):
    Ve=(V+math.sqrt(V*V+4*T/(ra*Ap)))/2; Pi=.5*T*(Ve+V); return Ve,Pi,Pi/ETAP
fuel=20.
for it in range(30):
    M=mass(fuel);m=sum(r[1] for r in M);W,p,u,Q,Pi,Ps=lift(m);R=craft(m);r20=[r for r in R if r['kn']==20][0]
    T=max(r20['num'],r20['reg']);Pp=prop(T,r20['V'])[2]
    nf=BSFC*(Ps+Pp)/1000*1.25
    if abs(nf-fuel)<1e-6:break
    fuel=nf
cg=[sum(r[1]*r[i] for r in M)/m for i in(2,3,4)]
out.update(mass=[list(r) for r in M],m=m,W=W,pc=p,uj=u,Q=Q,Pi=Pi,Ps=Ps,R=R,fuelL=fuel,fuel_rate=fuel/1.25,cg=cg,lam=p/(rw*G*Lc),Bc=Bc)
xc=(3.8*1.9*1.999-.09684*3.793)/Ac;out['xc']=xc;out['cg_off_pct']=(cg[0]/1000-xc)/Lc*100
out['CQ']=Q/(Ac*math.sqrt(2*p/ra))
out['prop']=[dict(kn=r['kn'],T=max(r['num'],r['reg']),**dict(zip(('Ve','Pi','Ps'),prop(max(r['num'],r['reg']),r['V'])))) for r in R]
# available thrust at continuous power
Pc_cont=.8*26.1e3;out['Pcont']=Pc_cont
def Tav(V,P):
    lo,hi=1,5000
    for _ in range(80):
        mid=(lo+hi)/2
        if prop(mid,V)[2]<P: lo=mid
        else: hi=mid
    return lo
out['Tav']=[(s,Tav(s*kn,Pc_cont)) for s in range(0,23)]
# fans
df,hf,nf_=.6,.24,3000;Af=2*math.pi/4*(df**2-hf**2);U=math.pi*df*nf_/60
out['fan']=dict(A=Af,c=Q/Af,U=U,dp=p*(1+LOSS),psi=p*(1+LOSS)/(.5*ra*U*U),phi=Q/Af/U)
out['proptip']=math.pi*Dp*1900/60;out['Ap']=Ap
# rudder
V=20*kn;Ve=out['prop'][[r['kn'] for r in R].index(20)]['Ve'];S_r=3*.30*1.1;CL=1.0
out['rud']=dict(F=.5*ra*Ve**2*S_r*CL,arm=cg[0]/1000+.185,Ve=Ve)
# floating
fan=2*math.pi/4*df**2;Aw=Awp-fan;vol=m/rw;Td=vol/Aw
I=4*8/12-2*(.05365*.888**2)-2*(math.pi*.3**2*.6**2+math.pi/4*.3**4)
KB=Td/2;BM=I/vol;GM=KB+BM-cg[2]/1000
mom=3*82.5*.775+82.5*.45;tan=mom/(m*GM)
out['float']=dict(Aw=Aw,T=Td,fb=Hh-Td,I=I,KB=KB,BM=BM,GM=GM,mom=mom,mmin=330*2/12,heel=math.degrees(math.atan(tan)),fbside=Hh-Td-tan,reserve=(Awp-fan)*Hh/vol)
# heave
out['heave']=math.sqrt(2*G/h)/2/math.pi
out['qmax']=.5*ra*(20*kn)**2
json.dump(out,open('results.json','w'),indent=1)
if __name__=='__main__':
    for k,v in out.items():
        if k in('data',):continue
        if k in('mass','R','prop','Tav'):
            for r in v:
                if isinstance(r,dict) and r['kn'] not in(5,10,15,20,6,7,7.5,8,9,22):continue
                print(k,r if not isinstance(r,dict) else {a:round(b,3) for a,b in r.items()})
        else:print(k,v)
