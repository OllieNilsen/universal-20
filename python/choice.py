"""Finding 93. Raising with choice functions (Reinhart 1997).

An indefinite is a plain subject, s, like a name: 'someone from his class' is f(from his class). So is 'his father', without the f. Seem passes on s, and there is no need to pass on a quantifier.
The noun is interpreted where a verb uses the phrase, as in raising.py. The f is closed (there is an f, such that ...)
use     by a verb, over itself, if it uses the phrase
clause  around a phrase that lacks at most a subject: the complement of a raising verb, or the whole sentence
Seem does not use its subject, so it cannot close over itself.
integrity: nothing between f and where it is closed binds into the noun (Schwarz 2001)

A real quantifier is (s -o t) -o t, and has no other type.

python3 choice.py"""
from itertools import product

from meanings import Undefined, meanings
from raising import P, Q, W, lift

USED, F = '@', 'f'                                                                      # in an assignment: where the phrase is used, and what was bound when f was closed


def close(p):
    def m(g):
        if F in g:
            raise KeyError('closed twice')
        return ('some f', p({**g, F: frozenset(k for k in g if k != USED)}))
    return m


OPTIONS = lambda p: p, close


def pronoun(i, at):
    def z(g):
        who, place = g[i]
        if place > max(at, g.get(USED, at)):
            raise KeyError('the binder is heard too late')
        return who, i
    return z


def noun(name, of=None, f=True, integrity=True):
    """a name of of's, or with f=False, the name of of's"""
    def m(g):
        who, i = of(g) if of else ('', None)
        if f and integrity and i and i not in g[F]:
            raise KeyError('bound between f and its closure')
        if f:
            g[F]
        return ('f' if f else 'the', f'{name} {who}'.strip())
    return [('s', m)]


def verb(name, at, *more):
    """more: other arguments, already there"""
    return [(P, lambda x, o=o: o(lambda g: (name, x({**g, USED: at}), *[y(g) for y in more]))) for o in OPTIONS]


def object_every(name, i, at):
    """verb + every, as one word. The verb can close under every, and the phrase that this gives can be closed too"""
    return [(P, lambda x, o=o, c=c: c(lambda g: ('every', o(lambda h: (name, x({**h, USED: at}), i[0]))({**g, i[0]: (i[0], i[1])})))) for o in OPTIONS for c in OPTIONS]


seem = [(W(P, P), lambda p, o=o: lambda x: lambda g: ('seem', o(p(x))(g))) for o in OPTIONS]
SEEM_TO = W(lift('e', W(P, P)), W(P, P))
seem_to = [(SEEM_TO, lambda E, o=o: E(lambda e: lambda p: lambda x: lambda g: ('seem', e(g), o(p(x))(g)))) for o in OPTIONS]
shout_to = lambda at: [(SEEM_TO, lambda E: E(lambda e: lambda p: lambda x, o=o: o(lambda g: ('shout', x({**g, USED: at}), e(g), p(x)(g))))) for o in OPTIONS]
to_every = lambda i: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: lambda g: ('every', R(lambda h: i[0])(p)(x)({**g, i[0]: (i[0], i[1])})))]
to = lambda who, i=None: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: lambda g: R(lambda h: who)(p)(x)({**g, i[0]: (who, i[1])} if i else g))]
to_self = lambda at: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: R(lambda g: x({**g, USED: at}))(p)(x))]
quantifier_binds = lambda q, i: [(Q, lambda p: lambda g: (q, p(lambda h: i[0])({**g, i[0]: (i[0], i[1])})))]
verb_object = lambda name, at: [(W('o', P), lambda y, o=o: lambda x: o(lambda g: (name, x({**g, USED: at}), y({**g, USED: at})))) for o in OPTIONS]
quantifier = lambda q, name: [(Q, lambda p: lambda g: (q, p(lambda h: name)(g)))]


def read(words):
    out = []
    for ws in product(*words):
        for m in meanings(list(ws), 't'):
            for o in OPTIONS:
                try:
                    v = o(m)({})
                except (KeyError, Undefined):
                    continue
                if v not in out and ('some f' not in str(v) or "('f'" in str(v)):         # an f that is closed is there
                    out.append(v)
    return out


