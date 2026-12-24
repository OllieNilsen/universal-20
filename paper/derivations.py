"""Writes derivations.tex: every derivation in the paper, found by the grammar itself (two rules), as bussproofs trees.
Run: python3 derivations.py"""

LEVEL = {'n0': 0, 'n1': 1, 'n2': 2, 'n3': 3, 'v': 10, 'u': 10.5, 'o': 11, 'a': 12, 's': 13, 'f': 14, 'c': 15}


def fits(have, want):
    """A lower level can stand where a higher one is wanted (n0 <= n1 ...)."""
    if have == want:
        return True
    return isinstance(have, str) and isinstance(want, str) and have in LEVEL and want in LEVEL and LEVEL[have] // 10 == LEVEL[want] // 10 and LEVEL[have] <= LEVEL[want]


def splits(t):
    s = []
    while True:
        yield s, t
        if isinstance(t, str):
            return
        s, t = s + [t[0]], t[1]


def wants(s, y):
    for x in reversed(s):
        y = (x, y)
    return y


def derive(words, goal):
    """All derivations: (type, tree). tree is a word or (rule, open arguments, left, right)."""
    n, basic = len(words), {t for _, t in words}
    chart = {(i, i + 1): [(t, w)] for i, (w, t) in enumerate(words)}
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = []
            for k in range(i + 1, i + size):
                for lt, l in chart[i, k]:
                    for rt, r in chart[k, i + size]:
                        if isinstance(rt, tuple):
                            cell += [(wants(s, rt[1]), ('basic', len(s), (lt, l), (rt, r))) for s, x in splits(lt) if fits(x, rt[0])]
                        if isinstance(lt, tuple) and lt in basic:
                            cell += [(wants(s, lt[1]), ('lift', len(s), (lt, l), (rt, r))) for s, x in splits(rt) if fits(x, lt[0])]
    return [d for d in chart[0, n] if d[0] == goal]


def count(d, f):
    _, t = d
    return 0 if isinstance(t, str) else f(t) + count(t[2], f) + count(t[3], f)


def show(t, inner=False):
    if isinstance(t, str):
        return f'{t[0]}_{t[1:]}' if len(t) > 1 else t
    s = f'{show(t[0], True)}\\wants {show(t[1])}'
    return f'({s})' if inner else s


def run(d):
    """A word lifted straight from the lexicon: (word, the words it takes one after the other), or None."""
    x = d[1]
    if not isinstance(x, tuple):
        return x, []
    if x[0] in ('lift', 'lifted') and (r := run(x[3])):
        return r[0], r[1] + [x[2]]
    return None


def infer(d):
    """The same derivation in single inferences: (type, word), (type, 'lift' or 'comp', premise) or (type, 'elim', argument, function).
    A word that is lifted has its lifted type from the lexicon. A phrase is lifted by an inference.
    elim: x and x -o y => y, argument first.   comp: x -o y => (s -o x) -o (s -o y).   lift: s -> x => (x -o y) -o (s -> y)."""
    t, x = d
    if not isinstance(x, tuple):
        return d
    if r := run(d):
        for m in reversed(r[1]):
            t = (m[0], t)
        out = (t, r[0])
        for m in r[1]:
            out = (out[0][1], 'elim', m, out)
        return out
    rule, k, left, right = x
    if rule == 'basic':
        f = infer(right)
        for s in reversed(wanted(left[0], k)):
            (need, give) = f[0]
            f = (((s, need), (s, give)), 'comp', f)
        return (t, 'elim', infer(left), f)
    return (t, 'elim', left, ((left[0], t), 'lift', infer(right)))


def wanted(t, k):
    return [] if k == 0 else [t[0]] + wanted(t[1], k - 1)


def objects(d):
    """A verb v wants its object: v = e -o o. Noun phrases and weak pronouns are lifted in the lexicon; tree() marks the argument of a weak pronoun."""
    full = lambda t: ('e', 'o') if t in ('v', 'u') else t if isinstance(t, str) else (full(t[0]), full(t[1]))
    if len(d) == 2:
        return (full(d[0]), d[1])
    return (full(d[0]), d[1], *map(objects, d[2:]))


def below(have, want):
    """have can stand where want is wanted: a lower level for a higher one, also inside a result."""
    return fits(have, want) or isinstance(have, tuple) and isinstance(want, tuple) and have[0] == want[0] and below(have[1], want[1])


def check(d):
    """Is every line an instance of its rule?"""
    if len(d) == 2:
        return True
    t, rule = d[:2]
    if rule == 'elim':
        a, f = d[2][0], d[3][0]
        good = below(a, f[0]) and f[1] == t
    elif rule == 'lift':
        (need, give), rest = t                                   # s -> x becomes (x -o y) -o (s -> y)
        good = any(below(x, need) and wants(s, give) == rest for s, x in splits(d[2][0]))
    else:
        (s, x), (s2, y) = t
        good = s == s2 and d[2][0] == (x, y)
    return good and all(map(check, d[2:]))


