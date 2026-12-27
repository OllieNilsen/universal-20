"""Finding 95. Condition C from redundancy (Schlenker 2005), with choice functions.

A context is what has been heard, and what is in scope: referents, variables and a world. There is one condition on when a noun is interpreted:
when    a noun is interpreted at a point from where its phrase is heard until the phrase is used, and no later than f is closed around a phrase, that is, before this phrase is over. A phrase that has been fronted is over when the subject is heard (trapping, finding 96)
Its pronouns can be bound by what is in the context at that point, and the world is the one there. Two conditions of choice.py then follow, integrity and the one about time.
names   a name is bad if its referent is already in the context (a pronoun would do: Minimize Restrictors)

strict  the noun is interpreted exactly where f is closed. Without it, it can also be interpreted earlier: low scope, but transparent

python3 names.py"""
from itertools import product

from choice import EXAMPLES as OLD, REPORTED as OLD_REPORTED
from meanings import Undefined, meanings
from raising import P, Q, W, lift

USED, WORLD, NOUN, F, END = '@', 'world', 'noun', 'f', 'end'                              # END: the last word of a fronted phrase, inside it
SEEM_TO = W(lift('e', W(P, P)), W(P, P))


def add(g, who, heard, variable=False):
    return {**g, who: (heard, variable)}


def context(g):
    return frozenset((k, v) for k, v in g.items() if k not in (USED, NOUN, F, END)), g.get(END, 99)


def interpret(p):
    def m(g):
        if NOUN in g or F in g:
            raise KeyError('twice, or below f')
        return p({**g, NOUN: context(g)})
    return m


def close(p):
    def m(g):
        if F in g or NOUN not in g:
            raise KeyError('twice, or f is closed above the noun')
        return ('some f', p({**g, F: context(g)}))
    return m


POINTS = lambda p: p, interpret, close, lambda p: interpret(close(p))


def noun(name, heard=0, pronoun=None, names=(), f=True, in_time=True):
    """pronoun: a variable that binds it. names: the names in it. Gives (f or the, name, world)"""
    def m(g):
        if f != (F in g):
            raise KeyError('no closure')
        if in_time and heard > min(g[NOUN][1], g[F][1] if f else 99):
            raise KeyError('trapped: the phrase around the point is over before the noun is heard')
        c, used = dict(g[NOUN][0]), g.get(USED, heard)
        there = {k for k, v in c.items() if k != WORLD and v[0] <= max(heard, used)}
        there |= {k for k, v in g.items() if k not in (USED, WORLD, NOUN, F, END) and v[0] < heard and not v[1]}      # a referent that was there when the phrase was heard. A variable has to be in scope
        if pronoun and pronoun not in there:
            raise KeyError('not bound')
        if set(names) & there:
            raise KeyError('a pronoun would do')
        return ('f' if f else 'the', name, c.get(WORLD, 'here'), 'early' if f and g[F] != g[NOUN] else 'there')
    return [('s', m)]


def who(name):
    """a pronoun that refers, or a name, as the subject"""
    return [('s', lambda g: name)]


def verb(name, at):
    return [(P, lambda x, o=o: o(lambda g: (name, x({**g, USED: at})))) for o in POINTS]


def with_object(name, at, y):
    """verb + object. The subject was heard before the object, and is in its context if it refers"""
    def m(x, g):
        s = x({**g, USED: at})
        return (name, s, y({**(add(g, s, 0) if isinstance(s, str) and s not in g else g), USED: at + 1}))   # the variable of a quantifier is already there
    return [(P, lambda x, o=o: o(lambda g: m(x, g))) for o in POINTS]


def object_every(name, i, heard):
    return [(P, lambda x, o=o, c=c: c(lambda g: ('every', o(lambda h: (name, x({**h, USED: heard - 1}), i))(add(g, i, heard, True))))) for o in POINTS for c in POINTS]


below = lambda g, v: {**g, WORLD: v}
seem = [(W(P, P), lambda p, o=o: lambda x: lambda g: ('seem', o(p(x))(below(g, 'seem')))) for o in POINTS]
# word by word: the experiencer is in the context of the complement
seem_to = [(SEEM_TO, lambda E, o=o: E(lambda e: lambda p: lambda x: lambda g: ('seem', e(g), o(p(x))(below(g, 'seem'))))) for o in POINTS]
shout_to = lambda at: [(SEEM_TO, lambda E, o=o: E(lambda e: lambda p: lambda x: o(lambda g: ('shout', x({**g, USED: at}), e(g), p(x)(g))))) for o in POINTS]
to_every = lambda i, heard: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: lambda g: ('every', R(lambda h: i)(p)(x)(add(g, i, heard, True))))]
to = lambda name, heard: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: lambda g: R(lambda h: name)(p)(x)(add(g, name, heard)))]
to_self = lambda at: [(lift('e', W(P, P)), lambda R: lambda p: lambda x: R(lambda g: x({**g, USED: at}))(p)(x))]
# a fronted phrase + 'he hopes', as one word: the phrase is passed on to the complement
hope = lambda name, heard: [(W(P, P), lambda p, o=o: lambda x: lambda g: ('hope', name, o(p(x))(below(add(g, name, heard), 'hope')))) for o in POINTS]
# how + a phrase that lacks a subject, or a fronted verb phrase. It asks for a clause that lacks a predicate. end: its last word
front = lambda end: [(W(P, W(Q, 't')), lambda p: lambda q: q(lambda x: lambda g: p(x)({**g, END: end})))]
is_ = [(W('s', Q), lambda x: lambda p: p(x))]
quantifier = lambda q, name, i=None: [(Q, lambda p: lambda g: (q, p(lambda h: i or name)(add(g, i, 0, True) if i else g)))]


