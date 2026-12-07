"""Verify odd torsion beyond the parity witness."""
from repair import relations,smith,relation
from itertools import combinations_with_replacement
import json
def null(rows,n,p):
    A=[[x%p for x in z] for z in rows];k=0;piv=[]
    for j in range(n):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[i],A[k]=A[k],A[i];v=pow(A[k][j],-1,p);A[k]=[x*v%p for x in A[k]]
        for i,z in enumerate(A):
            if i!=k and z[j]:A[i]=[(a-z[j]*b)%p for a,b in zip(z,A[k])]
        piv.append(j);k+=1
    for j in range(n):
        if j in piv:continue
        z=[0]*n;z[j]=1
        for i,k in enumerate(piv):z[k]=-A[i][j]%p
        yield z
def chars(rows,n,p):return [z for z in null(rows,n,p)]
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def main():
    out=[]
    for l in open('candidatos.txt'):
        trial,p,*a=map(int,l.split());n=len(a);L=relations(a,2);T=relations(a,3)
        info2=smith(L,n-2);info3=smith(L+T,n-2)
        assert info2['index'] and info2['index']%p==0
        # Both trivial gauge vectors always annihilate relations. A vector
        # seen by an order-three relation cannot be a trivial gauge vector.
        seen=None
        for z in chars(L,n,p):
            if any(dot(z,k)%p for k in T):
                seen=z;break
        assert seen is not None
        found=[]
        for left in combinations_with_replacement(a,3):
            found.append((sum(left),left))
        by={}
        for su,left in found:by.setdefault(su,[]).append(left)
        proof=None
        for bucket in by.values():
            for i,left in enumerate(bucket):
                for right in bucket[:i]:
                    r=relation(a,list(left),list(right))
                    if dot(seen,r)%p:
                        proof=(left,right,dot(seen,r)%p);break
                if proof:break
            if proof:break
        assert proof and all(dot(seen,k)%p==0 for k in L)
        row=dict(trial=trial,prime=p,offsets=a,two=info2,three=info3,phase_units_mod_p=seen,triple_relation=proof)
        out.append(row);print(row)
    json.dump(out,open('testigos_impares.json','w'),indent=2)
if __name__=='__main__':main()
