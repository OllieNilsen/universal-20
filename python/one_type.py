"""Finding 104. The condition of finding 103 without a condition: what a verb in front leaves behind is its own type.

fin, part, inf, at    verb phrases. A verb that wants an object is o -o fin. q: with a quantifier on top, r: with an adverb on top
VERB IN FRONT         v -o ... becomes (v -o Y) -o F, where v is its own type. It asks for a phrase that lacks it. No atoms for missing verbs
NOUN PHRASES          only ask for what lacks them. As the object of a verb in front they are lifted: (y -o Y) -o ((c -o y) -o Y)
                      definite ones with Y up to r, quantifiers up to q, others with fin only. They pass nothing on
QUANTIFIER            (o -o X) -o X'. X is a verb phrase. Varieties differ in whether X can also be a phrase where a verb is missing: 'pp', 'at'
A PHRASE THAT LACKS TWO THINGS     lacks them in an order.  við: o -o (v -o fin), the object first.  Sveini: v -o (o -o fin), the verb first, since the object is
                      only lacking once the verb is there. A quantifier wants the object to be first, and AK cannot change the order

python3 one_type.py"""
from functools import lru_cache
from itertools import permutations, product

import icelandic_orders
from reciprocals import W, lk
from strict_waiting import strict

a = lambda name: W('x', lk(name))
O, D, PP, F, S, CP, VF = (a(n) for n in ('o', 'd', 'pp', 'f', 's', 'cp', 'vf'))
P = {k: a(k) for k in ('fin', 'part', 'inf', 'at')}
Q, R = {k: a('q' + k) for k in P}, {k: a('r' + k) for k in P}
fin, q, r, part, inf, at = P['fin'], Q['fin'], R['fin'], P['part'], P['inf'], P['at']
RESTS = [fin, W(PP, fin), W(O, fin), W(at, fin)]                                         # what a verb gives when it has had its first argument


def curry(xs, y):
    for x in reversed(xs):
        y = W(x, y)
    return y

VERBS = [curry(f, fin) for f in ((O,), (D, O), (O, PP), (at,), (D, at), (PP,), (PP, PP))]


def on(x, y):
    return [W(x, y), W(W(O, x), W(O, y))]


def in_front(*frame):
    v = curry(frame, fin)
    return [curry(frame, F)] + [W(W(v, y), F) for y in (fin, q, r)]


def lifted(c, tops):
    """A noun phrase of type c after a verb in front. With one argument, the rest y is fin, and (c -o fin) -o fin is what is left"""
    return [W(W(c, fin), fin)] + [W(W(c, W(O, fin)), W(O, fin))] * (c == D) + [W(W(y, t), W(W(c, y), t)) for y in RESTS for t in tops]


def quantifier(across):
    out = [W(W(O, P[k]), Q[k]) for k in P]
    out += [W(W(O, W(W(x, fin), fin)), W(W(x, fin), q)) for name, x in (('pp', PP), ('at', at)) if name in across]
    if 'all' in across:                                                                 # whatever verb is missing
        out += [W(W(O, W(v, t)), W(v, q)) for v in VERBS for t in (fin, W(O, fin))]
    return out + [W(W(y, fin), W(W(O, y), q)) for y in RESTS if y != fin]


def lexicon(across, long=False):
    out = {}
    def put(words, types):
        for w in words.split():
            out[w] = out.get(w, []) + types
    neg = quantifier(across)
    put('ekkert engan engum engu engar-bækur enga-stráka', neg)
    put('margt margar-bækur fáar-bækur mörg-glös marga-stráka mörgum-bókum', neg + [O])
    put('bókina grjótinu hann', [O] + lifted(O, (fin, q, r)))
    put('eitur orð grjóti', [O] + lifted(O, (fin,)))
    put('Jóni Sveini henni', [D] + lifted(D, (fin, q, r)))
    for w, k in (('hefur', 'part'), ('getur', 'part'), ('mun', 'inf'), ('þarft', 'at'), ('ætlar', 'at')):
        put(w, [W(x[k], F) for x in (P, Q, R)])
    put('ennþá sennilega', [W(x[k], R[k]) for k in P for x in (P, Q)] + [W(W(v, y), W(v, r)) for v in VERBS for y in (fin, q)])
    put('lesið keypt gert kysst', [W(O, part)])
    put('lesa kyssa segja', [W(O, inf)])
    put('hafa', on(part, inf))
    put('viljað', on(inf, part) + on(CP, part))
    stand = W(W(at, fin), fin)                                                              # an infinitive after a verb in front
    put('að', on(inf, at) + on(inf, stand) + (on(S, CP) if long else [W(S, CP)]))
    put('lofað reynt', on(at, part))
    put('reyna', on(at, inf))
    put('skipað', [W(D, t) for t in on(at, part)])
    put('sagt skilað', [W(D, W(O, part))])
    put('sett', [W(O, t) for t in on(PP, part)])
    put('talað', on(PP, part) + [W(PP, t) for t in on(PP, part)])
    put('í við um', [W(O, PP), W(O, W(W(PP, fin), fin)), W(O, W(W(PP, W(PP, fin)), W(PP, fin))), W(O, W(W(W(PP, fin), fin), W(W(PP, W(PP, fin)), fin)))])
    put('talaði', in_front(PP, PP))
    put('vitað', [W(CP, part)])
    for w, frame in (('las', (O,)), ('sagði', (D, O)), ('setti', (O, PP)), ('lofaði', (at,)), ('skipaði', (D, at)), ('talaði', (PP,))):
        put(w, in_front(*frame))
    put('hún', [W(VF, S)] + ([W(W(O, VF), W(O, S))] if long else []))
    put('gæti', [W(x, VF) for x in (part, Q['part'])] + ([W(W(O, part), W(O, VF))] if long else []))
    put('veit-getur', [W(x, VF) for x in (part, Q['part'])])
    return out