def parts(m):
    if isinstance(m, tuple):
        yield m
        for x in m:
            yield from parts(x)


def scope(m):
    out = []
    while isinstance(m, tuple) and m[0] in ('some f', 'seem', 'hope', 'every', 'no'):
        out.append({'some f': 'some'}.get(m[0], m[0]))
        m = m[-1]
    return ' '.join(out)


def read(words, strict=False):
    """Pairs of a scope and the world of the noun"""
    out = set()
    for ws in product(*words):
        for m in meanings(list(ws), 't'):
            for o in POINTS:
                try:
                    v = o(m)({})
                except (KeyError, Undefined):
                    continue
                n = [x for x in parts(v) if len(x) == 4 and x[0] in ('f', 'the')]
                if ('some f' in str(v)) != any(x[0] == 'f' for x in n) or strict and any(x[3] == 'early' for x in n):
                    continue
                out.add((scope(v), n[0][2] if n else '-'))
    return out


# the sentences of choice.py
AGAIN = {
    'Someone seems to win': [noun('person'), seem, verb('win', 2)],
    'Someone seems to seem to win': [noun('person'), seem, seem, verb('win', 3)],
    'A soldier seems to Napoleon to die in every battle': [noun('soldier'), seem_to, to('Napoleon', 2), object_every('die in', 'b', 4)],
    'A soldier seems to himself to die in every battle': [noun('soldier'), seem_to, to_self(2), object_every('die in', 'b', 4)],
    'Every coin seems to land heads': [quantifier('every', 'coin'), seem, verb('land heads', 2)],
    'Nobody seems to win': [quantifier('no', 'person'), seem, verb('win', 2)],
    'Someone from his class seems to every professor to be a genius': [noun('from the class', pronoun='y'), seem_to, to_every('y', 2), verb('genius', 3)],
    'His father seems to every boy to be a genius': [noun('father', pronoun='y', f=False), seem_to, to_every('y', 2), verb('genius', 3)],
    'Someone from his class shouted to every professor to be careful': [noun('from the class', pronoun='y'), shout_to(1), to_every('y', 2), verb('careful', 3)],
    'His father wrote to every boy to be a genius': [noun('father', pronoun='y', f=False), shout_to(1), to_every('y', 2), verb('genius', 3)],
    'Someone from his class praised everyone': [noun('from the class', pronoun='y'), object_every('praise', 'y', 2)],
    'Someone from his class seems to have praised everyone': [noun('from the class', pronoun='y'), seem, object_every('praise', 'y', 3)],
    'A student of his seems to David to be at the party': [noun('student', pronoun='David'), seem_to, to('David', 2), verb('at the party', 3)],
    'No candidate submitted a paper he had written': [quantifier('no', 'candidate', 'c'), with_object('submit', 1, noun('paper', 2, pronoun='c')[0][1])],
}
D = 'David'
NAMES = {
    "A student of David's seems to him to be at the party": [noun('student', names=[D]), seem_to, to(D, 2), verb('at the party', 3)],
    "David's father seems to him to be a genius": [noun('father', names=[D], f=False), seem_to, to(D, 2), verb('genius', 3)],
    "A student of David's shouted to him to be careful": [noun('student', names=[D]), shout_to(1), to(D, 2), verb('careful', 3)],
    'He praised David': [who(D), with_object('praise', 1, noun('David', 2, names=[D], f=False)[0][1])],
    "He praised a student of David's": [who(D), with_object('praise', 1, noun('student', 2, names=[D])[0][1])],
    "He seems to have praised a student of David's": [who(D), seem, with_object('praise', 2, noun('student', 3, names=[D])[0][1])],
    'His father praised David': [who("David's father"), with_object('praise', 1, noun('David', 2, names=[D], f=False)[0][1])],
    'How many students who hate Anton does he hope will buy him a beer': [noun('students who hate Anton', names=['Anton']), hope('Anton', 1), verb('buy a beer', 2)],
}


# Ruys (2015), after Barss (1986) and Huang (1993): only high scope
TRAPPED = {
    'How likely to win is someone from New York': lambda t: [front(2), seem, verb('win', 2), is_, noun('from New York', 4, in_time=t)],
    'See everyone, someone did': lambda t: [front(1), object_every('see', 'y', 1), is_, noun('person', 3, in_time=t)],
}


def failures(strict=False):
    """Differences from what choice.py is compared with, in scope alone. As there, 'seem some every' is not counted"""
    return {s: (r, set(OLD_REPORTED[s])) for s, ws in AGAIN.items() if OLD_REPORTED[s] is not None and (r := {x for x, _ in read(ws, strict)} - {'seem some every'}) != set(OLD_REPORTED[s])}


if __name__ == '__main__':
    assert list(AGAIN) == list(OLD)
    for strict in (True, False):
        print('strict' if strict else '\nnot strict')
        for s, ws in {**AGAIN, **NAMES}.items():
            print(f"  {s:68} {'; '.join(f'{a or chr(45)} ({b})' for a, b in sorted(read(ws, strict))) or '*'}")
        print('  different from the reports:', failures(strict))
    for s, ws in TRAPPED.items():
        print(f"{s:45} {sorted({x for x, _ in read(ws(True))})}   if 'below' is only about scope: {sorted({x for x, _ in read(ws(False))})}")
