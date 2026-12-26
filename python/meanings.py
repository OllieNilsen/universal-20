"""Finding 68. Meanings from derivations, for reflexives and pronouns.

The listener of strict_waiting.py, without marks, where every word has a type and a meaning. There is one rule for meanings: when a word gets what it asks for, its meaning is applied to it.
So the lexicon and the derivation give the meaning of the sentence, and nothing is put together by hand, as it is in irreflexive.py.

o     an argument of the word's own (seg selv asks for a phrase that lacks it)
w     what seg and sin ask for: all that is passed on, and the argument of a place preposition
p     what a pronoun asks for. A word that asks for an o or w has a second entry with p (Jacobson's shift), but not if it passes something on
The second entry is not defined if the pronoun is the same as another argument of that word. In Norwegian, the pronoun is not defined either if it is the subject of what it takes.

python3 meanings.py"""
from itertools import product

from reciprocals import I, T1, T2, W, lift, need
from strict_waiting import strict


class Undefined(Exception):
    pass


def meanings(words, goal):
    """words: a list of (type, meaning). The meanings of all derivations, as a set, without those that are not defined"""
    out = set()

    def go(haves, needs, i):
        if needs and needs[-1][0] in [t for t, _ in haves]:
            for j, (t, v) in enumerate(haves):
                if t == needs[-1][0]:
                    meet(haves[:j] + haves[j + 1:], tuple((a, b, f, n - (n > j)) for a, b, f, n in needs), i, v)
        if i < len(words):
            hear(*words[i], haves, needs, i + 1)

    def meet(haves, needs, i, value):
        _, then, f, base = needs[-1]
        if len(haves) > base:
            return
        if f is None:                                                                   # this was the goal
            if not haves and i == len(words):
                out.add(value)
            return
        try:
            value = f(value)                                                            # the only rule for meanings
        except Undefined:
            return
        hear(then, value, haves, needs[:-1], i)

    def hear(t, v, haves, needs, i):
        if needs and t == needs[-1][0]:
            meet(haves, needs, i, v)
        if isinstance(t, str) or t[0] == 'x':
            go(haves + ((t, v),), needs, i)
        else:
            go(haves, needs + ((t[0], t[1], v, len(haves)),), i)

    go((), ((goal, None, None, 0),), 0)
    return out


# ---- types
X1, X2, F2, XP = W('s1', T1), W('s2', I), W('s2', T2), W('p', 'd')
Y2 = W('s3', I)                                                                         # bli omtalt
OBJ = {X: lift('d', X) for X in (X1, X2)}                                               # a noun phrase as an object of a verb with the subject lacking
PASSED = lift('w', X1)                                                                  # seg, or a noun phrase with sin in it, when it is passed on to the upper clause
PLACE = lift('place', X1)
M = lambda a: lift(a, X1)


def differ(x, *others):
    if x in others:
        raise Undefined
    return True


def takes(x, X, R, then=lambda t: t, wrap=lambda f: f):
    """A word that asks for a phrase of type (x -o X) -o X. R(shifted) is its meaning as a function of x. Two entries: with x, and with p, where R is not defined for the same arguments"""
    return [(then(lift(W(a, X), X)), wrap(lambda Q, R=R(a == 'p'): Q(R))) for a in (x, 'p')]


# ---- words
two = lambda name: lambda shifted: lambda x: lambda y: (not shifted or differ(x, y)) and (name, y, x)
NAME = lambda who, s, clause: [(lift(s, clause), lambda P: P(who))]
OBJECT = lambda who: [('d', who)]
NOUN = lambda name: [(lift(XP, O), lambda S: S(lambda p: (name, p))) for O in (*OBJ.values(), PASSED)]         # boken waits for sin

