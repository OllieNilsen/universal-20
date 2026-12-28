"""Research for the second paper: the Ask-or-Keep calculus as a theory of parts and time. See ARROWS.md, finding 108, for the proof. This tests it.

A thing is a set of words, given by their places in the string. It is part of another thing if it is included in it. Two things are connected if they share a word, or if
a word of one comes right after a word of the other. What a thing lacks is given by its type: (A, B) is A -o B, which lacks an A. ('[]', A) is a finished domain, used as an A.

AXIOMS     1, 2, 3    parts, connection, and words that are heard one at a time. They hold because of what things are
           4          everything is part of one whole
           5          anything larger than a word consists of something and what it lacks
           6          things share parts only if one is part of the other
           7          if something has been heard, lacks something, and has not been taken itself, the next word is part of what it lacks
           8          domains are self-connected

python3 parts_and_time.py [seconds]"""
import random
import sys
import time
from functools import lru_cache
from itertools import chain, combinations, permutations, product

import equivalence
import strict_waiting
import two_stacks
import who_lacks
from at_once import functor
from boxes import is_box


def connected(x, y):
    return bool(x & y) or any(abs(i - j) == 1 for i in x for j in y)


def self_connected(x):
    """It does not consist of two things that are not connected."""
    return all(connected(set(a), x - set(a)) for k in range(1, len(x)) for a in combinations(x, k))


def structures(words, goal, without=()):
    """All structures that satisfy axioms 3 to 6 and 8, where the whole is a goal. Each is a list of (f, a, stuck): the larger things consist of f, and of a, which f lacks.
    stuck: a lacks something too. That axioms 4 to 6 only leave trees is tested in only_trees()."""
    @lru_cache(None)
    def make(s):
        out = [(words[min(s)], ())] if len(s) == 1 else []
        for k in range(1, len(s)):
            for f in map(frozenset, combinations(sorted(s), k)):
                out += [(t[1], ((f, s - f, functor(u)), *x, *y)) for t, x in make(f) if functor(t) for u, y in make(s - f) if u == t[0]]
        for t, x in out:                                                                # out grows: what a domain gives can be a domain
            if is_box(t) and (8 in without or self_connected(s)):
                out.append((t[1], x))
        return out
    return [x for t, x in make(frozenset(range(len(words)))) if t == goal]


def next_word(structure, n):
    """Axiom 7, at any time. f lacks a until a has been heard. If a lacks something, it does so until f, which takes it, has been heard, and no word is part of what it lacks."""
    return not any(max(f) <= now < max(a) and now + 1 not in a or stuck and max(a) <= now < max(f) for f, a, stuck in structure for now in range(n - 1))


def derivable(words, goal, without=(), holes=True):
    """holes False: no thing may have a hole, wherever it is. This only mentions parts and connection, and there is no axiom 7."""
    if not holes:
        return any(all(self_connected(f | a) for f, a, _ in s) for s in structures(words, goal, without))
    return any(7 in without or next_word(s, len(words)) for s in structures(words, goal, without))


def listener(words, goal):
    """The calculus itself, with two stores. See finding 45."""
    return two_stacks.derives(words, goal, bag=True, tidy=True)


def compare(seconds, seed=0):
    """Random strings. Words can want functors, and they can complete domains."""
    random.seed(seed)
    end, n, heard, domains, stuck = time.time() + seconds, 0, 0, 0, 0
    while time.time() < end:
        words = equivalence.words_for('a', random.randint(2, 6), True, True)
        if str(words).count('[]') > 2:                                                   # more of them take too long
            continue
        random.shuffle(words)
        got = derivable(tuple(words), 'a')
        assert got == listener(tuple(words), 'a'), (words, got)
        n, heard, domains, stuck = n + 1, heard + got, domains + (got and '[]' in str(words)), stuck + (got and any(functor(w) and functor(w[0]) for w in words))
    return n, heard, domains, stuck


