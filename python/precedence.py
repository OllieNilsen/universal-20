"""Brody's precedence syntax (2015, 2017, 2018) compared to the axioms of parts_and_time.py. See ARROWS.md, finding 115, and paper/parts.tex, section 8. The sentences with sideward movement are in paper/shared.tex, section 9.

For Brody, domination is precedence. A tree is a partial order of categories and words, and the spellout string puts all of them in one order. In these trees, a phrase is a category together with
what it dominates, and Dem > Num > A > N have one category each: 1 > Dem, 2 and 2 > Num, 3 and so on.

(2)        if A immediately precedes B in syntax, X can intervene between A and B in spellout only if A precedes X in syntax (Brody 2018: 2)
ANNOUNCED  together with the requirement that spellout keeps the precedence relations of syntax, this says that every phrase is an unbroken string that begins with its category
MOVED      movement is a second attachment, higher up on the same path. If the phrase has to follow its new category immediately, it comes before its sister. If not, it can come after it as well
SIDEWARD   Brody (2019a) argues against movement to a different path, which is what sharing a part amounts to. These are his examples, with the conditions on sharing of shared_parts.py

python3 precedence.py"""
import random
from itertools import permutations

import parts_and_time as p
from shared_parts import WHO, B, C, G, SAY, T, V, W, closed, derives, e, fin, m, v1, v2, x


def tree(words):
    """A hierarchy, from the highest word to the lowest: {category or word: what it immediately dominates}."""
    return {**{i: (w, i + 1) for i, w in enumerate(words[:-1], 1)}, len(words): (words[-1],), **{w: () for w in words}}


def some_tree(n):
    """A random tree with n words."""
    out, top, k = {}, [f'w{i}' for i in range(n)], 0
    out.update({w: () for w in top})
    while len(top) > 1 or not k:
        k += 1
        some = random.sample(top, random.choice((1, 2)) if len(top) > 1 and k <= n else min(2, len(top)))
        out[k] = tuple(some)
        top = [x for x in top if x not in some] + [k]
    return out


def below(t, x):
    return {x}.union(*(below(t, y) for y in t[x]))


def spellout(t, order):
    """Precedence is kept, and (2) holds."""
    at, under = {x: i for i, x in enumerate(order)}, {x: below(t, x) for x in t}
    return all(at[x] < at[y] and under[x].issuperset(order[at[x]:at[y]]) for x in t for y in t[x])


def announced(t, order):
    """Every phrase is an unbroken string that begins with its category."""
    at, under = {x: i for i, x in enumerate(order)}, {x: below(t, x) for x in t}
    return all(set(order[at[x]:at[x] + len(under[x])]) == under[x] for x in t)


def the_same(trees=40, seed=0):
    """Are the two the same for every order of the categories and words of a tree? The hierarchy with three words, and random trees with up to seven nodes. How many orders, and how many are allowed."""
    random.seed(seed)
    todo, count = [tree(('Dem', 'A', 'N'))], [0, 0]
    while len(todo) < trees:
        t = some_tree(random.randint(2, 4))
        todo += [t] * (len(t) <= 7)
    for t in todo:
        for order in permutations(t):
            got = spellout(t, order)
            assert got == announced(t, order), (t, order)
            count = [count[0] + 1, count[1] + got]
    return tuple(count)


def in_place(words):
    """The orders of the words without movement."""
    if len(words) == 1:
        return {tuple(words)}
    return {o for r in in_place(words[1:]) for o in ((words[0], *r), (*r, words[0]))}


def moved(words, both_sides=False):
    """The orders of the words if phrases with the lowest word can be attached again, higher up and any number of times. Trees are pairs, in the order in which they are pronounced.
    both_sides: what is attached again can follow its sister as well."""
    low = words[-1]
    has = lambda t: t == low or isinstance(t, tuple) and any(map(has, t))
    flat = lambda t: (t,) if not isinstance(t, tuple) else (*flat(t[0]), *flat(t[1]))

    def without(t):
        """Every phrase with the lowest word that is part of t, and what is left of t."""
        if isinstance(t, tuple):
            for i in (0, 1):
                if has(t[i]):
                    yield t[i], t[1 - i]
                    for x, rest in without(t[i]):
                        yield x, (t[0], rest) if i else (rest, t[1])

    def attach(t):
        for x, rest in without(t):
            yield x, rest
            if both_sides:
                yield rest, x
        if isinstance(t, tuple):
            for i in (0, 1):
                for new in attach(t[i]):
                    yield (t[0], new) if i else (new, t[1])
    todo = [low]
    for w in reversed(words[:-1]):
        todo = [t for r in todo for t in ((w, r), (r, w))]
    done = set(todo)
    while todo:
        for t in attach(todo.pop()):
            if t not in done:
                done.add(t)
                todo.append(t)
    return {flat(t) for t in done}


