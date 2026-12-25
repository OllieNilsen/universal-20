"""Research for the second paper: a check of the proof that a numeral cannot lower. See ARROWS.md, finding 21.

A phrase about groups is a set of groups of things. A word that lowers takes it and gives a set of things again. Two conditions:
  same things   it gives only things that are members of the groups (it stays within the projection)
  functional    it brings no information about particular things: a permutation of the things that leaves alone what it takes leaves alone what it gives
Claim: for phrases built from a noun, with or without adjectives of things, by a numeral or by a numeral and a demonstrative, it gives all the members, or nothing.

python3 no_lowering.py"""
from itertools import chain, combinations, permutations

THINGS = range(5)
PERMUTATIONS = list(permutations(THINGS))


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for n in range(len(xs) + 1) for c in combinations(xs, n)]


def numeral(n, noun):
    return frozenset(map(frozenset, combinations(sorted(noun), n)))


def move(group, p):
    return frozenset(p[x] for x in group)


def lowered(phrase):
    """All that a functional word can give, if it takes this phrase and gives things that are in it."""
    same = [p for p in PERMUTATIONS if frozenset(move(g, p) for g in phrase) == phrase]
    members = frozenset(chain.from_iterable(phrase))
    return {x for x in subsets(members) if all(move(x, p) == x for p in same)}


def phrases():
    """(what it is, the noun with its adjectives, the phrase). The noun can be any set of things, so adjectives of things are covered."""
    for noun in subsets(THINGS):
        for n in range(1, len(noun) + 1):
            yield 'numeral', noun, numeral(n, noun)
            for g in numeral(n, noun):
                yield 'demonstrative', noun, frozenset({g})


def heavy_pairs():
    """A limit of the proof: an adjective of groups brings information that tells the members apart."""
    return frozenset({frozenset({0, 1}), frozenset({0, 2})})


if __name__ == '__main__':
    found = {}
    for what, noun, phrase in phrases():
        members = frozenset(chain.from_iterable(phrase))
        found.setdefault(what, []).append((lowered(phrase) == {members, frozenset()}, members == noun))
    for what, rows in found.items():
        print(f'After a {what}: {len(rows)} phrases; all the members or nothing: {all(a for a, _ in rows)}; the members are the noun back: {sum(b for _, b in rows)}')
    print('After an adjective of groups, for example heavy pairs 01, 02:', sorted(map(sorted, lowered(heavy_pairs()))))
