"""Complete binary/no-drift scan over the supplied 33 auxiliary offsets.

Only direct order-three characters and order-two characters having
exactly one auxiliary occurrence (coefficient +1/-1). Equal unit cost
per observation; auxiliary setup cost paid once. Synthetic amplitudes.
"""
from selector import select_binary_repetitions
from examples import OLD
from fractions import Fraction as F
from itertools import combinations_with_replacement,combinations
from collections import defaultdict
from math import prod
import json

def relations(freq,order):
    sums=defaultdict(list)
    for t in combinations_with_replacement(sorted(freq),order):
        sums[sum(t)].append(t)
    return [(l,r) for ts in sums.values() for l,r in combinations(ts,2)]

def parity(l,r):return (l.count(25)-r.count(25))%2

def amplitude(l,r,amps):return prod(amps[x] for x in l+r)

def run(amps,kappa=F(1),setup=0):
    directs=[(amplitude(l,r,amps),l,r) for l,r in relations(OLD,3) if parity(l,r)]
    a,l,r=max(directs)
    cd=(kappa/a)**2
    routes=[]
    auxiliary=[]
    for aux in range(min(OLD)+1,max(OLD)):
        if aux in OLD:continue
        groups=[[],[]]
        for l1,r1 in relations(OLD+(aux,),2):
            # One occurrence on one side, none on the other. +/-1 nuisance.
            if l1.count(aux)+r1.count(aux)!=1:continue
            groups[parity(l1,r1)].append((amplitude(l1,r1,amps),l1,r1))
        if not all(groups):
            auxiliary.append({"auxiliary":aux,"separable":False,"counts":[len(g) for g in groups]})
            continue
        a1,l1,r1=max(groups[0]);a2,l2,r2=max(groups[1])
        c1,c2=(kappa/a1)**2,(kappa/a2)**2
        routes.append((str(aux),c1,c2,1,1,setup))
        auxiliary.append({"auxiliary":aux,"separable":True,"counts":[len(g) for g in groups],
                         "relations":[[l1,r1],[l2,r2]],"amplitudes":[str(a1),str(a2)],
                         "c":[str(c1),str(c2)]})
    opt=select_binary_repetitions(cd,routes)
    # Check every integer allocation at one less than the claimed optimum
    # (monotonic feasibility makes that sufficient to exclude all cheaper).
    assert F(opt['routes'][0]['N'][0])>cd>=opt['routes'][0]['N'][0]-1
    for route,res in zip(routes,opt['routes'][1:]):
        name,c1,c2,w1,w2,S=route
        N1,N2=res['N']
        assert c1/N1+c2/N2<1 and res['cost']==S+N1+N2
        B=res['cost']-1-S
        assert all(c1/n+c2/(B-n)>=1 for n in range(1,B))
    return {"direct_relations":len(directs),"best_direct_relation":[l,r],
            "amplitudes":{str(x):str(y) for x,y in sorted(amps.items())},
            "kappa":str(kappa),"setup":setup,"auxiliary":auxiliary,**opt}

def main():
    uniform={f:F(13,20) for f in range(43)}
    # predetermined synthetic heterogeneity; not fitted to an optimum
    unequal={f:F(5+(7*f+3)%5,10) for f in range(43)}
    weak={**uniform,16:F(1,20),33:F(1,20)}
    return {"uniform":run(uniform),"heterogeneous":run(unequal,setup=2),
            "weak_16_33":run(weak)}
if __name__=='__main__':print(json.dumps(main(),indent=2))
