"""Research for the second paper: hypothetical reasoning, where what is supposed comes first or last. See ARROWS.md, finding 109, for the proofs. This tests them.

FIRST      D ; O |- A -o C   from   D, A ; O |- C      what is supposed has been kept, so it is complete. With functors=True it can also be a functor that waits, as in finding 40
LAST       D ; O |- A -o C   from   D ; O, A |- C      what is supposed is heard after the string. It cannot be a part of a domain
x ~> C     the other arrow of ordered linear logic, written ('~', x, C). It takes an x that has been kept, and nothing else, and what is supposed for it comes first
CUT        an unbroken string that makes an A can be used as a word of type A
The other rules are those of the calculus. Nothing is made from no words at all, as in finding 40.

python3 right_rule.py [seconds]"""
import random
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import permutations, product

import climbing
import equivalence
import strict_waiting
import zones
from at_once import boxes_in, marked, put
from boxes import is_box
from parts_and_time import LEXICONS, hierarchy, orders
from williams_cat import separable

is_a = lambda mark: lambda t: isinstance(t, tuple) and t[0] == mark
gapped, supposed = is_a('~'), is_a('^')                                                 # ('^', A) is an A that is supposed last
functor = lambda t: isinstance(t, tuple) and t[0] not in ('[]', '!', '~', '^')


def prover(where=None, functors=False):
    """The calculus, with what is supposed 'first', 'last', or not at all."""
    @lru_cache(None)
    def proves(d, o, goal):
        if len(d) == 1 and not o and d[0] == goal:                                      # End
            return True
        if gapped(goal) and proves(put(d, goal[1]), o, goal[2]):
            return True
        if functor(goal):
            a, c = goal
            if where == 'last' and proves(d, (*o, ('^', a)), c):
                return True
            if where == 'first' and (functors or not functor(a)) and proves(put(d, ('!', a) if functor(a) else a), o, c):
                return True
        end = next((i for i, t in enumerate(o) if supposed(t)), len(o))
        for b in set().union(*map(boxes_in, o[:end])):                                  # Domain
            for i in range(1, end + 1):
                if not (is_box(goal) and i == len(o) and not d) and proves((), o[:i], b) and use(b[1], d, o[i:], goal):
                    return True
        if any(marked(f) and use(f[1], d[:i] + d[i + 1:], o, goal) for i, f in enumerate(d)):
            return True
        return bool(o) and use(o[0][1] if supposed(o[0]) else o[0], d, o[1:], goal)     # Hear

    @lru_cache(None)
    def use(f, d, o, goal):
        if not (functor(f) or gapped(f)):
            return proves(put(d, f), o, goal)                                           # Keep
        if f == goal and not d and not o:                                               # Fit
            return True
        if gapped(f):
            return any(x == f[1] and use(f[2], d[:i] + d[i + 1:], o, goal) for i, x in enumerate(d))
        return any((one or i) and proves(one, o[:i], f[0]) and use(f[1], two, o[i:], goal) for one, two in zones.splits(d, False) for i in range(len(o) + 1))      # Ask

    def run(words, goal):
        return proves((), tuple(words), goal)
    run.clear = lambda: (proves.cache_clear(), use.cache_clear())
    return run


def with_cut(run, words, types):
    """Which of the types a string has, if its unbroken parts can be used as words of the types that they have."""
    def divide(i, j):
        for k in range(i + 1, j):
            yield from [((i, k), (k, j)), *(((i, k), *rest) for rest in divide(k, j))]

    @lru_cache(None)
    def have(i, j):
        found = {t for t in types if j == i + 1 and run(words[i:j], t)}
        for parts in divide(i, j):
            for s in product(*(have(*p) for p in parts)):
                found |= {t for t in types if t not in found and run(s, t)}
        return found
    return have(0, len(words))


def cut_or_not(n, where):
    """The orders of a hierarchy where every phrase is complete, without cut and with it."""
    lexicon, goal = hierarchy(n)
    run, l = prover(where), [f'l{i}' for i in range(1, n + 1)]
    types = l + [(b, a) for i, a in enumerate(l) for b in l[i + 1:]]                    # by the proof, no string has any other type
    strings = {o: tuple(lexicon[w][0] for w in o) for o in permutations(lexicon)}
    return {o for o, s in strings.items() if run(s, goal)}, {o for o, s in strings.items() if goal in with_cut(run, s, types)}


def with_functors(n):
    """How many orders are derived with one cut if functors can be supposed first: the first word is made into what asks for all the others, as they come."""
    lexicon, goal = hierarchy(n)
    run, count = prover('first', functors=True), 0
    for first, *others in permutations(t for (t,) in lexicon.values()):
        asks = goal
        for t in reversed(others):
            asks = (t, asks)
        count += run((first,), asks) and run((asks, *others), goal)
    return count


def lacking(n, where):
    """The orders of the first n - 1 words of a hierarchy in which they lack the last one."""
    lexicon, goal = hierarchy(n)
    run = prover(where)
    return {o for o in permutations(range(1, n)) if run([lexicon[w][0] for w in o], (f'l{n}', goal))}


