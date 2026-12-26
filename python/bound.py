"""Finding 69. Pronouns that are bound by quantifiers.

As in meanings.py, a derivation applies meanings to each other. The meaning of a pronoun is a variable, so all meanings depend on an assignment g, a dict from variables to people.
The types do not see variables, and no word passes on anything for them. A quantifier binds its variable in the phrases that it asks for:
    every i: takes P, and gives for every a: P(a), where i is a
Where a meaning is not defined, that person is left out. If no one is left, the sentence is not defined.
ORDER      a quantifier only binds pronouns that come after it. For this, g also has the place of the quantifier among the words. Without it, everyone gets to bind his in *His mother loves everyone,
           since the object asks for a phrase that lacks it and then for the subject, and this is so whether the object has scope over the subject (WIDE) or not

python3 bound.py"""
from itertools import product

from meanings import OBJ, XP, Undefined, differ, meanings
from reciprocals import I, T1, T2, W, lift, need

X1, X2, F2 = W('s1', T1), W('s2', I), W('s2', T2)
SUBJ = lift('s1', T1)
PEOPLE = 'Jon', 'Per', 'Kari'
WIDE = lift(X1, T1)                                                                     # an object with scope over the subject: it asks for what the subject does with the phrase

const = lambda a: lambda g: a


def fact(name, *xs, own=()):
    """name(xs). own: things that have to differ (Jacobson)"""
    def at(g):
        vs = [x(g) for x in xs]
        if own:
            differ(own[0](g), *[y(g) for y in own[1:]])
        return (name, *vs)
    return at


def variable(i, at, order):
    """The variable i of a pronoun that is word number at"""
    def z(g):
        who, place = g[i]
        if order and place > at:
            raise KeyError(i)
        return who
    return z


def every(kind, i, P):
    """P: from a person and what the quantifier does with g to a proposition"""
    def at(g):
        out = {}
        for a in PEOPLE:
            try:
                out[a] = P(const(a))({**g, i[0]: (a, i[1])})
            except Undefined:
                pass
        if not out:
            raise Undefined
        return (kind, *sorted(out.items()))
    return at


# ---- quantifiers and names. i: the variable, and the place of the word
subject = lambda kind, i, s='s1', T=T1: [(lift(s, T), lambda P: every(kind, i, P))]
name = lambda a, s, T: [(lift(s, T), lambda P: P(const(a)))]
thing = lambda a, t='d': [(t, const(a))]
upper_object = lambda kind, i: [(lift('d', W(T2, X1)), lambda R: lambda q: lambda y: every(kind, i, lambda a: R(a)(q)(y)))]
possessor = lambda kind, i: [(W(XP, SUBJ), lambda N: lambda V: every(kind, i, lambda a: V(N(a))))]
from_every = lambda kind, i: [(lift('o', T1), lambda P: every(kind, i, P))]


def object_(kind, i, wide=False):
    out = [(lift('o', X1), lambda R: lambda y: every(kind, i, lambda a: R(a)(y)))]
    return out + [(W(W('o', X1), WIDE), lambda R: lambda C: every(kind, i, lambda a: C(R(a))))] * wide


# ---- pronouns
def pronoun(z, condition=False):
    """him, and ham if condition: not the subject of what it takes"""
    other = lambda R: lambda y: (lambda g: (not condition or differ(z(g), y(g))) and R(z)(y)(g))
    return [(lift('p', X), other) for X in (X1, X2, F2)]


he = lambda z: [(lift('s2', T2), lambda P: P(z)), (lift('s1', T1), lambda P: P(z))]


def his(z, condition=False):
    return [(W(XP, OBJ[X1]), lambda N: lambda V: lambda y: (lambda g: (not condition or differ(z(g), y(g))) and V(N(z))(y)(g))), (W(XP, SUBJ), lambda N: lambda V: V(N(z)))]


# ---- other words
def verb(v, X):
    R = lambda own: lambda x: lambda y: fact(v, y, x, own=(x, y) if own else ())
    return [(lift(W('o', X), X), lambda Q: Q(R(False))), (lift(W('p', X), X), lambda Q: Q(R(True)))]


