"""Tupled pregroup grammar (Stabler, minimalist version) for Dem, Num, A and N.

An expression is a sorted tuple of (type, words). A type is a tuple of (atom, exponent):
exponent 0 is a plain type, -1 a left adjoint (written ^l), +1 a right adjoint (^r).
LEX holds the word forms; run() finds every full phrase that a choice of forms can build.
"""
from itertools import product
R={'n0':0,'n1':1,'n2':2,'n3':3}
le=lambda a,b:a==b or(a in R and b in R and R[a]<=R[b])
def T(s):
    o=[]
    for w in s.split():
        b,_,e=w.partition('^');o.append((b,e.count('r')-e.count('l')))
    return tuple(o)
def show(t):return ' '.join(b+('^'+('l'*-n if n<0 else 'r'*n) if n else '') for b,n in t)
def con(t):
    for i in range(len(t)-1):
        (a,n),(b,m)=t[i],t[i+1]
        if m==n+1 and (le(a,b) if n%2==0 else le(b,a)):yield t[:i]+t[i+2:]
atoms=lambda t:[b for b,n in t if n==0]
rl=lambda t:len(atoms(t))==1 and all(n>=0 for b,n in t[:[n for _,n in t].index(0)]) and all(n<=0 for b,n in t[[n for _,n in t].index(0):])
sat=lambda e:all(n==0 for t,_ in e for b,n in t)
def moves(e):   # Move then GCON (feature driven)
    for i in range(len(e)):
        for j in range(len(e)):
            if i!=j:
                (t,s),(u,v)=e[i],e[j]
                if not(sat((e[i],)) or sat((e[j],))) :continue
                rest=tuple(x for k,x in enumerate(e) if k not in(i,j))
                for c in con(t+u):
                    if len(t)+len(u)-2==len(c) and any(True for _ in[0]):yield tuple(sorted(rest+((c,s+v),)))
def proper(e):
    a=[x for t,_ in e for x in atoms(t)]
    return all(len(atoms(t))==1 for t,_ in e) and len(set(a))==len(a) and not any(True for t,_ in e for _ in con(t)) and not any(True for _ in moves(e))
def E(*c):return tuple(sorted((T(t),tuple(s.split())) for t,s in c))
LEX={'N':[('noun',E(('n0','N')))],
'A':[('basic',E(('n0^r n1','A'))),('lifted',E(('n1 n0^l','A'))),('loose',E(('n0^r n1',''),('a','A')))],
'Num':[('basic',E(('n1^r n2','Num'))),('lifted',E(('n2 n1^l','Num'))),('loose',E(('n1^r n2',''),('u','Num'))),('basic+a',E(('n1^r n2 a^l','Num')))],
'Dem':[('basic',E(('n2^r n3','Dem'))),('lifted',E(('n3 n2^l','Dem')))]+[('basic+'+k,E((f'n2^r n3 {t}','Dem'))) for k,t in(('a','a^l'),('u','u^l'),('a,u','u^l a^l'),('u,a','a^l u^l'))]}
for w in LEX.values():
    for n,e in w:assert all(rl(t) for t,_ in e) and proper(e),(n,e)
def run(items,restrict=True):
    out={};st=[(tuple(sorted(items)),())];seen=set()
    while st:
        s,h=st.pop()
        if s in seen:continue
        seen.add(s)
        if len(s)==1 and len(s[0])==1:
            t,w=s[0][0]
            if len(t)==1 and t[0][1]==0 and le(t[0][0],'n3') and t[0][0] in R:out.setdefault(' '.join(w),h+(s,))
        for i,e in enumerate(s):
            r=s[:i]+s[i+1:]
            for m in moves(e):st.append((tuple(sorted(r+(m,))),h+(s,)))
            for j in range(i+1,len(s)):
                f=s[j]
                if not restrict or(proper(e) and proper(f) and(sat(e) or sat(f))):
                    st.append((tuple(sorted(s[:i]+s[i+1:j]+s[j+1:]+(tuple(sorted(e+f)),))),h+(s,)))
    return out


WORDS = ['Dem', 'Num', 'A', 'N']


def orders(words=WORDS, restrict=True):
    """Every order the grammar allows for these words, with the choices of forms that give it."""
    out = {}
    for choice in product(*(LEX[w] for w in words)):
        for order in run([e for _, e in choice], restrict):
            out.setdefault(order, []).append(dict(zip(words, (name for name, _ in choice))))
    return out


if __name__ == '__main__':
    for order, forms in orders().items():
        print(f"{order:14s}", forms)
