"""Every derivation behind the paper, turned into one where functors come FIRST, with the same words in the same order.

In each step the two phrases swap roles: what was the argument is now the functor, and the other way around.
  phrase, functor           ->  lift the phrase, so that it takes the functor
  word, lifted phrase       ->  the lift goes away, and the word is the functor
  verb, lifted noun phrase  ->  the noun phrase is a plain argument of the verb
Waiting and landing stay as they are. Each new line is checked by the same rules (typed_clauses.check); only the order of argument and functor differs.

python3 flip.py    how many derivations have a counterpart, and which words then have to be functors"""
from collections import Counter
from itertools import permutations

import clusters
import romance
import typed_clauses as typed
from judgements import D, GAPS, NEW


def leaf(p):
    return len(p) == 2 or p[2] == 'waits'


def flip(p):
    if leaf(p):
        return p
    t, rule, *q = p
    if rule != 'elim':
        return (t, rule, *map(flip, q))
    a, f = q
    if f[1] == 'lift' and isinstance(a[0], tuple):                                 # word, lifted phrase: the word is the functor, and passes on open arguments
        g, (x, y) = f[2], a[0]
        for s, z in typed.tails(g[0]):
            if typed.fits(z, x) and typed.chain(s, y) == t:
                functor = flip(a)
                for b in reversed(s):
                    functor = (((b, functor[0][0]), (b, functor[0][1])), 'comp', functor)
                return (t, 'elim', flip(g), functor)
    if leaf(f) and isinstance(f[0][0], tuple) and isinstance(a[0], tuple) and f[0][0][1] == t == a[0][1] and typed.fits(f[0][0][0], a[0][0]):
        return (t, 'elim', (f[0][0][0], *f[1:]), flip(a))                          # verb, lifted noun phrase
    return (t, 'elim', flip(f), ((f[0], t), 'lift', flip(a)))                      # phrase, functor


def first(p):
    """(waiting words, main words), with the functor first in both."""
    if len(p) == 2:
        return [], [p[1]]
    if p[2] == 'waits':
        return [p[1]], []
    w, m = (sum(x, []) for x in zip(*map(first, reversed(p[2:]))))
    return ([], w + m) if p[1] == 'land' else (w, m)


def lifted(p, out=None):
    """The words that are functors only because they are lifted, by a type in the lexicon or by LIFT."""
    out = set() if out is None else out
    if leaf(p):
        if isinstance(p[0], tuple) and isinstance(p[0][0], tuple) and p[0][0][1] == p[0][1]:
            out.add(p[1])
        return out
    if p[1] == 'lift' and leaf(p[2]):
        out.add(p[2][1])
    for q in p[2:]:
        lifted(q, out)
    return out


def everything():
    for _, _, w in D + NEW + GAPS:
        yield from (('Norwegian', w, typed.proof(d)) for d in typed.derive(w).values())
    for language, name in (('it', 'Italian'), ('fr', 'French')):
        for s in romance.GOOD[language] + romance.BAD[language] + romance.EXTRA * (language == 'fr'):
            if d := romance.derive(s, language):
                yield name, s.split(), romance.proof(d)
    for n in (3, 4):
        for order in permutations(range(1, n + 1)):
            if got := clusters.least(order):
                yield 'Clusters', [f'A{i}' for i in range(1, n + 1)] + [f'V{i}' for i in order], typed.proof(got[1])


def counterpart(p, words):
    q = flip(p)
    return typed.check(q) and first(q) == ([], list(words)) and typed.pair(p) == ([], list(words))


if __name__ == '__main__':
    total, good, before, after = Counter(), Counter(), Counter(), Counter()
    seen = Counter()
    for name, words, p in everything():
        total[name] += 1
        good[name] += counterpart(p, words)
        for w in set(words):
            seen[name, w] += 1
        for c, x in ((before, p), (after, flip(p))):
            for w in lifted(x):
                c[name, w] += 1
    print({k: f'{good[k]} of {total[k]}' for k in total})
    print('How often a word is lifted: functors last, functors first')
    for (name, w), k in sorted(seen.items()):
        if w in {'O', 'Ow', 'I', 'Iw', 'Sw', 'lo', 'mi', 'me', 'le', 'moi', 'Maria', 'Marie', 'libro', 'A1', 'A2', 'A3', 'A4'}:
            print(f'  {name:10}{w:7}{before[name, w]:4}{after[name, w]:4}  of {k}')
