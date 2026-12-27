"""Finding 90. Raising without movement: scope, binding and reconstruction.

Seem takes a phrase that lacks a subject and gives one that lacks a subject. It passes on what is lacking, and this can be one of three things:
s     a person. The subject then has scope over seem
Q     a quantifier. The subject then has scope where the lower verb uses it
there the subject of there-clauses, which has no meaning of its own
A quantifier can ask for a phrase that lacks a person. If it can also ask for one that lacks a quantifier (low), we get reconstruction. Nothing moves.

Meanings depend on an assignment, as in bound.py. The condition on pronouns there was that the quantifier has to be heard before the pronoun.
Here it has to be heard before the phrase with the pronoun is used, and a quantifier that is lacking is used by the lower verb.

python3 raising.py"""
from itertools import permutations, product

from bound import every, fact
from meanings import Undefined, meanings
from reciprocals import W, lift

P = W('s', 't')                                                                         # lacks a person
Q = W(P, 't')                                                                           # a quantifier
PQ = W(Q, 't')                                                                          # lacks a quantifier
PT = W('there', 't')
LACKS = P, PQ, PT
USED = '@'                                                                              # in an assignment: where the phrase that is being interpreted is used


def pronoun(i, at, used=True):
    def z(g):
        who, place = g[i]
        if place > (max(at, g.get(USED, at)) if used else at):
            raise KeyError(i)
        return who
    return z


def use(q, at):
    """The quantifier q is used by word number at"""
    return lambda p: lambda g: q(p)({**g, USED: at})


def some(noun, of, i, low=True):
    """A quantifier with a restriction that depends on the assignment, like 'someone from his class'. of: a person, or None"""
    def m(p):
        def at(g):
            who = f'{noun} {of(g)}' if of else noun
            return ('some', who, p(lambda h: h[i[0]][0])({**g, i[0]: ('x', i[1])}))
        return at
    return [(Q, m)] + [(lift(Q, 't'), lambda F: F(m))] * low


def verb(name, at):
    return [(P, lambda x: fact(name, x)), (PQ, lambda q: use(q, at)(lambda x: fact(name, x)))]


there_verb = lambda name: [(PT, lambda _: fact(name))]
there = [(lift('there', 't'), lambda F: F(None))]
seem = [(W(c, c), lambda p: lambda x: fact('seem', p(x))) for c in LACKS]
middle = [(W(P, PQ), lambda p: lambda q: q(lambda x: fact('seem', p(x))))]               # for the scope between two raising verbs
seem_to = [(W(lift('e', W(c, c)), W(c, c)), lambda E: E(lambda e: lambda p: lambda x: fact('seem', e, p(x)))) for c in LACKS]
# a verb with a subject of its own (control). It uses its subject, so that a quantifier that is lacking has scope over it
def shout_to(at):
    m = lambda e: lambda p: lambda x: fact('shout', x, e, p(x))
    return [(W(lift('e', W(P, P)), W(P, P)), lambda E: E(m)), (W(lift('e', W(P, PQ)), W(P, PQ)), lambda E: E(lambda e: lambda p: lambda q: use(q, at)(m(e)(p))))]


to_every = lambda i: [(lift('e', W(a, c)), lambda R: lambda p: lambda x: every('every', i, lambda y: R(y)(p)(x))) for a in LACKS for c in LACKS]
to = lambda z: [(lift('e', W(a, c)), lambda R: lambda p: lambda x: R(z)(p)(x)) for a in LACKS for c in LACKS]
to_self = [(lift('e', W(P, P)), lambda R: lambda p: lambda x: R(x)(p)(x))]                # asks for a phrase that lacks a person
obj_every = lambda name, i, at: [(P, lambda x: every('every', i, lambda y: fact(name, x, y))), (PQ, lambda q: every('every', i, lambda y: use(q, at)(lambda x: fact(name, x, y))))]


def read(words, g={}):
    out = []
    for ws in product(*words):
        for m in meanings(list(ws), 't'):
            try:
                v = m(g)
            except (KeyError, Undefined):
                continue
            if v not in out:
                out.append(v)
    return out


his = lambda at, used: pronoun('y', at, used)
I = ('x', 0)
def binding(used=True):
    """name -> (words, bound reading as reported by Fox (1999), or None if there is no report here)"""
    s = lambda: some('from class of', his(0, used), I)
    E = ('y', 2)
    return {
        'Someone from his class seems to every professor to be a genius': ([s(), seem_to, to_every(E), verb('genius', 3)], True),
        'Someone from his class shouted to every professor to be careful': ([s(), shout_to(1), to_every(E), verb('careful', 3)], False),
        'Someone from his class praised everyone': ([s(), obj_every('praise', ('y', 2), 1)], None),
        'Someone from his class seems to have praised everyone': ([s(), seem, obj_every('praise', ('y', 3), 2)], None),
    }


def low(m):
    """Is the subject below seem?"""
    return m[0] == 'seem' or m[0] == 'every' and all(low(p) for _, p in m[1:])


def show(m):
    if isinstance(m, str):
        return m
    if m[0] == 'every':
        return f"every({'; '.join(show(p) for _, p in m[1:])})"
    return f"{m[0]}({', '.join(map(show, m[1:]))})"


SCOPE = {
    'Someone seems to win': [some('one', None, I), seem, verb('win', 2)],
    'Someone seems to seem to win': [some('one', None, I), seem, seem, verb('win', 3)],
    'the same, with an entry for the middle scope': [some('one', None, I), seem + middle, seem + middle, verb('win', 3)],
    'Someone seems to win, without low': [some('one', None, I, low=False), seem, verb('win', 2)],
    'Someone seems to himself to win': [some('one', None, I), seem_to, to_self, verb('win', 3)],
    'There seems to be-a-problem': [there, seem, there_verb('problem')],
    'There seems to win': [there, seem, verb('win', 2)],
}

if __name__ == '__main__':
    for s, ws in SCOPE.items():
        print(s, *map(show, read(ws)), sep='\n    ')
    for used in (False, True):
        print('\nThe quantifier has to be heard before', 'the pronoun is used' if used else 'the pronoun (finding 69)')
        for s, (ws, reported) in binding(used).items():
            got = read(ws)
            print(f"  {s:66} bound: {'yes' if got else 'no':4} reported: {({True: 'yes', False: 'no', None: '?'})[reported]:4}", 'only low' if got and all(map(low, got)) else '')
    # the pronoun bound by a name: the readings where 'a student of his' could be used in place of 'a student of David's'
    ws = [some('student of', pronoun('y', 0), I), seem_to, [(lift('e', W(c, c)), lambda R: lambda p: lambda x: lambda g: R(lambda h: h['y'][0])(p)(x)({**g, 'y': ('David', 2)})) for c in LACKS], verb('at the party', 3)]
    print('\nA student of his seems to David to be at the party, bound:', *map(show, read(ws)))
    words = {'S': some('one', None, I), 'seem': seem, 'win': verb('win', 0)}
    print('orders:', [' '.join(o) for o in permutations(words) if read([words[w] for w in o])])
