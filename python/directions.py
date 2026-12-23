"""What does the work: the direction (principle 1) or the limit on lifting?

A phrase covers neighbouring levels of the hierarchy (1 = highest, n = the noun). Two phrases combine if their levels are neighbours: the lower one is
what the higher one modifies. Either the higher one is the functor (basic), or the lower one is lifted and is the functor (lifted).
The limit says that the modifier is a single word, in lifted steps, in basic steps, in both or in neither.

python3 directions.py    the orders for each direction and each limit"""
from functools import cache
from itertools import permutations, product

LIMITS = {'lifted': (False, True), 'basic': (True, False), 'both': (True, True), 'neither': (False, False)}


def orders(n, last=True, limit='lifted'):
    """All orders of n words. last: functors follow (principle 1); otherwise functors come first."""
    basic, lifted = LIMITS[limit]

    @cache
    def build(i, j):                                             # levels i..j-1
        if j - i == 1:
            return {(i,)}
        out = set()
        for k in range(i + 1, j):                                # i..k-1 modifies k..j-1
            for m in build(i, k):
                for g in build(k, j):
                    if k - i == 1 or not basic:
                        out.add(g + m if last else m + g)        # the modifier is the functor
                    if k - i == 1 or not lifted:
                        out.add(m + g if last else g + m)        # the modified phrase is the functor
        return out
    return build(1, n + 1)


def mixed(n, modifiers='phrases'):
    """Each modifier has its own direction, and nothing is lifted. A phrase of modifiers wants what its lowest word wants, on the side that word chooses.
    modifiers: may a phrase of modifiers be a functor ('phrases'), only if it follows ('follow'), or never ('words')? All choices of direction together."""
    out = set()
    for last in product((True, False), repeat=n):
        @cache
        def build(i, j):
            if j - i == 1:
                return {(i,)}
            got = set()
            for k in range(i + 1, j):
                if k - i > 1 and (modifiers == 'words' or modifiers == 'follow' and not last[k - 2]):
                    continue
                got |= {g + m if last[k - 2] else m + g for m in build(i, k) for g in build(k, j)}
            return got
        out |= build(1, n + 1)
    return out


def avoids(order, pattern):
    rank = lambda t: tuple(sorted(t).index(x) + 1 for x in t)
    n = len(order)
    return not any(rank((order[a], order[b], order[c])) == pattern for a in range(n) for b in range(a + 1, n) for c in range(b + 1, n))


def pattern(n, got):
    return [p for p in permutations((1, 2, 3)) if got == {o for o in permutations(range(1, n + 1)) if avoids(o, p)}]


if __name__ == '__main__':
    for last in (True, False):
        for limit in LIMITS:
            sets = [orders(n, last, limit) for n in range(3, 8)]
            print(f"functors {'last ' if last else 'first'} | limit on {limit:8}", [len(s) for s in sets], '| avoids', [pattern(n, s) for n, s in zip(range(3, 7), sets)][-1])
    print('each language chooses, limit on lifted phrases  ', [len(orders(n) | orders(n, False)) for n in range(3, 8)])
    print('each word chooses, no lifting                   ', [len(mixed(n)) for n in range(3, 8)])
    print('  a phrase of modifiers must follow             ', [len(mixed(n, 'follow')) for n in range(3, 8)], [pattern(n, mixed(n, 'follow')) for n in range(3, 7)][-1])
    print('  a phrase of modifiers is no functor           ', [len(mixed(n, 'words')) for n in range(3, 8)])
