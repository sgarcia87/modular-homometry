"""Exact robust probe selection on a circle with graph-incidence nuisances.

All angles are integer ticks in a full turn of T ticks. Unknown phases are
CONTINUOUS; integer feasibility follows from integral difference constraints.
Every probe has a finite menu of exclusive, calibrated (cost, radius) levels.
Bounds are closed. Drift edges form a forest. No statistical noise assumption.
"""
from dataclasses import dataclass
from itertools import product, combinations
from functools import lru_cache
from math import prod
from fractions import Fraction

@dataclass(frozen=True)
class Level:
    cost: int
    radius: int

@dataclass(frozen=True)
class Probe:
    name: str
    u: int
    v: int
    phase: tuple
    levels: tuple
    setup: tuple = ()

@dataclass(frozen=True)
class Model:
    T: int
    nodes: tuple  # node 0 is an anchored phase
    hypotheses: tuple
    probes: tuple
    drift: tuple = ()  # (u,v,D), circular per-world drift, a forest
    setups: tuple = () # (name, integer cost)

    def validate(self):
        def integer(x): return type(x) is int
        def require(b, message='invalid model'):
            if not b: raise ValueError(message)
        require(integer(self.T) and self.T>=2)
        n=len(self.nodes)
        require(n>=1 and len(set(self.nodes))==n)
        require(len(self.hypotheses)>=2 and len(set(self.hypotheses))==len(self.hypotheses))
        d=dict(self.setups)
        require(len(d)==len(self.setups) and all(integer(c) and c>=0 for c in d.values()))
        require(len({p.name for p in self.probes})==len(self.probes))
        for p in self.probes:
            require(all(integer(x) and 0<=x<n for x in (p.u,p.v)))
            require(len(p.phase)==len(self.hypotheses) and all(integer(x) for x in p.phase))
            require(p.levels and len(set(p.setup))==len(p.setup) and all(s in d for s in p.setup))
            require(all(integer(l.cost) and l.cost>0 and integer(l.radius) and l.radius>=0 for l in p.levels))
        par=list(range(n))
        def find(x):
            while par[x]!=x: x=par[x]
            return x
        for u,v,D in self.drift:
            require(all(integer(x) and 0<=x<n for x in (u,v)))
            require(integer(D) and D>=0)
            a,b=find(u),find(v)
            require(a!=b, "drift must be a forest")
            par[a]=b
        return self

def dist(T,x,y=0):
    d=(x-y)%T
    return min(d,T-d)

def cost(M,plan):
    if len(plan)!=len(M.probes): raise ValueError('bad plan length')
    used=set()
    total=0
    for p,k in zip(M.probes,plan):
        if type(k) is not int or not 0<=k<=len(p.levels): raise ValueError('bad plan level')
        if k:
            total+=p.levels[k-1].cost
            used.update(p.setup)
    return total+sum(dict(M.setups)[s] for s in used)

def plans(M,limit=250000):
    count=prod(len(p.levels)+1 for p in M.probes)
    if count>limit: raise ValueError(f"plan budget exceeded: {count} > {limit}")
    return sorted(((cost(M,p),p) for p in product(*(range(len(q.levels)+1) for q in M.probes))))

def pair_arcs(M,plan,i,j):
    # d_v = theta_v^(i) - theta_v^(j). Difference between centers must
    # be <= sum of both angular error radii (equal calibration here).
    a=[(u,v,0,2*D) for u,v,D in M.drift]
    for p,k in zip(M.probes,plan):
        if k:
            a.append((p.u,p.v,p.phase[j]-p.phase[i],2*p.levels[k-1].radius))
    return a

def contains(T,arc,x):
    u,v,c,r=arc
    return dist(T,x[v]-x[u],c)<=r

def valid_witness(T,n,arcs,x):
    return (len(x)==n and all(type(v) is int and 0<=v<T for v in x)
            and x[0]==0 and all(contains(T,a,x) for a in arcs))

