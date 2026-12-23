"""Can each rival get Dryer's two extra orders with one small change, and what else comes in?

A tree is a word or a pair. After each modifier is added, up to K subtrees may move to an edge.
"""
import csv
from itertools import permutations, product
from grammar import LEX, WORDS, E, run

K = 2
D, U, A, N = WORDS
LANGS = {r['order']: int(r['languages']) for r in csv.DictReader(open('../data/dryer2018.csv'))}
ALL = [' '.join(p) for p in permutations(WORDS)]
EXTRA = {'Num N Dem A', 'N Num Dem A'}
words = lambda t: (t,) if isinstance(t, str) else words(t[0]) + words(t[1])


def cut(t):
    """(subtree, remainder) for every proper subtree"""
    if isinstance(t, str):
        return
    for i in (0, 1):
        yield t[i], t[1 - i]
        for s, r in cut(t[i]):
            yield s, ((r, t[1]) if i == 0 else (t[0], r))


def move(free, left, right):
    """free: modifiers may be merged on either side. left/right: which subtrees may move that way."""
    trees = {N}
    for m in (A, U, D):
        trees = {(m, t) for t in trees} | ({(t, m) for t in trees} if free else set())
        for _ in range(K):
            trees |= {(s, r) for t in trees for s, r in cut(t) if left(words(s))} | \
                     {(r, s) for t in trees for s, r in cut(t) if right(words(s))}
    return {' '.join(words(t)) for t in trees}


def stack(jump=lambda top, w: False, early=()):
    """Read left to right, output N A Num Dem. jump: w may leave from under top.
    early: words whose place in the output may be filled before they are heard."""
    ok = set()
    for o in permutations(WORDS):
        target = [w for w in (N, A, U, D) if w not in early]
        todo, seen = [(0, (), 0)], set()
        while todo:
            s = todo.pop()
            if s in seen:
                continue
            seen.add(s)
            i, st, k = s
            if k == len(target) and i == 4:
                ok.add(' '.join(o))
            if i < 4:
                todo.append((i + 1, st if o[i] in early else st + (o[i],), k))
            if k < len(target) and st:
                if st[-1] == target[k]:
                    todo.append((i, st[:-1], k + 1))
                if len(st) > 1 and st[-2] == target[k] and jump(st[-1], st[-2]):
                    todo.append((i, st[:-2] + st[-1:], k + 1))
    return ok


def ours(drop=(), add=()):
    lex = {w: [(n, e) for n, e in LEX[w] if (w, n) not in drop] for w in WORDS}
    for w, t in add:
        lex[w].append((t, E((t, w))))
    return {o for c in product(*(lex[w] for w in WORDS)) for o in run([e for _, e in c])}


no = lambda s: False
noun = lambda s: N in s
only = lambda *ws: lambda s: s in [(w,) for w in ws]
either = lambda f, g: lambda s: f(s) or g(s)

SYSTEMS = [
    ('Cinque', lambda: move(False, noun, no)),
    (' + any subtree moves left', lambda: move(False, lambda s: True, no)),
    (' + A alone moves left', lambda: move(False, either(noun, only(A)), no)),
    (' + A alone moves right', lambda: move(False, noun, only(A))),
    (' + any one modifier moves right', lambda: move(False, noun, only(A, U, D))),
    ('Abels & Neeleman', lambda: move(True, noun, no)),
    (' + any subtree moves left', lambda: move(True, lambda s: True, no)),
    (' + A alone moves left', lambda: move(True, either(noun, only(A)), no)),
    (' + A alone moves right', lambda: move(True, noun, only(A))),
    (' + Num alone moves right', lambda: move(True, noun, only(U))),
    (' + any one modifier moves right', lambda: move(True, noun, only(A, U, D))),
    ('Medeiros', stack),
    (' + any word may leave from second place', lambda: stack(lambda t, w: True)),
    (' + Num may leave from under Dem', lambda: stack(lambda t, w: (t, w) == (D, U))),
    (' + A may be counted before it is heard', lambda: stack(early=(A,))),
    (' + the same, but only after the noun', lambda: stack() | {o for o in stack(early=(A,)) if o.split().index(N) < o.split().index(A)}),
    ('Lifting and detours', ours),
    (' - Dem hosting A alone', lambda: ours(drop=[(D, 'basic+a')])),
    (' + lifted Dem hosts Num on its left', lambda: ours(add=[(D, 'u^r n3 n2^l')])),
    (' + lifted Num and Dem host on their left', lambda: ours(add=[(D, 'u^r n3 n2^l'), (D, 'a^r n3 n2^l'), (U, 'a^r n2 n1^l')])),
]

if __name__ == '__main__':
    base = None
    for name, f in SYSTEMS:
        got = f()
        if name[0] != ' ':
            base = got
        new, lost = got - base, base - got
        print(f"{name:45s} {len(got):2d} orders, {sum(LANGS.get(o, 0) for o in got)} languages, "
              f"extras {len(EXTRA & got)}/2, unattested {sum(not LANGS.get(o, 0) for o in got)}"
              + (f"\n      new: {', '.join(f'{o} ({LANGS.get(o, 0)})' for o in sorted(new, key=lambda o: -LANGS.get(o, 0)))}" if new else '')
              + (f"\n      lost: {', '.join(sorted(lost))}" if lost else ''))
