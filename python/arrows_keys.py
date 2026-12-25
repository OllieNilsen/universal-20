"""Research for the second paper: one arrow, one way of combining, and one pair of unary operators. See ARROWS.md.

A structure is a word, a pair (left, right), or a structure with a key: ('k', s). Every word of the noun phrase is locked (box): it needs a key.
The only key in what is pronounced is the one that the goal supplies, around the whole: <words> |- l_n. The rules are applied forwards, from the structure
where every functor follows its argument and every word has a key, to structures <s> where s has no key inside.

A rule adds at most one key. The program tries every triple of
  keep     A B    ->  A B       the order stays, keys may move
  swap     A B    ->  B A
  regroup  (A B) C  ->  A (B C)
with every choice of which parts must have a key before, and which have one after.

python3 arrows_keys.py"""
import sys
from functools import partial
from itertools import combinations, permutations, product
from multiprocessing import Pool

from open_lifting import avoids_213


def key(s, k):
    return ('k', s) if k else s


def opened(s, k):
    """s without its key if the rule wants one; None if it has none. A rule that wants no key applies to anything."""
    return s if not k else s[1] if isinstance(s, tuple) and s[0] == 'k' else None


def root(s, rules):
    keep, swap, regroup = rules
    if not isinstance(s, tuple) or s[0] == 'k':
        return
    a, b = s
    for r, flip in ((keep, False), (swap, True)):
        if r:
            (ka, kb), (na, nb, nw) = r
            x, y = opened(a, ka), opened(b, kb)
            if x is not None and y is not None:
                x, y = key(x, na), key(y, nb)
                yield key((y, x) if flip else (x, y), nw)
    if regroup:
        (kab, ka, kb, kc), (na, nb, nc, nbc, nw) = regroup
        ab, c = opened(a, kab), opened(b, kc)
        if ab is not None and c is not None and isinstance(ab, tuple) and ab[0] != 'k':
            x, y = opened(ab[0], ka), opened(ab[1], kb)
            if x is not None and y is not None:
                yield key((key(x, na), key((key(y, nb), key(c, nc)), nbc)), nw)


def step(s, rules):
    yield from root(s, rules)
    if isinstance(s, tuple):
        if s[0] == 'k':
            for x in step(s[1], rules):
                yield 'k', x
        else:
            for x in step(s[0], rules):
                yield x, s[1]
            for x in step(s[1], rules):
                yield s[0], x


def leaves(s, stay=False):
    """The words. None if there is a key inside, unless keys may stay."""
    if not isinstance(s, tuple):
        return (s,)
    if s[0] == 'k':
        return leaves(s[1], stay) if stay else None
    a, b = leaves(s[0], stay), leaves(s[1], stay)
    return a and b and a + b


def keys(s):
    return (s[0] == 'k') + sum(keys(x) for x in s if isinstance(x, tuple)) if isinstance(s, tuple) else 0


def reach(start, rules, most=4000):
    limit = 2 * keys(start)
    seen, todo = {start}, [start]
    while todo:
        for x in step(todo.pop(), rules):
            if keys(x) > limit:
                return None
            if x not in seen:
                seen.add(x)
                todo.append(x)
        if len(seen) > most:
            return None
    return seen


def orders(n, rules, stay=False, noun=True):
    """stay: keys may be left inside, and the goal supplies none. noun: the noun is locked too."""
    s = key(n, noun)
    for i in range(n - 1, 0, -1):
        s = (s, ('k', i))
    got = reach(s, rules)
    if got and stay:
        return {leaves(x, True) for x in got}
    return got and {o for x in got if isinstance(x, tuple) and x[0] == 'k' and (o := leaves(x[1]))}


bits = lambda n: list(product((0, 1), repeat=n))
TWO = [None] + [(b, a) for b in bits(2) for a in bits(3) if sum(a) <= sum(b) + 1]
THREE = [None] + [(b, a) for b in bits(4) for a in bits(5) if sum(a) <= sum(b)]
good = lambda n: {p for p in permutations(range(1, n + 1)) if avoids_213(p)}
GOOD = {n: good(n) for n in (2, 3, 4, 5)}


def search(job):
    keep, k = job
    out = []
    for swap in TWO[1:]:
        for regroup in THREE:
            r = (keep, swap, regroup)
            if orders(2, r, **k) == GOOD[2]:
                three = orders(3, r, **k)
                if three is not None and len(three) >= 5:
                    four = orders(4, r, **k)
                    if four is not None:
                        out.append((r, len(three), len(four), three == GOOD[3] and four == GOOD[4]))
    return out


def show(rules):
    b = lambda s, k: f'<{s}>' if k else s
    out = []
    for name, r in zip(('keep', 'swap', 'regroup'), rules):
        if r and name != 'regroup':
            (ka, kb), (na, nb, nw) = r
            parts = [b('A', na), b('B', nb)]
            out.append(f"{b('A', ka)} {b('B', kb)} -> {b(' '.join(parts if name == 'keep' else parts[::-1]), nw)}")
        elif r:
            (kab, ka, kb, kc), (na, nb, nc, nbc, nw) = r
            left = b(f"({b('A', ka)} {b('B', kb)})", kab) + ' ' + b('C', kc)
            out.append(f"{left} -> {b(b('A', na) + ' ' + b('(' + b('B', nb) + ' ' + b('C', nc) + ')', nbc), nw)}")
    return '   '.join(out)


if __name__ == '__main__':
    from collections import Counter
    for k in (dict(stay=False, noun=True), dict(stay=True, noun=True), dict(stay=True, noun=False)):
        with Pool(4) as pool:                                          # if keys stay, a rule that only removes or keeps them is never needed
            found = [x for xs in pool.imap_unordered(search, [(t, k) for t in (TWO[:1] if k['stay'] else TWO)]) for x in xs]
        print('\nkeys may stay' if k['stay'] else '\none key, from the goal', '; the noun is locked' if k['noun'] else '; the noun is not locked')
        print(len(found), 'sets of rules with all orders of two words and at least 5 of three. Orders of 3 and 4:', Counter((a, b, 'No 213' if ok else '') for _, a, b, ok in found).most_common(8))
        hits = [r for r, _, _, ok in found if ok]
        five = [r for r in hits if orders(5, r, **k) == GOOD[5]]
        print(len(hits), 'give No 213 for 3 and 4 words;', len(five), 'for 5 as well')
        for r in sorted(five, key=lambda r: sum(map(sum, (p for q in r if q for p in q))))[:12]:
            print('  ', show(r))
