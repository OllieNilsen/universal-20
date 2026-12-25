"""Research for the second paper: what is a complete projection? See ARROWS.md, finding 24.

Proposal: a projection is complete when it no longer describes, but gives a thing (a demonstrative, a name) or a claim (a finite clause).
For the grammar of finding 9, this decides the polarity: a description (level) is negative, and can be predicted; what is complete is positive, and cannot.
A complete phrase is used like an object: it is found by its verb, or it takes its verb (lifted). No box, and no rule about clauses.

python3 complete.py"""
from itertools import permutations, product

from incremental import fits
from polarity import BOX, step
from polarity import orders as before


def complete(t):
    """k: a thing or a claim. Lifted, it takes the word that wants it."""
    return t[0] == 'k' if isinstance(t, str) else isinstance(t[0], tuple) and isinstance(t[0][0], str) and t[0][0][0] == 'k'


def arrive(t, over, s):
    """As in polarity.py, but over counts the goals that something in this phrase was taken across, and that are still open.
    A phrase cannot be completed as long as there are any. Items: ('f', type, over) found; ('g', wanted, given, over) goal."""
    if complete(t) and over:
        return
    yield s + (('f', t, over),)
    if s and s[-1][0] == 'g' and s[-1][2] is not None and fits(t, s[-1][1]):
        yield from arrive(s[-1][2], max(over - 1, 0) + s[-1][3], s[:-1])
    if not isinstance(t, tuple):
        return
    x, y = t
    past = 0
    for i in range(len(s) - 1, -1, -1):
        if s[i][0] == 'f':
            if fits(s[i][1], x):
                yield from arrive(y, max(over, s[i][2], past), s[:i] + s[i + 1:])
            break
        past += 1
    if isinstance(x, str) and x[0] in 'lcm':
        yield s + (('g', x, y, over),)


def orders(lexicon, goal, closing=True, **k):
    """closing=False: the grammar of polarity.py, without the condition on completing."""
    if not closing or any(isinstance(t, tuple) and t[0][0] == BOX for t in lexicon.values()):
        return before(lexicon, goal, **{'negative': 'lcm', **k})
    out = set()
    for o in permutations(lexicon):
        states = {(('g', goal, None, 0),)}
        for w in o:
            states = {n for s in states for n in arrive(lexicon[w], 0, s)}
        if any(len(s) == 2 and s[1][0] == 'f' and fits(s[1][1], goal) for s in states):
            out.add(o)
    return out


def under(kind, closing=True):
    """X think that V. X belongs to the higher clause. {order} for each way to treat the lower clause."""
    out = set()
    think, fins = {'description': (('c', 'l0'), [('m0', 'c')]), 'box': (((BOX, 'c'), 'l0'), [('m0', 'c')]),
                   'complete': (('k', 'l0'), [('m0', 'k'), ('m0', (('k', 'l0'), 'l0'))])}[kind]
    for fin in fins:
        out |= orders({'X': step(1), 'think': think, 'C': fin, 'V': 'm0'}, 'l1', closing)
    return out


def nested(n, complete, closing=True, adverb=False):
    """n verbs, each with an argument, each under the one before. If complete, the lower ones are clauses of their own. As clusters() in incremental.py."""
    out = set()
    gives = lambda i: f'{"k" if complete else "l"}{i}'                                         # i: 1 is the highest
    args = {f'A{i}': f'a{i}' for i in range(1, n + 1)}
    for lifted in product((False, True), repeat=n - 1) if complete else [(False,) * (n - 1)]:
        up = lambda i: ((gives(i), rest_of[i - 1]), rest_of[i - 1]) if i > 1 and lifted[i - 2] else gives(i)
        rest_of = {}
        for i in range(1, n):
            rest_of[i] = (f'a{i}', up(i))
        verbs = {f'V{i}': (gives(i + 1), rest_of[i]) if i < n else (f'a{i}', up(i)) for i in range(1, n + 1)}
        if adverb:                                                                             # X modifies the highest clause
            top = verbs['V1']
            verbs['V1'] = (top[0], ('a1', 'l8'))
            out |= orders({**args, **verbs, 'X': ('l8', 'l9')}, 'l9', closing)
        else:
            out |= orders({**args, **verbs}, gives(1), closing)
    return out


def split(o, n):
    """Is there a lower clause with a word of a higher one inside it?"""
    for i in range(2, n + 1):
        at = [o.index(f'{x}{j}') for j in range(i, n + 1) for x in 'AV']
        if max(at) - min(at) + 1 != len(at):
            return True
    return False


if __name__ == '__main__':
    print('X think that V:')
    for kind, closing in (('description', False), ('box', False), ('complete', False), ('complete', True)):
        got = under(kind, closing)
        print(f'  {kind}{", and closed" if closing else ""}:', len(got), 'orders; lower clause split in', sorted(' '.join(o) for o in got if abs(o.index('C') - o.index('V')) > 1))
    print('Verbs with arguments, the lower ones incomplete, complete, complete and closed: (orders, how many are split)')
    for n, adverb in ((2, False), (3, False), (2, True)):
        got = [nested(n, *c, adverb) for c in ((False, False), (True, False), (True, True))]
        print(f'  {n} verbs{", and an adverb with the highest" if adverb else ""}:', [(len(g), sum(split(o, n) for o in g)) for g in got])
        if adverb:
            print('   ', sorted(' '.join(o) for o in got[1] - got[2]))
        assert nested(n, False, True, adverb) == got[0]                                        # the condition changes nothing for descriptions
    levels = [len(orders({4: 'l0', **{4 - i: step(i) for i in (1, 2, 3)}}, 'l3', c)) for c in (False, True)]
    print('Noun phrases of four words, without and with the condition:', levels)
