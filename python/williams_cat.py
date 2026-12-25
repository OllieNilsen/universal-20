"""Williams's (2003, ch. 8) CAT, and its relation to the orders of Universal 20 (ARROWS.md, finding 29).

Rule of Combination: X that wants Y, and Y that wants Z, give X that wants Z, in either order.
Element i wants element i+1. Every part that is built is thus a stretch of the hierarchy, (first, last + 1).
"""
from itertools import combinations, permutations

# Williams 2003:210, table (25), counted by hand: number of orders excluded from CAT
EXCLUDED = {3: 0, 4: 2, 5: 30, 6: 326, 7: 3234, 8: 31762, 9: 321244}


def in_cat(order):
    n, parts = len(order), {}
    for size in range(1, n + 1):
        for i in range(n - size + 1):
            k = i + size
            if size == 1:
                parts[i, k] = (order[i], order[i] + 1)
                continue
            parts[i, k] = None
            for j in range(i + 1, k):
                a, b = parts[i, j], parts[j, k]
                if a and b and (a[1] == b[0] or b[1] == a[0]):
                    parts[i, k] = (min(a[0], b[0]), max(a[1], b[1]))
                    break
    return parts[0, n] is not None


def contains(order, pattern):
    rank = lambda s: tuple(sorted(s).index(x) + 1 for x in s)
    return any(rank(c) == pattern for c in combinations(order, len(pattern)))


def separable(order):
    return not contains(order, (2, 4, 1, 3)) and not contains(order, (3, 1, 4, 2))


def schroeder(n):
    """The number of separable orders of n elements: 1, 2, 6, 22, 90, 394, ..."""
    s = [1, 2]
    for m in range(2, n):
        s.append((3 * (2 * m - 1) * s[m - 1] - (m - 2) * s[m - 2]) // (m + 1))
    return s[n - 1]


if __name__ == '__main__':
    print('elements  CAT    excluded  Williams  213-free, all in CAT')
    for n in range(3, 9):
        orders = list(permutations(range(1, n + 1)))
        cat = {p for p in orders if in_cat(p)}
        extra = ''
        if n < 7:
            ours = {p for p in orders if not contains(p, (2, 1, 3))}
            extra = f'{len(ours)}, {ours <= cat}'
            assert cat == {p for p in orders if separable(p)}
        assert len(cat) == schroeder(n)
        print(f'{n:<9} {len(cat):<6} {len(orders) - len(cat):<9} {EXCLUDED[n]:<9} {extra}')
    print(f'9         {schroeder(9):<6} {362880 - schroeder(9):<9} {EXCLUDED[9]:<9} (from the formula)')
