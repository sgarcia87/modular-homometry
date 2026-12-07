"""Global fixed/adaptive phase selector with a pathwise risk ledger.

Research code, not a network service. The bounded selector is preserved
unchanged. Gaussian actions are fresh acquisitions (one direct reading or
two independent readings combined into a declared net phase). No implicit
sharing of samples between Gaussian actions.
"""
from pathlib import Path
import sys
import json
import hashlib
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations

ROOT = Path(__file__).resolve().parent
BOUNDED = ROOT / "bounded" if (ROOT / "bounded").is_dir() else ROOT.parent / "selector"
sys.path.insert(0, str(BOUNDED))
sys.path.insert(0, str(ROOT / "gaussian"))
from selector import (Model, Probe, Level, from_dict, as_dict, cost, plans,
                      pair_arcs, solve_arcs, verify_refutation, valid_witness,
                      select_fixed, verify_fixed)
from adaptive import Game
from selector_conjunto import (sin2_lower, exp_lower, SQRT2PI_LO, PI_LO,
                                floor, ceil, threshold_checks)

def require(condition, msg="invalid request"):
    if not condition:
        raise ValueError(msg)

def exact(x):
    require(type(x) in (str,int), "exact rational string/integer required")
    require(len(str(x)) <= 100, "rational length limit")
    q = F(x)
    require(q.numerator.bit_length() <= 256 and q.denominator.bit_length() <= 256,
            "rational bit limit")
    return q

def integer(x, lo=0, hi=10**9):
    require(type(x) is int and lo <= x <= hi, "integer outside limits")
    return x

def keys(x, required, optional=()):
    require(type(x) is dict and set(required) <= set(x) <= set(required)|set(optional),
            "unexpected/missing field")

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False)

