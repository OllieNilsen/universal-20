"""Finding 103. Quantifier movement in Icelandic, with the examples of Svenonius (2000) and Engels (2011).

THE CONDITION   a quantifier asks for a phrase that lacks an object, and never for one that lacks a verb as well.
Part, Inf, At   nonfinite verb phrases: a participle, an infinitive, an infinitive with að. S: a clause with að
Q               (o -o P) -o qP, for these three. qP is not asked for by a nonfinite verb, only by a finite auxiliary or an adverb
                As the object of a verb in front, it is u -o q, where u is a missing verb that lacks its object, as Ola in Jeg så ikke Ola
AUXILIARIES     finite: P, qP or rP (with an adverb) -o F. They leave no missing verb behind
MAIN VERBS      a finite main verb asks for its arguments, or for a phrase that lacks it, as in Jeg så ikke Ola
PASSING ON      verbs, að, prepositions and indefinite nouns in a verb phrase pass on that an object is lacking
VARIATION       'long': speakers for whom að, the subject and a subjunctive verb pass on as well
                'third': varieties (Faroese, some Jutlandic) where a quantifier also takes an infinitive that lacks an object, where a verb in front (z) is missing

python3 icelandic_orders.py"""
from functools import lru_cache
from itertools import permutations, product

from reciprocals import W, lk
from strict_waiting import strict

a = lambda name: W('x', lk(name))                                                       # every phrase lacks something, and is not kept
O, D, PP, F = a('o'), a('d'), a('pp'), a('f')
P = {k: a(k) for k in ('part', 'inf', 'at')}
QP, RP = {k: a('q' + k) for k in P}, {k: a('r' + k) for k in P}
S, CP, VF = a('s'), a('cp'), a('vf')
q, r = a('q'), a('r')                                                                   # what follows a main verb in front, without and with an adverb
part, inf, at = P['part'], P['inf'], P['at']


def on(x, y):
    """takes x and gives y, and passes on a lacking object"""
    return [W(x, y), W(W(O, x), W(O, y))]


def finite_main(name, frame):
    """frame: its arguments. It asks for them, or for a phrase that lacks it (u: without its object, w: with it)"""
    t = F
    for x in reversed(frame):
        t = W(x, t)
    out = [t]
    if frame == (O,):
        out += [W(W('u', x), F) for x in (q, r)] + [W('def', W(W('w', x), F)) for x in (r,)]
    if frame[:1] == (D,) and frame[1:] == (O,):
        out += [W(D, W(W('u', x), F)) for x in (q, r)]
    if frame[0] == O and len(frame) > 1:                                                # verb, object and a rest: the object can be a quantifier
        out += [W(W('u', W(frame[1], q)), W(frame[1], F))]
    if frame[-1] == at:                                                                  # the infinitive takes the place of a missing verb
        rest = W(W('z', q), F)
        for y in reversed(frame[:-1]):
            rest = W(y, rest)
        out += [rest]
    return out


def quantifier(third):
    out = [W(W(O, P[k]), QP[k]) for k in P] + [W('u', q), W('u', W(PP, q)), W('u', W('prt', q))]
    return out + ([W(W(O, at), W('z', q))] if third else [])


def lexicon(third=False, long=False):
    out = {}
    def put(words, types):
        for w in words.split():
            out[w] = out.get(w, []) + types
    neg, weak = quantifier(third), quantifier(third) + [O, D]
    put('ekkert engan engum engu engar-bækur enga-stráka', neg)
    put('margt margar-bækur fáar-bækur mörg-glös marga-stráka mörgum-bókum', weak)
    put('bókina grjótinu hann', [O, 'def'])
    put('eitur orð grjóti', [O])
    put('Jóni Sveini henni', [D])
    for w, kinds in (('hefur', ['part']), ('getur', ['part']), ('mun', ['inf']), ('þarft', ['at']), ('ætlar', ['at'])):
        put(w, [W(x, F) for k in kinds for x in (P[k], QP[k], RP[k])])
    put('ennþá sennilega', [W(x[k], RP[k]) for k in P for x in (P, QP)] + [W('w', r), W(W('u', q), W('u', r))])
    put('lesið keypt gert kysst', [W(O, part)])
    put('lesa kyssa segja', [W(O, inf)])
    put('hafa', on(part, inf))
    put('viljað', on(inf, part) + on(CP, part))
    put('að', on(inf, at) + (on(S, CP) if long else [W(S, CP)]))
    put('lofað reynt', on(at, part))
    put('reyna', on(at, inf))
    put('skipað', [W(D, t) for t in on(at, part)])
    put('sagt', [W(D, W(O, part))])
    put('skilað', [W(D, W(O, part))])
    put('sett', [W(O, t) for t in on(PP, part)])
    put('talað', on(PP, part))
    put('í við', [W(O, PP)])
    put('vitað', [W(CP, part)])
    put('las', finite_main('las', (O,)))
    put('sagði', finite_main('sagði', (D, O)))
    put('setti', finite_main('setti', (O, PP)))
    put('lofaði', finite_main('lofaði', (at,)))
    put('skipaði', finite_main('skipaði', (D, at)))
    put('hún', [W(VF, S)] + ([W(W(O, VF), W(O, S))] if long else []))
    put('gæti', [W(x, VF) for x in (part, QP['part'])] + ([W(W(O, part), W(O, VF))] if long else []))         # subjunctive
    put('veit-getur', [W(x, VF) for x in (part, QP['part'])])                                                  # indicative
    return out