def only_trees(n):
    """Tries every set of things over n words. Those that satisfy axioms 4 to 6, types aside, and the trees with two branches at each node. Returns how many, and whether they are the same."""
    words, whole = [frozenset({i}) for i in range(n)], frozenset(range(n))
    between = [frozenset(c) for k in range(2, n) for c in combinations(range(n), k)]
    found = set()
    for some in chain.from_iterable(combinations(between, k) for k in range(len(between) + 1)):
        things = [*words, *some, whole]
        two = all(any(x | y == t for x, y in combinations([v for v in things if v < t], 2)) for t in things if len(t) > 1)
        if two and all(x <= y or y <= x or not x & y for x, y in combinations(things, 2)):
            found.add(frozenset(things))

    def trees(s):
        if len(s) == 1:
            return {frozenset({s})}
        return {x | y | {s} for k in range(1, len(s)) for a in map(frozenset, combinations(sorted(s), k)) for x in trees(a) for y in trees(s - a)}
    return len(found), found == trees(whole)


def by_the_letter(words, goal):
    """The axioms as they are stated in symbols in the paper (paper/parts.tex, appendix A). Tries every set of things over the words, and returns how many satisfy them. Up to four words."""
    n, whole = len(words), frozenset(range(len(words)))
    ones = [frozenset({i}) for i in range(n)]
    more = [frozenset(x) for k in range(2, n) for x in combinations(range(n), k)]
    opened = lambda t: opened(t[1]) if is_box(t) else t
    is_a = lambda t, a: t == a or is_box(t) and is_a(t[1], a)
    found = 0
    for k in range(len(more) + 1):
        for chosen in combinations(more, k):
            things = {*ones, *chosen, whole}                                             # axioms 3 and 4
            if any(x & y and not x <= y and not y <= x for x in things for y in things):  # axiom 6
                continue
            kind, takes = dict(zip(ones, words)), set()
            for x in sorted(things - set(ones), key=len):
                for f, a in product(things, repeat=2):
                    if f != x != a and f | a == x and f in kind and a in kind and functor(opened(kind[f])) and is_a(kind[a], opened(kind[f])[0]):
                        kind[x] = opened(kind[f])[1]
                        takes.add((f, a))
            if len(kind) < len(things) or not is_a(kind[whole], goal):                   # axiom 5
                continue
            time_ = all(any(g == f and (i >= max(a) or i + 1 in a) for g, a in takes) or not any(g == f for g, _ in takes) and any(a == f and max(g) <= i for g, a in takes)
                        for f in things if functor(opened(kind[f])) for i in range(max(f), n - 1))                     # axiom 7
            found += time_ and all(len(x) == max(x) - min(x) + 1 for x in things if is_box(kind[x]))                    # axiom 8
    return found


def letter(seconds, seed=0):
    """Random strings of up to four words: by_the_letter() finds as many structures as there are here."""
    random.seed(seed)
    end, n, found = time.time() + seconds, 0, 0
    while time.time() < end:
        words = equivalence.words_for('a', random.randint(2, 4), True, True)
        random.shuffle(words)
        here = {repr(x) for x in structures(tuple(words), 'a') if next_word(x, len(words))}
        assert by_the_letter(tuple(words), 'a') == len(here), words
        n, found = n + 1, found + len(here)
    return n, found


def usual_axioms(n):
    """Axiom 2 for all things over n words, and that a self-connected thing is an unbroken string."""
    things = [frozenset(c) for k in range(1, n + 1) for c in combinations(range(n), k)]
    return all(connected(x, x) and self_connected(x) == (max(x) - min(x) < len(x)) for x in things) and all(
        connected(x, y) == connected(y, x) and (not x <= y or all(connected(z, y) for z in things if connected(z, x))) for x in things for y in things)