# ---------------------------------------------------------------------------- sideward movement
# The numbers are Brody's (2019a: 2-6), and (3) has the same types as (2). As in shared_parts.py, only the reading that the judgment is about is tested. So each clause has a type of its own, and so has
# each noun with a relative clause. The conditions were fixed before I read the examples.
REL = lambda o, k: (o, (f'n{k}', f'n{k}'))                                              # who bought _, if it belongs to noun k
AFTER, WITHOUT, WANT = ('g1', closed((v1, v1))), ('g2', closed(('g1', 'g1'))), [fin(m, 'i', v1), m, ('g', 'i')]
EVERYONE, WOMAN = [('n1', closed('k')), 'n1'], [('n2', closed('l')), 'n2']
SIDEWARD = [
    ('Which book did you file _ without reading _', WHO + [V(x), W(), G(x)], '1'),
    ('*Which book did you review this paper without reading _', WHO + [V(m), m, W(), G(x)], '2'),
    ('*Which book did you believe that S before reading _', WHO + [SAY(), m, T(m, 2), v2, W(), G(x)], '4'),
    ('*Which lamp has the ice melted before you bought _', WHO + [v1, B(), m, T(m, 2), V(x, 2)], '5'),
    ('*Which lamp did you believe to have the ice melted before you bought _', WHO + [fin(m, 'i', v1), m, 'i', B(), e, T(e, 2), V(x, 2)], '6'),
    ('Which book did you believe _ to have been on sale before deciding to read _', WHO + [fin(x, 'i', v1), 'i', W(), G(x)], 'p. 4'),
    ('*Which book did you finally read _ after leaving the bookstore without finding _', WHO + [V(x), AFTER, (m, 'g1'), m, WITHOUT, (x, 'g2')], '7'),
    ('*Which book did you finally read _ leaving the bookstore without finding _', WHO + [V(x), (m, closed((v1, v1))), m, ('g2', closed((closed((v1, v1)),) * 2)), (x, 'g2')], 'p. 5'),
    ('Which book did everyone who bought _ want his classmates to read _', [x, C, *EVERYONE, REL(x, 1), T('k'), *WANT, G(x)], '8'),
    ('*Which book did everyone who met a woman who bought _ want his classmates to read _', [x, C, *EVERYONE, REL('l', 1), *WOMAN, REL(x, 2), T('k'), *WANT, G(x)], '9')]
GOOD = [                                                                                # like (7) and (9), but without the gap that is too deep. The types as such do not exclude anything
    ('Which book did you finally read _ after leaving the bookstore without finding my wallet', WHO + [V(x), AFTER, (m, 'g1'), m, WITHOUT, (e, 'g2'), e]),
    ('Which book did you finally read _ after finding _ without reading _', WHO + [V(x), AFTER, (x, 'g1'), WITHOUT, (x, 'g2')]),
    ('Which book did everyone who met a woman who bought a car want his classmates to read _', [x, C, *EVERYONE, REL('l', 1), *WOMAN, REL(e, 2), e, T('k'), *WANT, G(x)])]


if __name__ == '__main__':
    print('(2) says that every phrase is an unbroken string that begins with its category: %d orders of categories and words, %d allowed, no difference' % the_same())
    for n in (3, 4, 5):
        words, ours = tuple(range(1, n + 1)), p.orders(*p.hierarchy(n))
        got, both = moved(words), moved(words, True)
        print(n, 'words. In place:', len(in_place(words)), '| attached again before the sister:', len(got), '| the same as the axioms:', got == ours, '| on either side:', len(both))
    print('A Dem N is among the orders if what is attached again can follow its sister:', (2, 1, 3) in moved((1, 2, 3), True))
    wrong = [(name, source) for name, words, source in SIDEWARD if derives(words) == name.startswith('*')]
    print(len(SIDEWARD), 'examples against sideward movement. Wrong:', *(f'{name} ({source})' for name, source in wrong), '| good if the deepest gap is filled:', all(derives(words) for _, words in GOOD))
