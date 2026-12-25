"""Research for the second paper: verb clusters and Hungarian with two arrows, and no waiting in clusters. See ARROWS.md.

Clusters. Verb i wants the verb phrase below it, with a key, and then its own argument. An argument has no key, so it cannot swap.
Hungarian. Swap needs a licence. It comes from the top of the clause and is passed down through swapped steps only:
     [A o m]  ->  m * [A]
There is no Regroup. A prefix has no level, so the verb that wants it has no key and cannot swap with it.
In a focused clause one immediate part of a licensed phrase goes in front: what a verb applies to, or a verb with a key.

python3 arrows_clusters.py"""
from itertools import permutations

import hungarian
from open_lifting import avoids_213

pair = lambda s: isinstance(s, tuple)


def step(s):
    """Regroup and Swap, forwards. Words are strings: those that begin with V have a key."""
    if not pair(s):
        return
    a, m, b = s
    if m == 'o':
        if pair(a) and a[1] == 'o':
            yield a[0], 'o', (a[2], 'o', b)
        if not pair(b) and b[0] == 'V' and b[-1] != '!':
            yield b, '*', a
    for x in step(a):
        yield x, m, b
    for x in step(b):
        yield a, m, x


def leaves(s):
    return leaves(s[0]) + leaves(s[2]) if pair(s) else (s.strip('!'),)


def clusters(n):
    """All orders of n verbs with an argument each. The lowest verb wants only its argument, so it has no key ('!')."""
    s = (f'A{n}', 'o', f'V{n}!')
    for i in range(n - 1, 0, -1):
        s = (f'A{i}', 'o', (s, 'o', f'V{i}'))
    start, seen, todo = s, {s}, [s]
    while todo:
        for x in step(todo.pop()):
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return {leaves(x) for x in seen}


def hungarian_orders(n, prefix, clause):
    """n verbs, 1 is finite and always swaps. Orders as in hungarian.chain."""
    last = n + prefix
    out = set()
    for k in range(1, last if not prefix else n):                      # verbs 1..k swap; the licensed phrase that is left is last ... k+1
        rest = list(range(last, k, -1))
        verbs = list(range(1, k + 1))
        if clause == 'nonneutral':
            out.add((*verbs, *rest))
        parts = [[v] for v in verbs[1:]] + [rest]                      # swapped verbs, and the licensed phrase, a part of the one above
        if len(rest) > 1:
            parts.append(rest[:-1])                                    # what the last verb in it applies to
            if rest != [last, n] or not prefix:
                parts.append(rest[-1:])                                # that verb, if it has a key
        if clause == 'focus':
            for p in parts:
                out.add((*p, *(x for x in (*verbs, *rest) if x not in p)))
        if clause == 'neutral' and [last] in parts:
            out.add((last, *(x for x in (*verbs, *rest) if x != last)))
    return {''.join(map(str, o)) for o in out}


if __name__ == '__main__':
    for n in (2, 3, 4):
        got = clusters(n)
        first = {tuple(int(w[1]) for w in o[n:]) for o in got if all(w[0] == 'A' for w in o[:n])}
        args = {tuple(w for w in o if w[0] == 'A') for o in got}
        good = {p for p in permutations(range(1, n + 1)) if avoids_213(p)}
        print(n, 'verbs:', len(got), 'orders; arguments always in the order', args if len(args) < 4 else len(args), '; arguments first:', len(first), 'orders of the verbs', '= No 213' if first == good else sorted(first ^ good))
        if n == 2:
            print('  ', *(' '.join(o) for o in sorted(got)), sep='\n   ')
    for n in (2, 3, 4, 5):
        for prefix in (True, False):
            for clause in hungarian.CLAUSES:
                a, b = hungarian_orders(n, prefix, clause), hungarian.chain(n, prefix, clause)
                print(n, 'prefix' if prefix else '      ', clause, sorted(a) if n == 4 else len(a), 'same' if a == b else f'only here {sorted(a - b)} only paper {sorted(b - a)}')