def scope(m):
    """The operators from the top, down to the verb that uses the subject"""
    out = []
    while isinstance(m, tuple) and m[0] in ('some f', 'seem', 'every', 'no'):
        out.append({'some f': 'some'}.get(m[0], m[0]))
        m = m[-1]
    return ' '.join(out)


Y, D = ('y', 2), ('d', 2)
EXAMPLES = {
    'Someone seems to win': [noun('person'), seem, verb('win', 2)],
    'Someone seems to seem to win': [noun('person'), seem, seem, verb('win', 3)],
    'A soldier seems to Napoleon to die in every battle': [noun('soldier'), seem_to, to('Napoleon'), object_every('die in', ('b', 4), 3)],
    'A soldier seems to himself to die in every battle': [noun('soldier'), seem_to, to_self(2), object_every('die in', ('b', 4), 3)],
    'Every coin seems to land heads': [quantifier('every', 'coin'), seem, verb('land heads', 2)],
    'Nobody seems to win': [quantifier('no', 'person'), seem, verb('win', 2)],
    'Someone from his class seems to every professor to be a genius': [noun('from the class of', pronoun('y', 0)), seem_to, to_every(Y), verb('genius', 3)],
    'His father seems to every boy to be a genius': [noun('father of', pronoun('y', 0), f=False), seem_to, to_every(Y), verb('genius', 3)],
    'Someone from his class shouted to every professor to be careful': [noun('from the class of', pronoun('y', 0)), shout_to(1), to_every(Y), verb('careful', 3)],
    'His father wrote to every boy to be a genius': [noun('father of', pronoun('y', 0), f=False), shout_to(1), to_every(Y), verb('genius', 3)],
    'Someone from his class praised everyone': [noun('from the class of', pronoun('y', 0)), object_every('praise', ('y', 2), 1)],
    'Someone from his class seems to have praised everyone': [noun('from the class of', pronoun('y', 0)), seem, object_every('praise', ('y', 3), 2)],
    'A student of his seems to David to be at the party': [noun('student of', pronoun('d', 0)), seem_to, to('David', D), verb('at the party', 3)],
    'No candidate submitted a paper he had written': [quantifier_binds('no', ('c', 0)), verb_object('submit', 1), [('o', noun('paper of', pronoun('c', 2))[0][1])]],
}
# From Fox (1999), Lasnik (2019) and Schwarz (2001). None: no report. For the two sentences with 'his' and 'every', Fox reports that binding is possible, and the scope is what follows on Fox's account
REPORTED = dict(zip(EXAMPLES, [{'some seem', 'seem some'}, {'some seem seem', 'seem some seem', 'seem seem some'}, {'some seem every', 'seem every some'}, {'some seem every'}, {'every seem'}, {'no seem'},
                               {'every seem some'}, {'every seem'}, set(), set(), None, None, {'seem some'}, {'no some'}]))


def failures():
    """Readings that are reported and not derived"""
    return [(s, r) for s, ws in EXAMPLES.items() if REPORTED[s] is not None for r in REPORTED[s] ^ set(map(scope, read(ws))) if not (r == 'seem some every' and 'seem every some' in REPORTED[s])]


def without_integrity():
    return {s: sorted(set(map(scope, read([noun(n, pronoun(i, 0), integrity=False)] + EXAMPLES[s][1:])))) for s, n, i in (
        ('A student of his seems to David to be at the party', 'student of', 'd'), ('Someone from his class seems to every professor to be a genius', 'from the class of', 'y'))}  # the reading 'some seem' is the wrong one: 'his' is bound here


if __name__ == '__main__':
    for s, ws in EXAMPLES.items():
        r = REPORTED[s]
        print(f"{s:66} {', '.join(sorted(map(scope, read(ws)))) or '-':60} reported: {'?' if r is None else ', '.join(sorted(r)) or '-'}")
    print('without integrity:', without_integrity())
    print('wrong:', failures())
