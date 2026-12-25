"""Research for the second paper: why Dem > Num > A > N? See ARROWS.md, finding 20.

Kinds of meaning: the noun gives a set of things (it individuates). An adjective says something about things, a numeral takes things and gives groups, and a
demonstrative picks one thing or group. An adjective over groups needs an extra step, each: every member of the group is small.
Two conditions on a word: (a) it adds something: what it gives is not always the same as what it takes, or empty. (b) an extra step is used only if it makes
a difference: the same meaning cannot be had without it (compare Fox's Scope Economy).

python3 nominal_order.py"""
from itertools import chain, combinations, permutations, product

THINGS = range(4)
GROUPS = [frozenset(c) for n in range(1, 5) for c in combinations(THINGS, n)]
HEIGHT = (1, 2, 3, 4)


def subsets(xs):
    return [frozenset(c) for n in range(len(xs) + 1) for c in combinations(xs, n)]


def models():
    """The noun, the small things, what is pointed at (a thing or a group)."""
    return product(subsets(THINGS), subsets(THINGS), [*THINGS, *GROUPS])


def kind(phrase):
    return 'groups' if any(isinstance(x, frozenset) for x in phrase) else 'things'


def apply(word, phrase, model, over):
    """over: 'things' or 'groups', what the phrase is about. Gives (the new phrase, what it is about, extra steps), or None if the word cannot apply."""
    _, small, pointed = model
    if word == 'A':
        return (phrase & small, over, 0) if over == 'things' else (frozenset(g for g in phrase if g <= small), over, 1)
    if word == 'Num':                                                                          # counts things. A second count would need groups to be things
        return (frozenset(frozenset(c) for c in combinations(sorted(phrase), 2)), 'groups', 0) if over == 'things' else None
    return phrase & {pointed}, over, 0


def orders(words=('A', 'Num', 'Dem')):
    """For each order in which the words apply to the noun: why it is out, or None."""
    all_models, out = list(models()), {}
    results = {}
    for o in permutations(words):
        adds, coherent, extra, final = [False] * len(o), True, 0, []
        for m in all_models:
            phrase, over, steps = m[0], 'things', 0
            for i, w in enumerate(o):
                got = apply(w, phrase, m, over)
                if got is None:
                    coherent = False
                    break
                adds[i] |= bool(got[0]) and got[0] != phrase
                phrase, over, steps = got[0], got[1], steps + got[2]
            final.append(phrase)
            extra = steps
        results[o] = coherent, adds, extra, final
    for o, (coherent, adds, extra, final) in results.items():
        if not coherent:
            out[o] = 'a demonstrative gives one thing, and it cannot be counted' if o.index('Dem') < o.index('Num') else 'incoherent'
        elif not all(adds):
            out[o] = o[adds.index(False)] + ' adds nothing'
        elif extra and any(p[0] and all(p[1]) and p[2] < extra and p[3] == final for p in results.values()):
            out[o] = 'an extra step without effect'
        else:
            out[o] = None
    return out


def group_adjectives():
    """Does an adjective over groups differ from the same words with the adjective below the numeral? Compared with small of each thing in every possible way."""
    pairs = [frozenset(c) for c in combinations(THINGS, 2)]
    below = {frozenset(frozenset(c) for c in combinations(sorted(s), 2)) for s in subsets(THINGS)}  # what an adjective of things can give
    heavy = frozenset(g for g in pairs if sum(HEIGHT[x] for x in g) >= 5)                      # a heavy two: together
    tallest = frozenset(g for g in pairs if all(HEIGHT[x] > HEIGHT[y] for x in g for y in THINGS if y not in g))
    one = frozenset(x for x in THINGS if all(HEIGHT[x] > HEIGHT[y] for y in THINGS if y != x))
    return {'heavy together': heavy not in below, 'tallest two and two tallest': tallest != frozenset(frozenset(c) for c in combinations(one, 2)),
            'every property of each thing': any(frozenset(g for g in pairs if g <= s) not in below for s in subsets(THINGS))}


TYPES = {'N': (None, 'things'), 'A': ('things', 'things'), 'Num': ('things', 'groups'), 'Dem': ('groups', 'one')}


def linear(words, types=TYPES, top='one'):
    """The orders of the words, derived word by word as in incremental.py, with kinds of meaning instead of levels."""
    def after(t, items):
        if items and items[-1][0] == 'goal' and items[-1][1] == t:
            yield from after(items[-1][2], items[:-1])
        yield items + (('put', t),)

    def derives(o):
        states = {()}
        for w in o:
            wants, gives = types[w.rstrip('2')]
            new = set()
            for items in states:
                if wants is None:
                    new |= set(after(gives, items))
                    continue
                new.add(items + (('goal', wants, gives),))
                i = next((i for i in range(len(items) - 1, -1, -1) if items[i][0] == 'put'), None)
                if i is not None and items[i][1] == wants:
                    new |= set(after(gives, items[:i] + items[i + 1:]))
            states = new
        return (('put', top),) in states
    return {' '.join(o) for o in permutations(words) if derives(o)}


if __name__ == '__main__':
    print('From the noun outwards:')
    for o, why in orders().items():
        print('  ', 'N', *o, ':', why or 'fine')
    print('Can an adjective over groups say what one over things cannot?', group_adjectives())
    got = linear(('N', 'A', 'Num', 'Dem'))
    print('Orders with kinds of meaning instead of levels:', len(got))
    two = linear(('N', 'A', 'A2', 'Num', 'Dem'))
    print('With two adjectives:', len(two), 'of 120;', len(linear(('N', 'A', 'A2'), top='things')), 'of 6 for N A A2')
