"""Research for the second paper: which small sets of structural rules give which orders? See ARROWS.md.

Rules are applied forwards, from the structure in which every functor follows its argument. Modes: 'o' (loose, the mode of that structure) and '*' (tight).
  R ij>kl   (A i B) j C  ->  A k (B l C)      regroup to the right
  L ij>kl   A i (B j C)  ->  (A k B) l C      regroup to the left
  W i>j     A i m        ->  m j A            a word swaps
  P i>j     A i B        ->  B j A            a phrase or word swaps

python3 arrows_rules.py"""
from collections import defaultdict
from itertools import combinations, permutations, product

from open_lifting import avoids_213

MODES = 'o*'
RULES = [('R', *m) for m in product(MODES, repeat=4)] + [('L', *m) for m in product(MODES, repeat=4)] + [(k, *m) for k in 'WP' for m in product(MODES, repeat=2)]
pair = lambda s: isinstance(s, tuple)


def show(r):
    n = len(r) // 2 + 1
    return f"{r[0]} {''.join(r[1:n])}>{''.join(r[n:])}"


def step(s, rules):
    """Everything one rule can make of s, at any place."""
    if not pair(s):
        return
    a, m, b = s
    for r in rules:
        k = r[0]
        if k == 'R' and pair(a) and (a[1], m) == r[1:3]:
            yield a[0], r[3], (a[2], r[4], b)
        if k == 'L' and pair(b) and (m, b[1]) == r[1:3]:
            yield (a, r[3], b[0]), r[4], b[2]
        if k == 'P' and m == r[1] or k == 'W' and m == r[1] and not pair(b):
            yield b, r[2], a
    for x in step(a, rules):
        yield x, m, b
    for x in step(b, rules):
        yield a, m, x


def leaves(s):
    return leaves(s[0]) + leaves(s[2]) if pair(s) else (s,)


def orders(n, rules):
    s = n
    for i in range(n - 1, 0, -1):
        s = (s, 'o', i)
    seen, todo = {s}, [s]
    while todo:
        for x in step(todo.pop(), rules):
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return frozenset(leaves(s) for s in seen)


def rank(t):
    return tuple(sorted(t).index(x) + 1 for x in t)


def missing(got, n):
    """The shortest patterns that are never found, if they describe the set exactly."""
    three = [p for p in permutations((1, 2, 3)) if not any(rank([o[i] for i in c]) == p for o in got for c in combinations(range(n), 3))]
    out = {o for o in permutations(range(1, n + 1)) if not any(rank([o[i] for i in c]) in three for c in combinations(range(n), 3))}
    return 'without ' + ', '.join('-'.join(map(str, p)) for p in three) if three and out == got else ''


if __name__ == '__main__':
    found = defaultdict(list)
    for size in range(4):
        for rules in combinations(RULES, size):
            if len(orders(3, rules)) > 1 or not size:
                found[orders(4, rules)].append(rules)
    print(len(found), 'sets of orders of 4 words, from', sum(map(len, found.values())), 'sets of at most 3 rules')
    for got, sets in sorted(found.items(), key=lambda x: (min(map(len, x[1])), -len(x[1]))):
        least = min(map(len, sets))
        print(f'{len(got):3} orders, {len(sets):5} rule sets, smallest {least}: {"; ".join(" + ".join(map(show, s)) for s in [s for s in sets if len(s) == least][:3])}   {missing(got, 4)}')
    good = frozenset(p for p in permutations((1, 2, 3, 4)) if avoids_213(p))
    print('\nNo 213, all sets with two rules:', *(' + '.join(map(show, s)) for s in found[good] if len(s) == 2), sep='\n  ')
