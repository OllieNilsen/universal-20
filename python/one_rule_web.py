"""What the web page shows: the derivation of each of the 24 orders with the two rules of the paper (types without direction, see simple.py),
and examples with waiting words (pairs.py). derive() gives steps (rule, open needs, left, right). infer() turns them into single inferences: elim, lift and comp."""
from itertools import combinations, product

from derivations import frequencies
from one_rule_costs import WORDS, costs, table
from open_lifting import avoids_213
from pairs import CHAIN, fits
from simple import tails, wants

SUB = '₀₁₂₃₄₅'
TYPES = {1: ('n2', 'n3'), 2: ('n1', 'n2'), 3: ('n0', 'n1'), 4: 'n0'}                 # Dem, Num, A, N


def show(t, inner=False):
    if isinstance(t, str):
        return t[0] + ''.join(SUB[int(c)] for c in t[1:])
    s = f'{show(t[0], True)} ⊸ {show(t[1])}'
    return f'({s})' if inner else s


def derive(words):
    """Every derivation of the string: (type, word) or (type, (rule, open needs, left, right))."""
    n, basic = len(words), set(TYPES.values())
    chart = {(i, i + 1): [(TYPES[w], w)] for i, w in enumerate(words)}
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = []
            for k in range(i + 1, i + size):
                for left, right in product(chart[i, k], chart[k, i + size]):
                    if isinstance(right[0], tuple):
                        cell += [(wants(s, right[0][1]), ('basic', len(s), left, right)) for s, x in tails(left[0]) if x == right[0][0]]
                    if isinstance(left[0], tuple) and left[0] in basic:
                        cell += [(wants(s, left[0][1]), ('lifted', len(s), left, right)) for s, x in tails(right[0]) if x == left[0][0]]
    return [d for d in chart[0, n] if d[0] == 'n3']


def nodes(d):
    return [] if isinstance(d[1], int) else [d[1]] + nodes(d[1][2]) + nodes(d[1][3])


def simplest(o):
    """The derivation shown: fewest steps with an open need, then fewest lifts."""
    return min(derive(o), key=lambda d: (sum(s > 0 for _, s, _, _ in nodes(d)), sum(r == 'lifted' for r, *_ in nodes(d))))


def form(d):
    """How each modifier is placed: it follows, or a lifted phrase takes it, perhaps past an open need."""
    out = {w: 'follows' for w in (1, 2, 3)}
    for rule, open_needs, left, _ in nodes(d):
        if rule == 'lifted':
            out[left[1]] = 'open' if open_needs else 'first'
    return [out[w] for w in (1, 2, 3)]


def run(d):
    """A word lifted straight from the lexicon: (word, the words it takes one after the other), or None."""
    x = d[1]
    if isinstance(x, int):
        return x, []
    if x[0] == 'lifted' and (r := run(x[3])):
        return r[0], r[1] + [x[2]]
    return None


def infer(d):
    """The same derivation in single inferences: (type, word), (type, 'lift' or 'comp', premise) or (type, 'elim', argument, function).
    A word that is lifted has its lifted type from the lexicon. A phrase is lifted by an inference.
    elim: x and x -o y => y, argument first.   comp: x -o y => (s -o x) -o (s -o y).   lift: s -> x => (x -o y) -o (s -> y)."""
    t, x = d
    if isinstance(x, int):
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


def below(have, want):
    """A lower level can stand where a higher one is wanted, also as a result."""
    if isinstance(have, str) and isinstance(want, str):
        return have[0] == want[0] and have[1:] <= want[1:]
    return isinstance(have, tuple) and isinstance(want, tuple) and have[0] == want[0] and below(have[1], want[1])


def valid(d):
    """Is every line an instance of its rule, and every type of a word its simple type or a lifted one?"""
    if len(d) == 2:
        t = d[0]
        while t != TYPES[d[1]] and isinstance(t, tuple) and t[0] in TYPES.values() and isinstance(t[0], tuple):
            t = t[1]
        s = TYPES[d[1]][0] if isinstance(TYPES[d[1]], tuple) else None
        return t == TYPES[d[1]] or (isinstance(t, str) if s is None else isinstance(t, tuple) and t[0] == s)
    t, rule = d[:2]
    if rule == 'elim':
        good = below(d[2][0], d[3][0][0]) and d[3][0][1] == t
    elif rule == 'lift':
        good = any(below(x, t[0][0]) and wants(s, t[0][1]) == t[1] for s, x in tails(d[2][0]))
    else:
        good = t[0][0] == t[1][0] and d[2][0] == (t[0][1], t[1][1])
    return good and all(map(valid, d[2:]))


def tree(d):
    if len(d) == 2:
        return [show(d[0]), WORDS[d[1]], d[0] != TYPES[d[1]]]
    return [show(d[0]), d[1], *map(tree, d[2:])]


