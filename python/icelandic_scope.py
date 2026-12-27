"""Finding 106. The scope of quantifiers in Icelandic, from their types. Data: Svenonius (2000 and the paper on the PIC), Engels (2011), Christensen (2005).

Two kinds of noun phrases:
individual     o, and what lifting makes of it: (o -o fin) -o fin and so on. An indefinite is f(books), and f can be closed anywhere above the place where it is used (atom) or where it asks (lifted): findings 93 and 95
quantifier     acts where it asks. It has two types:
  moved        (o -o (v -o fin)) -o (v -o q)     scope over the missing verb v. This is not a lifted type, since what it gives is not what it asks for
  low          (o -o part) -o ((part -o fin) -o q)   the same place, and scope below the missing verb. Only with low=True
  in situ      (o -o part) -o part               asked for by the participle. Scope just above that verb
Finite auxiliaries are verbs in front, and leave a missing verb behind like the others. In finding 103 they did not. So a quantifier always asks for a phrase that lacks a verb, and a variety chooses which

python3 icelandic_scope.py"""
from itertools import product

from meanings import meanings
from reciprocals import W, lk

a = lambda name: W('X', lk(name))                                                       # nothing here is kept: every phrase lacks an X, which no word gives (finding 54)
O, D, PP, F, VF, S, CP = (a(n) for n in ('o', 'd', 'pp', 'f', 'vf', 's', 'cp'))
fin, q, r = a('fin'), a('qfin'), a('rfin')
part, inf, at0, at1 = a('part'), a('inf'), a('at0'), a('at1')                           # at0: below an auxiliary. at1: control, where the verb is higher
AUX = [W(k, fin) for k in (part, inf, at0)]
ICELANDIC = AUX + [W(PP, fin)]                                                          # the missing verbs that a moved quantifier accepts
TOP = {part: AUX[0], inf: AUX[1], at0: AUX[2]}


def ends(k):
    """A nonfinite verb phrase, and the same lifted over the auxiliary"""
    return [(k, lambda p: p)] + ([(W(TOP[k], fin), lambda p: lambda v: v(p))] if k in TOP else [])


def nonfinite(name, k):
    """verb + o: with an individual, and with a quantifier in situ"""
    return [t for out, up in ends(k) for t in (
        (W(O, out), lambda x, up=up: up((name, x))),
        (W(W(W(O, k), k), out), lambda e, up=up: up(e(lambda x: (name, x)))))]


def two_objects(name, k):
    return [t for out, up in ends(k) for t in (
        (W(D, W(O, out)), lambda y, up=up: lambda x: up((name, y, x))),
        (W(W(W(D, k), k), W(O, out)), lambda e, up=up: lambda x: up(e(lambda y: (name, y, x)))),
        (W(D, W(W(W(O, k), k), out)), lambda y, up=up: lambda e: up(e(lambda x: (name, y, x)))))]


def above(op, x, k):
    """a nonfinite verb with a clause or verb phrase x, which also passes on that an object is lacking"""
    f = (lambda p: (op, p)) if op else (lambda p: p)
    return [t for out, up in ends(k) for t in ((W(x, out), lambda p, up=up: up(f(p))), (W(W(O, x), W(O, out)), lambda P, up=up: lambda x: up(f(P(x)))))]


def in_front(v, m, F=F):
    return [(W(W(v, y), F), lambda R: R(m)) for y in (fin, q, r)] + ([(W(W(O, W(v, fin)), W(O, F)), lambda R: lambda x: R(x)(m))] if F == VF else [])


def adverb(op):
    return [(W(fin, r), lambda p: (op, p))] + [(W(W(v, y), W(v, r)), lambda R: lambda v: (op, R(v))) for v in AUX + [W(O, fin)] for y in (fin, q)]


def individual(name, f=True):
    """f: indefinite. As an object, or lifted when its verb is in front. The lifted one can also shift over an adverb"""
    x = ('f' if f else 'the', name)
    return [(O, x), (W(W(O, fin), fin), lambda v: ('here', v(x)))] + [(W(W(fin, t), W(W(O, fin), t)), lambda R: lambda v: ('here', R(v(x)))) for t in (r,)]


