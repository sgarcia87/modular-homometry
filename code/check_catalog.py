"""Independent exact window counts for the mixed-radix catalogue theorem."""
from itertools import product, combinations
from collections import Counter
from math import prod, gcd
from pathlib import Path
import json

def word(radices, bits, alpha, K, e=0):
    assert len(radices)==len(bits) and all(b>=3 for b in radices) and alpha>=K+1 and K>=2
    weights=[0]; W=0
    for b, bit in zip(radices,bits):
        v=[max(0,i-1) for i in range(b)]
        if bit: v=[v[-1]-x for x in v[::-1]]
        weights=[i*W+v[i]+x for i in range(b) for x in weights]
        W=weights[-1]
    B=prod(radices); assert len(weights)==B
    p=[weights[i] for i in range(B) for j in range(alpha)]
    p += [W+e+weights[i]+i*K+max(0,j-(alpha-1-K)) for i in range(B) for j in range(alpha)]
    s=[b-a for a,b in zip(p,p[1:])]; assert set(s)<={0,1}
    return ''.join(map(str,s)),p

def profile(p):
    return [Counter(b-a for a,b in zip(p,p[d:])) for d in range(1,len(p))]

def modular(C,m):
    out=[]
    for c in C:
        a=[0]*m
        for k,v in c.items():a[k%m]+=v
        out.append(tuple(a))
    return tuple(out)

def direct(s,d):return Counter(s[i:i+d].count('1') for i in range(len(s)-d+1))
def diff(a,b):return {k:a[k]-b[k] for k in a.keys()|b.keys() if a[k]!=b[k]}

def expected(radices,j,K,e,sign):
    B=prod(radices[:j]);W=0
    for b in radices[:j]:W=b*W+b-2
    d=Counter()
    for k,v in [(e+W,-1),(e+W+1,1),(e+W+K*B,1),(e+W+K*B+1,-1)]:d[k]+=sign*v
    return {k:v for k,v in d.items() if v}

def run():
    suites=[(3,),(4,),(5,),(3,3),(3,4),(4,3),(3,3,3),(3,4,3),(3,3,3,3)]
    stats=Counter();examples=[]
    for rad in suites:
        params=list(product([2,3,4,5],[0,1],[0,1])) if len(rad)<=2 else [(3,0,0),(4,1,1),(5,0,1)] if len(rad)==3 else [(3,0,0)]
        for K,u,e in params:
            alpha=K+u+1
            cat={bits:word(rad,bits,alpha,K,e) for bits in product([0,1],repeat=len(rad))}
            assert len({s for s,p in cat.values()})==len(cat)
            C={bits:profile(p) for bits,(s,p) in cat.items()}
            mods=set(range(2,13))|{K*prod(rad[:j]) for j in range(len(rad))}
            M={m:{bits:modular(c,m) for bits,c in C.items()} for m in sorted(mods)}
            for a,b in combinations(cat,2):
                j=next(j for j,(x,y) in enumerate(zip(a,b)) if x!=y);B=prod(rad[:j]);d=alpha*B+1
                assert C[a][:d-1]==C[b][:d-1], (rad,K,a,b,d)
                delta=diff(C[a][d-1],C[b][d-1]);exp=expected(rad,j,K,e,1 if a[j]==0 else -1)
                assert delta==exp,(rad,K,a,b,d,delta,exp)
                for m in mods:
                    assert (M[m][a]==M[m][b])==(K*B%m==0),(rad,K,a,b,m)
                    stats['pair_modulus_checks']+=1
                stats['pair_first_difference_checks']+=1
            for bits,(s,p) in cat.items():
                for d in {1,len(s),alpha+1,alpha*prod(rad[:-1])+1}:
                    assert direct(s,d)==C[bits][d-1];stats['direct_substring_checks']+=1
            stats['catalogues']+=1;stats['words']+=len(cat);stats['window_histograms']+=sum(len(s) for s,p in cat.values())
            if rad==(3,3,3) and K==3 and u==e==0 or rad==(3,3,3,3):
                examples.append(dict(radices=rad,K=K,alpha=alpha,e=e,length=len(next(iter(cat.values()))[0]),words={''.join(map(str,b)):s for b,(s,p) in cat.items()},fibres={str(m):len(set(M[m].values())) for m in sorted(mods)}))
    return dict(stats=stats,examples=examples)
if __name__=='__main__':
    result=run(); p=Path(__file__).resolve().parents[1]/'results'/'catalog.json';p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['stats'],indent=2)); print([(e['length'],e['fibres']) for e in result['examples']])