that = lambda v: [(W(T2, X1), lambda q: lambda y: fact(v, y, q))]
ask = [(need('d', X2, X1), lambda d: lambda P: lambda y: fact('ask', y, d, P(d)))]
told = [(W(lift('d', W(T2, X1)), W(T2, X1)), lambda Q: Q(lambda d: lambda q: lambda y: fact('tell', y, d, q)))]
reads = [(W(OBJ[X1], X1), lambda Q: Q(lambda x: lambda y: fact('read', y, x)))]
noun = lambda n: [(XP, lambda p: fact(n, p))]
of_noun = lambda n: [(W(XP, XP), lambda N: lambda p: N(fact(n, p)))]                    # mother's, in everyone's mother's dog
man_from = [(W(lift('o', T1), SUBJ), lambda Q: lambda V: Q(lambda x: V(fact('man from', x))))]            # passes on that its o is lacking (finding 63)
won, cried = [(X1, lambda y: fact('win', y))], [(X1, lambda y: fact('cry', y))]
and_ = [(need(T1, T1, T1), lambda p: lambda q: fact('and', p, q))]


def subject_his(z):
    """his mother, also for an object with scope over it"""
    return his(z) + [(W(XP, W(WIDE, T1)), lambda N: lambda G: G(lambda P: P(N(z))))]


def sentences(condition=False, wide=False, order=True):
    """name -> a function from the variable of the pronoun to the words. The quantifier has the variable x"""
    V = lambda z, at: variable(z, at, order)
    P, H = lambda z, at: pronoun(V(z, at), condition), lambda z, at: his(V(z, at), condition)
    return {
        'Every candidate praises him': lambda z: [subject('every', ('x', 0)), verb('praise', X1), P(z, 2)],
        'Every man thinks that Mary praised him': lambda z: [subject('every', ('x', 0)), that('think'), name('Mary', 's2', T2), verb('praise', F2), P(z, 4)],
        'Every man asked Mary to talk about him': lambda z: [subject('every', ('x', 0)), ask, thing('Mary'), verb('talk about', X2), P(z, 4)],
        'Every man reads his book': lambda z: [subject('every', ('x', 0)), reads, H(z, 2), noun('book of')],
        'Every candidate thinks that he praised him': lambda z: [subject('every', ('x', 0)), that('think'), he(V('x', 2)), verb('praise', F2), P(z, 4)],
        'Every man believes that no man praised him': lambda z: [subject('every', ('x', 0)), that('believe'), subject('no', ('y', 2), 's2', T2), verb('praise', F2), P(z, 4)],
        'We told every man that Mary praised him': lambda z: [name('we', 's1', T1), told, upper_object('every', ('x', 2)), name('Mary', 's2', T2), verb('praise', F2), P(z, 5)],
        "Everyone's mother loves him": lambda z: [possessor('every', ('x', 0)), noun('mother of'), verb('love', X1), P(z, 3)],
        "Everyone's mother's dog loves him": lambda z: [possessor('every', ('x', 0)), of_noun('mother of'), noun('dog of'), verb('love', X1), P(z, 4)],
        'A man from every city loves it': lambda z: [man_from, from_every('every', ('x', 1)), verb('love', X1), P(z, 3)],
        'His mother loves everyone': lambda z: [subject_his(V(z, 0)) if wide else H(z, 0), noun('mother of'), verb('love', X1), object_('every', ('x', 3), wide)],
        'No man won, and he cried': lambda z: [subject('no', ('x', 0)), won, and_, he(V(z, 3)), cried],
    }


BOUND = dict.fromkeys(sentences(), True) | dict.fromkeys(
    ['Every candidate praises him', 'Every candidate thinks that he praised him', 'His mother loves everyone', 'No man won, and he cried'], False)


def values(words, g):
    """The meanings of all derivations with g. One where a variable has no value, or which is not defined, is left out"""
    out = []
    for ws in product(*words):
        for m in meanings(ws, T1):
            try:
                out.append(m(g))
            except (KeyError, Undefined):
                pass
    return out


def bound(sentence, **k):
    return values(sentences(**k)[sentence]('x'), {})


def free(sentence, **k):
    return values(sentences(**k)[sentence]('z'), {'z': ('Ida', -1)})


def failures():
    return [(s, wide) for s in BOUND for wide in (False, True) if bool(bound(s, wide=wide)) != BOUND[s] or not free(s, wide=wide)]


def show(m):
    if isinstance(m, str):
        return m
    if m[0] in ('every', 'no'):
        return f"{m[0]}({'; '.join(show(p) for _a, p in m[1:])})"
    return f"{m[0]}({', '.join(map(show, m[1:]))})"


if __name__ == '__main__':
    for s in BOUND:
        got = bound(s)
        print(f"{s:46} bound: {'yes' if got else 'no':4} reported: {'yes' if BOUND[s] else 'no':4} other person: {'yes' if free(s) else 'no'}   {show(got[0]) if got else ''}")
    print('wrong:', failures())
    print('his is like Norwegian hans: Every man reads his book, bound:', bool(bound('Every man reads his book', condition=True)))
    print('without the condition on order, wrong:', [s for s in BOUND if bool(bound(s, order=False)) != BOUND[s]])
