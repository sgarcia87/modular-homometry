"""Reproducible selector tests, using exhaustive independent finite references."""
import json,random,copy,time,itertools,math,hashlib
from pathlib import Path
from fractions import Fraction as F
import selector as s
from adaptive import Game
from examples import bank
from catalog_scan import main as scan
ROOT=Path(__file__).resolve().parent
SEED=736205
R=random.Random(SEED)

# Independent circular interval predicate; does not use selector.contains.
def arc_ok(T,u,v,c,r,x):
    z=(x[v]-x[u]-c)%T
    return z<=r or z>=T-r

def grid(T,n,arcs):
    for tail in itertools.product(range(T),repeat=n-1):
        x=(0,)+tail
        if all(arc_ok(T,*a,x) for a in arcs):return x
    return None

def grid_ref_fixed(M):
    T=M.T
    states=[(0,)+x for x in itertools.product(range(T),repeat=len(M.nodes)-1)
            if all(arc_ok(T,u,v,0,2*D,(0,)+x) for u,v,D in M.drift)]
    allmask=(1<<len(states))-1
    pairs=list(itertools.combinations(range(len(M.hypotheses)),2))
    masks={}
    for i,j in pairs:
        for a,p in enumerate(M.probes):
            for k,L in enumerate(p.levels,1):
                m=0
                for idx,x in enumerate(states):
                    if arc_ok(T,p.u,p.v,p.phase[j]-p.phase[i],2*L.radius,x):m|=1<<idx
                masks[i,j,a,k]=m
    def own_cost(p):
        return sum(M.probes[i].levels[k-1].cost for i,k in enumerate(p) if k)+sum(
            c for name,c in M.setups if any(k and name in M.probes[i].setup for i,k in enumerate(p)))
    best=None
    for p in itertools.product(*(range(len(q.levels)+1) for q in M.probes)):
        c=own_cost(p)
        if best is not None and c>=best:continue
        separates=True
        for i,j in pairs:
            m=allmask
            for a,k in enumerate(p):
                if k:m&=masks[i,j,a,k]
            if m:separates=False;break
        if separates:best=c
    return best

def check_realization(M,plan,i,j,w):
    # Check separate, actual phase assignments; half/quarter ticks.
    z=s.realize_pair(M,plan,i,j,w)
    x,y=z["theta_i_half_ticks"],z["theta_j_half_ticks"]
    assert x[0]==y[0]==0
    for u,v,D in M.drift:
        assert arc_ok(2*M.T,u,v,0,2*D,x)
        assert arc_ok(2*M.T,u,v,0,2*D,y)
    for p,k,obs in zip(M.probes,plan,z["common_quarter_ticks"]):
        if not k:assert obs is None;continue
        a=4*p.phase[i]+2*(x[p.v]-x[p.u])
        b=4*p.phase[j]+2*(y[p.v]-y[p.u])
        r=4*p.levels[k-1].radius
        assert min((obs-a)%(4*M.T),(a-obs)%(4*M.T))<=r
        assert min((obs-b)%(4*M.T),(b-obs)%(4*M.T))<=r
    return z

def ref_pair_two_worlds(M,p,i,j):
    # Enumerate each physical world's phase on HALF-tick grid independently.
    T=2*M.T
    X=[(0,)+x for x in itertools.product(range(T),repeat=len(M.nodes)-1)
       if all(arc_ok(T,u,v,0,2*D,(0,)+x) for u,v,D in M.drift)]
    mu=[]
    for h in (i,j):
        mu.append([tuple((2*q.phase[h]+x[q.v]-x[q.u])%T for q,k in zip(M.probes,p) if k) for x in X])
    radii=[4*q.levels[k-1].radius for q,k in zip(M.probes,p) if k]
    return any(all(min((a-b)%T,(b-a)%T)<=r for a,b,r in zip(v,w,radii)) for v in mu[0] for w in mu[1])

