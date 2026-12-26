"""Research for the revision of the first paper: verb clusters whose arguments ask for the verb. See ARROWS.md, finding 54.

Verbs 1 > ... > n, verb i with an argument Ai. No phrase is complete and nothing waits. The types are full types, and derives() of two_stacks.py is the listener of the formal paper.

  V(i, L)         a phrase with the verbs i ... n that lacks the arguments in L:  a -o (b -o ... vi)
  argument        (a -o R) -o R:  it asks for a phrase that lacks it. In an SVO language the verb asks for it instead
  verb i          wants V(i + 1, L) and gives V(i, L + ai). What the verb below it lacks is passed on:  PASSING ON, needed for clitics that climb as well
  a phrase k      is wanted by verb k - 1, and follows it, or asks for the verbs above it, one or more, and precedes them. It asks when it has got what it wants itself
  verbs j ... k-1 can go together before k:  verb i wants [V(k) -o V(i + 1)] and gives [V(k) -o V(i)].  This is passing on again, now of a verb phrase

python3 dutch.py"""
from functools import lru_cache
from itertools import permutations, product

from two_stacks import derives


def lacks(args, then):
    """A phrase that lacks these arguments, the first one first."""
    return (args[0], lacks(args[1:], then)) if args else then


def phrase(i, n, missing):
    return lacks(missing, f'v{i}')


def lexica(n, order, asks=True, together=True):
    """Every choice of types for the verbs. order: the open arguments of the whole cluster, the first to be supplied first; None: no arguments."""
    X = {i: phrase(i, n, tuple(a for a in order or () if int(a[1:]) >= i)) for i in range(1, n + 1)}

    def result(i):
        """What a phrase with the verbs i ... n can be: what verb i - 1 wants, or something that asks for the verbs j ... i - 1."""
        yield X[i]
        for j in range(i - 1, 0, -1) if asks else ():
            if j == i - 1 or together:
                for r in result(j):
                    yield (X[i], X[j]), r

    def verb(i):
        if i == n:
            yield from result(n)
            return
        for r in result(i):
            yield X[i + 1], r
        for k in range(i + 2, n + 1) if together else ():
            yield (X[k], X[i + 1]), (X[k], X[i])
    return X, product(*(list(verb(i)) for i in range(1, n + 1)))


def orders(n, order=None, **k):
    """All orders of the verbs, and of the arguments that ask for them, for all the lexica together; and the most orders with one lexicon."""
    out, most = set(), 0
    X, lex = lexica(n, order, **k)
    arguments, r = {}, X[1]
    for a in order or ():
        arguments[a] = (r, r[1])
        r = r[1]
    words = [*(order or ()), *range(1, n + 1)]
    for types in lex:
        t = {**arguments, **{i + 1: x for i, x in enumerate(types)}}
        found = {o for o in permutations(words) if derives(tuple(t[w] for w in o), 'v1', bag=True, tidy=True)}
        out, most = out | found, max(most, len(found))
    return out, most


def raised(n):
    """As in Dutch, but a verb can also take a phrase that has got some of its arguments."""
    names = [f'a{i}' for i in range(1, n + 1)]
    out = set()
    # got[i]: the verb phrase i has got its arguments from outside (False) or inside (True) before verb i - 1 takes it
    for got in product((False, True), repeat=n - 1):
        lack, t = (), {}
        for i in range(n, 0, -1):
            below = lack
            lack = tuple(sorted(below + (names[i - 1],), reverse=True))
            t[i] = (phrase(i + 1, n, below), phrase(i, n, lack)) if i < n else phrase(n, n, lack)
            if i == 1 or got[i - 2]:
                for a in lack:
                    x = phrase(i, n, lack[lack.index(a):])
                    t[a] = (x, x[1])
                lack = ()
        out |= {o for o in permutations(names + list(range(1, n + 1))) if derives(tuple(t[w] for w in o), 'v1', bag=True, tidy=True)}
    return out


def english(n):
    """The verb asks for its own argument, and then for the verb phrase. The arguments lack something, and so they cannot wait."""
    t = {f'a{i}': ('x', f'd{i}') for i in range(1, n + 1)}
    t.update({i: (('x', f'd{i}'), (f'w{i + 1}', f'w{i}') if i < n else f'w{n}') for i in range(1, n + 1)})
    return {o for o in permutations(t) if derives(tuple(t[w] for w in o), 'w1', bag=True, tidy=True)}


strict = lambda n: tuple(f'a{i}' for i in range(n, 0, -1))                              # the argument of the lowest verb is supplied first, and so it is the innermost
show = lambda found: sorted(' '.join(map(str, o)) for o in found)
no_213 = lambda o: not any(o[j] < o[i] < o[k] for i in range(len(o)) for j in range(i + 1, len(o)) for k in range(j + 1, len(o)))

if __name__ == '__main__':
    for n in (2, 3, 4, 5):
        for name, k in (('without going together', {'together': False}), ('with it', {})):
            found, most = orders(n, **k)
            print(n, 'verbs,', name, len(found), 'orders, at most', most, 'for one lexicon; all without 2-1-3:', all(map(no_213, found)), '| all of those:', len(found) == sum(map(no_213, permutations(range(1, n + 1)))))
    for n in (2, 3):
        found, most = orders(n, strict(n))
        print('Dutch,', n, show(found), most)
    print('German, any order of the arguments, 2:', show(set().union(*(orders(2, o)[0] for o in permutations(strict(2))))))
    print('A verb phrase can get its own arguments first, 2:', show(raised(2)), len(raised(3)))
    print('English:', show(english(2)), show(english(3)))
