"""Verificaciones independientes por minimización de cuerdas y presupuestos enteros."""
from math import asin, sin, pi, sqrt, fsum
from cmath import exp
from fractions import Fraction as F
from random import Random
import json
from collections import Counter

routes = [[(8,8,0,16),(16,25,0,41)], [(8,25,0,33),(33,8,0,41)]]
def vec(L,R):
    v=Counter(L); v.subtract(R); return {k:x for k,x in v.items() if x}
target=vec([8,8,25],[0,0,41])
for route in routes:
    v=Counter()
    for a,b,c,d in route: v.update(vec([a,b],[c,d]))
    assert {k:x for k,x in v.items() if x}==target

def overlap(A,B,e,f,D):
    # Intersecting disks iff distance between centers <= sum of radii.
    # Minimize max(normalized chord lengths) for required sum separation.
    S=max(0.,pi-2*D)
    lo,hi=0.,S
    for _ in range(60):
        k=(lo+hi)/2
        if A*sin(k/2)/e<B*sin((S-k)/2)/f: lo=k
        else: hi=k
    k=(lo+hi)/2
    return max(abs(A*(1-exp(1j*k)))/(2*e),abs(B*(1-exp(1j*(S-k))))/(2*f))<=1+1e-12

rng=Random(62033)
for _ in range(5000):
    A,B=[rng.uniform(.01,2) for _ in range(2)]
    e,f=[k*rng.uniform(.001,1.3) for k in (A,B)]
    D=rng.uniform(0,pi/2)
    predicted=(e>=A or f>=B or asin(e/A)+asin(f/B)+D>=pi/2)
    assert predicted==overlap(A,B,e,f,D)

for a,b in [(F(i),F(j)) for i in range(1,13) for j in range(1,13)]:
    # c_i = a²,b². Bound (a+b)²; test all allocations below and at bound.
    limit=int((a+b)**2)
    assert all(a*a/n+b*b/(limit-n)>=1 for n in range(1,limit))
    assert any(a*a/n+b*b/(limit+1-n)<1 for n in range(1,limit+1))

def costs(r):
    A=r[8]**2*r[25]*r[0]**2*r[41]
    z={'directa': float(1/A**2)}
    for mode,route in zip((16,33),routes):
        B,C=[r[a]*r[b]*r[c]*r[d] for a,b,c,d in route]
        z[str(mode)]=float((1/B+1/C)**2)
    return dict(coste_relativo={k:v/z['directa'] for k,v in z.items()},
                ventaja_frente_directa={k:z['directa']/v for k,v in z.items()})
u=lambda r,t: {**dict.fromkeys((0,8,25,41),F(r)),**dict.fromkeys((16,33),F(t))}
out={'igual_0.30':costs(u('.30','.30')),
     'igual_0.80':costs(u('.80','.80')),
     'auxiliar_debil':costs(u('.30','.03')),
     'asimetrico':costs(dict(zip((0,8,25,41,16,33),map(F,('.45','.30','.20','.50','.12','.18'))))),
     'casos_ruido':5000,'casos_presupuesto':144}
print(json.dumps(out,indent=2))