def interval_menu(T,arc):
    u,v,c,r=arc
    if 2*r>=T: return None  # full circle
    c%=T
    # Representatives of every phase lie in [0,T], so differences in [-T,T].
    k0=-((T+c+r)//T)
    k1=(T-c+r)//T
    return [(u,v,min(T,c+r+k*T),max(-T,c-r+k*T)) for k in range(k0,k1+1)]

def ordered_arcs(T,arcs):
    menus=[interval_menu(T,a) for a in arcs]
    return sorted((m for m in menus if m is not None),key=lambda m:(len(m),m))

def base_edges(T,n):
    return [(0,i,T) for i in range(1,n)]+[(i,0,0) for i in range(1,n)]

def lin_edges(option):
    u,v,hi,lo=option
    return [(u,v,hi),(v,u,-lo)]

def bf(n,edges):
    """Integral potential, or explicit directed negative cycle."""
    d=[0]*n
    pred=[None]*n
    for _ in range(n):
        last=None
        for u,v,w in edges:
            if d[v]>d[u]+w:
                d[v]=d[u]+w
                pred[v]=(u,v,w)
                last=v
        if last is None:
            return d,None
    x=last
    for _ in range(n):
        x=pred[x][0]
    start=x
    cycle=[]
    while True:
        e=pred[x]
        cycle.append(e)
        x=e[0]
        if x==start: break
    cycle.reverse()
    assert sum(e[2] for e in cycle)<0
    assert all(cycle[i][1]==cycle[(i+1)%len(cycle)][0] for i in range(len(cycle)))
    return None,cycle

def solve_arcs(T,n,arcs,proof=False):
    """Exact feasibility over continuous circular phase differences.

    Returns (witness,None) or (None, refutation). Refutation is a tree over
    every wrap lift, with a negative-cycle certificate at each leaf.
    """
    menus=ordered_arcs(T,arcs)
    def visit(k,edges):
        d,neg=bf(n,edges)
        if neg is not None:
            return None,{"negative_cycle":neg} if proof else None
        if k==len(menus):
            x=[(v-d[0])%T for v in d]
            assert valid_witness(T,n,arcs,x)
            return x,None
        children=[]
        for opt in menus[k]:
            w,cert=visit(k+1,edges+lin_edges(opt))
            if w is not None: return w,None
            if proof: children.append(cert)
        return None,{"all_lifts":children} if proof else None
    return visit(0,base_edges(T,n))

def verify_refutation(T,n,arcs,cert):
    """Check all wrap branches and each explicit negative cycle; no BF/search."""
    menus=ordered_arcs(T,arcs)
    def go(k,edges,c):
        if not isinstance(c,dict): return False
        if set(c)=={"negative_cycle"}:
            seq=c["negative_cycle"]
            if not isinstance(seq,(list,tuple)) or not seq: return False
            if any(not isinstance(e,(list,tuple)) or len(e)!=3 or
                   any(type(v) is not int for v in e) or tuple(e) not in edges for e in seq):
                return False
            return sum(e[2] for e in seq)<0 and all(e[1]==seq[(i+1)%len(seq)][0] for i,e in enumerate(seq))
        if set(c)!={"all_lifts"} or k>=len(menus): return False
        children=c["all_lifts"]
        return isinstance(children,list) and len(children)==len(menus[k]) and all(
            go(k+1,edges+lin_edges(opt),sub) for opt,sub in zip(menus[k],children))
    return go(0,base_edges(T,n),cert)

def select_fixed(M,limit=250000):
    """Exact least-cost nonadaptive selection, with upper and lower proofs."""
    M.validate()
    lower=[]
    pairs=list(combinations(range(len(M.hypotheses)),2))
    examined=0
    for c,p in plans(M,limit):
        examined+=1
        collision=None
        for i,j in pairs:
            w,_=solve_arcs(M.T,len(M.nodes),pair_arcs(M,p,i,j))
            if w is not None:
                collision={"plan":p,"pair":[i,j],"witness":w}
                break
        if collision is not None:
            lower.append(collision)
        else:
            upper=[]
            for i,j in pairs:
                w,proof=solve_arcs(M.T,len(M.nodes),pair_arcs(M,p,i,j),True)
                assert w is None
                upper.append({"pair":[i,j],"refutation":proof})
            return {"status":"optimal","cost":c,"plan":p,"upper":upper,
                    "lower":[r for r in lower if cost(M,r["plan"])<c],"examined":examined}
    return {"status":"infeasible","lower":lower,"examined":examined}

def verify_fixed(M,cert,limit=250000):
    """Validate universal separation of the selected plan, and counterexamples
    for EVERY strictly cheaper plan. A result is optimal only within the menu.
    """
    try:
        M.validate()
        ps=plans(M,limit)
        pairs=set(combinations(range(len(M.hypotheses)),2))
        if cert["status"]=="optimal":
            p=tuple(cert["plan"])
            c=cost(M,p)
            if type(cert["cost"]) is not int or c!=cert["cost"]: return False
            seen=set()
            for u in cert["upper"]:
                ij=tuple(u["pair"])
                if any(type(x) is not int for x in ij) or ij not in pairs or ij in seen: return False
                seen.add(ij)
                if not verify_refutation(M.T,len(M.nodes),pair_arcs(M,p,*ij),u["refutation"]): return False
            if seen!=pairs: return False
            required={p for d,p in ps if d<c}
        elif cert["status"]=="infeasible":
            required={p for d,p in ps}
        else: return False
        seen=set()
        for row in cert["lower"]:
            p=tuple(row["plan"])
            ij=tuple(row["pair"])
            if any(type(x) is not int for x in ij+p) or ij not in pairs or p not in required or p in seen: return False
            if not valid_witness(M.T,len(M.nodes),pair_arcs(M,p,*ij),row["witness"]): return False
            seen.add(p)
        return seen==required
    except (ValueError,TypeError,KeyError,IndexError,AssertionError,RecursionError):
        return False

def select_binary_repetitions(c_direct,bridges,direct_unit=1):
    """Exact binary/no-drift special case, epsilon_i=kappa/sqrt(N_i).
    c_i=(kappa/A_i)^2, rational. Costs are positive integer per-repetition;
    bridges list (name,c1,c2,unit1,unit2,setup). Strict boundary.
    """
    c_direct=Fraction(c_direct)
    assert c_direct>0 and type(direct_unit) is int and direct_unit>0
    n=c_direct.numerator//c_direct.denominator+1
    out=[{"name":"direct","N":[n],"cost":n*direct_unit}]
    for name,c1,c2,w1,w2,setup in bridges:
        c1,c2=Fraction(c1),Fraction(c2)
        assert c1>0 and c2>0 and all(type(x) is int for x in (w1,w2,setup))
        assert w1>0 and w2>0 and setup>=0
        floor=lambda x:x.numerator//x.denominator
        a,b=floor(2*c1)+1,floor(2*c2)+1
        best=(w1*a+w2*b+setup,a,b)
        # Any N1 with cost already >= best cannot strictly improve it.
        for n1 in range(floor(c1)+1,(best[0]-setup)//w1+1):
            if w1*n1+w2+setup>=best[0]: break
            n2=floor(c2/(1-c1/n1))+1
            q=(w1*n1+w2*n2+setup,n1,n2)
            if q<best: best=q
        assert c1/best[1]+c2/best[2]<1
        out.append({"name":name,"N":[best[1],best[2]],"cost":best[0]})
    return {"routes":out,"optimal":min(out,key=lambda a:a["cost"])}

def as_dict(M):
    return {"T":M.T,"nodes":M.nodes,"hypotheses":M.hypotheses,"drift":M.drift,
            "setups":M.setups,"probes":[{"name":p.name,"u":p.u,"v":p.v,"phase":p.phase,
            "setup":p.setup,"levels":[{"cost":l.cost,"radius":l.radius} for l in p.levels]} for p in M.probes]}

def from_dict(d):
    return Model(d["T"],tuple(d["nodes"]),tuple(d["hypotheses"]),
        tuple(Probe(p["name"],p["u"],p["v"],tuple(p["phase"]),tuple(Level(**l) for l in p["levels"]),
                    tuple(p.get("setup",()))) for p in d["probes"]),
        tuple(tuple(a) for a in d.get("drift",())),tuple(tuple(a) for a in d.get("setups",()))).validate()


def realize_pair(M,plan,i,j,d):
    """Construct two physical phase assignments in half-ticks, and one
    common angular observation per selected probe in quarter-ticks.
    Applicable because drift constraints form a forest.
    """
    if not valid_witness(M.T,len(M.nodes),pair_arcs(M,plan,i,j),d):
        raise ValueError("invalid collision witness")
    T=M.T
    adj=[[] for _ in M.nodes]
    for u,v,D in M.drift:
        adj[u].append((v,D));adj[v].append((u,D))
    x=[None]*len(M.nodes)
    y=[None]*len(M.nodes)
    def signed(z,period):return (z+period//2)%period-period//2
    for root in range(len(x)):
        if x[root] is not None:continue
        x[root]=d[root];y[root]=-d[root]
        stack=[root]
        while stack:
            u=stack.pop()
            for v,D in adj[u]:
                if x[v] is not None:continue
                delta=signed(d[v]-d[u],T)
                assert abs(delta)<=2*D
                x[v]=x[u]+delta
                y[v]=y[u]-delta
                stack.append(v)
    x=[z%(2*T) for z in x];y=[z%(2*T) for z in y]
    obs=[]
    for p,k in zip(M.probes,plan):
        if not k:obs.append(None);continue
        a=(2*p.phase[i]+x[p.v]-x[p.u])%(2*T)
        b=(2*p.phase[j]+y[p.v]-y[p.u])%(2*T)
        delta=signed(b-a,2*T)
        z=(2*a+delta)%(4*T)
        assert dist(4*T,z,2*a)<=4*p.levels[k-1].radius
        assert dist(4*T,z,2*b)<=4*p.levels[k-1].radius
        obs.append(z)
    return {"theta_i_half_ticks":x,"theta_j_half_ticks":y,"common_quarter_ticks":obs}
