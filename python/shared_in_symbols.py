"""Research for the second paper: the conditions on shared parts in symbols. See ARROWS.md, findings 111 and 112. This tests that they are those of the programs.

shared_parts.py and shared_last.py make things from the words, and look at a structure when it is finished. Here, every set of things over the words is tried, and the conditions are read
as they are stated in the paper (paper/shared.tex, appendix A). A structure is {thing: type} and {(f, a)}, where f takes a. A thing is a set of words, given by their places in the string.

python3 shared_in_symbols.py [seconds] [seed]"""
import random
import sys
import time
from collections import Counter
from functools import cache
from itertools import combinations

import equivalence
import shared_last
import shared_parts
from at_once import functor
from boxes import is_box

bare = lambda t: bare(t[1]) if is_box(t) else t                                         # the type without the boxes in front of it
is_a = lambda t, a: t == a or is_box(t) and is_a(t[1], a)


def used(kind, takes):
    """Everything larger than a word is made once, a functor takes one thing at most, and everything but the whole either takes something or is taken."""
    taking, taken = {f for f, _ in takes}, {a for _, a in takes}
    return len(taking) == len(takes) == sum(len(x) > 1 for x in kind) and all((x in taking) != (x in taken) for x in kind if x != max(kind, key=len))


def structures(words, goal):
    """What does not depend on order: what takes what, and what this makes. Two things can have words in common."""
    n, found = len(words), []
    whole, larger = frozenset(range(n)), [frozenset(c) for k in range(2, n + 1) for c in combinations(range(n), k)]

    def extend(k, kind, takes):
        if k == len(larger):
            if whole in kind and is_a(kind[whole], goal) and used(kind, takes):
                found.append((kind, takes))
            return
        x = larger[k]
        if x != whole:
            extend(k + 1, kind, takes)
        for f in kind:
            if not functor(bare(kind[f])) or not f < x or any(g == f for g, _ in takes):
                continue
            lacks, gives = bare(kind[f])
            for a in kind:
                if f | a != x or f <= a or a <= f:
                    continue
                if lacks[0] == 'has':                                                   # an s^z: an s where something takes z
                    if not is_a(kind[a], lacks[2]) or not any(z == lacks[1] and g | z <= a for g, z in takes):
                        continue
                elif not is_a(kind[a], lacks):
                    continue
                now = (('has', a, gives[0][2]), gives[1]) if functor(gives) and gives[0][0] == 'has' and gives[0][1] is None else gives
                extend(k + 1, {**kind, x: now}, takes | {(f, a)})
    extend(0, {frozenset({i}): t for i, t in enumerate(words)}, frozenset())
    return found


def sharing(takes, last=True):
    """What takes something, what is shared, what of this comes last, what a thing shares with the rest, and whether something is known at a word."""
    takers = cache(lambda z: [f for f, a in takes if a == z])
    shared = {a for _, a in takes if len(takers(a)) > 1}
    comes_last = {z for z in shared if all(max(f) < max(z) for f in takers(z))} if last else set()
    shares = cache(lambda x: {z for z in shared if z < x and any(not f | z <= x for f in takers(z))})
    known = lambda z, i: max(z) < i or z in comes_last and any(max(f) < i for f in takers(z))
    return takers, shared, comes_last, shares, known


def remains(x, shares, known):
    """X without what it shares with the rest and is known at b(X), the last word i such that X begins with i when what is known at i is taken away."""
    left = {i: x.difference(*(z for z in shares(x) if known(z, i))) for i in x}
    return next(left[i] for i in sorted(x, reverse=True) if left[i] and min(left[i]) == i)


def something_left(kind, takes):
    """The proposition in appendix A.2: something is left of each thing when everything that it shares with the rest is taken away, and b(X) exists. Fails if not.
    Returns the number of things from which more than one thing is taken away."""
    several, (*_, shares, known) = 0, sharing(takes)
    for x in kind:
        assert x.difference(*shares(x)), (kind, takes)
        rest = remains(x, shares, known)
        several += sum(not z & rest for z in shares(x)) > 1
    return several


