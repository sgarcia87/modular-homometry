"""Reproducible regression and independent exhaustive controls.
Run with standard Python; SciPy checks are optional numeric cross-checks.
The frozen bank is never altered by this script.
"""
import json,copy,hashlib,random,itertools,functools,sys
from fractions import Fraction as F
from pathlib import Path
import global_selector as s
ROOT=Path(__file__).resolve().parent
def check(cond,msg):
    if not cond: raise AssertionError(msg)

def circumference(T,x,y):
    d=(x-y)%T
    return min(d,T-d)

def price(M,p):
    setups=set();z=0
    for q,k in zip(M.probes,p):
        if k:z+=q.levels[k-1].cost;setups.update(q.setup)
    return z+sum(v for k,v in M.setups if k in setups)

def brute_fixed(M,risks,alpha):
    # Enumerate differences of worlds rather than solve lifted inequalities.
    # Integrality of feasible lifted constraints is the previously proved
    # reduction; this oracle does not call the Bellman-Ford implementation.
    candidates=list(itertools.product(*[range(len(p.levels)+1) for p in M.probes]))
    candidates.sort(key=lambda p:price(M,p))
    ds=[(0,)+x for x in itertools.product(range(M.T),repeat=len(M.nodes)-1)]
    ds=[x for x in ds if all(circumference(M.T,x[v]-x[u],0)<=2*D for u,v,D in M.drift)]
    for p in candidates:
        if sum((a[k-1] for a,k in zip(risks,p) if k),F(0))>alpha:continue
        separates=True
        for i,j in itertools.combinations(range(len(M.hypotheses)),2):
            if any(all(not k or circumference(M.T,x[q.v]-x[q.u],q.phase[j]-q.phase[i])
                       <=2*q.levels[k-1].radius for q,k in zip(M.probes,p)) for x in ds):
                separates=False;break
        if separates:return price(M,p)
    return None

def brute_adaptive(M,bins,risks,alpha):
    T=M.T;half=T//(2*bins)
    pts=[(0,)+x for x in itertools.product(range(T),repeat=len(M.nodes)-1)]
    worlds=tuple((h,x) for h in range(len(M.hypotheses)) for x in pts
                 if all(circumference(T,x[v]-x[u],0)<=D for u,v,D in M.drift))
    setup=dict(M.setups)
    # Independent recursive search over explicit sets of worlds,
    # no Game, bit masks, or producer certificate invoked.
    @functools.lru_cache(None)
    def val(w,used,risk):
        if len(set(h for h,x in w))<=1:return 0
        best=None
        active=set(k for j in used for k in M.probes[j].setup)
        for i,p in enumerate(M.probes):
            if i in used:continue
            for k,l in enumerate(p.levels):
                a=risks[i][k]
                if a>risk:continue
                sub=[]
                for b in range(bins):
                    cen=(2*b+1)*half
                    subw=tuple((h,x) for h,x in w
                     if circumference(T,p.phase[h]+x[p.v]-x[p.u],cen)<=l.radius+half)
                    if subw:sub.append(val(subw,tuple(sorted(used+(i,))),risk-a))
                if any(c is None for c in sub):continue
                c=l.cost+sum(setup[z] for z in p.setup if z not in active)+max(sub)
                if best is None or c<best:best=c
        return best
    return val(worlds,(),alpha)

def calibrations():
    rng=random.Random(7412027);rows=0
    # Arbitrary rational risk, SNR, unequal amplitudes, and total budgets.
    alphas=[F(1,100),F(1,200),F(1,300),F(1,400),F(1,1000),F(1,10**8),F(1,4)]
    for a in alphas:
        for kind in ('energy4','projection1','projection2'):
            q=s.threshold(a,kind)
            if kind=='energy4':
                check((1+q/2)/s.exp_lower(q/2,80)<=a,'energy tail')
            else:
                # The grid root is exact.
                from math import isqrt
                z=F(isqrt(q.numerator),isqrt(q.denominator))
                check(z*z==q,'square threshold')
                k=1 if kind=='projection1' else 2
                g=(z*z+2)/(z**3+3*z)
                check(k*g/(s.SQRT2PI_LO*s.exp_lower(z*z/2,80))<=a,'projection tail')
    for _ in range(1200):
        a,b=F(rng.randint(1,80),10),F(rng.randint(1,80),10)
        h=F(rng.randint(1,90));v=s.sin2(h)
        q=s.threshold(rng.choice(alphas),'energy4')
        N=rng.randint(2,100)
        good=[]
        for n in range(1,N):
            w=a*n;u=b*(N-n)
            if w+u>=2*q and w*u*v>=q*(w+u-q):good.append(n)
        x=s.split(a,b,v,q,N)
        check(bool(x)==bool(good) and (not x or x[0] in good),'split mismatch')
        rows+=1
    for _ in range(200):
        a,b=F(rng.randint(1,100),10),F(rng.randint(1,100),10)
        h=F(rng.randint(10,90));v=s.sin2(h);cap=rng.randint(2,60)
        q=s.threshold(rng.choice(alphas),'energy4')
        expected=None
        for N in range(2,cap+1):
            if any(a*n+b*(N-n)>=2*q and a*n*b*(N-n)*v>=q*(a*n+b*(N-n)-q)
                   for n in range(1,N)):
                expected=N;break
        p=s.minimum_split(a,b,v,q,cap)
        check(expected==(sum(p) if p else None),'minimum mismatch')
    return {"threshold_controls":21,"split_controls":rows,"minimum_controls":200}

