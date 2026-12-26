"""Findings 70 and 71. Passive, reflexive and causative as functions on verbs, and the Mirror Principle (Baker 1985).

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
from reciprocals import T1, W, lift, lk

P = W('s', T1)
R = W('o', P)
R2 = W('o', R)
T0 = lk('begun')                                                                        # a clause with an inceptive (finding 71). P and R with it are PB and RB
PB = W('s', T0)
RB = W('o', PB)
BASE = P, R, R2, PB, RB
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
    names = {P: 'x', R: 'yx', R2: 'zyx', PB: 'x', RB: 'yx'}[t]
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


# ---- North Sámi, from Julien (2013). Finding 71
CAUS_ILL = (R, R2, lambda r: lambda e: lambda t: lambda c: ('cause', c, r(t)(e)))        # the causee is in the illative. The other object is asked for after it, and is what the passive makes the subject
PASS2 = (R2, R, lambda r: lambda e: lambda x: r(e)(x)(SOME))                            # passes on that the causee is lacking


def begin(sorts):
    """-goahtit, with an object that is lacking or not. sorts: what it gives is another kind of clause, which the passive and the causative do not take"""
    p, r = (PB, RB) if sorts else (P, R)
    return [(P, p, lambda v: lambda x: ('begin', v(x))), (R, r, lambda v: lambda o: lambda x: ('begin', v(o)(x)))]


suit, boil = (P, lambda s: ('suit', s)), (P, lambda s: ('boil', s))
eat, hear = trans('eat'), trans('hear')
SAMI = {    # verb and suffixes: the meanings as reported, for each goal without a mark. INC: begin
    'heive-h-uvvo-, be adjusted': ([suit, CAUS, PASS], P, {('cause', SOME, ('suit', 'x'))}),
    'bora-h-uvvo-, be fed to': ([eat, CAUS_ILL, PASS2], R, {('cause', SOME, ('eat', 'y', 'x'))}),
    'gull-o-goahti-, begin to be heard': ([hear, PASS, 'INC'], P, {('begin', ('hear', SOME, 'x'))}),
    'duoldda-hiš-goahti-, begin to make boil': ([boil, CAUS, 'INC'], R, {('begin', ('cause', 'x', ('boil', 'y')))}),
    '*gulla-gohtto-juvvu-, begin-PASS': ([hear, 'INC', PASS], P, set()),
    '*duolda-goađi-h-, begin-CAUS': ([boil, 'INC', CAUS], R, set()),
}


def sami(name, sorts=True):
    words, goal, _want = SAMI[name]
    goals = {goal, {P: PB, R: RB}[goal]}
    return set().union(*[read([b if w == 'INC' else w for w in words], g, [plain]) for g in goals for b in begin(sorts)])


# ---- Pairs of suffixes in Chichewa, from Hyman (2003)
APP = [(P, R, lambda p: lambda b: lambda s: ('for', b, p(s))), (R, R2, lambda r: lambda b: lambda t: lambda s: ('for', b, r(t)(s)))]
SUFFIXES = {'C': [CAUS, CAUS_OBJECT], 'A': APP, 'R': [REFL, REFL2, (R2, R, lambda r: lambda t: lambda y: r(y)(t)(y))]}
cry = (P, lambda s: ('cry', s))
SCOPE = {   # what applies last is written last: (verb, goal, meaning)
    'CR': (tie, R, ('cause', 'x', ('tie', 'x', 'y'))), 'RC': (tie, R, ('cause', 'x', ('tie', 'y', 'y'))),
    'CA': (cry, R2, ('for', 'z', ('cause', 'x', ('cry', 'y')))), 'AC': (cry, R2, ('cause', 'x', ('for', 'z', ('cry', 'y')))),
    'AR': (tie, R, ('for', 'x', ('tie', 'x', 'y'))), 'RA': (tie, R, ('for', 'y', ('tie', 'x', 'x'))),
}
CHICHEWA = {'CR': ['CR', 'RC'], 'RC': ['RC'], 'CA': ['CA', 'AC'], 'AC': [], 'AR': ['AR', 'RA'], 'RA': []}     # order: scopes, as reported


def scopes(order, passing):
    """The scopes that an order of two suffixes has, when the suffixes in passing can pass on what the verb is lacking"""
    def derived(scope):
        verb, goal, want = SCOPE[scope]
        return any(want in {value(goal, m) for ws in product(stem(*verb), *[plain(f) + (passes(f) if a in passing else []) for a, f in zip(order, fs)]) for m in meanings(ws, goal)}
                   for fs in product(*[SUFFIXES[a] for a in order]))
    return [s for s in (order, order[::-1]) if derived(s)]


def failures():
    wrong = [(s, read(w, g, [plain])) for s, (w, g, want) in DATA.items() if read(w, g, [plain]) != want]
    for s, (w, g, want, k, _order) in NEEDS.items():
        other = first if k is passes else passes
        if read(w, g, [plain]) or read(w, g, [plain, other]) or read(w, g, [plain, k]) != want:
            wrong.append((s, read(w, g, [plain]), read(w, g, [plain, other]), read(w, g, [plain, k])))
    wrong += [(s, sami(s)) for s, (_w, _g, want) in SAMI.items() if sami(s) != want]
    if [s for s, (_w, _g, want) in SAMI.items() if sami(s, sorts=False) != want] != [s for s in SAMI if s[0] == '*']:
        wrong.append('sorts')
    # with a causative that passes on, only the two orders that are never found are wrong, and each has its own scope
    wrong += [(o, scopes(o, 'C')) for o, want in CHICHEWA.items() if scopes(o, 'C') != (want or [o])]
    wrong += [] if [o for o in CHICHEWA if scopes(o, '') != scopes(o, 'C')] == ['CR', 'CA'] else ['the causative']
    wrong += [] if scopes('RC', 'CR') == ['RC', 'CR'] else ['a reciprocal that passes on']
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
    for s in SAMI:
        print(f'{s:42}', *map(show, sami(s)) or ['none'], '| without sorts:', *map(show, sami(s, sorts=False)))
    for o, want in CHICHEWA.items():
        print(o, 'reported:', *want or ['none'], *[f'| {p or "none"} passing: ' + ' '.join(scopes(o, p)) for p in ('', 'C', 'CA', 'CAR')])
    print('wrong:', failures())
