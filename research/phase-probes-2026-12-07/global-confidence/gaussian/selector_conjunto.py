"""Research prototype: 99% Gaussian phase-probe risk bounds.
Only independent isotropic Gaussian errors on averaged complex readings,
known rational amplitudes/sigma, deterministic bounded differential drift,
equal unit cost. No claim of optimality for actual probability of error.
All budget comparisons use rational arithmetic and conservative thresholds.
"""
from fractions import Fraction as F
import json

def rational(v):
    if type(v) not in (str,int,F):
        raise ValueError("use exact rational strings/integers, not floats")
    return F(v)

def floor(x):
    return x.numerator//x.denominator

def ceil(x):
    return -floor(-x)

def atan_bounds(x,n=32):
    s=sum(((-1)**k*x**(2*k+1)/ (2*k+1) for k in range(n)), F(0))
    t=s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)

l5,u5=atan_bounds(F(1,5))
l239,u239=atan_bounds(F(1,239))
PI_LO,PI_HI=16*l5-4*u239,16*u5-4*l239

def sin_bounds(x,n=24):
    term=x
    s=F(0)
    for k in range(n):
        s+=term
        term=-term*x*x/((2*k+2)*(2*k+3))
    return min(s,s+term),max(s,s+term)

def sin2_lower(deg):
    """Lower enclosure for sin²(deg*pi/180) on [0,90]."""
    deg=rational(deg)
    if not 0<=deg<=90: raise ValueError("angle out of range")
    if deg==90:return F(1)
    lo,_=sin_bounds(deg*PI_LO/180)
    # floor to 24 decimal places to keep exact comparison inexpensive
    return F(floor(lo*lo*10**24),10**24) if lo*lo>=F(1,10**24) else lo*lo

def exp_lower(x,n=48):
    if x<0:raise ValueError("positive argument required")
    s=t=F(1)
    for k in range(1,n+1):
        t=t*x/k
        s+=t
    return s

# Rational conservative energy quantiles; validated below.
Q2=F("9.211")
Q4=F("13.277")
Z1=F("2.33")
Z2=F("2.58")
SQRT2PI_LO=F("2.50662")
ALPHA=F(1,100)

def threshold_checks():
    # Chi²2 and chi²4 tails: exp(-q/2), exp(-q/2)(1+q/2).
    # All comparisons are rational; no libm CDF used for a decision.
    assert 1/exp_lower(Q2/2)<ALPHA
    assert (1+Q4/2)/exp_lower(Q4/2)<ALPHA
    assert SQRT2PI_LO**2<2*PI_LO
    # Mills ratio upper bound g(z)=(z²+2)/(z³+3z).
    # g'-zg+1=-6/[z²(z²+3)²]<0, integrate to infinity.
    for z,k in [(Z1,1),(Z2,2)]:
        g=(z*z+2)/(z**3+3*z)
        assert k*g/(SQRT2PI_LO*exp_lower(z*z/2))<ALPHA
    return True

def direct_budget(a,h,mode="projection"):
    """a=(amplitude/sigma_per_component)^2."""
    a,h=rational(a),rational(h)
    if a<=0 or not 0<h<=90:raise ValueError("invalid direct parameters")
    q=Q2 if mode=="radial" else ((Z1 if h==90 else Z2)**2)
    if mode not in ("radial","projection"):raise ValueError("mode")
    return ceil(q/(a*sin2_lower(h)))

def bridge_margin(a,b,s,N,n):
    """Exact sufficient-energy comparison at the conservative sin² bound."""
    w1,w2=a*n,b*(N-n)
    S=w1+w2
    return S-2*Q4,w1*w2*s-Q4*(S-Q4)

def bridge_ok(a,b,s,N,n):
    if not 1<=n<N:return False
    return min(bridge_margin(a,b,s,N,n))>=0

def best_split(a,b,s,N):
    """Find feasible allocation by maximizing a concave quadratic,
    restricted to S>=2Q4. Ties: choose smallest allocation tested."""
    if N<2 or min(a,b,s)<=0:return None
    lo,hi=1,N-1
    d=a-b
    if d>0:lo=max(lo,ceil((2*Q4-b*N)/d))
    elif d<0:hi=min(hi,floor((2*Q4-b*N)/d))
    elif b*N<2*Q4:return None
    if lo>hi:return None
    x=F(N,2)-Q4*d/(2*a*b*s)
    candidates=sorted({min(hi,max(lo,floor(x))),min(hi,max(lo,ceil(x)))})
    n=max(candidates,key=lambda k:bridge_margin(a,b,s,N,k)[1])
    return (n,N-n) if bridge_ok(a,b,s,N,n) else None

def bridge_budget(a,b,h,D,cap):
    a,b,h,D=map(rational,(a,b,h,D))
    if type(cap)!=int or cap<0 or min(a,b)<=0 or not 0<h<=90 or D<0:
        raise ValueError("invalid bridge parameters")
    if D>=h:return None
    s=sin2_lower(h-D)
    if not best_split(a,b,s,cap):return None
    lo,hi=2,cap
    while lo<hi:
        m=(lo+hi)//2
        if best_split(a,b,s,m):hi=m
        else:lo=m+1
    return best_split(a,b,s,lo)

def select(a0,h,routes,budget=None,mode="projection"):
    """Each route: (a,b,D), where a,b are squared per-repeat SNRs.
    Chooses cheapest among these sufficient bounds, not among arbitrary
    joint experimental designs. Each route is a fixed preplanned budget."""
    h=rational(h)
    n=direct_budget(a0,h,mode)
    if budget is not None and (type(budget)!=int or budget<0):
        raise ValueError("invalid budget")
    cap=min(n,budget) if budget is not None else n
    feasible={"directa":[n]} if n<=cap else {}
    for key,(a,b,D) in routes.items():
        if key=="directa":raise ValueError("reserved route")
        p=bridge_budget(a,b,h,D,cap)
        if p:feasible[key]=list(p)
    return {"preferida":min(feasible,key=lambda k:(sum(feasible[k]),k)) if feasible else "abstenerse",
            "factibles":feasible,"confianza_minima":"0.99",
            "criterio":"sufficient_gaussian_bound","direct_bound":mode}

def verify_selection(a0,h,routes,record,budget=None,mode="projection"):
    # Independent verifier can also enumerate allocations at the claimed
    # budget and one less, using bridge_ok; this simple replay checks
    # canonical output. Never accepts a changed objective or route menu.
    return record==select(a0,h,routes,budget,mode)

if __name__=="__main__":
    threshold_checks()
    r=F("0.65")
    h=F(45)
    a0=r**12
    a=(r**3*F("0.75"))**2
    print(json.dumps(select(a0,h,{"16":(a,a,F(0))}),indent=2))
