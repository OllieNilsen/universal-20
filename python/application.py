"""Types without direction (FORMAL.md). A type is a level, or (argument, result). There is one rule of order:
when a function applies to an argument, the argument is pronounced first. Lifting is a linear lambda term, not an extra rule of order:

    finished phrase   x  =>  \\m. m x             (type raising)
    composition       f  =>  \\g. \\y. f (g y)     (a function takes a phrase that still needs something)
    open argument         g  =>  \\m. \\y. m (g y)     (raising and composition)

Every phrase carries its meaning, a real function, so each derivation can be checked against Dem(Num(A(N))).
Words are numbered 1 (outermost) to n (the head). Level 0 is the bare head, level n-1 the finished phrase."""
from itertools import permutations

from open_lifting import avoids_213


def lifts(t, f, top, reach, wait):
    """Composition, and all ways to lift one phrase. reach: 'next' (it takes the next modifier only) or 'any' (any phrase that is a function of it).
    wait: it can also take a higher modifier first, and leave a gap for the one that belongs in between."""
    def results(k):
        return range(k + 1, k + 2 if reach == 'next' else top + 1)
    if isinstance(t, int):
        for r in results(t):
            if r <= top:
                yield ((t, r), r), lambda m, f=f: m(f)
        if wait:
            for j in range(t + 1, top + 1):
                for r in results(j):
                    if r <= top:
                        yield ((j, r), ((t, j), r)), lambda m, f=f: lambda gap: m(gap(f))
    elif isinstance(t[1], int):
        need, k = t
        if isinstance(need, int):
            for y in range(need):
                yield ((y, need), (y, k)), lambda g, f=f: lambda y: f(g(y))
            if wait:
                for y in range(need):
                    for z in range(y + 1, need + 1):
                        yield (((y, z), need), ((y, z), k)), lambda g, f=f: lambda y: f(g(y))
        if isinstance(need, int) or wait:
            for r in results(k):
                if r <= top:
                    yield ((k, r), (need, r)), lambda m, f=f: lambda y: m(f(y))


def derive(order, reach='next', wait=False):
    n = len(order)
    top, meaning = n - 1, 'x'
    for w in range(n - 1, 0, -1):
        meaning = f'{w}({meaning})'
    chart = {}

    def add(cell, t, f):
        if t in cell:
            return
        cell[t] = f
        for u, g in lifts(t, f, top, reach, wait):
            add(cell, u, g)
    for i, w in enumerate(order):
        cell = chart[i, i + 1] = {}
        add(cell, 0, 'x') if w == n else add(cell, (n - w - 1, n - w), lambda y, w=w: f'{w}({y})')
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = {}
            for j in range(i + 1, i + size):
                for t, x in chart[i, j].items():
                    for u, f in chart[j, i + size].items():
                        if not isinstance(u, int) and u[0] == t:                 # the function comes last
                            add(cell, u[1], f(x))
    done = chart[0, n].get(top)
    assert done is None or done == meaning, (order, done)
    return done is not None


SETTINGS = {'lift to take the next modifier': {}, 'lift to take any function': dict(reach='any'), 'and with gaps for modifiers': dict(wait=True)}


def orders(n, **options):
    return {o for o in permutations(range(1, n + 1)) if derive(o, **options)}


if __name__ == '__main__':
    from derivations import frequencies
    freq = {o: int(r['languages']) for o, r in frequencies().items()}
    word = dict(enumerate(('Dem', 'Num', 'A', 'N'), 1))
    for name, options in SETTINGS.items():
        got = {n: orders(n, **options) for n in (3, 4, 5)}
        named = {' '.join(word[w] for w in o) for o in got[4]}
        print(f'{name}: {[len(g) for g in got.values()]} orders of 3, 4, 5 words; {sum(freq[o] for o in named)} languages;',
              'exactly No 213;' if all(g == {o for o in permutations(range(1, n + 1)) if avoids_213(o)} for n, g in got.items()) else '',
              'missing', ', '.join(f'{o} ({freq[o]})' for o in freq if o not in named) if len(named) > 14 else '10')


# Pairs. A phrase is (main part, waiting part). Application works on each part in the same way: argument first, function last.
def apply(function, argument):
    return tuple(' '.join(p for p in (a, f) if p) for a, f in zip(argument, function))


def grow(steps):
    """steps, innermost first: (pair, lifted). A lifted phrase is the function, so the new word comes first in both parts."""
    phrase = steps[0][0]
    for new, lifted in steps[1:]:
        phrase = apply(phrase, new) if lifted else apply(new, phrase)
    return phrase


def close(phrase):
    """The waiting part is pronounced first."""
    return ' '.join(p for p in reversed(phrase) if p)


def series(pairs):
    """Verbs in the main part, their arguments in the waiting part, added together. Every choice of lifting."""
    out = {}
    for choice in range(2 ** (pairs - 1)):
        steps = [((f'V{pairs}', f'A{pairs}'), False)] + [((f'V{i}', f'A{i}'), bool(choice >> (pairs - 1 - i) & 1)) for i in range(pairs - 1, 0, -1)]
        out[close(grow(steps))] = [lifted for _, lifted in steps[1:]]
    return out


def clause(text):
    """'word' is basic, '^word' is taken by a lift, '(word)' combines here but waits. Innermost first."""
    return close(grow([(('', w.strip('()')) if '(' in w else (w.strip('^'), ''), w.startswith('^')) for w in text.split()]))


CLAUSES = ['sett (Ola) ^ikke ^jeg ^har', '(kysset) henne ikke ^jeg ^har', '(kysset) henne ^har ^han ^at ^ikke ^jeg ^tror']

if __name__ == '__main__':
    print('\nThree verbs with their arguments, one waiting part')
    for o, lifted in series(3).items():
        print(' ', o, ' lifted:', lifted)
    print()
    for c in CLAUSES:
        print(f'  {c}  ->  {clause(c)}')
