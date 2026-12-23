"""The two rules of simple.py on pairs (FORMAL.md, "Tuples again"). A phrase is (waiting part ; main part). Both rules put each part together in
the same order: argument before function. At a landing place the waiting part is pronounced first. No phrase may have more than `bound` open arguments."""
from itertools import permutations

from open_lifting import avoids_213
from simple import noun_phrase, series, tails, wants

CHAIN = 'v o a s f c'.split()


def fits(have, want, chain):
    return have == want or have in chain and want in chain and chain.index(have) < chain.index(want)


def needs(t):
    return 0 if isinstance(t, str) else 1 + needs(t[1])


def orders(lexicon, goal, bound=1, wait='nothing', land=None, chain=(), limit=9):
    """All orders of the words. wait: 'nothing', 'simple' (words that want nothing always wait, the others never) 'any-simple' (they may wait) or 'any' (every word may wait).
    land: {type: type it becomes} where the waiting part is pronounced; None = anywhere."""
    words, basic = list(lexicon), set(lexicon.values())
    full = (1 << len(words)) - 1
    table = {}

    def add(mask, item):
        cell = table.setdefault(mask, set())
        if item in cell:
            return
        cell.add(item)
        t, w, m = item
        if w and len(w) <= limit:
            if land is None:
                add(mask, (t, (), w + m))
            else:
                for low, new in land.items():
                    if t == low or isinstance(t, str) and fits(t, low, chain):
                        add(mask, (new, (), w + m))

    for i, w in enumerate(words):
        t = lexicon[w]
        if wait != 'simple' or not isinstance(t, str):
            add(1 << i, (t, (), (w,)))
        if wait == 'any' or wait != 'nothing' and isinstance(t, str):
            add(1 << i, (t, (w,), ()))
    for mask in range(1, full + 1):
        sub = (mask - 1) & mask
        while sub:
            for ft, fw, fm in list(table.get(sub, ())):
                if isinstance(ft, str):
                    continue
                for gt, gw, gm in list(table.get(mask ^ sub, ())):
                    for s, x in tails(gt):
                        if len(s) + needs(ft[1]) <= bound and (x == ft[0] or isinstance(x, str) and isinstance(ft[0], str) and fits(x, ft[0], chain)):
                            new = wants(s, ft[1])
                            add(mask, (new, gw + fw, gm + fm))                     # basic: G F
                            if ft in basic:
                                add(mask, (new, fw + gw, fm + gm))                 # lifted: M G
            sub = (sub - 1) & mask
    return {m for t, w, m in table.get(full, ()) if t == goal and not w}


NORWEGIAN = {                                     # objects want the verb; a clause lands one waiting word at its edge
    'så': 'v', 'sett': 'v', "'n": ('v', 'o'), 'Ola': ('v', 'o'), 'ikke': ('o', 'a'), 'jeg': ('a', 's'), 'har': ('s', 'f'), 'at': ('s', 'c')}
ARGUMENTS = {**NORWEGIAN, 'så': ('n', 'v'), 'sett': ('n', 'v'), "'n": 'n', 'Ola': 'n'}      # the verb wants its object
CORE = [(1, "jeg så 'n ikke"), (1, 'jeg så ikke Ola'), (1, "jeg har ikke sett 'n"), (0, "jeg har 'n ikke sett"), (1, "at jeg ikke så 'n"), (0, "at jeg 'n ikke så"),
        (1, 'Ola har jeg ikke sett'), (1, "sett har jeg 'n ikke"), (1, 'Ola så jeg ikke'), (1, 'ikke har jeg sett Ola')]


def core(lexicon):
    out = []
    for good, s in CORE:
        w = s.split()
        got = tuple(w) in orders({x: lexicon[x] for x in w}, 'c', wait='any', land={'f': 'c'}, chain=CHAIN, limit=1)
        out.append((good, got, s))
    return out


def dutch(n):
    return tuple(f'A{i}' for i in range(1, n + 1)) + tuple(f'V{i}' for i in range(1, n + 1))


def clusters(n, bound):
    """Every argument waits, and lands above the finished cluster."""
    return orders(series(n), 'clause', bound, wait='simple', land={'v1': 'clause'})


if __name__ == '__main__':
    for n in (3, 4, 5):
        want = {tuple(map(str, o)) for o in permutations(range(1, n + 1)) if avoids_213(o)}
        print(n, 'words, one open argument. No 213 if nothing waits:', orders(noun_phrase(n), f'n{n - 1}') == want,
              '| if every word may wait:', len(orders(noun_phrase(n), f'n{n - 1}', wait='any')), 'orders')
        if n < 5:
            print('   if only the noun may wait, and lands anywhere:', orders({**noun_phrase(n)}, f'n{n - 1}', wait='any-simple') == want)
    for bound in (2, 3, 4):
        for n in (2, 3, 4, 5):
            got = clusters(n, bound)
            verbs = {tuple(int(w[1]) for w in o if w[0] == 'V') for o in got}
            want = {o for o in permutations(range(1, n + 1)) if avoids_213(o)}
            print(f'at most {bound} open arguments, {n} verbs: {len(got)} orders, Dutch {dutch(n) in got}, verbs = No 213: {verbs == want}, inside No 213: {verbs <= want},',
                  'arguments outermost first:', all(o[:n] == dutch(n)[:n] for o in got))
    for name, lex in (('objects want the verb', NORWEGIAN), ('the verb wants its object', ARGUMENTS)):
        print(name)
        for good, got, s in core(lex):
            print('  ', 'ok  ' if good == got else 'WRONG', '' if good else '*', s)