def orders(lexicon, goal, derives=derivable, **k):
    """lexicon: the types that each word can have."""
    return {o for o in permutations(lexicon) if any(derives(c, goal, **k) for c in product(*(lexicon[w] for w in o)))}


def hierarchy(n):
    return {i: [(f'l{i + 1}', f'l{i}')] if i < n else [f'l{n}'] for i in range(1, n + 1)}, 'l1'


def clause(adverbs, obj, verb):
    """A verb that can also ask for a phrase that lacks it, its object, and adverbs."""
    lacks = lambda i: ('v', f'l{i}')
    front = [(lacks(i), f'l{i}') for i in range(1, adverbs + 1)]
    levels = {f'X{i}': [(f'l{i - 1}', f'l{i}'), (lacks(i - 1), lacks(i))] for i in range(1, adverbs + 1)}
    return {'V': [verb, *front], 'O': obj, **levels}, f'l{adverbs}'


WEAK = ('x', 'o')                                                                      # an object that lacks something
LEXICONS = {                                                                           # those of the corollaries in the formal paper
    **{f'a hierarchy of {n} words': hierarchy(n) for n in (3, 4, 5)},
    **{'phrases: ' + ', '.join(k): ({w: [t] for w, t in who_lacks.grammar(k).items()}, 'c') for k in product(who_lacks.KINDS, repeat=3)},
    **{f'a verb in front, word {k} of 4': (strict_waiting.lacking(4, k), 'l1') for k in (2, 3)},
    'adverb, verb, [Dem A N]': ({'X': [('l0', 'l1')], 'V': [('d', 'l0')], 'Dem': [('a', ('[]', 'd'))], 'A': [('n', 'a')], 'N': ['n']}, 'l1'),
    **{f'{name}, {i} adverbs': clause(i, obj, verb) for i in (1, 2) for name, obj, verb in (
        ('complete object', ['o'], ('o', 'l0')), ('weak pronoun', [WEAK], (WEAK, 'l0')), ('full object', [WEAK, ('v', 'l0')], (WEAK, 'l0')), ('object that asks', [(('o', 'l0'), 'l0')], ('o', 'l0')))}}


def pictures(n):
    """How many derived orders of a hierarchy are not derived when they are reversed, and when the picture with a line from each word's place in the hierarchy to its place in the string is turned round."""
    good = orders(*hierarchy(n))
    return sum(o[::-1] not in good for o in good), sum(tuple(n + 1 - w for w in reversed(o)) not in good for o in good)


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    print('the usual axioms for connection hold:', all(usual_axioms(n) for n in (2, 3, 4, 5)))
    print('axioms 4 to 6 for 2, 3 and 4 words: %s sets of things, and these are the trees: %s' % tuple(zip(*(only_trees(n) for n in (2, 3, 4)))))
    print('the axioms as the paper states them in symbols: %d random strings of up to four words, %d structures, no difference' % letter(seconds / 3))
    print('the same as the calculus: %d random strings, %d derived, %d of them with domains and %d with words that want functors' % compare(seconds))
    print('the lexicons of the corollaries: %d, all with the same orders: %s' % (len(LEXICONS), all(orders(*x) == orders(*x, derives=listener) for x in LEXICONS.values())))
    for n in (3, 4, 5):
        words = hierarchy(n)
        print(n, 'words. No holes:', len(orders(*words, holes=False)), '| the axioms:', len(orders(*words)), '| without 7:', len(orders(*words, without=(7,))),
              '| derived, but not when reversed, or turned round:', *pictures(n))
    split = lambda o: max(map(o.index, ('Dem', 'A', 'N'))) - min(map(o.index, ('Dem', 'A', 'N'))) > 2
    for without in ((), (8,)):
        got = orders(*LEXICONS['adverb, verb, [Dem A N]'], without=without)
        print('adverb, verb, [Dem A N], without', without or 'nothing', '|', len(got), 'orders, the object is split in', sum(map(split, got)))
