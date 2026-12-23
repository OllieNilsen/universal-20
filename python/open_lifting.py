"""One device instead of two: lifting also applies to a phrase that is still waiting for something.

Every modifier has one type and follows, as in lifting.py. A phrase of type n1 is lifted to take a modifier on its left:
    n1            ->  n2^r n1^rr n2
A phrase that still needs n0 on its left is lifted in the same way. The new need is met first:
    n0^r n1       ->  n2^r n1^rr n0^r n2
Lifting is written on the last word. If the open argument belongs to an earlier word, the last word passes it on:
    red three:  n0^r n1 . n1^r n2      three -> n1^r n0^rr n3^r n2^rr n0^r n3
There are no tuples, no detours and no silent words. Words are numbered 1 (outermost) to n (the noun).
"""
from collections import defaultdict
from itertools import combinations, permutations


def lift(level, levels):
    """The new needs, and the level reached. Each step takes the next modifier; exact levels, no subtyping."""
    out = ()
    for j in levels:
        assert j == level + 1
        out, level = out + ((j, 1), (level, 2)), j
    return out, level


def forms(k, top, open_needs=True, passing=True):
    """All types of the word at level k: (type, how). how = modifiers taken before its own need is met,
    then before each passed-on need is met, then after all needs are met."""
    def rest(level, below, t, how):
        for c in range(top - level + 1):                                # the last lifts, after all needs
            after, end = lift(level, range(level + 1, level + c + 1))
            yield t + after + ((end, 0),), how + (c,)
        for need in range(below) if passing else ():                    # or pass on an open argument, and lift before it
            for b in range(1, top - level + 1):
                middle, y = lift(level, range(level + 1, level + b + 1))
                yield from rest(y, need, t + ((need, 2),) + middle + ((need, 1),), how + (b,))
    out = []
    for a in range(top - k + 1 if open_needs and k else 1):
        before, x = lift(k, range(k + 1, k + a + 1))
        out += rest(x, k - 1, before + (((k - 1, 1),) if k else ()), (a,))
    return out


def reductions(t):
    """Every type t contracts to. Contraction: x^(i) x^(i+1) -> 1."""
    todo, seen = [t], {t}
    while todo:
        t = todo.pop()
        for i in range(len(t) - 1):
            if t[i][0] == t[i + 1][0] and t[i + 1][1] == t[i][1] + 1 and (c := t[:i] + t[i + 2:]) not in seen:
                seen.add(c)
                todo.append(c)
    return seen


def orders(n, **options):
    """Every order, with its derivations: for each word, how it was lifted. The words are read from left to right."""
    top, out = n - 1, defaultdict(set)
    fs = {w: forms(n - w, top, **options) for w in range(1, n + 1)}
    for o in permutations(range(1, n + 1)):
        chart = {(): {()}}
        for w in o:
            new = defaultdict(set)
            for t, ways in chart.items():
                for f, how in fs[w]:
                    for r in reductions(t + f):
                        if r and r[0][1] < 2:             # nothing precedes, so a leading x^rr could never cancel
                            new[r] |= {x + ((w, how),) for x in ways}
            chart = new
        for x in chart.get(((top, 0),), ()):
            out[o].add(x)
    return dict(out)


def avoids_213(o):
    return not any(b < a < c for a, b, c in combinations(o, 3))


def cancel(t):
    """Contract from the left as far as possible."""
    out = []
    for a, i in t:
        if out and out[-1] == (a, i - 1):
            out.pop()
        else:
            out.append((a, i))
    return tuple(out)


def derive(o, n):
    """The proof in ONE_RULE.md as a program: the word types for a 213-avoiding order. Returns [(word, type)], the open argument and the result.
    Levels are exact here: word w has the basic type (n-w-1)^r (n-w), and the noun has type 0."""
    if len(o) == 1:
        k = n - o[0]
        need = ((k - 1, 1),) if o[0] < n else ()
        return [(o[0], need + ((k, 0),))], need, k
    outer = min(o)
    p = o.index(outer)
    if p:                                                        # L i R: the second part needs the first
        left, need, _ = derive(o[:p], n)
        right, _, result = derive(o[p:], n)
        return left + right, need, result
    words, need, result = derive(o[1:], n)                       # i X: X is lifted to take i
    assert result == n - outer - 1
    w, t = words[-1]
    lifted = t[:-1] + tuple((a, i + 1) for a, i in need) + ((result + 1, 1), (result, 2)) + need + ((result + 1, 0),)
    return [(outer, ((result, 1), (result + 1, 0)))] + words[:-1] + [(w, cancel(lifted))], need, result + 1


SETTINGS = {'lifting finished phrases only': dict(open_needs=False, passing=False), 'and a word whose own need is open': dict(passing=False),
            'and a phrase with an open argument': {}}


def report(job):
    n, name = job
    got = orders(n, **SETTINGS[name])
    want = {o for o in permutations(range(1, n + 1)) if avoids_213(o)}
    return f"{n} words, {name}: {len(got)} orders. 213-avoiding: {len(want)}, missing {len(want - set(got))}, extra {len(set(got) - want)}. Derivations per order: {sorted({len(w) for w in got.values()})}"


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool() as pool:
        for line in pool.imap(report, [(n, name) for n in (3, 4, 5) for name in SETTINGS], 1):
            print(line, flush=True)
    for n in range(1, 9):
        good = [o for o in permutations(range(1, n + 1)) if avoids_213(o)]
        fine = sum(((n - 1, 0),) in reductions(sum((t for _, t in derive(o, n)[0]), ())) for o in good)
        print(f'{n} words: types from the proof work for {fine} of {len(good)} orders')