def quantifier(name, vs, c=O, situ=True, low=False):
    m = lambda R: lambda v: (name, R(name + "'")(v))
    out = [(W(W(c, W(v, fin)), W(v, q)), m) for v in vs]
    out += [(W(W(D, W(O, W(v, fin))), W(D, W(v, q))), lambda R: lambda y: lambda v: (name, R(y)(name + "'")(v))) for v in vs if c == O]
    out += [(W(W(D, W(v, q)), W(v, q)), m) for v in vs if c == D]
    out += [(W(W(D, W(O, W(v, fin))), W(O, W(v, q))), lambda R: lambda x: lambda v: (name, R(name + "'")(x)(v))) for v in vs if c == D]
    if low:
        out += [(W(W(c, v[0]), W(v, q)), lambda P: lambda v: v((name, P(name + "'")))) for v in vs if v in AUX]
    if situ:
        out += [(W(W(c, x), x), lambda P: (name, P(name + "'"))) for x in (part, inf)]
    return out + [(W(W(O, fin), fin), lambda v: (name, v(name + "'")))] * (c == O) + [(W(W(W(O, fin), fin), W(W(D, W(O, fin)), fin)), lambda R: lambda v: (name, R(v(name + "'"))))] * (c == D)


def lexicon(vs=ICELANDIC, low=False):
    many = lambda n: individual(n) + quantifier(n, vs, situ=False, low=low)
    out = {'margar-bækur': many('many'), 'margt': many('many'), 'þrjár-bækur': many('three'), 'nokkrar-myndir': many('some'), 'eitthvað': individual('some'),
           'fáar-bækur': quantifier('few', vs), 'ekkert': quantifier('no', vs, low=low), 'engin-stig': quantifier('no', vs, low=low), 'engan': quantifier('no', vs),
           'allar-bækur': quantifier('every', vs), 'bókina': individual('book', False),
           'hverju-vitni': quantifier('every', vs, D), 'öllum': quantifier('every', vs, D), 'ýmsum': quantifier('various', vs, D), 'Sveini': [(D, 'Svein')],
           'hefur': in_front(AUX[0], lambda p: ('have', p)), 'getur': in_front(AUX[0], lambda p: ('can', p)), 'mun': in_front(AUX[1], lambda p: ('will', p)),
           'þarft': in_front(AUX[2], lambda p: ('must', p)), 'gæti': in_front(AUX[0], lambda p: ('can', p), VF),
           'las': in_front(W(O, fin), lambda x: ('read', x)), 'sagði': in_front(W(D, W(O, fin)), lambda y: lambda x: ('tell', y, x)),
           'ekki': adverb('not'), 'ennþá': adverb('yet'),
           'lesið': nonfinite('read', part), 'keypt': nonfinite('buy', part), 'fengið': nonfinite('get', part), 'lesa': nonfinite('read', inf), 'segja': nonfinite('say', inf),
           'sagt': two_objects('tell', part), 'sýnt': two_objects('show', part),
           'viljað': above('want', inf, part) + above('want', CP, part), 'vitað': above('know', CP, part), 'lofað': above('promise', at1, part), 'hafa': above('have', part, inf),
           'að': above(None, inf, at0) + above(None, inf, at1) + above(None, S, CP), 'hún': [(W(VF, S), lambda p: p), (W(W(O, VF), W(O, S)), lambda P: P)]}
    return out


def closings(m):
    """The formulas where every f has been closed. Below 'here', the f of a lifted phrase cannot be closed"""
    def find(m, path=()):
        if not isinstance(m, tuple):
            return []
        return [(m[1], path)] if m[0] == 'f' else [y for i, x in enumerate(m[1:], 1) for y in find(x, path + (i,))]

    def put(m, path, new):
        return new(m) if not path else m[:path[0]] + (put(m[path[0]], path[1:], new),) + m[path[0] + 1:]

    found = find(m)
    if not found:
        return {m}
    name, path = found[0]
    above, x = [], m                                                                     # what contains the f, from the top
    for i in path:
        above.append(x)
        x = x[i]
    here = [i for i, x in enumerate(above) if x[0] == 'here']
    used = put(m, path, lambda x: name + "'")
    return {y for i in range(here[-1] + 1 if here else len(above)) for y in closings(put(used, path[:i], lambda x: (name, x)))}


def scope(m):
    """The operators from the top. The arguments of a verb are not operators here"""
    out = []
    while isinstance(m, tuple) and len(m) == 2 and isinstance(m[1], tuple):
        if m[0] != 'here':
            out.append(m[0])
        m = m[1]
    return ' '.join(out)


def readings(string, vs=ICELANDIC, have=False, low=False):
    lex, out = lexicon(vs, low), set()
    for ws in product(*[lex[w] for w in string.split()]):
        for m in meanings(list(ws), F):
            out |= {scope(x) for x in closings(m)}
    return out if have else {' '.join(w for w in s.split() if w != 'have') for s in out}


