"""How far plain (Lambek) pregroups go: basic and lifted modifiers only, no tuples.

A string of words is a noun phrase if its types contract to n0, n1, n2 or n3.
Contraction: x x^r -> 1 and x^l x -> 1, where n0 <= n1 <= n2 <= n3.
"""
from itertools import permutations, product

from grammar import LEX, WORDS, con, le


def contracts(t, seen=None):
    seen = set() if seen is None else seen
    if len(t) == 1 and t[0][1] == 0 and le(t[0][0], 'n3'):
        return True
    if t in seen:
        return False
    seen.add(t)
    return any(contracts(c, seen) for c in con(t))


def orders():
    """Every order that plain contraction allows, with the choices of forms that give it."""
    plain = {w: [(name, e[0][0]) for name, e in LEX[w] if name in ('noun', 'basic', 'lifted')] for w in WORDS}
    out = {}
    for order in permutations(WORDS):
        for choice in product(*(plain[w] for w in order)):
            if contracts(sum((t for _, t in choice), ())):
                out.setdefault(' '.join(order), []).append(dict(zip(order, (n for n, _ in choice))))
    return out


if __name__ == '__main__':
    for order, forms in orders().items():
        print(f'{order:14s}', forms)