def main():
    bank=json.loads((ROOT/'bank.json').read_text())
    output={};counts={"bounded":0,"route":0,"new_fixed":0,"new_adaptive":0,"special":0,"mutations":0}
    outdir=ROOT/'certificates';outdir.mkdir(exist_ok=True)
    for row in bank:
        name,req=row['name'],row['request']
        c=s.solve(req);check(s.verify(req,c),name+' verify')
        proof=c['proof'];val=proof.get('cost')
        if req['uncertainty']=='bounded':
            old=json.loads((s.BOUNDED/'certificados'/(name[len('bounded_'):]+'.json')).read_text())
            old=old.get('proof',old)
            check(val==old.get('cost') and proof['status']==old['status'],name+' bounded regression')
            counts['bounded']+=1
        else:
            M,risks,budget,_=s.prepare(req)
            if req['mode']=='fixed':
                ref=brute_fixed(M,risks,budget)
            else:
                ref=brute_adaptive(M,req['bins'],risks,budget)
            check(val==ref and (proof['status']=='optimal')==(ref is not None),name+' oracle')
            counts['route' if name.startswith('route_') else 'new_'+req['mode'] if name.startswith('new_') else 'special']+=1
            if val is not None:
                check(F(c['confidence_lower'])>=1-budget,name+' risk')
            # Mutations in different parts of the new record.
            bad=copy.deepcopy(c);bad['request_sha256']='0'*64
            check(not s.verify(req,bad),name+' binding');counts['mutations']+=1
            bad=copy.deepcopy(c);bad['calibration']['risk_budget']='1/2'
            check(not s.verify(req,bad),name+' calibration');counts['mutations']+=1
            if proof['status']=='optimal':
                for key,value in [('cost',proof['cost']+1),('risk_upper','0')]:
                    bad=copy.deepcopy(c);bad['proof'][key]=value
                    check(not s.verify(req,bad),name+' proof '+key);counts['mutations']+=1
                bad=copy.deepcopy(c);bad['confidence_lower']='1'
                check(not s.verify(req,bad),name+' confidence');counts['mutations']+=1
                bad=copy.deepcopy(c)
                if req['mode']=='fixed':bad['proof']['upper'].pop()
                else:bad['proof']['upper']['branches'].pop()
                check(not s.verify(req,bad),name+' upper');counts['mutations']+=1
            else:
                bad=copy.deepcopy(c)
                if req['mode']=='fixed':bad['proof']['lower'].pop()
                else:
                    # At least one admissible action may not exist.
                    if bad['proof']['lower']['all_actions']:bad['proof']['lower']['all_actions'].pop()
                    else:bad['proof']['lower']['all_actions'].append({'action':[999,1],'bin':0,'next':{}})
                check(not s.verify(req,bad),name+' lower');counts['mutations']+=1
        (outdir/(name.replace('/','_')+'.json')).write_text(json.dumps(c,indent=2,ensure_ascii=False)+'\n')
        output[name]={"status":proof['status'],"cost":val,"risk":proof.get('risk_upper'),
                      "confidence":c.get('confidence_lower'),"plan":proof.get('plan')}
    # Exact risk trap and adaptive advantage.
    check(output['mixed_fixed']['cost']==5 and output['mixed_adaptive']['cost']==2,'adaptive example')
    check(output['half_fixed']['status']=='infeasible' and output['half_adaptive']['cost']==2,'half example')
    check(output['full_fixed']['status']==output['full_adaptive']['status']=='infeasible','risk trap')
    # Deliberately transplant a valid 2%-risk robust adaptive tree into
    # a request allowing only 1%, rebuilding the envelope/calibrations.
    row=next(x for x in bank if x['name']=='full_adaptive')
    q=copy.deepcopy(row['request']);q['model']['risk_budget']='1/50'
    valid=s.solve(q);check(s.verify(q,valid) and valid['proof']['status']=='optimal','2 percent example')
    bad=copy.deepcopy(valid);bad['request_sha256']=s.digest(row['request'])
    bad['calibration']=json.loads(s.canonical(s.prepare(row['request'])[3]))
    check(not s.verify(row['request'],bad),'excess path risk');counts['mutations']+=1
    q=copy.deepcopy(next(x for x in bank if x['name']=='mixed_fixed')['request'])
    q['model']['probes'][0]['snr2']=[0.65]
    try:s.solve(q)
    except ValueError:counts['mutations']+=1
    else:raise AssertionError('float accepted')
    result={'bank_sha256':hashlib.sha256((ROOT/'bank.json').read_bytes()).hexdigest(),
            'counts':counts,'calibration_controls':calibrations(),'cases':output}
    (ROOT/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'},indent=2))

if __name__=='__main__':main()