def web_rows():
    lifted, number = {r[0]: r[3] for r in table()}, {w: i for i, w in enumerate(WORDS)}
    rows = []
    for order, r in frequencies().items():
        o = tuple(number[w] for w in order.split())
        row = {'order': order, 'languages': int(r['languages']), 'frequency': float(r['adjusted_frequency'])}
        assert bool(derive(o)) == avoids_213(o)
        if derive(o):
            best = simplest(o)
            row['tree'], row['form'] = tree(infer(best)), form(best)
            row['costs'] = [c for c, on in zip(('stopping', 'lifting past an open need'), costs(lifted[order])) if on]
        else:
            row['banned'] = next([WORDS[w] for w in t] for t in combinations(o, 3) if t[1] < t[0] < t[2])
        rows.append(row)
    return rows


# Waiting. A phrase is (type, waiting part, main part), built one word at a time.
def step(phrase, word, t, how):
    """how: 'basic' (the word follows), 'lifted' (the phrase is lifted and takes it), 'waits' (it combines by the basic rule, but waits)."""
    pt, w, m = phrase
    if isinstance(pt, tuple) and pt[0] == t:                                          # the word is the argument, so it comes first
        assert how == 'waits'
        return pt[1], [word] + w, m
    assert isinstance(t, tuple) and (pt == t[0] or fits(pt, t[0], CHAIN)), (phrase, t)
    return (t[1], w + [word], m) if how == 'waits' else (t[1], w, m + [word] if how == 'basic' else [word] + m)


def build(start, steps, goal=None, waits=False):
    phrase = (start[1], [start[0]], []) if waits else (start[1], [], [start[0]])
    rows = [[start[0], 'first' if waits else '', phrase]]
    for word, t, how in steps:
        phrase = step(phrase, word, t, how)
        rows.append([word, how, phrase])
    phrase = (goal or phrase[0], [], phrase[1] + phrase[2])
    rows.append(['', 'land', phrase])
    return {'order': ' '.join(phrase[2]), 'steps': [[word, how, show(t), ' '.join(w), ' '.join(m)] for word, how, (t, w, m) in rows]}


def clusters(n):
    """n verbs with their arguments. Key: for V(n-1) ... V1, 1 if the phrase is lifted to take the verb."""
    out = {}
    for choice in product((0, 1), repeat=n - 1):
        steps = [(f'A{n}', f'a{n}', 'waits')]
        for i, lift in zip(range(n - 1, 0, -1), choice):
            steps += [(f'V{i}', (f'v{i + 1}', (f'a{i}', f'v{i}')), 'lifted' if lift else 'basic'), (f'A{i}', f'a{i}', 'waits')]
        out[''.join(map(str, choice))] = build((f'V{n}', (f'a{n}', f'v{n}')), steps)
    return out


OBJ, ADV, SUBJ, FIN = ('v', 'o'), ('o', 'a'), ('a', 's'), ('s', 'f')
TOPICS = [
    ('Ola, I haven’t seen', ('sett', 'v'), [('Ola', OBJ, 'waits'), ('ikke', ADV, 'lifted'), ('jeg', SUBJ, 'lifted'), ('har', FIN, 'lifted')]),
    ('I haven’t seen Ola', ('sett', 'v'), [('Ola', OBJ, 'basic'), ('ikke', ADV, 'lifted'), ('jeg', SUBJ, 'waits'), ('har', FIN, 'lifted')]),
    ('I haven’t seen Ola, with negation first', ('sett', 'v'), [('Ola', OBJ, 'basic'), ('ikke', ADV, 'waits'), ('jeg', SUBJ, 'lifted'), ('har', FIN, 'lifted')]),
    ('Kissed her, I haven’t', ('kysset', 'v'), [('henne', OBJ, 'basic'), ('ikke', ADV, 'basic'), ('jeg', SUBJ, 'lifted'), ('har', FIN, 'lifted')]),
    ('I didn’t see him', ('så', 'v'), [('’n', OBJ, 'basic'), ('ikke', ADV, 'basic'), ('jeg', SUBJ, 'waits')]),
]


def waiting():
    return {'verbs': {n: clusters(n) for n in (2, 3, 4, 5)}, 'topics': [{'gloss': g, **build(start, steps, 'c', start[0] == 'kysset')} for g, start, steps in TOPICS]}


if __name__ == '__main__':
    def text(t, depth=0):
        if t[1] in WORDS:
            return f"{'  ' * depth}{t[1]}: {t[0]}{' (lifted in the lexicon)' * t[2]}"
        return '\n'.join([f"{'  ' * depth}{t[0]}   ({t[1]})", *(text(x, depth + 1) for x in t[2:])])
    for r in web_rows():
        print(f"\n{r['order']} ({r['languages']})", 'banned: ' + ' … '.join(r['banned']) if 'banned' in r else f"{r['form']} costs: {', '.join(r['costs']) or 'none'}\n{text(r['tree'], 1)}")
    data = waiting()
    for e in [data['verbs'][3]['11'], *data['topics']]:
        print('\n' + e['order'])
        for s in e['steps']:
            print('  ', ' | '.join(s))