def verbs(n, k, where):
    """The corollary on verbs that ask for a phrase that lacks them, but the words above the verb, k, only have their usual types. The orders, and those of the corollary."""
    lexicon = {w: types if w >= k else types[:1] for w, types in strict_waiting.lacking(n, k).items()}
    return orders(lexicon, 'l1', derives=prover(where)), {o for o in permutations(lexicon) if strict_waiting.hierarchical(o, k)}


def random_cut(kind):
    """A string, the place of a word in it, and a string that may be of the same type as this word. box: with domains. arrows: with words that have or ask for the other arrow."""
    def make(goal):
        words = equivalence.words_for(goal, random.randint(2, 4), True, kind == 'box')
        for i, t in enumerate(words):
            if kind == 'arrows' and functor(t):
                if isinstance(t[0], str):
                    words[i] = ('~', *t) if random.random() < .4 else t
                elif functor(t[0]) and isinstance(t[0][0], str) and random.random() < .6:
                    words[i] = (('~', *t[0]), t[1])
        return words
    while True:
        outer = make('a')
        random.shuffle(outer)
        i = random.randrange(len(outer))
        a = outer[i]
        if gapped(a) or functor(a) and random.random() < .7:                            # leave out what it lacks, so that it has to be supposed
            inner = make(a[-1])
            if a[-2] in inner:
                inner.remove(a[-2])
        else:
            inner = make(a)
        random.shuffle(inner)
        if inner and str(outer + inner).count('[]') <= 2:                               # more of them take too long
            return tuple(outer), i, tuple(inner)


def cuts(where, kind, seconds, seed=0):
    """Does a string that makes an A always do what a word of type A does? How many times this was tried, how many times A was not complete, and how many times it did not."""
    random.seed(seed)
    run, end, n, functors, lost = prover(where), time.time() + seconds, 0, 0, 0
    while time.time() < end:
        outer, i, inner = random_cut(kind)
        if run(outer, 'a') and run(inner, outer[i]):
            n, functors, lost = n + 1, functors + (functor(outer[i]) or gapped(outer[i])), lost + (not run(outer[:i] + inner + outer[i + 1:], 'a'))
        if random.random() < .003:
            run.clear()
    return n, functors, lost


@lru_cache(None)
def balance(t):
    """How many times each atom is given, less the times it is wanted."""
    if isinstance(t, str):
        return Counter({t: 1})
    out = Counter(balance(t[1]))
    out.subtract(balance(t[0]))
    return out


def choices(rows, goal):
    """A type for each word, in all ways where every atom is given as often as it is wanted."""
    def total(types, start=()):
        out = Counter(dict(start))
        for t in types:
            out.subtract(balance(t))
        return frozenset((a, k) for a, k in out.items() if k)
    left, half = {}, len(rows) // 2
    for x in product(*rows[:half]):
        left.setdefault(frozenset((a, -k) for a, k in total(x)), []).append(x)
    for y in product(*rows[half:]):
        for x in left.get(total(y, balance(goal).items()), ()):
            yield x + y


def clitics(language, where):
    """The Italian or French strings of the empirical paper: the good ones that are not derived, and the bad ones that are."""
    lexicon, run, judged = strict_waiting.without_marks({'it': climbing.ITALIAN, 'fr': climbing.FRENCH}[language]), prover(where), climbing.romance
    derived = lambda x: any(run(c, g) for g in climbing.GOALS[language] for c in choices([lexicon[w] for w in x.split()], g))
    return [x for x in judged.GOOD[language] if not derived(x)], [x for x in judged.BAD[language] if derived(x)]


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 5
    for n in (3, 4, 5, 6):
        every = set(permutations(range(1, n + 1)))
        print(n, 'words,', ' | '.join('%s: %d orders, with cut %d%s' % (where or 'nothing supposed', len(a), len(b), ', the separable ones' * (b == set(filter(separable, every)))) for where in (None, 'first', 'last') for a, b in [cut_or_not(n, where)]),
              '| first, also functors, with cut:', with_functors(n), 'of', len(every))
    for where in ('first', 'last'):
        print(f'\n{where.upper()}. In how many orders do the first 2, 3, 4 words lack the next one:', *(len(lacking(n, where)) for n in (3, 4, 5)))
        run = prover(where)
        for name, x in LEXICONS.items():
            new = orders(*x, derives=run) ^ orders(*x)
            if new:
                print('  other orders than before:', name, *new)
        for n, k in ((4, 2), (4, 3), (5, 2), (5, 3), (5, 4)):
            got, want = verbs(n, k, where)
            print(f'  {n} words, word {k} asks for a phrase that lacks it, and those above it have their usual types: {len(got)} orders, {len(want)} in the corollary, the same: {got == want}')
        for kind in ('plain', 'box', 'arrows'):
            print('  cut, %s: tried %d times, %d of them with a type that is not complete, lost %d times' % (kind, *cuts(where, kind, seconds)))
        for language in ('it', 'fr'):
            print('  clitics, %s: good but not derived %s, bad but derived %s' % (language, *clitics(language, where)))
