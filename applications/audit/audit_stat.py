# Auditoría independiente de "stationary coherence" con construcción propia del catálogo (base 6, K=3, alfa=4, e=1)
import itertools as it, numpy as np, math
def catalog(ss,K,al,e,c):
    r=len(ss); bs=[2*s for s in ss]; B=[1]; Wt=[0]
    for s,b in zip(ss,bs): B.append(b*B[-1]); Wt.append(b*Wt[-1]+s-1)
    v=lambda j,cj,i: max(0,i-ss[j]) if cj==0 else min(i,ss[j]-1)
    U=[sum(((l//B[j])%bs[j])*Wt[j]+v(j,c[j],(l//B[j])%bs[j]) for j in range(r)) for l in range(B[r])]
    p=[U[l] for l in range(B[r]) for h in range(al)]+[Wt[r]+e+U[l]+l*K+max(0,h-(al-1-K)) for l in range(B[r]) for h in range(al)]
    return np.array(p)
th=4*np.pi/3
for r in (1,2,3):
    al=4; ss=(3,)*r; D=[al*6**j for j in range(r)]; L=2*al*6**r
    P={c:catalog(ss,3,al,1,c) for c in it.product((0,1),repeat=r)}
    # 1) criterio de lags, directamente desde las palabras (sin la fórmula f)
    ok=True
    for d in range(1,L):
        for j in range(r):
            carries=False
            for c in P:
                if c[j]==1: continue
                c2=list(c); c2[j]=1; c2=tuple(c2)
                dp=(P[c2]-P[c])                      # cambio de fase relativo por capa
                if np.any(((dp[d:]-dp[:-d])*2)%3!=0): carries=True; break
            pred=not ((d%(6*D[j])==0) or (L-d<=D[j]))
            ok&=(carries==pred)
    print(f'r={r} (L={L}): criterio exacto de lags verificado desde las palabras: {ok}')
    if r>2: continue
    # 2) peine único d_j=L-5D_j: éxito de Helstrom con matrices densas
    z={c:np.exp(2j*np.pi*((2*P[c]-np.arange(L))%3)/3)/np.sqrt(L) for c in P}
    idx=np.arange(L); dl=idx[:,None]-idx[None,:]
    def rho(c,G): return G*np.outer(z[c],z[c].conj())
    def S(a,b,G): return 0.5+0.25*np.abs(np.linalg.eigvalsh(rho(a,G)-rho(b,G))).sum()
    for j in range(r):
        dj=L-5*D[j]; G=(dl%dj==0).astype(float)
        a=tuple([0]*r); b=list(a); b[j]=1; b=tuple(b)
        print(f'   bit {j}: peine d={dj}: Helstrom {S(a,b,G):.6f}  fórmula {0.5+2*math.sqrt(3)*D[j]/L:.6f}')
    # 3) cota universal: canales estacionarios aleatorios que ocultan k (peines modulados con periodo q en [L-D_k, L))
    if r==2:
        j,k=0,1; Dk=D[k]; bound=0.5+Dk/L; best=0; rng=np.random.default_rng(1)
        hidesk=True
        for trial in range(400):
            qs=rng.choice(np.arange(L-Dk,L),size=rng.integers(1,6),replace=False); w=rng.dirichlet(np.ones(len(qs))); psi=rng.uniform(0,2*np.pi,len(qs))
            G=sum(wi*(dl%q==0)*np.exp(1j*ph*np.round(dl/q)) for wi,q,ph in zip(w,qs,psi))
            assert np.linalg.eigvalsh(G).min()>-1e-10
            # comprobar que oculta k para todas las entradas
            for c in P:
                c2=list(c); c2[k]^=1; hidesk&= np.allclose(rho(c,G),rho(tuple(c2),G))
            for hi in (0,1):
                a=(0,hi); b=(1,hi); best=max(best,S(a,b,G))
        print(f'   cota (ocultar bit 1, leer bit 0): {bound:.4f}; mejor de 400 canales aleatorios admisibles: {best:.4f}; todos ocultan el bit 1: {hidesk}')
