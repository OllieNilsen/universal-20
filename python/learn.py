"""Iterated learning of noun phrase order: the first version of the simulation, in Python with numpy.

The Rust version in ../sim follows the same assumptions and is the one the web page runs.
"""
import itertools as it
from math import lgamma
from multiprocessing import Pool

import numpy as np

from derivations import frequencies

betaln=np.vectorize(lambda a,b:lgamma(a)+lgamma(b)-lgamma(a+b))
CODE={'Dem':0,'Num':1,'A':2,'N':3}
D={tuple(CODE[w] for w in o.split()):(int(r['languages']),int(r['genera']),float(r['adjusted_frequency'])) for o,r in frequencies().items()}
O=[p for p in D if list(p[:p.index(3)])==sorted(p[:p.index(3)])];assert len(O)==16
nest=lambda p:p[:p.index(3)+1]+tuple(sorted(p[p.index(3)+1:],reverse=True))
NE=[O.index(nest(p)) for p in O];LI=np.array([[m in p[:p.index(3)] for m in range(3)] for p in O],int)
SUB=[s for k in(1,2,3) for s in it.combinations(range(3),k)]
OUT=[(s,o) for s in SUB for o in it.permutations(s+(3,))]
SH=np.array([[tuple(x for x in p if x in o)==o for s,o in OUT] for p in O],float)   # what each language says for each subset
KO=np.array([1/np.prod(range(1,len(o)+1)) for s,o in OUT]);SI=np.array([SUB.index(s) for s,o in OUT])
F={'freq':np.array([D[p][2] for p in O],float),'genera':np.array([D[p][1] for p in O],float)}
def rank(x):
    x=np.round(np.asarray(x,float),12);return np.array([(x<v).sum()+((x==v).sum()+1)/2 for v in x])
rho=lambda a,b:np.corrcoef(rank(a),rank(b))[0,1]
def one(a):
    seed,H,W,R,learner=a;g=np.random.default_rng(seed)
    n=int(np.exp(g.uniform(np.log(5),np.log(300))));p2=g.uniform(.05,.3);p3=g.uniform(.005,.05);u=g.dirichlet([1,1,1]);eps=g.uniform(.01,.1);w=g.uniform(.01,.2);al=np.exp(g.uniform(np.log(.1),0));ka=np.exp(g.uniform(0,np.log(10)))
    ps=np.array([(1-p2-p3)*u[s[0]] if len(s)==1 else p2*u[s[0]]*u[s[1]] if len(s)==2 else p3 for s in SUB])
    t=ps[3:6].sum();ps[3:6]*=p2/t if t>0 else 1;ps/=ps.sum()
    say=(1-w)*SH+w*SH[NE] if W else SH                                  # speakers
    P=((1-eps)*say+eps*KO)*ps[SI]
    LL=np.log(((1-eps)*SH+eps*KO))                                      # child's model: allows errors, knows nothing of W
    k=LI.sum(1);pr=betaln(al+k,al+3-k) if H else np.zeros(16)
    # detoured grammars share the prior of their lift pattern equally: no built-in penalty for detours
    M=200;tot=np.zeros(16)
    for side,share in((0,579/720),(1,141/720)):
        q=pr+(np.log(ka)*(LI[:,R]==side) if R is not None else 0);T=np.zeros((16,16))
        for i in range(16):
            c=g.multinomial(n,P[i]/P[i].sum(),size=M);s=c@LL.T+q
            s=s+(1e-6 if learner=='map' else 1)*g.gumbel(size=s.shape);T[i]=np.bincount(s.argmax(1),minlength=16)/M
        T=.998*T+.002/16;v=np.ones(16)/16
        A=np.vstack([T.T-np.eye(16),np.ones(16)]);v=np.linalg.lstsq(A,np.r_[np.zeros(16),1],rcond=None)[0].clip(0)
        tot+=share*v/v.sum()
    return tot
if __name__=='__main__':
    N=400;V={}
    for l in('map','sample'):
        for name,(H,W,R) in {'none':(0,0,None),'H':(1,0,None),'W':(0,1,None),'R':(0,0,2),'H+W':(1,1,None),'H+R':(1,0,2),'W+R':(0,1,2),'H+W+R':(1,1,2),'ctrl Dem':(1,1,0),'ctrl Num':(1,1,1)}.items():V[l,name]=(H,W,R,l)
    with Pool() as p:res=p.map(one,[(s,)+v for v in V.values() for s in range(N)],50)
    f=F['freq'];oth=[i for i,p in enumerate(O) if p not in((3,2,1,0),(0,1,2,3))];g=np.random.default_rng(1);out={}
    print('learner sources   rho16 (p shuffle) | rho other 14 | genera | median single run [5%,95%]')
    for j,(k,v) in enumerate(V.items()):
        X=np.array(res[j*N:(j+1)*N]);m=X.mean(0);out[k]=m;r=rho(m,f);pv=np.mean([rho(m,g.permutation(f))>=r for _ in range(4000)]);rr=[rho(x,f) for x in X if np.ptp(x)>1e-9]
        print(f'{k[0]:7s}{k[1]:9s} {r:.2f} ({pv:.4f}) | {rho(m[oth],f[oth]):.2f} | {rho(m,F["genera"]):.2f} | {np.median(rr):.2f} [{np.quantile(rr,.05):.2f},{np.quantile(rr,.95):.2f}]')
    W='Dem Num A N'.split();a=out['map','H+W+R'];b=out['sample','H+W+R']
    print('\nshare % (within the 16): actual, map, sample')
    for i in np.argsort(-f):print(f"{' '.join(W[x] for x in O[i]):13s} {100*f[i]/f.sum():5.1f} {100*a[i]:5.1f} {100*b[i]:5.1f}")