def passing(types):
    """Finding 105. The types with which these words pass on that an object is lacking. An atom is ('x', name) under 'x', and has nothing to pass on"""
    return [W(W(O, t[0]), W(O, t[1])) for t in types if t[0] != 'x']


@lru_cache(None)
def table(across, long, free=False):
    """free: noun phrases and prepositional phrases pass on as well"""
    out = lexicon(across, long)
    if free:
        for w in 'bókina grjótinu hann eitur orð grjóti Jóni Sveini henni'.split():
            out[w] = out[w] + passing(out[w])
        for w in 'í við um'.split():
            out[w] = out[w] + [W(O, t) for t in passing([t[1] for t in out[w] if t[0] == O])]
    return out


def closure(steps):
    """What lifting and passing on make of an indirect object. Passing on is only for functors"""
    atoms = [O, D, fin]
    goals, out = atoms + [W(O, fin), W(D, W(O, fin))], {D}
    for _ in range(steps):
        out = out | {W(W(t, y), y) for t in out for y in goals} | {W(W(c, t[0]), W(c, t[1])) for t in out if t != D for c in goals}
    return out - {D}, atoms


def good(string, across=('pp',), long=False, free=False):
    lex = table(across, long, free)
    return any(strict(ws, F) for ws in product(*[lex[w] for w in string.split()]))


DATA = icelandic_orders.DATA + [('40b', 1, 'talaði engan við'), ('40a', 1, 'hefur engan talað við'), ('40c', 0, 'talaði við engan'), ('E, talk', 1, 'talaði ennþá við hann'),
                         ('44a', 1, 'hefur ekkert talað við hann um'), ('44b', 0, 'talaði ekkert við hann um')]
# Engels (2011), table 5: crossing an indirect object, a preposition and an infinitive when the main verb is in front
CROSS = {'io': 'sagði ekkert Sveini', 'pp': 'talaði engan við', 'at': 'lofaði engan að kyssa'}


NEVER = ['sagði ekkert Sveini', 'setti mörg-glös eitur í', 'talaði ekkert við hann um', 'skipaði engum henni að kyssa']       # even if every verb can be missing


def crosses(across):
    return {k for k, s in CROSS.items() if good(s, across)}


def failures():
    wrong = [d for d in DATA if good(d[2]) != d[1]]
    wrong += [('long',) + d for d in DATA if d[0] in ('27a', '27b', '27c', '28b', '28c', '26b', '25b') and good(d[2], long=True) != (d[1] or d[0] == '27c')]
    wrong += [s for s in NEVER if good(s, ('pp', 'at', 'all'))]
    wrong += [('free',) + d for d in DATA if good(d[2], free=True) != d[1]]
    wrong += [('free', x) for x in ((), ('pp',), ('at',), ('pp', 'at'), ('all',)) if good(CROSS['io'], x, free=True)]
    types, atoms = closure(3)
    wrong += [t for t in types if t[0] in atoms]
    return wrong + [(x, crosses(x)) for x in ((), ('pp',), ('at',), ('pp', 'at')) if crosses(x) != set(x)]


def more():
    known = {d[2] for d in DATA}
    return sorted({s for d in DATA if len(d[2].split()) <= 6 for o in permutations(d[2].split()[1:]) if (s := ' '.join((d[2].split()[0],) + o)) not in known and good(s)})


if __name__ == '__main__':
    print(len(DATA), 'examples, wrong:', failures())
    for x in ((), ('pp',), ('at',), ('pp', 'at')):
        print('a missing verb with', x or 'nothing', '-> crosses', crosses(x) or 'nothing')
    print('with every missing verb -> crosses', crosses(('all',)), '; still out:', *[s for s in NEVER if not good(s, ('pp', 'at', 'all'))], sep='  ')
    print('and if noun phrases pass on as well:', *[s for s in NEVER if not good(s, ('pp', 'at', 'all'), free=True)], sep='  ')
    print('other orders that are derived:', *more(), sep='\n   ')
