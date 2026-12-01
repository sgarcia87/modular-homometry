"""Exact integer window census for extended modular family; no hashing of signatures."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]

def word(q,b,alpha,K,reverse=False,e=0):
    v=[max(0,r-1) for r in range(b)]
    if reverse:v=[v[-1]-x for x in v[::-1]]
    p=[]; start=0
    for g in range(q):
        kg=K if g==q-1 else 0
        local=[max(0,r-(alpha-1-kg)) for r in range(alpha)]
        p.extend(start+v[i]+i*kg+x for i in range(b) for x in local)
        start=p[-1]+e
    bits=[y-x for x,y in zip(p,p[1:])]
    assert all(x in (0,1) for x in bits)
    return ''.join(map(str,bits))

def direct(s,d):
    return Counter(s[i:i+d].count('1') for i in range(len(s)-d+1))

def delta(s,t,d):
    a=direct(s,d);a.subtract(direct(t,d));return {k:v for k,v in a.items() if v}

def check(q,b,alpha,K,e):
    s,t=[word(q,b,alpha,K,rev,e) for rev in (False,True)]
    assert len(s)==len(t)==q*b*alpha-1
    p=np.r_[0,np.cumsum(np.fromiter(map(int,s),int))];v=np.r_[0,np.cumsum(np.fromiter(map(int,t),int))]
    for d in range(1,len(s)+1):
        a=p[d:]-p[:-d];c=v[d:]-v[:-d]
        assert np.array_equal(np.bincount(a%K,minlength=K),np.bincount(c%K,minlength=K)),(q,b,alpha,K,e,d)
        if d<=alpha: assert np.array_equal(np.bincount(a,minlength=d+1),np.bincount(c,minlength=d+1))
    expected={e:-1,e+1:1,e+K:1,e+K+1:-1}
    assert delta(s,t,alpha+1)==expected,(q,b,alpha,K,e,delta(s,t,alpha+1))
    return s,t

def main():
    examples=[]
    for m in range(3,13):
        alpha=m+1 if (m+1)%2 else m+2
        s,t=check(3,3,alpha,m,0)
        for d in range(1,len(s)+1):
            c=direct(s,d);a=direct(t,d)
            assert all(sum(v for k,v in c.items() if k%m==r)==sum(v for k,v in a.items() if k%m==r) for r in range(m))
        assert s!=t and s!=t[::-1] and (len(s)+1)%2==1
        examples.append(dict(m=m,n=len(s),s=s,t=t,first_difference=alpha+1,delta=delta(s,t,alpha+1)))
    total=0;windows=0
    for q,b,K,u,e in product(range(2,5),range(3,6),range(2,11),range(3),range(2)):
        a=K+u+1;s,t=check(q,b,a,K,e);total+=1;windows+=len(s)
    out=dict(parameter_cases=total,window_lengths_checked=windows,odd_prefix_length_examples=examples)
    (ROOT/'results'/'extension.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
