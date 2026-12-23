"""Cross-serial dependencies: does the grammar allow the unattested inverse pattern of Abels (2007)?

A hierarchy alternates two series: A1 > V1 > A2 > V2 > ... > An > Vn.
  straight   both series outermost first:  A1 A2 A3 V1 V2 V3, or V1 V2 V3 A1 A2 A3
  inverse    both series innermost first:  A3 A2 A1 V3 V2 V1, or V3 V2 V1 A3 A2 A1
The inverse pattern stops at k + 1 pairs if a host has at most k places: A2 to An must all wait until V1 has
been added, so V1 hosts them all, and it needs a place for each, because a waiting word comes before the one it hosts.
The types are those of lifting.py, for any number of words. Words are numbers, 1 outermost.
"""
import sys
from functools import cache
from itertools import combinations, permutations


def le(a, b):
    return a == b or (a[0] == b[0] == 'n' and int(a[1:]) <= int(b[1:]))


@cache
def meet(t, u):
    k = 0
    while k < min(len(t), len(u)):
        (a, n), (b, m) = t[-1 - k], u[k]
        if m != n + 1 or not (le(a, b) if n % 2 == 0 else le(b, a)):
            break
        k += 1
    return t[:len(t) - k] + u[k:] if k else None


def joins(e, timing=True):
    """timing: a modifier combines with the phrase before it picks up a waiting word."""
    for i, j in permutations(range(len(e)), 2):
        (t, s), (u, v) = e[i], e[j]
        if timing and u[0][0][0] == 'w' and t[0][0][0] != 'w' and any(b[0] == 'n' for k in range(len(e)) if k not in (i, j) for b, _ in e[k][0]):
            continue
        if (new := meet(t, u)) is not None:
            yield tuple(sorted([x for k, x in enumerate(e) if k not in (i, j)] + [(new, s + v)]))


def lifts(before, level, top):
    """The phrase n<level>, and each way to lift it so that it takes one or more later modifiers."""
    for size in range(top - level + 1):
        for ls in combinations(range(level + 1, top + 1), size):
            yield before + tuple(x for j in ls for x in ((f'n{j}', 1), (f'n{j - 1}', 2))) + ((f'n{ls[-1] if ls else level}', 0),)


def orders(n, places=9, relay=False, first=False, timing=True, targets=None):
    """Every order of n words. places: the most places one host offers.
    relay: a waiting word can itself offer a place to a word that is already waiting.
    first: a waiting word must be picked up by the first pronounced modifier added after it."""
    top = n - 1
    ok = lambda s: targets is None or len(s) < 2 or any(t[i:i + len(s)] == s for t in targets for i in range(n))
    states = {((t, (n,)),) for t in lifts((), 0, top)}
    for level in range(1, n):
        word, need, new = n - level, ((f'n{level - 1}', 1),), set()
        for e in states:
            waiting = [t[0][0] for t, _ in e if t[0][0][0] == 'w']
            forms = [(((t + tuple((w, 0) for w in p)), (word,)),) for t in lifts(need, level, top)
                     for k in range(min(places, len(waiting)) + 1) if not (first and k < len(waiting)) for p in permutations(waiting, k)]
            forms += [((t, ()), (((f'w{word}', 1),) + p, (word,))) for t in lifts(need, level, top)
                      for p in [()] + [((w, 0),) for w in waiting if relay]]
            for x in forms:
                todo, seen = [tuple(sorted(e + x))], set()
                while todo:
                    y = todo.pop()
                    if y in seen or not all(ok(s) for _, s in y):
                        continue
                    seen.add(y)
                    more = list(joins(y, timing))
                    todo += more
                    # finished with this word: one phrase, and waiting words that offer nothing more
                    if not more and sum(t[0][0][0] == 'n' for t, _ in y) == 1 and all(t[0][0][0] == 'n' or len(t) == 1 for t, _ in y) \
                            and not any(b[0] == 'w' for t, _ in y if t[0][0][0] == 'n' for b, _ in t):
                        new.add(y)
        states = new
    return {e[0][1] for e in states if len(e) == 1 and e[0][0] == ((f'n{top}', 0),)}


def patterns(pairs):
    a, v = tuple(range(1, 2 * pairs, 2)), tuple(range(2, 2 * pairs + 1, 2))
    return {'straight, A first': a + v, 'straight, V first': v + a, 'inverse, A first': a[::-1] + v[::-1], 'inverse, V first': v[::-1] + a[::-1]}


SETTINGS = {'hosts with any number of places': {}, 'at most two places': dict(places=2), 'at most two places, waiting words can host': dict(places=2, relay=True),
            'the same, without the timing rule': dict(places=2, relay=True, timing=False),
            'any number of places, without the timing rule': dict(timing=False),
            'picked up by the first pronounced modifier': dict(first=True)}


def run(job):
    name, pairs = job
    p = patterns(pairs)
    got = orders(2 * pairs, **SETTINGS[name], targets=list(p.values()))
    return name, pairs, [k for k, o in p.items() if o in got]


if __name__ == '__main__':
    from multiprocessing import Pool
    print({name: len(orders(4, **s)) for name, s in SETTINGS.items()}, 'orders of four words')
    with Pool() as pool:
        for name, pairs, got in pool.imap(run, [(s, k) for k in (2, 3, 4) for s in SETTINGS], 1):
            print(f'{pairs} pairs, {name}:', ', '.join(got) or 'none', flush=True)