omtaler = takes('o', X1, two('review'))
vasker = takes('o', X1, two('wash')) + takes('w', X1, two('wash'))
snakket_om = takes('o', F2, two('talk about'))
snakke_om = (takes('o', X2, two('talk about')) + [(W(lift('w', X1), M(X2)), lambda Q: lambda C: Q(lambda x: C(two('talk about')(False)(x))))]
             + [(W(OBJ[X2], X2), lambda Q: Q(two('talk about')(False)))])
ask = lambda d: lambda P: lambda y: ('ask', y, d, P(d))
ba = [(need('d', X2, X1), ask), (need('d', M(X2), X1), lambda d: lambda G: G(ask(d)))]
sa_at = [(W(T2, X1), lambda q: lambda y: ('say', y, q))]
leser = [(W(OBJ[X1], X1), lambda Q: Q(two('read')(False)))]
reviews = lambda x: ('reviews of', x)
omtaler_av = (takes('o', OBJ[X1], lambda shifted: lambda x: lambda V: V(reviews(x)))                       # nothing is passed on: what lacks o has no subject
              + [(W(lift(x, X1), OBJ[X1]), lambda Q: lambda V: Q(lambda x: V(reviews(x)))) for x in 'ow'])
fortalte = [(W('d', t), lambda d, s=t[0][0][0] == 'p': lambda Q: Q(lambda x: lambda y: (not s or differ(x, d, y)) and ('tell about', y, d, x)))
            for t in (W(lift(a, X1), X1) for a in 'op')]
saa = [(need('d', PLACE, X1), lambda d: lambda P: P(lambda place: lambda y: ('see', y, d, place(d))))]
bak = [(W(lift(a, X1), PLACE), lambda Q, s=a == 'p': lambda V: Q(lambda x: V(lambda thing: (not s or differ(x, thing)) and ('behind', thing, x)))) for a in 'wp']
sparket = [(need('d', OBJ[X1], X1), lambda d: lambda Q: Q(lambda place: lambda y: ('kick in', y, d, place)))]
hoerte = [(need('d', X2, X1), lambda d: lambda P: lambda y: ('hear', y, P(d)))]
hoerte_obj = [(W(lift(a, X1), W(Y2, X1)), lambda Q, s=a == 'p': lambda P: Q(lambda x: lambda y: (not s or differ(x, y)) and ('hear', y, P(x)))) for a in 'owp']
bli_omtalt = [(Y2, lambda x: ('be reviewed', x))]

# ---- reflexives and pronouns. All have the type (x -o X) -o X, or the possessive form of it
same = lambda R: lambda y: R(y)(y)
RESULTS = (X1, X2, F2)


def reflexive(x):
    return [(lift(x, X), same) for X in RESULTS]


def pronoun(z, own_condition):
    def other(R):
        return lambda y: (not own_condition or differ(y, z)) and R(z)(y)
    return [(lift('p', X), other) for X in RESULTS] + [(lift('p', OBJ[X1]), lambda R: R(z))]


SIN = [(W(XP, O), lambda N: lambda V: lambda y: V(N(y))(y)) for O in (*OBJ.values(), PASSED)]


def his(z, own_condition):
    return [(W(XP, OBJ[X]), lambda N: lambda V: lambda y: (not own_condition or differ(y, z)) and V(N(z))(y)) for X in (X1, X2)]


