import math
def Rw(p,V,L,B,rho=1000.0,g=9.81):
    """Havelock pressure-patch wave drag, uniform pressure p on L x B rectangle, deep water [N]"""
    k0=g/V**2
    def f(s): # u=sinh-like substitution
        u=math.sinh(s);c=math.sqrt(1+u*u);kx=k0*c;ky=k0*c*u
        a=2*math.sin(kx*L/2)/kx; b=B if abs(ky*B)<1e-9 else 2*math.sin(ky*B/2)/ky
        return c**3*(p*a*b)**2*c
    n=40000;smax=6.0;h=smax/n
    t=f(0)+f(smax)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n))
    return k0**3/(math.pi*rho*g)*t*h/3
if __name__=='__main__':
    for v in(5,10,15,20):print(v,round(Rw(1093,v*.514444,3.8,7.12316/3.8),1))