def random_model(T=12,n=None,h=None,probes=None,levels=2):
    n=n or R.randrange(1,4);h=h or R.randrange(2,5);probes=probes or R.randrange(2,6)
    dr=[]
    for v in range(1,n):
        if R.random()<0.45:dr.append((R.randrange(v),v,R.randrange(T//4+1)))
    ps=[]
    for i in range(probes):
        u,v=R.randrange(n),R.randrange(n)
        L=tuple(s.Level(R.randrange(1,6),R.randrange(T//3+1)) for _ in range(R.randint(1,levels)))
        setup=('a',) if R.random()<0.35 else ()
        ps.append(s.Probe(str(i),u,v,tuple(R.randrange(T) for _ in range(h)),L,setup))
    return s.Model(T,tuple(map(str,range(n))),tuple(map(str,range(h))),tuple(ps),tuple(dr),(('a',2),)).validate()

def ref_adaptive(M,bins):
    # Independent history-based recursion. Continuous feasibility reduced
    # to grid by the integrality theorem, but NO bitset game or value DP.
    from functools import lru_cache
    T=M.T;half=T//(2*bins)
    pts=[(0,)+p for p in itertools.product(range(T),repeat=len(M.nodes)-1)
         if all(arc_ok(T,u,v,0,D,(0,)+p) for u,v,D in M.drift)]
    @lru_cache(None)
    def labels(hist):
        return tuple(h for h in range(len(M.hypotheses)) if any(all(
            arc_ok(T,M.probes[i].u,M.probes[i].v,(2*b+1)*half-M.probes[i].phase[h],
                   half+M.probes[i].levels[k-1].radius,x)
            for i,k,b in hist) for x in pts))
    @lru_cache(None)
    def can(hist,B):
        if len(labels(hist))<=1:return True
        used={i for i,k,b in hist}
        active={name for i in used for name in M.probes[i].setup}
        for i,p in enumerate(M.probes):
            if i in used:continue
            for k,L in enumerate(p.levels,1):
                c=L.cost+sum(v for name,v in M.setups if name in p.setup and name not in active)
                if c>B:continue
                if all(can(tuple(sorted(hist+((i,k,b),))),B-c) for b in range(bins)):
                    return True
        return False
    cap=sum(max(l.cost for l in p.levels) for p in M.probes)+sum(v for k,v in M.setups)
    # Determine optimum from a budget decision oracle (not direct value DP).
    if not can((),cap):return None
    lo,hi=0,cap
    while lo<hi:
        mid=(lo+hi)//2
        if can((),mid):hi=mid
        else:lo=mid+1
    return lo

def test_mutations(M,c):
    mutations=[]
    def add(name,fn):
        q=copy.deepcopy(json.loads(json.dumps(c)));fn(q);mutations.append((name,q))
    add('missing_lower_plan',lambda q:q['lower'].pop())
    add('false_cost',lambda q:q.__setitem__('cost',q['cost']-1))
    add('missing_upper_pair',lambda q:q['upper'].pop())
    add('float_plan',lambda q:q['plan'].__setitem__(0,float(q['plan'][0])))
    add('float_witness',lambda q:q['lower'][0]['witness'].__setitem__(0,0.0))
    def bad_cycle(q):
        x=q['upper'][0]['refutation']
        while 'all_lifts' in x:x=x['all_lifts'][0]
        x['negative_cycle'][0][2]+=100000
    add('fabricated_cycle',bad_cycle)
    def missing_lift(q):
        x=q['upper'][0]['refutation']
        if 'all_lifts' in x:x['all_lifts'].pop()
        else:x.clear()
    add('missing_wrap_branch',missing_lift)
    for name,q in mutations:assert not s.verify_fixed(M,q),name
    return [n for n,_ in mutations]

def adaptive_mutations(g,c):
    mut=[]
    def add(name,fn):
        q=copy.deepcopy(json.loads(json.dumps(c)));fn(q);mut.append((name,q))
    add('missing_bin',lambda q:q['upper']['branches'].pop())
    add('false_budget',lambda q:q.__setitem__('cost',q['cost']-1))
    add('repeated_or_float_action',lambda q:q['upper']['action'].__setitem__(0,0.0))
    add('missing_lower_action',lambda q:q['lower']['all_actions'].pop())
    def wrong_label(q):
        x=q['upper']
        while 'branches' in x:x=x['branches'][0]['next']
        x['label']=(x['label']+1)%len(g.M.hypotheses)
    add('wrong_terminal_label',wrong_label)
    for name,q in mut:assert not g.verify(q),name
    return [n for n,_ in mut]

def run():
    t=time.perf_counter()
    # Test arbitrary circular constraint systems, including cycles, loops,
    # full-circle arcs, exact boundaries, and disconnected nodes.
    counts={'feasible':0,'infeasible':0}
    for _ in range(1200):
        T=R.randrange(3,13);n=R.randrange(1,5)
        arcs=[(R.randrange(n),R.randrange(n),R.randrange(-2*T,2*T+1),R.randrange(T//2+2))
              for _ in range(R.randrange(0,9))]
        ref=grid(T,n,arcs)
        w,c=s.solve_arcs(T,n,arcs,True)
        assert (ref is None)==(w is None),(T,n,arcs)
        if w is None:
            assert s.verify_refutation(T,n,arcs,c);counts['infeasible']+=1
        else:
            assert s.valid_witness(T,n,arcs,w);counts['feasible']+=1
    # Directly enumerate two physically different worlds to independently
    # check the difference-of-phases reduction, including nonzero drift.
    pairs_checked=0
    for q in range(100):
        M=random_model(T=R.choice([4,6,8]),n=(3 if q<20 else 2),h=2,probes=R.randrange(1,5),levels=1)
        p=tuple(R.randrange(len(x.levels)+1) for x in M.probes)
        w,_=s.solve_arcs(M.T,len(M.nodes),s.pair_arcs(M,p,0,1))
        assert (w is not None)==ref_pair_two_worlds(M,p,0,1)
        if w is not None:check_realization(M,p,0,1,w)
        pairs_checked+=1
    # Independently enumerate fixed menus and compare every optimum.
    fixed={'optimal':0,'infeasible':0,'lower_witnesses':0}
    for _ in range(60):
        M=random_model()
        c=s.select_fixed(M)
        assert s.verify_fixed(M,json.loads(json.dumps(c)))
        assert c.get('cost')==grid_ref_fixed(M)
        fixed[c['status']]+=1
        for row in c['lower']:
            check_realization(M,row['plan'],*row['pair'],row['witness'])
            fixed['lower_witnesses']+=1
    # Adaptivity on exactly the same declared finite observation alphabet.
    adaptive={'optimal':0,'infeasible':0,'better_than_fixed':0}
    for _ in range(24):
        M=random_model(T=12,n=R.randrange(1,3),h=R.randrange(2,4),probes=R.randrange(2,5),levels=2)
        g=Game(M,3)
        c=g.solve();assert g.verify(json.loads(json.dumps(c)))
        assert c.get('cost')==ref_adaptive(M,3)
        fixed_b=g.fixed()
        if c['status']=='optimal':
            assert fixed_b is not None and c['cost']<=fixed_b['cost']
            if c['cost']<fixed_b['cost']:adaptive['better_than_fixed']+=1
        else:assert fixed_b is None
        adaptive[c['status']]+=1
    # Binary exact integer budgets: compare with exhaustive affordable N1,N2.
    for _ in range(200):
        c1=F(R.randrange(1,81),R.randrange(1,9));c2=F(R.randrange(1,81),R.randrange(1,9))
        cd=F(R.randrange(1,81),R.randrange(1,9))
        w1,w2,setup=R.randrange(1,4),R.randrange(1,4),R.randrange(0,5)
        ans=s.select_binary_repetitions(cd,[('bridge',c1,c2,w1,w2,setup)])
        row=ans['routes'][1];B=row['cost']-1-setup
        assert all(c1/n+c2/((B-w1*n)//w2)>=1
            for n in range(1,B//w1+1) if (B-w1*n)//w2>0)
        a,b=row['N'];assert c1/a+c2/b<1 and row['cost']==w1*a+w2*b+setup
    # Historical catalogues and purpose-built stress examples.
    certs={};examples={}
    for name,M in bank().items():
        c=s.select_fixed(M);assert s.verify_fixed(M,c)
        for row in c['lower']:check_realization(M,row['plan'],*row['pair'],row['witness'])
        examples[name]={'status':c['status'],'cost':c.get('cost'),'plan':c.get('plan'),
                        'lower_plans':len(c['lower']),'examined':c['examined']}
        certs[name]={'model':s.as_dict(M),'fixed':c}
        if name in ('shared_reading','three_edge_cycle','adaptive_four'):
            g=Game(M,6);a=g.solve();assert g.verify(a)
            assert a.get('cost')==ref_adaptive(M,6)
            examples[name].update(bins=6,fixed_binned=g.fixed(),adaptive_cost=a.get('cost'),adaptive_states=a['states'])
            certs[name]['bins']=6;certs[name]['adaptive']=a
    # Equality of closed intervals means actual common data.
    M=bank()['boundary_touch'];q=certs['boundary_touch']['fixed']
    row=next(x for x in q['lower'] if tuple(x['plan'])==(1,1))
    certs['boundary_touch']['explicit_overlap']=check_realization(M,row['plan'],*row['pair'],row['witness'])
    mutants=test_mutations(bank()['shared_reading'],certs['shared_reading']['fixed'])
    g=Game(bank()['adaptive_four'],6)
    mutants+=adaptive_mutations(g,certs['adaptive_four']['adaptive'])
    # Budget exhaustion is not a proof of infeasibility.
    limits=0
    for fn in (lambda:s.select_fixed(bank()['shared_reading'],limit=1),
               lambda:Game(bank()['three_edge_cycle'],6,world_limit=1),
               lambda:Game(bank()['adaptive_four'],6,state_limit=1).solve()):
        try:fn()
        except ValueError:limits+=1
        else:raise AssertionError('budget must fail closed')
    # The doubled-drift reduction is NOT sound for arbitrary drift cycles.
    T=12; d=(0,4,8); dr=[(0,1,2),(1,2,2),(2,0,2)]
    assert all(arc_ok(T,u,v,0,2*D,d) for u,v,D in dr)
    pts=[(0,a,b) for a,b in itertools.product(range(2*T),repeat=2)
         if all(arc_ok(2*T,u,v,0,2*D,(0,a,b)) for u,v,D in dr)]
    assert not any(all((x[k]-y[k])%(2*T)==2*d[k] for k in range(3)) for x in pts for y in pts)
    try:s.Model(T,('0','1','2'),('A','B'),(),tuple(dr)).validate()
    except ValueError:pass
    else:raise AssertionError('cyclic drift must be rejected')
    cycle_control={'period':T,'drift':dr,'difference':d,'doubled_constraints_feasible':True,
        'two_worlds_realizable':False,'half_tick_worlds_per_hypothesis':len(pts),
        'explanation':'Each world has three signed edge increments in [-2,2] and sum zero. Their differences must be +4 on every edge, hence sum 12, impossible.'}
    report={'seed':SEED,'graph_controls':counts,'physical_two_world_controls':pairs_checked,
            'random_fixed':fixed,'random_adaptive':adaptive,'binary_integer_budget_controls':200,
            'certificate_mutations_rejected':mutants,'budget_controls':limits,
            'cyclic_drift_counterexample':cycle_control,'examples':examples,'catalog_scan':scan(),'elapsed_seconds':time.perf_counter()-t}
    return report,certs
if __name__=='__main__':
    r,c=run()
    (ROOT/'resultados.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
    (ROOT/'certificados.json').write_text(json.dumps(c,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='catalog_scan'},indent=2,ensure_ascii=False))
