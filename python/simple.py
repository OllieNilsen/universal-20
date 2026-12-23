"""The simplest version so far (FORMAL.md). Types are closed under linear implication: (x, y) wants x and gives y.
s -> x is a phrase of type x with a list s of needs still open (s may be empty). Two rules, both function composition:

    basic    G: s -> x,  F: (x, y)   =>  "G F": s -> y
    lifted   M: (x, y),  G: s -> x   =>  "M G": s -> y      where M has the type of a word

free=True drops the last condition."""
from itertools import permutations

from open_lifting import avoids_213


def tails(t):
    """Every way to read t as s -> x."""
    s = ()
    while True:
        yield s, t
        if isinstance(t, str):
            return
        s, t = s + (t[0],), t[1]


def wants(s, y):
    for x in reversed(s):
        y = (x, y)
    return y


def parse(words, lexicon, free=False):
    """{type: {meaning}} for the whole string. Meanings are (function, arguments so far) trees, as text with numbered gaps."""
    n = len(words)
    basic = set(lexicon.values())
    chart = {(i, i + 1): {(lexicon[w], w)} for i, w in enumerate(words)}

    def join(f, g):                                     # f: (term, (x, y)); g: (term, s -> x). Meaning: \s. f (g s)
        (ft, fm), (gt, gm) = f, g
        for s, x in tails(gt):
            if not isinstance(ft, str) and x == ft[0]:
                yield wants(s, ft[1]), ('B', len(s), fm, gm)
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = set()
            for j in range(i + 1, i + size):
                for left in chart[i, j]:
                    for right in chart[j, i + size]:
                        cell |= set(join(right, left))
                        if free or left[0] in basic:
                            cell |= set(join(left, right))
    return chart[0, n]


def value(m, args=()):
    """Normal form: the word with all its arguments."""
    if isinstance(m, str):
        return f"{m}({', '.join(args)})" if args else m
    _, k, f, g = m
    return value(f, (value(g, args[:k]),) + tuple(args[k:]))


def orders(lexicon, goal, meaning=None, **options):
    out = set()
    for o in permutations(lexicon):
        done = {value(m) for t, m in parse(o, lexicon, **options) if t == goal}
        assert not done or meaning is None or done == {meaning}, (o, done)
        if done:
            out.add(o)
    return out


def noun_phrase(n):
    return {**{str(w): (f'n{n - w - 1}', f'n{n - w}') for w in range(1, n)}, str(n): 'n0'}


def series(pairs):
    """Verb i wants the verb phrase below it, then its own argument."""
    lex = {f'A{i}': f'a{i}' for i in range(1, pairs + 1)}
    lex |= {f'V{i}': (f'v{i + 1}', (f'a{i}', f'v{i}')) for i in range(1, pairs)}
    return lex | {f'V{pairs}': (f'a{pairs}', f'v{pairs}')}


if __name__ == '__main__':
    for n in (3, 4, 5, 6):
        want = {tuple(map(str, o)) for o in permutations(range(1, n + 1)) if avoids_213(o)}
        print(n, 'words:', len(orders(noun_phrase(n), f'n{n - 1}')), 'orders, No 213:', orders(noun_phrase(n), f'n{n - 1}') == want,
              '| free:', len(orders(noun_phrase(n), f'n{n - 1}', free=True)) if n < 6 else '')
    for free in (False, True):
        for pairs in (2, 3):
            got = orders(series(pairs), 'v1', free=free)
            print(f'\n{pairs} verbs with arguments, free={free}: {len(got)} orders')
            if len(got) < 40:
                print('  ' + '\n  '.join(' '.join(o) for o in sorted(got)))
            for name, a, v in (('straight', 1, 1), ('inverse', -1, -1), ('nested', 1, -1)):
                A, V = [f'A{i}' for i in range(1, pairs + 1)][::a], [f'V{i}' for i in range(1, pairs + 1)][::v]
                print(f'  {name}: A first {tuple(A + V) in got}, V first {tuple(V + A) in got}')
    straight = parse('A1 A2 A3 A4 V1 V2 V3 V4'.split(), series(4))
    print('\nfour pairs, straight:', {value(m) for t, m in straight if t == 'v1'}, '| inverse:', [x for x in ('A4 A3 A2 A1 V4 V3 V2 V1', 'V4 V3 V2 V1 A4 A3 A2 A1') if any(t == 'v1' for t, _ in parse(x.split(), series(4)))])
    print('\nLong distance')
    LONG = dict(kysset='v', henne=('v', 'o'), har=('o', 'f'), han=('f', 's'), at=('s', 'c'), ikke=('c', 'a'), jeg=('a', 't'), tror=('t', 'm'))
    print(' ', {value(m) for t, m in parse('kysset tror jeg ikke at han har henne'.split(), LONG) if t == 'm'})
    print('  object as a need of the verb:', sorted(' '.join(o) for o in orders({'O': 'o', 'neg': ('v', 'a'), 'V': ('o', 'v')}, 'a')))
    print('  object as a modifier:        ', sorted(' '.join(o) for o in orders({'O': ('v', 'o'), 'neg': ('o', 'a'), 'V': 'v'}, 'a')))
    TOPIC = dict(Ola='o', sett=('o', 'v'), ikke=('v', 'a'), jeg=('a', 's'), har=('s', 'c'))
    print('  *Jeg har n ikke sett, with n a need of the verb:', {value(m) for t, m in parse('jeg har n ikke sett'.split(), dict(n='o', sett=('o', 'v'), ikke=('v', 'a'), har=('a', 'f'), jeg=('f', 'c'))) if t == 'c'})
    print('  Ola har jeg ikke sett:', {value(m) for t, m in parse('Ola har jeg ikke sett'.split(), TOPIC) if t == 'c'})
