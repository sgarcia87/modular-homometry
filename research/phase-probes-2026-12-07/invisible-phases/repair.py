"""Exact finite witness and its auxiliary-mode repairs."""
import itertools, json, math
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
A=(0,8,13,18,21,25,27,36,41,42)
def relations(a,order):
    cache={};out=[]
    for comb in itertools.combinations_with_replacement(range(len(a)),order):
        s=sum(a[i] for i in comb);v=[0]*len(a)
        for i in comb:v[i]+=1
        if s in cache:out.append([x-y for x,y in zip(v,cache[s])])
        else:cache[s]=v
    return out
def smith(M,target):
    D=smith_normal_form(Matrix(M),domain=ZZ)
    diag=[int(abs(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return {'rank':len(diag),'factors':diag,'index':math.prod(diag) if len(diag)==target else None}
def bez(a,b):
    if not b:return (abs(a),1 if a>=0 else -1,0)
    d,x,y=bez(b,a%b);return d,y,x-(a//b)*y
def eliminate_last(L):
    """Integer row operations: return the entire intersection with last coordinate 0."""
    out=[];pivot=None
    for row in L:
        if not row[-1]:out.append(row[:-1]);continue
        if pivot is None:pivot=row;continue
        a,b=pivot[-1],row[-1];g,u,v=bez(a,b)
        assert u*a+v*b==g>0
        out.append([-(b//g)*x+(a//g)*y for x,y in zip(pivot[:-1],row[:-1])])
        pivot=[u*x+v*y for x,y in zip(pivot,row)]
    return out
def relation(a,left,right):
    return [left.count(x)-right.count(x) for x in a]
def main():
    L=relations(A,2); L3=L+relations(A,3)
    s2=smith(L,len(A)-2); s3=smith(L3,len(A)-2)
    assert s2['index']==2 and s3['index']==1
    result=[]
    for extra in range(A[0]+1,A[-1]):
        if extra in A:continue
        a=A+(extra,);rows=relations(a,2);ind=smith(rows,len(a)-2)
        old=eliminate_last(rows);t=smith(old,len(A)-2)
        odd=next((x for x in old if x[A.index(25)]%2),None)
        assert t['index'] in (1,2) and (odd is not None)==(t['index']==1)
        if odd:assert sum(odd)==0 and sum(x*y for x,y in zip(odd,A))==0
        result.append(dict(auxiliary=extra,old_index=t['index'],all_index=ind['index'],witness=odd))
    a=A+(16,)
    l=relation(a,[8,8],[0,16]);r=relation(a,[16,25],[0,41])
    b=relation(a,[8,8,25],[0,0,41])
    assert [x+y for x,y in zip(l,r)]==b and b[-1]==0
    passed=[x['auxiliary'] for x in result if x['old_index']==1]
    print('two_pairs',s2,'three_pairs',s3)
    print('repairs',len(passed),'of',len(result),passed)
    print('non_repairs',[x['auxiliary'] for x in result if x['old_index']==2])
    print('bridge_16',l,r,b)
    with open('reparaciones.json','w') as f:json.dump(dict(two=s2,three=s3,frequency=A,checks=result,bridge16=[l,r,b]),f,indent=2)
if __name__=='__main__':main()
