"""Research for the second paper: why is 'three two cats' not three pairs of cats, if 'three hundred cats' is fine? See ARROWS.md, finding 22.

To count is to divide into things that do not overlap (a criterion of identity is a partition, finding 18). 'Two cats' is all groups of two cats, and these overlap.
python3 counting_groups.py"""
from itertools import combinations, permutations


def groups(n, things):
    return frozenset(map(frozenset, combinations(sorted(things), n)))


def divisions(n, things):
    """All ways to divide the things into groups of n."""
    things = sorted(things)
    if not things:
        return {frozenset()}
    first, rest = things[0], things[1:]
    return {d | {frozenset((first, *c))} for c in combinations(rest, n - 1) for d in divisions(n, [x for x in rest if x not in c])} if len(things) % n == 0 else set()


def functional(n, things):
    """The divisions that a word can give if it brings no information about particular things: no permutation of the things changes them."""
    things = sorted(things)
    ps = [dict(zip(things, p)) for p in permutations(things)]
    return {d for d in divisions(n, things) if all(frozenset(frozenset(p[x] for x in g) for g in d) == d for p in ps)}


def overlapping(m, n, things):
    """m groups of n things, if they may overlap: how many things can that be?"""
    return {len(frozenset().union(*c)) for c in combinations(groups(n, things), m)}


def times(m, n, things):
    """The groups that can be divided, in some way, into m groups of n."""
    return frozenset(g for k in range(1, len(things) + 1) for g in groups(k, things) if any(len(d) == m for d in divisions(n, g)))


if __name__ == '__main__':
    print('Three groups of two cats, if they may overlap, can be this many cats:', sorted(overlapping(3, 2, range(6))))
    for k in (2, 3, 4, 6):
        print(f'{k} cats:', {n: (len(divisions(n, range(k))), len(functional(n, range(k)))) for n in range(1, k + 1) if k % n == 0}, '(size of the groups: ways to divide, ways without choosing)')
    print('Can be divided into m groups of n = m times n:', all(times(m, n, range(7)) == groups(m * n, range(7)) for m in range(1, 5) for n in range(1, 5) if m * n <= 7))
