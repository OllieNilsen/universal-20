"""What the web page shows: the derivation of each of the 24 orders with the two rules of the paper (types without direction, see simple.py),
and examples with waiting words (pairs.py). A step is (rule, open needs, left, right); types are written with ⊸."""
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
    s = f'{show(t[0], True)} ⊸ {show(t[1], isinstance(t[1], tuple))}'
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


def tree(d):
    t, x = d
    return [show(t), WORDS[x]] if isinstance(x, int) else [show(t), x[0], x[1], tree(x[2]), tree(x[3])]


def web_rows():
    lifted, number = {r[0]: r[3] for r in table()}, {w: i for i, w in enumerate(WORDS)}
    rows = []
    for order, r in frequencies().items():
        o = tuple(number[w] for w in order.split())
        row = {'order': order, 'languages': int(r['languages']), 'frequency': float(r['adjusted_frequency'])}
        assert bool(derive(o)) == avoids_213(o)
        if derive(o):
            best = simplest(o)
            row['tree'], row['form'] = tree(best), form(best)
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


def build(start, steps, goal=None):
    phrase = (start[1], [], [start[0]])
    rows = [[start[0], '', phrase]]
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
    ('I didn’t see him', ('så', 'v'), [('’n', OBJ, 'basic'), ('ikke', ADV, 'basic'), ('jeg', SUBJ, 'waits')]),
]


def waiting():
    return {'verbs': {n: clusters(n) for n in (2, 3, 4, 5)}, 'topics': [{'gloss': g, **build(start, steps, 'c')} for g, start, steps in TOPICS]}


if __name__ == '__main__':
    def text(t, depth=0):
        if len(t) == 2:
            return f"{'  ' * depth}{t[1]}: {t[0]}"
        return '\n'.join([f"{'  ' * depth}{t[0]}   ({t[1]}{'+' if t[2] else ''})", text(t[3], depth + 1), text(t[4], depth + 1)])
    for r in web_rows():
        print(f"\n{r['order']} ({r['languages']})", 'banned: ' + ' … '.join(r['banned']) if 'banned' in r else f"{r['form']} costs: {', '.join(r['costs']) or 'none'}\n{text(r['tree'], 1)}")
    data = waiting()
    for e in [data['verbs'][3]['11'], *data['topics']]:
        print('\n' + e['order'])
        for s in e['steps']:
            print('  ', ' | '.join(s))
