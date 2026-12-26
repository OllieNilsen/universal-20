"""Finding 84. Quantifiers leave clauses that clitics do not leave, although they stand lower.

The words are those of embedding.py: f1 ... f4 build up the clause above, and the verb takes a clause of level k. What has left the clause is at level m.
DATA       French (Cinque 2006, ch. 3, after Kayne and Pollock). en and y are high (before the finite verb), tous, tout and rien low (after it, and before a participle)
             restructuring infinitive (vouloir)            both leave
             other infinitive (promettre), irrealis clause (falloir que)     only quantifiers, the last for some speakers
             indicative clause (dire que)                  neither
Three accounts:
LEVEL      nothing is passed on by the verb. Position and size decide (finding 73). Any sizes, and any positions with the clitic above the quantifier
VERB       some verbs pass on that an object, o, is lacking (finding 72)
KIND       a verb can want o or q. Clitics ask for a phrase that lacks o, and quantifiers for one that lacks q. Verbs with an irrealis complement pass on q, and not o
All words of a clause that take its lower part pass on both.

python3 subjunctives.py"""
from itertools import product

from embedding import A, TOP, asks, derived
from reciprocals import W, lk

O, Q = lk('o'), lk('q')
CONTEXTS = ('restructuring', 'infinitive', 'irrealis', 'indicative')
DATA = {'clitic': (True, False, False, False), 'quantifier': (True, True, True, False)}
SIZE = dict(zip(CONTEXTS, (0, 4, 4, 4)))
PLACE = {'clitic': 3, 'quantifier': 1}
PASSES = {'infinitive': [Q], 'irrealis': [Q]}


def step(j, lacks):
    return [W(A[j - 1], A[j])] + [W(W(x, A[j - 1]), W(x, A[j])) for x in lacks]


def leaves(k, m, gap, passes=()):
    """Can something that asks for a phrase of level m that lacks gap leave a clause of level k? passes: what the verb passes on"""
    f = [step(j, [gap, A[k]]) for j in range(TOP, 0, -1)]
    if k:
        f = [ws + [W(W(A[k], A[j - 1]), W(W(W(A[k], A[k]), W(gap, A[k])), W(gap, A[k])))] if j == k else ws for j, ws in zip(range(TOP, 0, -1), f)]
    verb = [W(A[k], A[0])] + [W(W(x, A[k]), W(x, A[0])) for x in passes]
    if k == 0:
        verb += [W(asks(0, gap), W(gap, A[0]))]
        low = [[asks(0, gap), W(gap, A[0])]]
    else:
        low = [[W(W(gap, A[k - 1]), asks(k, gap)), W(W(gap, A[k - 1]), W(gap, A[k]))]] + [step(j, [gap]) for j in range(k - 1, 0, -1)] + [[W(gap, A[0])]]
    return derived(f[:TOP - m] + [[W(W(gap, A[m]), A[m])]] + f[TOP - m:] + [verb] + low)


def by_level():
    """Sizes for the four contexts and places for the two, with the clitic higher, that give DATA if no verb passes anything on"""
    can = {(k, m): leaves(k, m, O) for k in range(TOP + 1) for m in range(TOP + 1)}
    fits = lambda who, m, sizes: tuple(can[k, m] for k in sizes) == DATA[who]
    return [(c, q, s) for s in product(range(TOP + 1), repeat=4) for c in range(TOP + 1) for q in range(c) if fits('clitic', c, s) and fits('quantifier', q, s)]


def by_verb():
    """The same, if verbs can pass on o, for each choice of the contexts where they do"""
    can = {(k, m, p): leaves(k, m, O, [O] if p else []) for k in range(TOP + 1) for m in range(TOP + 1) for p in (0, 1)}
    fits = lambda who, m, sizes, ps: tuple(can[k, m, p] for k, p in zip(sizes, ps)) == DATA[who]
    return [(c, q, s, ps) for s in product(range(TOP + 1), repeat=4) for ps in product((0, 1), repeat=4) for c in range(TOP + 1) for q in range(c) if fits('clitic', c, s, ps) and fits('quantifier', q, s, ps)]


def by_kind():
    gap = {'clitic': O, 'quantifier': Q}
    return {who: tuple(leaves(SIZE[c], PLACE[who], gap[who], PASSES.get(c, [])) for c in CONTEXTS) for who in DATA}


def topics():
    """A topic, of the highest level, leaves all of them, whatever the verb passes on"""
    return tuple(leaves(SIZE[c], TOP, O) for c in CONTEXTS)


def failures():
    wrong = [('level', x) for x in by_level()] + [('verb', x) for x in by_verb()]
    wrong += [('size', k, m) for k in range(TOP + 1) for m in range(TOP + 1) if leaves(k, m, O) != (m >= k)]
    return wrong + ([] if by_kind() == DATA else [('kind', by_kind())]) + ([] if all(topics()) else ['topics'])


if __name__ == '__main__':
    print('LEVEL: ways to get the data', len(by_level()), '  VERB:', len(by_verb()))
    print('KIND ', *[f'{c:14}' for c in CONTEXTS])
    for who, row in list(by_kind().items()) + [('topic', topics())]:
        print(f'{who:11}', *[f'{"yes" if x else "*":14}' for x in row])
    print('wrong:', failures())