@lru_cache(None)
def table(third, long):
    return lexicon(third, long)


def good(string, third=False, long=False):
    lex = table(third, long)
    return any(strict(ws, F) for ws in product(*[lex[w] for w in string.split()]))


# The clause without its subject. Numbers: Svenonius (2000), or E: Engels (2011). Some words are replaced by others of the same kind, and long phrases are shortened
DATA = [('12a', 0, 'hefur keypt ekkert'), ('12b', 1, 'hefur ekkert keypt'), ('13a', 1, 'hefur keypt margt'), ('13b', 1, 'hefur margt keypt'),
        ('10b', 0, 'hefur grjóti keypt'), ('11c', 0, 'hefur grjótinu ennþá keypt'), ('15', 0, 'hefur bókina lesið'),
        ('17a', 1, 'hefur talað við margt'), ('17b', 1, 'hefur margt talað við'), ('17c', 0, 'hefur við margt talað'),
        ('22a', 1, 'hefur skilað Jóni mörgum-bókum'), ('22b', 1, 'hefur mörgum-bókum skilað Jóni'),
        ('24b', 1, 'ætlar margt að lesa'), ('25a', 1, 'mun margt hafa viljað lesa'), ('25b', 0, 'mun hafa margt viljað lesa'), ('25c', 0, 'mun hafa viljað margt lesa'),
        ('26a', 1, 'hefur lofað að lesa margar-bækur'), ('26b', 1, 'hefur margar-bækur lofað að lesa'),
        ('27a', 1, 'hefur viljað að hún gæti keypt margt'), ('27b', 1, 'hefur viljað að hún gæti margt keypt'), ('27c', 0, 'hefur margt viljað að hún gæti keypt'),
        ('28b', 1, 'hefur vitað að hún veit-getur margt keypt'), ('28c', 0, 'hefur margt vitað að hún veit-getur keypt'),
        ('29a', 1, 'getur ennþá lesið fáar-bækur'), ('29b', 1, 'getur ennþá fáar-bækur lesið'), ('29c', 0, 'getur fáar-bækur ennþá lesið'),
        ('29d', 1, 'las bókina ennþá'), ('50b', 0, 'las fáar-bækur ennþá'), ('50c', 1, 'las ennþá fáar-bækur'), ('37a', 1, 'las ekkert'),
        ('39b', 0, 'þarft að segja ekkert'), ('39c', 1, 'þarft ekkert að segja'),
        ('42a', 1, 'hefur ekkert sagt Sveini'), ('42b', 0, 'sagði ekkert Sveini'), ('42c', 1, 'sagði Sveini ekkert'),
        ('43a', 1, 'hefur sett eitur í mörg-glös'), ('43b', 1, 'hefur mörg-glös sett eitur í'), ('43c', 1, 'setti eitur í mörg-glös'), ('43d', 0, 'setti mörg-glös eitur í'), ('43e', 0, 'setti eitur mörg-glös í'),
        ('45', 1, 'setti ekkert í bókina'), ('46c', 1, 'hefur engum skipað henni að kyssa'), ('46d', 0, 'skipaði henni engum að kyssa'),
        ('E25a', 1, 'hefur engan lofað að kyssa'), ('E25b', 0, 'lofaði engan að kyssa'), ('E, note', 1, 'hefur engan lofað að reyna að kyssa')]


def failures():
    wrong = [d for d in DATA if good(d[2]) != d[1]]
    for third, long, changed in ((True, False, {'E25b', '46d'}), (False, True, {'27c'})):
        wrong += [(third, long) + d for d in DATA if good(d[2], third, long) != (d[1] or d[0] in changed)]
    return wrong


def more():
    """Every order of the words of the examples that keeps the finite verb first, beyond those in the list"""
    known = {d[2] for d in DATA}
    return sorted({s for d in DATA if len(d[2].split()) <= 6 for o in permutations(d[2].split()[1:]) if (s := ' '.join((d[2].split()[0],) + o)) not in known and good(s)})


if __name__ == '__main__':
    print(len(DATA), 'examples, wrong:', failures())
    print('other orders that are derived:', *more(), sep='\n   ')
