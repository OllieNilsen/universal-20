"""Holmberg's Generalization without movement, after the remnant movement analysis in Nilsen (2003).

A clause is a tuple of two main pieces. The front piece (l) is the finite verb and whatever
stays with it. The rest (Xi) is everything added later: X says which detoured argument is
inside (r none, o object, i indirect object or participle, s subject or finite verb) and i is
the rank of the next adverb allowed. Weak pronouns have no detoured form.
"""
LET='rois'
def T(s):
    o=[]
    for w in s.split():
        b,_,e=w.partition('^');o.append((b,e.count('r')-e.count('l')))
    return tuple(o)
isr=lambda a:len(a)==2 and a[0] in LET and a[1].isdigit()
def le(a,b):return a==b or(isr(a) and isr(b) and LET.index(a[0])<=LET.index(b[0]) and a[1]>=b[1])
def con(t):
    for i in range(len(t)-1):
        (a,n),(b,m)=t[i],t[i+1]
        if m==n+1 and(le(a,b) if n%2==0 else le(b,a)):return t[:i]+t[i+2:]
satt=lambda t:len(t)==1 and t[0][1]==0
sat=lambda e:all(satt(t) for t,_ in e)
def moves(e):
    out=[]
    for i,(t,s) in enumerate(e):
        for j,(u,v) in enumerate(e):
            if i!=j and(satt(t) or satt(u)):
                c=con(t+u)
                if c is not None:out.append(tuple(sorted([x for k,x in enumerate(e) if k not in(i,j)]+[(c,s+v)])))
    return out
at=lambda t:next('R' if isr(b) else b for b,n in t if n==0)
def close(e):
    st=[e];seen={e};fin=set()
    while st:
        x=st.pop();m=moves(x)
        if not m:
            a=[at(t) for t,_ in x]
            if len(set(a))==len(a):fin.add(x)      # proper: no two pieces with the same atom
        for y in m:
            if y not in seen:seen.add(y);st.append(y)
    return fin
def E(*c):return tuple(sorted((T(t),tuple(s.split())) for t,s in c))
# silent forms: Xd = detoured, Xt = topic. A verb may take a detoured argument only if its lower arguments are detoured or topics too (order kept).
def A(w,k,top):return[E((k,w)),E((top,''),('x',w))]
def frames(args,det=True):
    out=[()]
    for n,forms in args:                        # lowest argument first
        nx=[]
        for f in out:
            for k in forms:
                if k.endswith('d') and(not det or any(x[-1] not in 'dt' for x in f)):continue
                nx.append(f+(k,))
        out=nx
    return [''.join(f'{k}^l ' for k in f) for f in out]
O_=('O',('o','w','od','ot'));I_=('I',('i','z','id','it'));S_=('S',('s','sd','st'))
def lex(w):
    b=w[0]
    if w=='x':return[E(('x','x'))]
    if w=='S':return A(w,'s','st')+[E(('sd',''),('fs',w)),E(('sw',''),('fs w^l',w))]
    if w=='Sw':return A(w,'s','st')
    if w=='Ow':return A(w,'w','ot')
    if w=='Iw':return A(w,'z','it')
    if w=='O':return A(w,'o','ot')+[E(('od',''),('fo',w))]
    if w=='I':return A(w,'i','it')+[E(('id',''),('fi',w))]
    if w=='v9':
        r=[E((f'l {f}',w),('r9','')) for a in([S_],[O_,S_],[O_,I_,S_]) for f in frames(a)]+[E(('l sw^l',w),('r9',''))]
        for a in([],[O_],[O_,I_]):
            for f in frames(a,False):r+=[E((f'h {f}',w)),E(('x',w),(f'k {f}',''))]
        return r
    if w=='v1':return[E((f'l {s}^l',w),('i9 h^l','')) for s in('s','sd','st')]+[E((f'l k^l {s}^l',w),('r9','')) for s in('s','st')]+[E(('h h^l',w))]
    if b=='v':return[E(('h h^l',w))]
    if w=='C':return[E(('e s1^l l^l',w))]
    i=int(w[1:]);r=[E((f'{L}{i} {L}{min(i+1,9)}^l',w)) for L in LET]
    if b=='f':r+=[E((f's{i} s{i+1}^l l^l',w))]
    return r
FOC=[E((f'{hi}{i} {lo}{i}^l f{hi}^l','')) for hi,lo in(('o','r'),('i','o'),('s','i')) for i in(1,2,3,4,5,6,7,8,9)]
CC=[E(('x^r c s1^l l^l','')),E(('x^r c s1^l','')),E(('l s^l',''),('i9 h^l',''))]   # last: silent auxiliary of embedded clauses
# Prepositional phrases, needed only for the ten newer judgements.
def lex_pp(w):
    if w=='P':return[E(('p','P'))]
    r=lex(w)
    if w=='v9':
        r=list(r)
        for a in([],[O_],[O_,I_]):
            for f in frames(a,False):r+=[E((f'h p^l {f}',w))]
        r+=[E(('l p^l '+f,w),('r9','')) for a in([S_],[O_,S_],[O_,I_,S_]) for f in frames(a)]
        # fronted verb phrase: arguments may stay with V in the topic; one left behind needs its lower ones left behind too (order rule)
        for p in('','p^l '):
            for o in('w','o'):
                r+=[E((f'x {p}{o}^l',w),('k','')),E((f'x {p}',w),(f'k {o}^l',''))]
            r+=[E((f'x {p}',w),('k',''))]+[E((f'x {p}{x}',w),(f'k {y}','')) for x,y in(('w^l z^l',''),('z^l','w^l'),('','w^l z^l'))]
    return r

