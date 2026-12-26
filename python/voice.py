"""Finding 70. Passive, reflexive and causative as functions on verbs, and the Mirror Principle (Baker 1985).

P = s -o t      lacks a subject: an intransitive verb, or a verb phrase
R = o -o P      lacks an object too: a transitive verb
REFL, REC       R -o P      R(y)(y)             the type of seg selv and each other
PASS            R -o P      someone R(x)        the same type, but the object that is lacking becomes the subject
CAUS            P -o R      c makes o P         the other way around
                R -o R      c has o R-ed        the causee is not expressed (Quechua, la seg)
                R -o (o -o R)                   the causee is an object (Bemba)
R and P are functors, so a verb is not kept. If it comes before what takes it, it has to ask for that: (C -o Z) -o Z. The entries of a morpheme A -o B are
PLAIN     A -o B, and with its result lifted
PASSES    (C -o A) -o (C -o B): passes on that C is lacking, as in findings 62 to 65
FIRST     (B -o D) -o (A -o D): asks for what takes it before it asks for what it takes. A verb that takes its object before the infinitive, as in let them go, has this type

python3 voice.py"""
from itertools import permutations, product

from meanings import meanings
from reciprocals import T1, W, lift

P = W('s', T1)
R = W('o', P)
R2 = W('o', R)
BASE = P, R, R2
RESULTS = BASE + tuple(lift(b, a) for b in BASE for a in BASE)
SOME = 'someone'


def lifts(t, v):
    """A phrase, and the same phrase when it asks for a phrase that lacks it"""
    return [(t, v)] + [(lift(t, z), lambda F: F(v)) for z in RESULTS]


def stem(t, v):
    return lifts(t, v)


def plain(f):
    a, b, m = f
    return [(W(a, b), m)] + [(W(a, lift(b, z)), lambda x: lambda F: F(m(x))) for z in BASE]


def passes(f):
    a, b, m = f
    return [(W(W(c, a), W(c, b)), lambda G: lambda x: m(G(x))) for c in BASE]


def first(f):
    a, b, m = f
    return [(W(W(b, d), W(a, d)), lambda F: lambda x: F(m(x))) for d in BASE]


# ---- verbs and morphemes
trans = lambda name: (R, lambda o: lambda s: (name, s, o))
REFL = (R, P, lambda r: lambda y: r(y)(y))
REFL2 = (R2, R, lambda r: lambda t: lambda y: r(t)(y)(y))                              # passes on that a second object is lacking
PASS = (R, P, lambda r: lambda x: r(x)(SOME))
CAUS = (P, R, lambda p: lambda o: lambda c: ('cause', c, p(o)))
CAUS_NO_CAUSEE = (R, R, lambda r: lambda o: lambda c: ('cause', c, r(o)(SOME)))
CAUS_OBJECT = (R, R2, lambda r: lambda t: lambda e: lambda c: ('cause', c, r(t)(e)))
control = lambda name: (R, R, lambda r: lambda o: lambda s: (name, s, r(o)(s)))          # avoid, try: passes on that the object is lacking


def value(t, m):
    """A meaning with the arguments x (the subject), y and z"""
    names = {P: 'x', R: 'yx', R2: 'zyx'}[t]
    for a in names:
        m = m(a)
    return m


def read(words, goal, kinds):
    """The meanings of the string. words: verbs (type, meaning) and morphemes (a, b, meaning)"""
    entries = [stem(*w) if len(w) == 2 else sum((k(w) for k in kinds), []) for w in words]
    return {value(goal, m) for ws in product(*entries) for m in meanings(ws, goal)}



def orders(tree, goal, kinds):
    """The orders of 1 > 2 > 3 that are derived with the meaning 1(2(3))"""
    one, two, three = tree
    want = value(goal, one[2](two[2](three[1])))
    return [''.join(str(i + 1) for i in o) for o in permutations(range(3)) if want in read([tree[i] for i in o], goal, kinds)]


