"""Research for the second paper: the order of a functor and its argument comes from which of them lacks something. See ARROWS.md, finding 42.

The rules are those of holmberg_at_once.py. Between a functor F and the phrase it goes with, there are three possibilities:
           complete    F: A -o B             the phrase: A
           lacking     F: (x -o A) -o B      the phrase: x -o A          it lacks something, and F takes it like that
           asking      F: A -o B             the phrase: (A -o B) -o B   it asks for F

python3 who_lacks.py"""
from itertools import permutations, product

from holmberg_at_once import before_adverb, orders

KINDS = 'complete', 'lacking', 'asking'


def grammar(kinds, goal='c'):
    """Words 1 ... n, from the highest to the lowest. kinds[i] is what the phrase of word i + 2 is for word i + 1."""
    words, result = {}, goal
    for i, kind in enumerate(kinds):
        a = f'a{i}_'
        if kind == 'lacking':
            a = (f'x{i}_', a)
        words[i + 1] = (a, result)
        result = (words[i + 1], result) if kind == 'asking' else a
    words[len(kinds) + 1] = result
    return words


CLAUSE = {kind: {'V': grammar((kind,), 'l0')[1], 'O': grammar((kind,), 'l0')[2], 'X': ('l0', 'l1')} for kind in KINDS}
avoids_213 = lambda p: not any(p[j] < p[i] < p[k] for i in range(len(p)) for j in range(i + 1, len(p)) for k in range(j + 1, len(p)))


def side_by_side(n):
    """The orders where each word is next to the phrase that it goes with."""
    found = {(n,)}
    for m in range(n - 1, 0, -1):
        found = {(m, *o) for o in found} | {(*o, m) for o in found}
    return found


if __name__ == '__main__':
    for n in (3, 4, 5, 6):
        got = [orders(grammar(k), 'c') for k in product(KINDS[1:], repeat=n - 1)]
        print(n, 'words, nothing complete: one order each:', {len(g) for g in got} == {1}, '| these are the ones with everything side by side:', set().union(*got) == side_by_side(n), len(side_by_side(n)))
    for suppose in (False, True):
        for kind, waiting in product(KINDS, ((), ('V',))):
            got = orders(CLAUSE[kind], 'l1', waiting, suppose)
            print(f'suppose {suppose}, object {kind}, verb can wait: {bool(waiting)}:', *(''.join(p) for p in sorted(got)))
    for n in (3, 4, 5):
        for suppose in (False, True):
            found = {k: orders(grammar(k), 'c', (), suppose) for k in product(KINDS, repeat=n - 1)}
            union = set().union(*found.values())
            single = {o for g in found.values() if len(g) == 1 for o in g}
            print(n, suppose, 'grammars', len(found), 'union', len(union), 'all without 2-1-3:', all(map(avoids_213, union)), 'every such order:', len(union) == sum(map(avoids_213, permutations(range(1, n + 1)))), 'orders that a grammar has alone:', len(single))
            if n < 5:
                for k, g in found.items():
                    print('   ', *k, len(g), *(''.join(map(str, o)) for o in sorted(g)))
