"""Research for the second paper: arguments, and the boundary of an extended projection. See ARROWS.md, finding 24.

It is stipulated which types are arguments (ARGUMENTS). An extended projection ends where one of them is reached. Everything else refers to this list:
  a word that wants an argument cannot predict it (it is positive, in the terms of finding 9). A word that wants anything else can;
  an argument can be lifted, and take the word that wants it;
  an argument is closed: what was taken across a goal cannot be part of it, unless that goal has been met.

python3 complete.py"""
from itertools import permutations, product

from incremental import fits
from polarity import BOX, step
from polarity import orders as before


ARGUMENTS = 'akd'                                                                              # first letters. a: names; k: finite clauses; d: noun phrases with a determiner


def argument(t, arguments):
    """An argument, as it is or lifted."""
    x = t if isinstance(t, str) else t[0][0] if isinstance(t[0], tuple) else ''
    return isinstance(x, str) and x[:1] != '' and x[0] in arguments


def goals(s):
    return sum(i[0] == 'g' for i in s)


def arrive(t, base, s, arguments):
    """As in polarity.py, but base says from how far back the words of this phrase come: the number of goals that were there before the first of them.
    An argument is finished only if there are no other goals now. Items: ('f', type, base) found; ('g', wanted, given, base) goal."""
    if argument(t, arguments) and base < goals(s):
        return
    yield s + (('f', t, base),)
    if s and s[-1][0] == 'g' and s[-1][2] is not None and fits(t, s[-1][1]):
        yield from arrive(s[-1][2], min(base, s[-1][3]), s[:-1], arguments)
    if not isinstance(t, tuple):
        return
    x, y = t
    i = next((i for i in range(len(s) - 1, -1, -1) if s[i][0] == 'f'), None)                  # what was found last, also past goals
    if i is not None and fits(s[i][1], x):
        yield from arrive(y, min(base, s[i][2]), s[:i] + s[i + 1:], arguments)
    if isinstance(x, str) and x[0] not in arguments:
        yield s + (('g', x, y, base),)


def orders(lexicon, goal, closing=True, arguments=ARGUMENTS):
    """closing=False: the grammar of polarity.py, where arguments are not closed."""
    if not closing or any(isinstance(t, tuple) and t[0][0] == BOX for t in lexicon.values()):
        return before(lexicon, goal, negative=''.join(c for c in 'abcdefghijklmnopqrstuvwxyz' if c not in arguments))
    out = set()
    for o in permutations(lexicon):
        states = {(('g', goal, None, 0),)}
        for w in o:
            states = {n for s in states for n in arrive(lexicon[w], goals(s), s, arguments)}
        if any(len(s) == 2 and s[1][0] == 'f' and fits(s[1][1], goal) for s in states):
            out.add(o)
    return out


def under(kind, closing=True):
    """X think that V. X belongs to the higher clause. {order} for each way to treat the lower clause."""
    out = set()
    think, fins = {'description': (('c', 'l0'), [('m0', 'c')]), 'box': (((BOX, 'c'), 'l0'), [('m0', 'c')]),
                   'argument': (('k', 'l0'), [('m0', 'k'), ('m0', (('k', 'l0'), 'l0'))])}[kind]
    for fin in fins:
        out |= orders({'X': step(1), 'think': think, 'C': fin, 'V': 'm0'}, 'l1', closing)
    return out


def nested(n, complete, closing=True, adverb=False):
    """n verbs, each with an argument, each under the one before. complete: clauses are arguments. As clusters() in incremental.py."""
    arguments = ARGUMENTS if complete else 'a'                                                 # the same words: only the list differs
    out = set()
    gives = lambda i: f'k{i}'                                         # i: 1 is the highest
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
            out |= orders({**args, **verbs, 'X': ('l8', 'l9')}, 'l9', closing, arguments)
        else:
            out |= orders({**args, **verbs}, gives(1), closing, arguments)
    return out


def noun_phrase(is_argument, closing=True, adjective=False):
    """X (an adverb), V, and an object: Dem (A) N."""
    out = set()
    top = 'n1' if adjective else 'n0'
    for dem in [(top, 'd'), (top, (('d', 'l0'), 'l0'))][:1 + is_argument]:
        out |= orders({'X': step(1), 'V': ('d', 'l0'), 'Dem': dem, 'N': 'n0', **({'A': ('n0', 'n1')} if adjective else {})}, 'l1', closing, ARGUMENTS if is_argument else 'ak')
    return out


def apart(o):
    """Is the object not in one piece?"""
    at = [o.index(w) for w in ('Dem', 'A', 'N') if w in o]
    return max(at) - min(at) + 1 != len(at)


def split(o, n):
    """Is there a lower clause with a word of a higher one inside it?"""
    for i in range(2, n + 1):
        at = [o.index(f'{x}{j}') for j in range(i, n + 1) for x in 'AV']
        if max(at) - min(at) + 1 != len(at):
            return True
    return False


if __name__ == '__main__':
    print('X think that V:')
    for kind, closing in (('description', False), ('box', False), ('argument', False), ('argument', True)):
        got = under(kind, closing)
        print(f'  {kind}{", and closed" if closing else ""}:', len(got), 'orders; lower clause split in', sorted(' '.join(o) for o in got if abs(o.index('C') - o.index('V')) > 1))
    print('Verbs with arguments, the lower ones not arguments, arguments, arguments and closed: (orders, how many are split)')
    for n, adverb in ((2, False), (3, False), (2, True)):
        got = [nested(n, *c, adverb) for c in ((False, False), (True, False), (True, True))]
        print(f'  {n} verbs{", and an adverb with the highest" if adverb else ""}:', [(len(g), sum(split(o, n) for o in g)) for g in got])
        if adverb:
            print('   ', sorted(' '.join(o) for o in got[1] - got[2]))
        assert nested(n, False, True, adverb) == got[0]                                        # the condition changes nothing if they are not arguments
    levels = [len(orders({4: 'l0', **{4 - i: step(i) for i in (1, 2, 3)}}, 'l3', c)) for c in (False, True)]
    print('Noun phrases of four words, without and with the condition:', levels)
    print('An adverb, a verb, and an object with a demonstrative (and an adjective): (orders, how many have the object in pieces)')
    for a in (False, True):
        print('   not an argument, an argument, an argument and closed:', [(len(g), sum(map(apart, g))) for g in (noun_phrase(False, False, a), noun_phrase(True, False, a), noun_phrase(True, True, a))])