J1, P1, V1 = NAME('Jon', 's1', T1), NAME('Per', 's1', T1), NAME('we', 's1', T1)
_, _S = 'object', 'possessive'
S = {   # sentence: (words, seg selv, seg or sin, ham or hans). The antecedents reported in findings 64 to 67. None: not looked at
    'Jon omtaler _': ([J1, omtaler, _], ['Jon'], [], []),
    'Jon vasker _': ([J1, vasker, _], ['Jon'], ['Jon'], []),
    'Per så en slange bak _': ([P1, saa, OBJECT('a snake'), bak, _], None, ['Per'], []),
    'Jon ba Per snakke om _': ([J1, ba, OBJECT('Per'), snakke_om, _], ['Per'], ['Jon'], ['Jon']),
    'Jon sa at Per snakket om _': ([J1, sa_at, NAME('Per', 's2', T2), snakket_om, _], ['Per'], [], ['Jon']),
    'Jon leste noen omtaler av _': ([J1, leser, omtaler_av, _], ['Jon'], ['Jon'], ['Jon']),
    'Vi fortalte Jon om _': ([V1, fortalte, OBJECT('Jon'), _], None, None, []),
    'Jon hørte _ bli omtalt': ([J1, hoerte_obj, _, bli_omtalt], ['Jon'], ['Jon'], []),
    'Jon leser boken _s': ([J1, leser, NOUN('book of'), _S], None, ['Jon'], []),
    'Vi sparket Jon inne i haven _s': ([V1, sparket, OBJECT('Jon'), NOUN('garden of'), _S], None, [], ['Jon']),
    'Vi hørte Jon snakke om pengene _s': ([V1, hoerte, OBJECT('Jon'), snakke_om, NOUN('money of'), _S], None, ['Jon'], []),
    'Jon ba Per snakke om grammatikken _s': ([J1, ba, OBJECT('Per'), snakke_om, NOUN('grammar of'), _S], None, ['Jon', 'Per'], ['Jon']),
}
ENGLISH = {'Per så en slange bak _': ['Per'], 'Jon leser boken _s': ['Jon'], 'Vi hørte Jon snakke om pengene _s': ['Jon'], 'Jon ba Per snakke om grammatikken _s': ['Jon', 'Per']}


def interpret(words, item):
    out = set()
    for ws in product(*[item if isinstance(w, str) else w for w in words]):
        out |= meanings(ws, T1)
    return out


def people(m):
    """Who the anaphor is in a meaning: the last thing in it, or the person in the last thing"""
    m = m[-1]
    return people(m) if isinstance(m, tuple) else m


def who(sentence, item):
    """The meanings with each antecedent. In 'hear ... be reviewed' and all others the anaphor comes last in the meaning"""
    return {people(m): m for m in interpret(S[sentence][0], item) if people(m) in ('Jon', 'Per')}


def readings(sentence, norwegian=True):
    poss = _S in S[sentence][0]
    items = {'seg selv': None if poss else reflexive('o'), 'seg/sin': SIN if poss else reflexive('w')}
    out = {name: who(sentence, item) if item else None for name, item in items.items()}
    make = his if poss else pronoun
    out['ham/hans'] = {z: m for z in ('Jon', 'Per') if z in sentence for m in interpret(S[sentence][0], make(z, norwegian))}
    return out


def failures():
    wrong = []
    for s, (_words, *reported) in S.items():
        for (name, got), want in zip(readings(s).items(), reported):
            if want is not None and sorted(got) != want:
                wrong.append((s, name, sorted(got), want))
        english = sorted(readings(s, norwegian=False)['ham/hans'])
        if english != ENGLISH.get(s, reported[2]):
            wrong.append((s, 'him/his', english))
    return wrong


def same_strings():
    """The listener with meanings derives what the one with types only does, where all meanings are defined"""
    for s, (words, *_rest) in S.items():
        for ws in product(*[(SIN if w == _S else reflexive('o') + reflexive('w')) if isinstance(w, str) else w for w in words]):
            if bool(meanings(ws, T1)) != strict(tuple(t for t, _m in ws), T1):
                return False
    return True


def show(m):
    return m if isinstance(m, str) else f"{m[0]}({', '.join(map(show, m[1:]))})"


if __name__ == '__main__':
    for s in S:
        print(s)
        for name, got in readings(s).items():
            if got is not None:
                print(f'    {name:9}', '; '.join(f'{z}: {show(m)}' for z, m in sorted(got.items())) or 'none')
        print('    him/his  ', ', '.join(sorted(readings(s, norwegian=False)['ham/hans'])) or 'none')
    print('wrong:', failures(), 'the same strings as without meanings:', same_strings())
