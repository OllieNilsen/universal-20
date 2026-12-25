"""Research for the second paper: why nothing can apply after a demonstrative. See ARROWS.md, finding 23.

A demonstrative gives the thing pointed at, and nothing else (Kaplan: it refers directly). So two phrases with different nouns can give the same thing.
A word that applies afterwards takes only this thing, and has to say the same in both cases.
python3 demonstratives.py"""
from itertools import combinations, product

from individuation import CRITERIA, STAGES, numeral, things

SIZES = (1, 2, 4, 7)                                                                           # of four things, 0 to 3


def nouns():
    return [frozenset(c) for n in range(1, 5) for c in combinations(range(4), n)]


def small(noun):
    """Small for one of these: smaller than the average."""
    return frozenset(x for x in noun if SIZES[x] < sum(SIZES[y] for y in noun) / len(noun))


def red(noun):
    return noun & {0, 3}


def contradictions(adjective):
    """(a thing, a noun, another noun) such that the thing is A for the first and not for the second: after a demonstrative, A would have to be both."""
    return [(x, a, b) for a, b in product(nouns(), repeat=2) for x in a & b if x in adjective(a) and x not in adjective(b)]


def two_counts():
    """The same stretch of the world, pointed at, under two criteria: the pairs of numbers that a numeral would have to give for it."""
    whole = frozenset(STAGES)
    counts = {len(things((whole, c))) for c in CRITERIA}
    assert all(numeral(len(things((whole, c))), (whole, c)) == {whole} for c in CRITERIA)      # 'those n Ns' is the same group for all of them
    return counts


def same_or_nothing():
    """What any word that only narrows can give for one thing."""
    one = frozenset({'g'})
    return {frozenset(c) for n in range(len(one) + 1) for c in combinations(one, n)}


if __name__ == '__main__':
    print('small:', len(contradictions(small)), 'contradictions, for example', contradictions(small)[0], '; red:', len(contradictions(red)))
    print('One group, and the numbers that it would have to have:', sorted(two_counts()))
    print('A word that narrows can give for one thing:', [sorted(x) for x in same_or_nothing()])
