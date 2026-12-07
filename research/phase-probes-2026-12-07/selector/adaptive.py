"""Exact finite-bin adaptive minimax on the continuous phase model.

The observation alphabet is declared upfront. A bin is a CLOSED arc; at
boundaries either adjacent bin may be reported. The integer-world representation
is exact for feasibility of each history, not a discretization of physical phases.
"""
from functools import lru_cache
from itertools import product
from selector import dist,plans,cost,contains

class Game:
    def __init__(self,M,bins,world_limit=100000,state_limit=250000):
        M.validate()
        if type(bins) is not int or bins<2 or M.T%(2*bins):
            raise ValueError("T must be divisible by 2*bins")
        if len(M.hypotheses)*M.T**(len(M.nodes)-1)>world_limit:
            raise ValueError("grid-world budget exceeded")
        self.M=M
        self.bins=bins
        self.half=M.T//(2*bins)
        self.centers=[(2*b+1)*self.half for b in range(bins)]
        drift=[(u,v,0,D) for u,v,D in M.drift]
        points=[(0,)+p for p in product(range(M.T),repeat=len(M.nodes)-1)
                if all(contains(M.T,a,(0,)+p) for a in drift)]
        self.worlds=[(h,x) for h in range(len(M.hypotheses)) for x in points]
        if not self.worlds: raise ValueError("no compatible world")
        self.all=(1<<len(self.worlds))-1
        self.hmask=[0]*len(M.hypotheses)
        for k,(h,x) in enumerate(self.worlds): self.hmask[h]|=1<<k
        self.actions=[(p,k) for p,q in enumerate(M.probes) for k in range(1,len(q.levels)+1)]
        self.masks={}
        for i,k in self.actions:
            p=M.probes[i]; l=p.levels[k-1]
            arr=[0]*bins
            for j,(h,x) in enumerate(self.worlds):
                mu=p.phase[h]+x[p.v]-x[p.u]
                for b,c in enumerate(self.centers):
                    if dist(M.T,mu,c)<=l.radius+self.half: arr[b]|=1<<j
            if (self.all & ~self._union(arr))!=0:
                raise AssertionError("each world must have at least one bin")
            self.masks[i,k]=tuple(arr)
        self.setup=dict(M.setups)
        self.cap=sum(max(l.cost for l in p.levels) for p in M.probes)+sum(self.setup.values())
        self.inf=self.cap+1
        self.states=0
        self.state_limit=state_limit

    @staticmethod
    def _union(xs):
        a=0
        for x in xs:a|=x
        return a

    def labels(self,mask):
        return [i for i,m in enumerate(self.hmask) if m&mask]

    @lru_cache(None)
    def active(self,used):
        return frozenset(s for i,p in enumerate(self.M.probes) if used>>i&1 for s in p.setup)

    def actions_at(self,used):
        return [a for a in self.actions if not used>>a[0]&1]

    def price(self,a,used):
        i,k=a;p=self.M.probes[i]
        return p.levels[k-1].cost+sum(self.setup[s] for s in p.setup if s not in self.active(used))

    def children(self,mask,a):
        return [(b,mask&m) for b,m in enumerate(self.masks[a]) if mask&m]

    @lru_cache(None)
    def value(self,mask,used):
        self.states+=1
        if self.states>self.state_limit: raise ValueError("state budget exceeded")
        if len(self.labels(mask))<=1:return 0
        best=self.inf
        for a in self.actions_at(used):
            c=self.price(a,used)
            if c>=best:continue
            worst=0
            for b,m in self.children(mask,a):
                worst=max(worst,self.value(m,used|1<<a[0]))
                if c+worst>=best:break
            best=min(best,c+worst)
        return best

    def upper(self,mask,used):
        lab=self.labels(mask)
        if len(lab)==1:return {"label":lab[0]}
        v=self.value(mask,used)
        for a in self.actions_at(used):
            ch=self.children(mask,a); new=used|1<<a[0]
            if self.price(a,used)+max(self.value(m,new) for b,m in ch)==v:
                return {"action":a,"branches":[{"bin":b,"next":self.upper(m,new)} for b,m in ch]}
        raise AssertionError("no winning action")

    def lower(self,mask,used,B):
        """For each affordable action, give a compatible adversarial bin
        and a proof that the residual budget is insufficient."""
        assert len(self.labels(mask))>1 and self.value(mask,used)>B
        rows=[]
        for a in self.actions_at(used):
            c=self.price(a,used)
            if c>B:continue
            new=used|1<<a[0]
            b,m=next((b,m) for b,m in self.children(mask,a) if self.value(m,new)>B-c)
            rows.append({"action":a,"bin":b,"next":self.lower(m,new,B-c)})
        return {"all_actions":rows}

    def solve(self):
        v=self.value(self.all,0)
        if v==self.inf:
            return {"status":"infeasible","lower":self.lower(self.all,0,self.cap),"states":self.states}
        return {"status":"optimal","cost":v,"upper":self.upper(self.all,0),
                "lower":self.lower(self.all,0,v-1),"states":self.states}

    def verify(self,cert):
        """Replay the upper tree and the lower adversary without invoking value."""
        def action(a):
            if not isinstance(a,(list,tuple)) or len(a)!=2 or any(type(x) is not int for x in a):
                raise ValueError("bad action")
            return tuple(a)
        def upper(mask,used,c):
            if set(c)=={"label"}:
                if type(c["label"]) is not int or self.labels(mask)!=[c["label"]]:
                    raise ValueError("ambiguous leaf")
                return 0
            if set(c)!={"action","branches"}:raise ValueError("bad node")
            a=action(c["action"])
            if a not in self.actions_at(used):raise ValueError("unavailable action")
            children=dict(self.children(mask,a))
            seen={}
            for b in c["branches"]:
                i=b["bin"]
                if type(i) is not int or i not in children or i in seen:raise ValueError("bad bin")
                seen[i]=upper(children[i],used|1<<a[0],b["next"])
            if set(seen)!=set(children):raise ValueError("missing bin")
            return self.price(a,used)+max(seen.values())
        def lower(mask,used,B,c):
            if len(self.labels(mask))<=1 or set(c)!={"all_actions"}:return False
            need={a for a in self.actions_at(used) if self.price(a,used)<=B}
            seen=set()
            for row in c["all_actions"]:
                a=action(row["action"]);b=row["bin"]
                if a not in need or a in seen or type(b) is not int:return False
                seen.add(a)
                ch=dict(self.children(mask,a))
                if b not in ch:return False
                if not lower(ch[b],used|1<<a[0],B-self.price(a,used),row["next"]):return False
            return seen==need
        try:
            if cert["status"]=="optimal":
                v=cert["cost"]
                return type(v) is int and v==upper(self.all,0,cert["upper"]) and lower(self.all,0,v-1,cert["lower"])
            if cert["status"]=="infeasible":return lower(self.all,0,self.cap,cert["lower"])
            return False
        except (ValueError,TypeError,KeyError,IndexError,RecursionError):return False

    def fixed(self):
        """Optimal fixed selection using EXACTLY the same binned observations."""
        @lru_cache(None)
        def win(mask,acts):
            if len(self.labels(mask))<=1:return True
            if not acts:return False
            return all(win(m,acts[1:]) for b,m in self.children(mask,acts[0]))
        for c,p in plans(self.M):
            acts=tuple((i,k) for i,k in enumerate(p) if k)
            if win(self.all,acts):return {"cost":c,"plan":p}
        return None