SCOPES = {'cause (be beaten)': ((CAUS, PASS, trans('beat')), R), 'be (caused to sleep)': ((PASS, CAUS, (P, lambda s: ('sleep', s))), P),
          'have oneself beaten': ((REFL, CAUS_NO_CAUSEE, trans('beat')), P), 'be tried to repair': ((PASS, control('try'), trans('repair')), P)}
MIRROR = [o for o in (''.join(p) for p in permutations('123')) if o not in ('213', '312')]     # 2 is next to 3, so what applies first is closer to the verb

beat, see, tie = trans('beat'), trans('see'), trans('tie')
# string: (morphemes in their order, goal, meanings as reported). x: the subject, y: the object, z: a second object
DATA = {
    'maqa-naku-chi (Quechua)': ([beat, REFL, CAUS], R, {('cause', 'x', ('beat', 'y', 'y'))}),
    'maqa-chi-ku (Quechua)': ([beat, CAUS_NO_CAUSEE, REFL], P, {('cause', 'x', ('beat', SOME, 'x'))}),
    'mon-an-ya (Bemba)': ([see, REFL, CAUS], R, {('cause', 'x', ('see', 'y', 'y'))}),
    'mon-eshy-ana (Bemba)': ([see, CAUS_OBJECT, REFL2], R, {('cause', 'x', ('see', 'x', 'y'))}),
    "na'-in-saolak (Chamorro)": ([CAUS, PASS, trans('spank')], R, {('cause', 'x', ('spank', SOME, 'y'))}),
    'mal-es (Norwegian)': ([trans('paint'), PASS], P, {('paint', SOME, 'x')}),
    'reparieren versucht wurde (German)': ([trans('repair'), control('try'), PASS], P, {('try', SOME, ('repair', SOME, 'x'))}),
}
NEEDS = {   # not derived with plain entries: which others are needed
    'mang-its-an, cause (tie each other) (Chichewa)': ([tie, CAUS, REFL], R, {('cause', 'x', ('tie', 'y', 'y'))}, passes, '312'),
    'unngå-s å gjøre (Norwegian)': ([control('avoid'), PASS, trans('do')], P, {('avoid', SOME, ('do', SOME, 'x'))}, first, '213'),
    'la seg behandle (Norwegian)': ([CAUS_NO_CAUSEE, REFL, trans('treat')], P, {('cause', 'x', ('treat', SOME, 'x'))}, first, '213'),
}


def failures():
    wrong = [(s, read(w, g, [plain])) for s, (w, g, want) in DATA.items() if read(w, g, [plain]) != want]
    for s, (w, g, want, k, _order) in NEEDS.items():
        other = first if k is passes else passes
        if read(w, g, [plain]) or read(w, g, [plain, other]) or read(w, g, [plain, k]) != want:
            wrong.append((s, read(w, g, [plain]), read(w, g, [plain, other]), read(w, g, [plain, k])))
    for s, (tree, goal) in SCOPES.items():
        got = [orders(tree, goal, ks) for ks in ([plain], [plain, passes], [plain, first])]
        if got != [MIRROR, sorted(MIRROR + ['312']), sorted(MIRROR + ['213'])]:
            wrong.append((s, got))
    return wrong


def show(m):
    return m if isinstance(m, str) else f"{m[0]}({', '.join(map(show, m[1:]))})"


if __name__ == '__main__':
    for s, (tree, goal) in SCOPES.items():
        print(f'{s:24} plain:', *orders(tree, goal, [plain]), '| passes:', *orders(tree, goal, [plain, passes]), '| first:', *orders(tree, goal, [plain, first]))
    for s, (w, g, _want) in DATA.items():
        print(f'{s:38}', *map(show, read(w, g, [plain])))
    for s, (w, g, _want, k, o) in NEEDS.items():
        print(f'{s:38}', o, 'plain:', *map(show, read(w, g, [plain])) or ['none'], f'| {k.__name__}:', *map(show, read(w, g, [plain, k])))
    print('wrong:', failures())
