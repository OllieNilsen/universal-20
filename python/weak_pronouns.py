"""Weak pronouns: can the condition 'weak' in one_rule_clauses.py be derived?

A verb wants its object, e -o o. A full noun phrase is lifted in the lexicon, (e -o o) -o o. A weak pronoun is a plain e, so it has to be lifted in
the derivation. Assume that a need created by such a lift cannot be passed on by another lift. Then *ikke Ola* can be a phrase that still wants the
verb and is lifted again, but *ikke 'n* cannot.

After a fronted verb the subject may be low, as in the remnant VP of Nilsen (2003): kysset har [jeg 'a] ikke. The open argument of *jeg 'a* is that of
*jeg*, so the phrase can be lifted over *har*. Without the low subject, this order is lost unless the fronted verb waits (wait=True).

Versions compared: none; stipulated (the old condition); strict (a pronoun combines only with the verb and its arguments);
subject (or with a subject too); need (the assumption above)."""
from functools import cache

import one_rule_clauses as m
from judgements import D, NEW
from one_rule_clauses import AUX, C, FIN, OBJ, PP, SUBJ, V, adverb, argument, helper


def low_auxiliary(seq):
    """An auxiliary that is not in second position may be just above the verb: kysset tror jeg ikke at han [har 'a]."""
    return tuple((V - 1 + (k - AUX) / 100 if AUX < k < OBJ - 1 and w[0] == 'v' else k, w) for k, w in seq)


def analyses(words, low=True):
    for seq, finite, fronted in subjects(words, low):
        yield seq, finite, fronted
        if low and low_auxiliary(seq) != seq:
            yield low_auxiliary(seq), finite, fronted


def subjects(words, low):
    for seq, finite, fronted in m.analyses(words):
        yield seq, finite, fronted
        high = [i for i, (k, w) in enumerate(seq) if w[0] == 'S' and k % 1 == .5]
        if low and high and fronted:
            for level in (SUBJ, OBJ + .5):                        # below or above the indirect object
                yield tuple((level if i in high else k, w) for i, (k, w) in enumerate(seq)), finite, fronted


weakw=lambda w:w[1][-1]=='w'
def derivable(seq, finite, fronted, on, W, silent=()):
    """silent: a phrase with the verb that waits; seq is then the main part."""
    allw=silent+seq
    lv=sorted(k for k,_ in allw)
    if len(set(lv))<len(lv): return False
    rank={k:i for i,k in enumerate(lv)}
    def span(s,q):
        r=[rank[k] for k,_ in s+(silent if q else ())]; return min(r),max(r)
    ok=lambda s,q:(lambda a:a[1]-a[0]+1==len(s)+(len(silent) if q else 0))(span(s,q))
    hasV=lambda s,q:q or any(k==V for k,_ in s)
    args=lambda s:all(argument(w) or w[0]==V for w in s)
    @cache
    def build(s,q):
        if not s: return q
        if not ok(s,q): return False
        if len(s)==1 and not q: return True
        lo,_=span(s,q)
        # lifted: the first word is taken by the rest
        if rank[s[0][0]]==lo and (len(s)>1 or q) and take(s[0],s[1:],q) and build(s[1:],q): return True
        for c in range(0 if q else 1,len(s)):
            for ql in ((True,False) if q else (False,)):
                x,y=s[:c],s[c:]
                if not x and not ql: continue
                qr=q and not ql
                if qr: continue                       # the verb is innermost, so it is on the argument side
                if span(x,ql)[0]==span(y,qr)[1]+1 and join(x,y,ql) and build(x,ql) and build(y,qr): return True
        return False
    def take(i,x,q):
        whole=hasV(x,q)
        if not x: return i[0]!=FIN and not argument(i)  # only the silent verb phrase
        if 'arguments' in on and argument(i) and x[0][0]!=PP: return False
        if 'second' in on and adverb(i) and finite and whole and not (x[0][1][0]=='f' or adverb(x[0]) or i[1][0]=='f' and x[0][0]==V): return False
        if weakw(x[0]):
            if W=='stipulated' and adverb(i): return False
            if W in('strict','subject') and not whole: return False
            if W=='need' and not whole: return False
        return i[0]!=FIN or whole!=(fronted and not silent)
    def join(x,y,q):
        if y[0][0]==FIN: return fronted and not silent
        if x and 'arguments' in on and x[-1][0]==PP and argument(y[0]): return False
        if W in('strict','subject'):
            if weakw(y[0]):
                if len(y)>1: return False             # an unlifted pronoun has nothing to combine with there
                if not (args(x) and (hasV(x,q) or W=='subject' and not any(map(weakw,x)))): return False
            if x and weakw(x[0]) and not hasV(x,q): return False
        if 'modifiers' in on:
            if any(k>=V-1 for k,_ in x) and not finite and any(map(helper,y)): return False  # x contains a verb
            if any(map(helper,x)) and helper(max(y)) or any(helper(w) and not adverb(w) for w in y): return False
        return max(y)[0] not in (C,FIN)
    return build(seq,bool(silent))
def gram(words,on=frozenset({'arguments','modifiers','second'}),W='need',wait=False,low=True):
    for seq,fin,fr in analyses(tuple(words),low):
        if seq and seq[0][0]==0 and seq[0][1]!='C': continue
        if derivable(seq,fin,fr,on,W): return True
        if wait and fr:
            for c in range(1,len(seq)):
                if any(k==V for k,_ in seq[:c]) and derivable(seq[:c],fin,False,on,W) and derivable(seq[c:],fin,True,on,W,seq[:c]): return True
    return False
three=frozenset({'arguments','modifiers','second'})
def embedded(words):
    """An embedded clause whose verb is in front of the main clause: C S h Ow is "at han har 'a" (h = har)."""
    level = {'C': C, 'a4': 14, 'Ow': OBJ, 'O': OBJ}
    for subject in (13.5, 14.5):
        for har in (AUX + 1, V - 1):
            seq = tuple((subject if t == 'S' else har if t == 'h' else level[t], 'v1' if t == 'h' else t) for t in words.split())
            if derivable(seq, False, False, three, 'need'):
                return True
    return False


if __name__=='__main__':
    full=three|{'weak'}
    assert all(gram(w,three,'stipulated',False,False)==m.grammatical(w,full) for _,_,w in D+NEW)
    assert all(gram(w,frozenset(),'none',False,False)==m.grammatical(w,frozenset()) for _,_,w in D+NEW)
    for on,lab in((three,'conditions 1-3'),(frozenset(),'no conditions')):
        for wait in(False,True):
            for W in('none','stipulated','strict','subject','need'):
                bad=[(n,'*' if not g else '',' '.join(w)) for n,g,w in D+NEW if gram(w,on,W,wait)!=bool(g)]
                print(f'{lab:15} fronted verb waits={wait!s:5} {W:11} right {61-len(bad)}/61  wrong:',' | '.join(f'{b[1]}{b[2]} ({b[0]})' for b in bad) if on else len(bad))
    print()
    for s in ("S v9 Ow a4","S v9 a4 Ow","S v9 a4 O","S v9 O a4","S v1 a4 v9 Ow","S v1 Ow a4 v9","S v1 a4 v9 O","C S a4 v9 Ow","C S Ow a4 v9","v9 v1 S Ow a4","v9 v1 S a4 Ow","v9 v1 S a4 O","x v9 a4 S Ow"):
        print(f'{s:16}',{(W,wt):gram(s.split(),three,W,wt) for W in('none','strict','subject','need') for wt in(False,True)})