# with the readings that are reported. 'have' is only shown where it matters. 'can' is left out in 27a, 54b and 54c, where Svenonius only gives the scope with regard to 'want'
DATA = [('51a', 'sagði öllum eitthvað', {'every some', 'some every'}),
        ('51b', 'hefur viljað lesa margar-bækur', {'want many', 'many want'}),
        ('54a', 'hefur margar-bækur viljað lesa', {'many want'}),
        ('27a', 'hefur viljað að hún gæti keypt margt', {'want many', 'many want'}),
        ('54b', 'hefur viljað að hún gæti margt keypt', {'want many'}),
        ('54c', 'hefur margt viljað að hún gæti keypt', {'many want'}),
        ('53a', 'hefur sýnt hverju-vitni nokkrar-myndir', {'every some', 'some every'}),
        ('53b', 'hefur nokkrar-myndir sýnt hverju-vitni', {'some every'}),
        ('53c', 'hefur hverju-vitni sýnt nokkrar-myndir', {'every some', 'some every'}),
        ('56a', 'hefur ýmsum ekkert sagt', {'various no'}),
        ('52a', 'las ekki þrjár-bækur', {'not three', 'three not'}),
        ('52b', 'las þrjár-bækur ekki', {'three not'}),
        ('37c', 'getur engan keypt', {'no can'}),
        ('39c', 'þarft ekkert að segja', {'no must'})]
# only the word order is reported here
ORDERS = [('29c', 'getur fáar-bækur ennþá lesið', False), ('29b', 'getur ennþá fáar-bækur lesið', True), ('50b', 'las fáar-bækur ennþá', False), ('50c', 'las ennþá fáar-bækur', True), ('25a', 'mun margt hafa viljað lesa', True),
          ('25b', 'mun hafa margt viljað lesa', False), ('25c', 'mun hafa viljað margt lesa', False), ('26b', 'hefur margar-bækur lofað að lesa', True),
          ('11c', 'hefur bókina ennþá lesið', False), ('15', 'hefur bókina lesið', False), ('29d', 'las bókina ennþá', True), ('42a', 'hefur ekkert sagt Sveini', True)]
ZERO = 'hefur fengið engin-stig'                                                        # 'I scored zero points', and not 'I have not received points' (Christensen)
MOVED = 'hefur engin-stig fengið'                                                       # both readings (Christensen). In Danish, only the second
PREDICTED = ['hefur viljað lesa fáar-bækur', 'hefur viljað lesa allar-bækur', 'hefur viljað lesa ekkert', 'hefur ekkert ýmsum sagt', 'hefur vitað að hún gæti keypt margt', 'hefur hverju-vitni nokkrar-myndir sýnt']


def seen(n, s, low=False):
    return {' '.join(w for w in x.split() if w != 'can' or 'gæti' not in s) for x in readings(s, low=low)}


def failures():
    wrong = [(n, s, seen(n, s)) for n, s, want in DATA if seen(n, s) != want]
    wrong += [('low', n, s) for n, s, want in DATA if n not in ('37c', '39c') and seen(n, s, True) != want]                 # for these two, only the reading with 'no' at the top is mentioned
    wrong += [('low', n, s) for n, s, want in ORDERS if bool(readings(s, low=True)) != want]
    wrong += ['moved zero'] * (readings(MOVED, have=True, low=True) != {'have no', 'no have'})
    wrong += [(n, s) for n, s, want in ORDERS if bool(readings(s)) != want]
    wrong += [ZERO] * (readings(ZERO, have=True) != {'have no'})
    # Norwegian: no missing verb is accepted, so har kysst ingen only has low scope, and har ingen kysst is out
    return wrong + ['Norwegian'] * ((readings('hefur keypt engan', (), True), readings('hefur engan keypt', ())) != ({'have no'}, set()))


if __name__ == '__main__':
    for n, s, want in DATA:
        print(f'{n:4} {s:42} {", ".join(sorted(readings(s))) or "-"}')
    print('zero:', readings(ZERO, have=True))
    print('moved zero:', readings(MOVED, have=True), 'with low:', readings(MOVED, have=True, low=True))
    print('54b with low:', readings(DATA[4][1], low=True))
    for s in PREDICTED:
        print('     ' + s, readings(s, have=True) or '-')
    print('wrong:', failures())
