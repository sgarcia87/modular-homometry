import json
from repair import eliminate_last,relations,relation,smith
for item,bridge in zip(json.load(open('testigos_impares.json')),[13,37]):
    a=tuple(item['offsets']);b=a+(bridge,)
    old=eliminate_last(relations(b,2))
    t=smith(old,len(a)-2)
    u,v,_=item['triple_relation']
    r1=relation(b,list(u[:2]),[0,bridge]);r2=relation(b,[bridge,u[2]],list(v)[1:])
    assert sum(x*y for x,y in zip(r1,b))==0 and sum(x*y for x,y in zip(r2,b))==0
    assert [x+y for x,y in zip(r1,r2)]==relation(b,list(u),list(v))
    assert t['index']==1
    print(a,bridge,t)