def tree(d):
    if len(d) == 2:
        kind = f'{show(d[0][0], True)}^{{\\circ}}\\wants {show(d[0][1])}' if d[1] in ("'n", "'a") else show(d[0])
        return [f'\\AxiomC{{\\word{{{d[1]}}}}}', f'\\noLine\\UnaryInfC{{${kind}$}}']
    t, rule, *premises = d
    return sum(map(tree, premises), []) + [f'\\RightLabel{{\\{rule}}}\\{"Binary" if rule == "elim" else "Unary"}InfC{{${show(t)}$}}']


A, NUM, DEM, N = ('n0', 'n1'), ('n1', 'n2'), ('n2', 'n3'), 'n0'
OBJ, ADV, SUBJ = ('v', 'o'), ('o', 'a'), ('a', 's')
V2, V1 = ('a2', 'v2'), ('v2', ('a1', 'v1'))
FIGURES = {
    'yoruba': ([('books', N), ('red', A), ('three', NUM), ('these', DEM)], 'n3'),
    'english': ([('these', DEM), ('three', NUM), ('red', A), ('books', N)], 'n3'),
    'later': ([('these', DEM), ('books', N), ('red', A), ('three', NUM)], 'n3'),
    'open': ([('books', N), ('red', A), ('these', DEM), ('three', NUM)], 'n3'),
    'openb': ([('books', N), ('these', DEM), ('red', A), ('three', NUM)], 'n3'),
    'dutch': ([('A1', 'a1'), ('A2', 'a2'), ('V1', V1), ('V2', V2)], 'v1'),
    'german': ([('A1', 'a1'), ('A2', 'a2'), ('V2', V2), ('V1', V1)], 'v1'),
    'aux': ([('jeg', ('f', 'c')), ('har', ('a', 'f')), ('ikke', ADV), ('sett', 'v'), ("'n", OBJ)], 'c'),
    'embedded': ([('at', ('s', 'c')), ('jeg', SUBJ), ('ikke', ADV), ("så", 'v'), ("'n", OBJ)], 'c'),
    'shift': ([('jeg', ('f', 'c')), ("så", 'v'), ("'n", OBJ), ('ikke', ADV)], 'c'),
    'full': ([('jeg', ('f', 'c')), ("så", 'v'), ('ikke', ADV), ('Ola', OBJ)], 'c'),
    # u is a verb with its low subject; it still wants its object, so it is shown like v
    'french': ([('je', ('f', 'c')), ("l'", 'e'), ('ai', ('a', 'f')), ('pas', ADV), ('vu', ('e', 'o'))], 'c'),
    'remnant': ([('kysset', 'v'), ('har', ('a', 'f')), ('jeg', ('v', 'u')), ("'a", ('u', 'o')), ('ikke', ADV)], 'f'),
}

if __name__ == '__main__':
    out = ['% Written by derivations.py. Do not edit by hand.']
    for name, (words, goal) in FIGURES.items():
        ds = derive(words, goal)
        assert ds, name
        if name == 'remnant':                                      # the one in which jeg 'a is a phrase
            ds = [d for d in ds if "(('v', 'u'), 'jeg'), (('u', 'o'), \"'a\")" in str(d)]
        if name == 'french':                                       # the clitic is not lifted
            ds = [d for d in ds if "('basic', 0, ('e', \"l'\")" in str(d)]
        best = min(ds, key=lambda d: (count(d, lambda t: t[1] > 0), count(d, lambda t: t[0] == 'lift')))
        proof = objects(infer(best))
        assert check(proof), name
        if name == 'remnant':                                      # to save space: v for e -o o
            short = lambda t: 'v' if t == ('e', 'o') else t if isinstance(t, str) else (short(t[0]), short(t[1]))
            walk = lambda d: (short(d[0]), *(walk(x) if isinstance(x, tuple) else x for x in d[1:]))
            proof = walk(proof)
        body = '\n'.join(tree(proof)).replace('A1}', '\\textup{A\\textsubscript{1}}}').replace('A2}', '\\textup{A\\textsubscript{2}}}').replace('V1}', '\\textup{V\\textsubscript{1}}}').replace('V2}', '\\textup{V\\textsubscript{2}}}')
        out.append(f'\\newcommand{{\\deriv{name}}}{{%\n{body}\n\\DisplayProof}}')
        print(name, len(ds))
    for bad in ('jeg har n ikke sett', ):
        w = [('jeg', ('f', 'c')), ('har', ('a', 'f')), ("'n", OBJ), ('ikke', ADV), ('sett', 'v')]
        assert not derive(w, 'c')
    open('derivations.tex', 'w').write('\n'.join(out) + '\n')