def times(takes, comes_last, solid):
    """taken(f, z) is when f takes z, and has(g, z) when g has z: the smallest numbers that fit the definition. They are found from below."""
    made, never = {f | a: (f, a) for f, a in takes}, 10 ** 6
    end = lambda x: max(solid(x))
    now, old = {}, None
    get = lambda g, z: now.get((g, z), 0)
    taken = lambda f, z: max(end(f), end(z), *(get(b, z) for h, b in takes if b not in comes_last and z < b and not f <= b and max(h) < end(z) <= end(b)))
    while now != old:
        old, now = now, {(g, z): min(never if g not in made else taken(*made[g]) if made[g][1] == z else never if not z <= made[g][1] else
                                     max(g) if made[g][1] in comes_last else max(end(made[g][0]), get(made[g][1], z)),
                                     get(made[g][0], z) if g in made else never) for g in {x for pair in takes for x in (*pair, pair[0] | pair[1])} for z in {a for _, a in takes}}
    return taken, get


def holds(kind, takes, last=False):
    """The conditions. last: those where something can also come last."""
    n = len(max(kind, key=len))
    complete = lambda x: not functor(bare(kind[x]))
    takers, shared, comes_last, shares, known = sharing(takes, last)
    made = {f | a: (f, a) for f, a in takes}
    solid = cache(lambda x: x if x not in made else solid(made[x][0]) if made[x][1] in comes_last else solid(made[x][0]) | solid(made[x][1]))       # without what comes last
    taken, has = times(takes, comes_last, solid) if last else (lambda f, z: max(f), lambda g, z: max(g))
    for z in shared - comes_last:                                                       # 6', and its second half with these times if something can come last
        again = [f for f in takers(z) if any(z <= g and f | z <= a and has(g, z) < taken(f, z) for g, a in takes)]
        if not complete(z) or any(max(z) > max(f) for f in takers(z)) or len(again) < len(takers(z)) - 1:
            return False
    domains = [x for x in kind if is_box(kind[x])]
    if not last:
        for f in (f for f in kind if functor(bare(kind[f]))):                           # 7
            for i in range(max(f), n - 1):
                if not any(g == f and (max(a) <= i or i + 1 in a) or a == f and max(g) <= i for g, a in takes):
                    return False
        for x in domains:                                                               # 8', first part
            own = x.difference(*shares(x))
            if max(own) - min(own) + 1 != len(own):
                return False
    else:                                                                               # in the place of 7 and of the first part of 8'
        own = cache(lambda x: remains(x, shares, known))
        if any(max(f) >= min(own(z)) for z in comes_last for f in takers(z)):           # (d)
            return False

        def awaited(x, i, j):
            begun = [(y, min(own(y)), frozenset().union(*(z for z in comes_last if z <= x and z <= y))) for y in kind]
            return all(k in x or any(k in y and i < b <= k and all(w in both for w in x if w >= b) for y, b, both in begun) for k in range(i + 1, j + 1))
        for f, a in takes:                                                              # (a) and (c)
            new = a.difference(*(z for z in comes_last if z <= a and known(z, max(f))))
            if new and not awaited(a, max(f), max(new)) or functor(bare(kind[a])) and max(f) > max(a):
                return False
        for x in domains:
            there = solid(x).union(*(own(z) for z in comes_last if z <= x))
            if not all(k in there for k in range(min(own(x)), max(own(x) & solid(x)) + 1)):       # (b)
                return False
            for z in shares(x):                                                         # (e)
                if z in comes_last:
                    if z & solid(x) and max(z & solid(x)) > min(own(x) - z):
                        return False
                elif z & own(x) and not any(z <= w for w in shares(x) & comes_last):
                    return False
    for x in domains:                                                                   # 8', second part
        around = [y for y in kind if x < y and complete(y)]
        old = [z for z in shares(x) if not any(z <= w for w in shares(x) & comes_last)]
        if not all(any(f | z <= y and not f | z <= x for f in takers(z)) for z in old for y in around if not any(o < y for o in around)):
            return False
    return True


back = lambda s: frozenset(i for i in range(s.bit_length()) if s >> i & 1)              # the programs write a set of words as the digits of a number


