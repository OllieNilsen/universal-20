"""Verb clusters whose main verb is an adjective or a noun (after Barbiers, Bennis and Dros-Hendriks 2018).

Verbs are numbered 1 (outermost) to n (the main verb). As a verb, the main verb has type n0 and can be lifted.
As an adjective or noun it has type p. The verb above it, p^r n1, needs it on its left. A p is not a verb phrase,
so it cannot be lifted to take a verb. It therefore always comes before the verb that needs it.

p^r n1 can be lifted in two ways. The new need comes after the old one, or before it:
    p^r n2^r n1^rr n2      1 p 2    takes p, then verb 1        (the rule used everywhere else)
    n2^r n1^rr p^r n2      p 1 2    takes verb 1, then p        (needed for any Dutch object: het boek moet lezen)
"""
from functools import cache
from itertools import combinations, permutations, product

from crossing import le


@cache
def reduces(t, goal):
    if t == ((goal, 0),):
        return True
    return any(m == n + 1 and (le(a, b) if n % 2 == 0 else le(b, a)) and reduces(t[:i] + t[i + 2:], goal)
               for i, ((a, n), (b, m)) in enumerate(zip(t, t[1:])))


def lift(level, levels):
    return tuple(x for j in levels for x in ((f'n{j}', 1), (f'n{j - 1}', 2))), ((f'n{levels[-1] if levels else level}', 0),)


def forms(level, top, nominal, early):
    """Types of the word at this level, each with True if a lift stops before the top."""
    need = () if level == 0 else (('p' if nominal and level == 1 else f'n{level - 1}', 1),)
    if nominal and level == 0:
        return [((('p', 0),), False)]
    out = []
    for size in range(top - level + 1):
        for ls in combinations(range(level + 1, top + 1), size):
            a, end = lift(level, ls)
            stops = bool(ls) and ls[-1] < top
            out.append((need + a + end, stops))
            if early and ls and (early == 'every need' or need[:1] == (('p', 1),)):
                out += [(lift(level, ls[:k])[0] + need + lift(level, ls[k:])[0] + end, stops) for k in range(1, len(ls) + 1)]
    return out


def orders(n, nominal=False, early=True):
    """Orders without detours, each with True if some derivation has no lift that stops."""
    top, out = n - 1, {}
    fs = {w: forms(n - w, top, nominal, early) for w in range(1, n + 1)}
    for o in permutations(range(1, n + 1)):
        for choice in product(*(fs[w] for w in o)):
            if reduces(sum((t for t, _ in choice), ()), f'n{top}'):
                out[o] = out.get(o, False) or not any(s for _, s in choice)
    return out


if __name__ == '__main__':
    name = lambda d: ', '.join('-'.join(map(str, o)) + ('' if free else ' (stops)') for o, free in d.items())
    for n in (3, 4):
        print(f'{n} verbs, main verb is a verb:          ', name(orders(n, early=False)))
        print(f'{n} verbs, adjective, usual lift only:   ', name(orders(n, True, False)))
        print(f'{n} verbs, adjective, both lifts:        ', name(orders(n, True)))
        print(f'{n} verbs, verb, early lift for all needs:', name(orders(n, early='every need')))
