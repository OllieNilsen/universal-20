# Three manners that exclude each other. A world: which manners hold. Plain: exactly one. allowed: any non-empty set. required: at most one.
from itertools import combinations
M='PIN'
def subsets(x,lo=0): return [frozenset(c) for k in range(lo,len(x)+1) for c in combinations(x,k)]
W={'plain':[frozenset(m) for m in M],'allowed':subsets(M,1),'required':[frozenset()]+[frozenset(m) for m in M]}
for name,ws in W.items():
    # negation: a complete answer 'not a' says that a is the only manner that does not hold
    print(name,'| not: complete answer possible:',any(len(set(M)-w)==1 for w in ws))
    # know whether: knows for a, and for no other manner. States are pairs (world, beliefs that include it)
    def states(): return [(w,B) for B in subsets(ws,1) for w in B]
    kw=lambda B,m: len({m in w for w in B})==1
    ans=[(w,B) for w,B in states() if kw(B,'P') and not kw(B,'I') and not kw(B,'N')]
    print('   know whether: complete answer possible:',bool(ans),'| always the same as "knows that not":',bool(ans) and all('P' not in x for _,B in ans for x in B),
          '| values of P when it holds:',{'P' in w for w,_ in ans})
    # her 'wonder': in all worlds that x wants, x knows whether a; for each other manner, in some such world x does not.
    st=states(); good=[s for s in st if kw(s[1],'P')]
    # a desire state is a set of such states; what do complete answers share?  Which wanted states can occur in one?
    need=lambda m:[s for s in good if not kw(s[1],m)]
    ok=bool(need('I')) and bool(need('N'))
    print('   wonder whether: complete answer possible:',ok,'| states that show "does not know whether I" have P in', {'P' in s[0] for s in need('I')})