def strings(ws,target=None,lex=lex):
    n=len(ws);ch={}
    ok=(lambda s:True) if target is None else (lambda s:not s or any(target[i:i+len(s)]==s for i in range(n)))
    def add(m,e,st):
        if e not in ch.setdefault(m,set()) and all(ok(s) for _,s in e):ch[m].add(e);st.append((m,e))
    st=[]
    for i,w in enumerate(ws):
        for e in lex(w):add(1<<i,e,st)
    while st:
        m,e=st.pop();a=sat(e)
        for f in FOC+CC:
            if a:
                fs=[t for t,_ in e]
                if f in FOC and T(f[0][0][2][0]) not in fs:continue
                for y in close(tuple(sorted(e+f))):add(m,y,st)
        for m2 in [k for k in ch if not k&m]:
            for g in list(ch[m2]):
                if a or sat(g):
                    for y in close(tuple(sorted(e+g))):add(m|m2,y,st)
    return {s for e in ch.get((1<<n)-1,()) if len(e)==1 for t,s in e if t in(T('c'),T('e'))}


def grammatical(words, lex=lex):
    return tuple(words) in strings(tuple(words), tuple(words), lex)


def check(item):
    name, good, words, new = item
    return name, bool(good), grammatical(words, lex_pp if new else lex), words


# The derivations in section 5 of the paper: words with their forms, added in order. The first adverb rank stands for "ikke".
TOPIC = 'st : ε, x : S'
CLOSE = 'x^r c s1^l l^l : ε'
CLAUSES = {
    'Jeg så ’n ikke': [('v9', 'l w^l st^l : v9, r9 : ε'), ('S', TOPIC), ('Ow', 'w : Ow'), ('a2', 'r2 r3^l : a2'), ('', CLOSE)],
    'Jeg har ikke sett ’n': [('v9', 'h w^l : v9'), ('Ow', 'w : Ow'), ('v1', 'l st^l : v1, i9 h^l : ε'), ('S', TOPIC), ('a2', 'i2 i3^l : a2'), ('', CLOSE)],
    'Kysset har jeg henne ikke': [('v9', 'k w^l : ε, x : v9'), ('Ow', 'w : Ow'), ('v1', 'l k^l s^l : v1, r9 : ε', ('S', 's : S')), ('a2', 'r2 r3^l : a2'), ('', CLOSE)],
    'Jeg så ikke Ola': [('v9', 'l od^l st^l : v9, r9 : ε'), ('S', TOPIC), ('O', 'od : ε, fo : O'), ('', 'o3 r3^l fo^l : ε'), ('a2', 'o2 o3^l : a2'), ('', CLOSE)],
}


def parse(text):
    return E(*((t.strip(), w.replace('ε', '')) for t, w in (p.split(' : ') for p in text.split(','))))


def show(e):
    return ',   '.join(' '.join(b + ('ˡ' * -n if n < 0 else 'ʳ' * n) for b, n in t) + ' : ' + (' '.join(w) or 'ε') for t, w in e)


def walk(steps):
    """Combine the forms in the order given. Every form must be in the lexicon and every step must be allowed."""
    def form(w, text):
        x = parse(text)
        assert x in (lex(w) if w else FOC + CC), text
        return x

    def join(e, x):
        assert sat(e) or sat(x), (e, x)
        done = close(tuple(sorted(e + x)))
        assert len(done) == 1, done
        return done.pop()
    e, out = None, []
    for w, text, *first in steps:
        x = form(w, text)
        for f in first:
            x = join(x, form(*f))
        e = x if e is None else join(e, x)
        out.append((w, text, show(e)))
    assert e[0][0] == T('c')
    return out, ' '.join(e[0][1])


if __name__ == '__main__' and '--derivations' in __import__('sys').argv:
    for clause, steps in CLAUSES.items():
        out, order = walk(steps)
        print(f'\n{clause}   ({order})')
        for w, text, result in out:
            print(f"  + {w:3s} {text}\n      = {result}")
elif __name__ == '__main__':
    from multiprocessing import Pool
    from judgements import D, NEW
    for title, data, new in (('Nilsen 2003', D, False), ('Nilsen 2005', NEW, True)):
        with Pool() as pool:
            done = pool.map(check, [(*d, new) for d in data], 1)
        print(title, sum(g == r for _, g, r, _ in done), 'of', len(done), 'right')
        for name, g, r, words in done:
            if g != r:
                print('  ', name, 'should be', 'good' if g else 'out', ':', ' '.join(words))