def program(words, goal, last=False):
    found = [frozenset((back(y[0]), back(y[1])) for y in x if y[0] != '[]') for x in (shared_last if last else shared_parts).structures(tuple(words), goal)]
    assert len(set(found)) == len(found), words
    return set(found)


def strings(seed, most):
    """Random strings of up to so many words, every other one with a filler and C in front."""
    random.seed(seed)
    while True:
        words = equivalence.words_for('a', random.randint(2, most + 1), random.random() < .5, random.random() < .7)
        random.shuffle(words)
        if random.random() < .5:
            z = random.choice('abc')                                                    # most of the words of this type are left out, so that the filler has to be taken by several others
            words, goal = [z, (z, (('has', None, 'a'), 'r')), *(t for t in words if t != z or random.random() < .25)], 'r'
            if random.random() < .3:
                random.shuffle(words)
        else:
            goal, twice = 'a', [i for i, t in enumerate(words) if t in words[:i]]
            if twice and random.random() < .8:
                del words[random.choice(twice)]
        if 2 + (goal == 'r') <= len(words) <= most and str(words).count('[]') <= 3:
            yield tuple(words), goal


def compare(seconds, seed=0, most=4):
    """Strings, structures that satisfy the conditions, and those of them with sharing, with both sets of conditions. Fails if there is a difference.
    If nothing comes last, the two sets of conditions have to allow the same structures. Then all structures, whether they satisfy the conditions or not, and the things in them from which more than one thing is taken away: see something_left()."""
    end, count = time.time() + seconds, Counter()
    for words, goal in strings(seed, most):
        if time.time() > end:
            return tuple(count[k] for k in ('strings', 'structures', 'shared', 'all', 'several'))
        made = structures(words, goal)
        count.update(strings=1, all=len(made), several=sum(something_left(*x) for x in made))
        before = {takes for kind, takes in made if holds(kind, takes)}
        assert before == {takes for kind, takes in made if holds(kind, takes, True) and not sharing(takes)[2]}, (words, goal)
        for last in (False, True):
            found = {takes for kind, takes in made if holds(kind, takes, last)} if last else before
            assert found == program(words, goal, last), (words, goal, last)
            count.update(structures=len(found), shared=sum(len({a for _, a in x}) < len(x) for x in found))


def sentences(rows=shared_parts.ROWS, last=False):
    """Everything that chart() makes of the sentences in the two programs. The structures, those that satisfy the conditions, and the things from which more than one thing is taken away.
    Fails if there is a difference."""
    good, made, right, several = shared_last.good if last else shared_parts.good, 0, 0, 0
    for _, name, words, _ in rows:
        for y in shared_parts.chart(tuple(words), last=last).get(((1 << len(words)) - 1, 'r' if shared_parts.C in words else 's'), ()):
            kind = {frozenset({i}): t for i, t in enumerate(words)}
            kind.update((back(f | a), (('has', back(a), t[1][0][2]), t[1][1]) if t == shared_parts.C else t[1]) for f, a, t in y if f != '[]')
            takes = frozenset((back(f), back(a)) for f, a, *_ in y if f != '[]')
            assert (used(kind, takes) and holds(kind, takes, last)) == good(y), name
            made, right, several = made + 1, right + good(y), several + (used(kind, takes) and something_left(kind, takes))
    return made, right, several


if __name__ == '__main__':
    seconds, seed = float(sys.argv[1]) if len(sys.argv) > 1 else 5, int(sys.argv[2]) if len(sys.argv) > 2 else 0
    print('what is shared comes first: %d structures of the sentences, %d of them right, %d things from which several are taken away' % sentences())
    print('or it comes last:           %d structures of the sentences, %d of them right, %d things from which several are taken away' % sentences(shared_parts.ROWS + shared_last.ROWS + shared_last.LATER + shared_last.LATEST, True))
    for most in (4, 5):
        print(f'random strings of up to {most} words:', '%d strings, %d structures, %d with sharing. Before the conditions, %d structures, %d things from which several are taken away' % compare(seconds, seed, most))