def digest(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()

def same(x,y):
    # JSON serialization is type sensitive (unlike Python == on booleans).
    return canonical(x)==canonical(y)

def risk_value(x):
    q=exact(x)
    require(F(1,10**8)<=q<=F(1,4), "risk outside supported range [1e-8,1/4]")
    return q

@lru_cache(maxsize=512)
def sin2(deg):
    return sin2_lower(deg)

def first_grid(ok, top, scale):
    lo,hi=1,top*scale
    require(ok(F(hi,scale)), "threshold cap")
    while lo<hi:
        m=(lo+hi)//2
        if ok(F(m,scale)): hi=m
        else:lo=m+1
    return F(lo,scale)

@lru_cache(maxsize=256)
def threshold(alpha, kind):
    """Conservative grid thresholds using exact rational tail upper bounds."""
    require(F(1,10**8)<=alpha<=F(1,4))
    if kind=="energy4":
        return first_grid(lambda q:(1+q/2)/exp_lower(q/2,80)<=alpha,100,1000)
    if kind in ("projection1","projection2"):
        k=1 if kind=="projection1" else 2
        def ok(z):
            g=(z*z+2)/(z**3+3*z)
            return k*g/(SQRT2PI_LO*exp_lower(z*z/2,80))<=alpha
        return first_grid(ok,10,100)**2
    raise ValueError("unknown threshold")

def margins(a,b,s,q,N,n):
    w1,w2=a*n,b*(N-n)
    S=w1+w2
    return S-2*q, w1*w2*s-q*(S-q)

def split(a,b,s,q,N):
    """Feasible integer split at fixed total, exact concave quadratic."""
    if N<2 or min(a,b,s)<=0: return None
    lo,hi=1,N-1;d=a-b
    if d>0:lo=max(lo,ceil((2*q-b*N)/d))
    elif d<0:hi=min(hi,floor((2*q-b*N)/d))
    elif b*N<2*q:return None
    if lo>hi:return None
    v=F(N,2)-q*d/(2*a*b*s)
    cand=sorted({min(hi,max(lo,floor(v))),min(hi,max(lo,ceil(v)))})
    n=max(cand,key=lambda j:(margins(a,b,s,q,N,j)[1],-j))
    return (n,N-n) if min(margins(a,b,s,q,N,n))>=0 else None

def minimum_split(a,b,s,q,cap):
    if not split(a,b,s,q,cap):return None
    lo,hi=2,cap
    while lo<hi:
        mid=(lo+hi)//2
        if split(a,b,s,q,mid):hi=mid
        else:lo=mid+1
    return split(a,b,s,q,lo)

def calibrate(kind,snrs,radius,T,alpha,drift,cap,unit):
    """Returns sufficient per-action confidence calibration or None.
    Integer minimum is relative to the conservative rational inequalities."""
    h=F(360*radius,T)
    H=h-F(360*drift,T)
    if H<=0:return None
    s=sin2(H)
    if s<=0:return None
    if kind=="direct":
        method="projection1" if h==90 else "projection2"
        q=threshold(alpha,method)
        n=ceil(q/(snrs[0]*s))
        if n>cap:return None
        reps=[n]
    else:
        method="energy4";q=threshold(alpha,method)
        p=minimum_split(*snrs,s,q,cap)
        if p is None:return None
        reps=list(p)
    return dict(radius=radius,risk=str(alpha),repetitions=reps,
                cost=unit*sum(reps),criterion=method,
                threshold=str(q),sin2_lower=str(s))

def compile_gaussian(d):
    """Declare direct/bridge effective phase probes, with finite calibration menus.
    An omitted level could not meet its own radius and risk within repeat_cap.
    Its absence is NOT a statistical impossibility result."""
    keys(d,["T","nodes","hypotheses","probes","risk_budget"],
         ["drift","setups","repeat_cap"])
    T=integer(d["T"],4,360000)
    budget=risk_value(d["risk_budget"])
    cap=integer(d.get("repeat_cap",1000000),1,10000000)
    require(type(d["nodes"]) is list and type(d["hypotheses"]) is list)
    require(all(type(s) is str and s for s in d["nodes"]+d["hypotheses"]))
    require(type(d["probes"]) is list and len(d["probes"])<=32)
    ps=[];risk=[];details=[];excluded=[];names=set()
    for p in d["probes"]:
        keys(p,["name","u","v","phase","kind","snr2","levels"],
             ["bridge_drift","setup","unit_cost"])
        name=p["name"];require(type(name) is str and name and name not in names)
        names.add(name)
        kind=p["kind"];require(kind in ("direct","bridge"))
        require(type(p["snr2"]) is list and len(p["snr2"])==(1 if kind=="direct" else 2))
        a=list(map(exact,p["snr2"]));require(all(F(1,10**12)<=x<=10**12 for x in a))
        D=integer(p.get("bridge_drift",0),0,T//2)
        require(kind=="bridge" or D==0,"direct drift must be in the model, not bridge_drift")
        unit=integer(p.get("unit_cost",1),1,1000000)
        u=integer(p["u"],0,len(d["nodes"])-1)
        v=integer(p["v"],0,len(d["nodes"])-1)
        require(type(p["phase"]) is list and len(p["phase"])==len(d["hypotheses"]))
        phase=tuple(integer(x,-10**9,10**9) for x in p["phase"])
        require(type(p.get("setup",[])) is list and all(type(x) is str for x in p.get("setup",[])))
        levels=[];rr=[];dd=[]
        require(type(p["levels"]) is list and 0<len(p["levels"])<=32)
        for k,l in enumerate(p["levels"],1):
            keys(l,["radius","risk"])
            rad=integer(l["radius"],1,T//4);al=risk_value(l["risk"])
            c=calibrate(kind,a,rad,T,al,D,cap,unit)
            if c is None:
                excluded.append({"probe":name,"input_level":k,"reason":"calibration_not_within_cap"})
                continue
            c["input_level"]=k
            levels.append(Level(c["cost"],rad));rr.append(al);dd.append(c)
        if levels:
            ps.append(Probe(name,u,v,phase,tuple(levels),tuple(p.get("setup",[]))))
            risk.append(tuple(rr));details.append({"probe":name,"levels":dd})
    # Validate topology and setup costs even when all its levels were excluded.
    raw=Model(T,tuple(d["nodes"]),tuple(d["hypotheses"]),
              tuple(Probe(p["name"],p["u"],p["v"],tuple(p["phase"]),(Level(1,1),),
                          tuple(p.get("setup",[]))) for p in d["probes"]),
              tuple(tuple(a) for a in d.get("drift",[])),
              tuple(tuple(a) for a in d.get("setups",[]))).validate()
    M=Model(T,raw.nodes,raw.hypotheses,tuple(ps),raw.drift,raw.setups).validate()
    return M,tuple(risk),budget,{"compiled_model":as_dict(M),"calibrations":details,
                                "excluded":excluded,"risk_budget":str(budget)}

def plan_risk(risks,p):
    return sum((rs[k-1] for rs,k in zip(risks,p) if k),F(0))

def legal_plans(M,risks,budget):
    return [(c,p) for c,p in plans(M) if plan_risk(risks,p)<=budget]

def fixed_solve(M,risks,budget):
    pairs=list(combinations(range(len(M.hypotheses)),2))
    lower=[]
    for c,p in legal_plans(M,risks,budget):
        for i,j in pairs:
            w,_=solve_arcs(M.T,len(M.nodes),pair_arcs(M,p,i,j))
            if w is not None:
                lower.append({"plan":p,"pair":[i,j],"witness":w})
                break
        else:
            upper=[]
            for i,j in pairs:
                w,proof=solve_arcs(M.T,len(M.nodes),pair_arcs(M,p,i,j),True)
                assert w is None
                upper.append({"pair":[i,j],"refutation":proof})
            return {"status":"optimal","cost":c,"plan":p,
                    "risk_upper":str(plan_risk(risks,p)),"upper":upper,
                    "lower":[r for r in lower if cost(M,r["plan"])<c]}
    return {"status":"infeasible","lower":lower}

def fixed_verify(M,risks,budget,c):
    ps=dict((p,d) for d,p in legal_plans(M,risks,budget))
    pairs=set(combinations(range(len(M.hypotheses)),2))
    def plan(v):
        require(type(v) in (list,tuple) and len(v)==len(M.probes))
        require(all(type(x) is int for x in v) and tuple(v) in ps)
        return tuple(v)
    def pair(v):
        require(type(v) in (list,tuple) and len(v)==2 and all(type(x) is int for x in v))
        require(tuple(v) in pairs)
        return tuple(v)
    try:
        if c["status"]=="optimal":
            keys(c,["status","cost","plan","risk_upper","upper","lower"])
            p=plan(c["plan"]);d=integer(c["cost"],0,10**18)
            require(ps[p]==d and c["risk_upper"]==str(plan_risk(risks,p)))
            seen=set()
            for u in c["upper"]:
                keys(u,["pair","refutation"])
                ij=pair(u["pair"]);require(ij not in seen);seen.add(ij)
                require(verify_refutation(M.T,len(M.nodes),pair_arcs(M,p,*ij),u["refutation"]))
            require(seen==pairs)
            need={p for p,price in ps.items() if price<d}
        elif c["status"]=="infeasible":
            keys(c,["status","lower"]);need=set(ps)
        else:return False
        seen=set()
        for row in c["lower"]:
            keys(row,["plan","pair","witness"])
            p=plan(row["plan"]);ij=pair(row["pair"])
            require(p in need and p not in seen)
            require(valid_witness(M.T,len(M.nodes),pair_arcs(M,p,*ij),row["witness"]))
            seen.add(p)
        return seen==need
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,AssertionError):
        return False

class RiskGame(Game):
    """Exact minimax on the finite-bin robust surrogate with path risk."""
    def __init__(self,M,bins,risks,budget):
        super().__init__(M,bins)
        self.risks=risks
        self.budget=budget

    def charge(self,a):
        i,k=a
        return self.risks[i][k-1]

    def available(self,used,left):
        return [a for a in self.actions_at(used) if self.charge(a)<=left]

    @lru_cache(None)
    def rv(self,mask,used,left):
        self.states+=1
        if self.states>self.state_limit:raise ValueError("state budget exceeded")
        if len(self.labels(mask))<=1:return 0
        best=self.inf
        for a in self.available(used,left):
            new=used|1<<a[0];rr=left-self.charge(a)
            c=self.price(a,used)
            if c>=best:continue
            worst=max(self.rv(m,new,rr) for _,m in self.children(mask,a))
            best=min(best,c+worst)
        return best

    def rup(self,mask,used,left):
        lab=self.labels(mask)
        if len(lab)==1:return {"label":lab[0]}
        v=self.rv(mask,used,left)
        for a in self.available(used,left):
            new=used|1<<a[0];rr=left-self.charge(a)
            ch=self.children(mask,a)
            if self.price(a,used)+max(self.rv(m,new,rr) for _,m in ch)==v:
                return {"action":a,"branches":[{"bin":b,"next":self.rup(m,new,rr)} for b,m in ch]}
        raise AssertionError("no winning action")

    def rlow(self,mask,used,left,B):
        assert len(self.labels(mask))>1 and self.rv(mask,used,left)>B
        rows=[]
        for a in self.available(used,left):
            c=self.price(a,used)
            if c>B:continue
            new=used|1<<a[0];rr=left-self.charge(a)
            b,m=next((b,m) for b,m in self.children(mask,a) if self.rv(m,new,rr)>B-c)
            rows.append({"action":a,"bin":b,"next":self.rlow(m,new,rr,B-c)})
        return {"all_actions":rows}

    def upper_check(self,mask,used,left,c):
        if set(c)=={"label"}:
            require(type(c["label"]) is int and self.labels(mask)==[c["label"]],"ambiguous leaf")
            return 0,F(0)
        keys(c,["action","branches"])
        a=self.action(c["action"]);require(a in self.available(used,left))
        ch=dict(self.children(mask,a));seen={}
        rr=left-self.charge(a);new=used|1<<a[0]
        for b in c["branches"]:
            keys(b,["bin","next"])
            i=b["bin"];require(type(i) is int and i in ch and i not in seen)
            seen[i]=self.upper_check(ch[i],new,rr,b["next"])
        require(set(seen)==set(ch))
        return self.price(a,used)+max(v[0] for v in seen.values()),self.charge(a)+max(v[1] for v in seen.values())

    @staticmethod
    def action(a):
        require(type(a) in (tuple,list) and len(a)==2 and all(type(x) is int for x in a))
        return tuple(a)

    def lower_check(self,mask,used,left,B,c):
        require(len(self.labels(mask))>1)
        keys(c,["all_actions"])
        need={a for a in self.available(used,left) if self.price(a,used)<=B}
        seen=set()
        for row in c["all_actions"]:
            keys(row,["action","bin","next"])
            a=self.action(row["action"]);b=row["bin"]
            require(a in need and a not in seen and type(b) is int)
            seen.add(a);ch=dict(self.children(mask,a));require(b in ch)
            self.lower_check(ch[b],used|1<<a[0],left-self.charge(a),B-self.price(a,used),row["next"])
        require(seen==need)

    def solve_risk(self):
        v=self.rv(self.all,0,self.budget)
        if v==self.inf:
            return {"status":"infeasible","lower":self.rlow(self.all,0,self.budget,self.cap)}
        u=self.rup(self.all,0,self.budget)
        cc,r=self.upper_check(self.all,0,self.budget,u)
        assert v==cc
        return {"status":"optimal","cost":v,"risk_upper":str(r),"upper":u,
                "lower":self.rlow(self.all,0,self.budget,v-1)}

    def verify_risk(self,c):
        try:
            if c["status"]=="optimal":
                keys(c,["status","cost","risk_upper","upper","lower"])
                v=integer(c["cost"],0,10**18)
                vv,r=self.upper_check(self.all,0,self.budget,c["upper"])
                require(v==vv and c["risk_upper"]==str(r) and r<=self.budget)
                self.lower_check(self.all,0,self.budget,v-1,c["lower"])
            elif c["status"]=="infeasible":
                keys(c,["status","lower"])
                self.lower_check(self.all,0,self.budget,self.cap,c["lower"])
            else:return False
            return True
        except (ValueError,TypeError,KeyError,IndexError,RecursionError,AssertionError):
            return False

def prepare(req):
    keys(req,["uncertainty","mode","model"],["bins"])
    kind,mode=req["uncertainty"],req["mode"]
    require(kind in ("bounded","gaussian") and mode in ("fixed","adaptive"))
    if mode=="adaptive":integer(req["bins"],2,10000)
    else:require("bins" not in req)
    if kind=="bounded":
        M=from_dict(req["model"])
        return M,None,None,None
    return compile_gaussian(req["model"])

def solve(req):
    M,r,a,cal=prepare(req)
    mode=req["mode"];kind=req["uncertainty"]
    if kind=="bounded":
        p=select_fixed(M) if mode=="fixed" else Game(M,req["bins"]).solve()
    else:
        p=fixed_solve(M,r,a) if mode=="fixed" else RiskGame(M,req["bins"],r,a).solve_risk()
    out={"version":1,"request_sha256":digest(req),"uncertainty":kind,"mode":mode,
         "scope":"robust_finite_menu" if kind=="bounded" else "sufficient_gaussian_robust_menu",
         "calibration":cal,"proof":p}
    if p["status"]=="optimal":
        out["confidence_lower"]=str(1-F(p["risk_upper"])) if kind=="gaussian" else None
    return json.loads(canonical(out))

def verify(req,record):
    try:
        M,r,a,cal=prepare(req);mode=req["mode"];kind=req["uncertainty"]
        keys(record,["version","request_sha256","uncertainty","mode","scope","calibration","proof"],["confidence_lower"])
        require(type(record["version"]) is int and record["version"]==1)
        require(record["request_sha256"]==digest(req) and record["mode"]==mode and record["uncertainty"]==kind)
        require(record["scope"]==("robust_finite_menu" if kind=="bounded" else "sufficient_gaussian_robust_menu"))
        require(same(cal,record["calibration"]))
        p=record["proof"]
        if p["status"]=="optimal":
            conf=str(1-F(p["risk_upper"])) if kind=="gaussian" else None
            require("confidence_lower" in record and same(conf,record["confidence_lower"]))
        else:require("confidence_lower" not in record)
        if kind=="bounded":
            return verify_fixed(M,p) if mode=="fixed" else Game(M,req["bins"]).verify(p)
        return fixed_verify(M,r,a,p) if mode=="fixed" else RiskGame(M,req["bins"],r,a).verify_risk(p)
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,AssertionError,ZeroDivisionError):
        return False

def load(path):
    def unique(pairs):
        d={}
        for k,v in pairs:
            require(k not in d,"duplicate JSON key");d[k]=v
        return d
    def bad(v):raise ValueError("nonfinite JSON value")
    p=Path(path);require(p.stat().st_size<=32*1024*1024,"file size limit")
    return json.loads(p.read_text(),object_pairs_hook=unique,parse_constant=bad)

def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("solve","verify"))
    parser.add_argument("request")
    parser.add_argument("certificate")
    args=parser.parse_args()
    try:
        req=load(args.request)
        if args.action=="solve":
            result=solve(req)
            require(verify(req,result),"internal verification failed")
            Path(args.certificate).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
            print(json.dumps({k:result["proof"].get(k) for k in ("status","cost","risk_upper")}))
            return 0
        ok=verify(req,load(args.certificate))
        print("VERIFIED" if ok else "REJECTED")
        return 0 if ok else 1
    except (ValueError,TypeError,KeyError,IndexError,RecursionError,AssertionError,OSError) as exc:
        print(f"NOT VERIFIED: {exc}",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
