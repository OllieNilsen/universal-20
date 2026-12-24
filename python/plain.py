"""What follows from plain lifting, and what needs a limit on it? Each generalization is tested with the same small parser under several limits.

  plain    functors follow, LIFT and COMP. A phrase, or an argument, can be lifted over anything that wants it
  word     and what a lifted phrase takes is a single word                             (one half of One step)
  level    and what a lifted phrase takes wants a level, so an argument is not lifted  (the other half)
  both     One step
  comp     One step, and a simple argument is only passed on by something that wants a level. ('in order' in typed_clauses.py)
           The stronger statement, that only what wants a level passes anything on, is wrong: a lifted object has to pass on the verb in ikke Jens 'a

Types are (x, y) for x -o y. l0 < l1 < ... are levels: the verb phrase with its objects, and what modifiers add. e1, e2 are simple arguments, e1 wanted first.
A lifted object is lifted in the lexicon, (e -o t) -o t. Nothing waits, except where a verb is said to: then it is put in front at the end.
This parser is independent of typed_clauses.py and romance.py, whose conditions for Norwegian and Romance are not used here.

python3 plain.py"""
from functools import cache
from itertools import permutations

from simple import tails, wants

LIMITS = {'plain': (), 'word': ('word',), 'level': ('level',), 'both': ('word', 'level'), 'comp': ('word', 'level', 'comp')}
level = lambda t: isinstance(t, str) and t[0] == 'l'


def fits(have, want):
    if isinstance(have, tuple) and isinstance(want, tuple):
        return have[0] == want[0] and fits(have[1], want[1])
    return have == want or level(have) and level(want) and int(have[1:]) <= int(want[1:])


def parse(types, goal, on):
    """types: a tuple of tuples of types, one for each word in order. Is the whole a goal?"""
    n = len(types)
    skips = lambda s, x: 'comp' in on and not level(x) and any(a[0] == 'e' for a in s)            # a simple argument is passed on by what wants no level

    @cache
    def build(i, j):
        if j - i == 1:
            return frozenset(types[i])
        out = set()
        for k in range(i + 1, j):
            for left in build(i, k):
                for right in build(k, j):
                    if isinstance(right, tuple):                                                 # argument, then functor
                        out |= {wants(s, right[1]) for s, x in tails(left) if fits(x, right[0]) and not skips(s, right[0])}
                    if isinstance(left, tuple) and ('word' not in on or k == i + 1) and ('level' not in on or level(left[0])):
                        out |= {wants(s, left[1]) for s, x in tails(right) if fits(x, left[0]) and not skips(s, left[0])}      # lifted
        return frozenset(out)
    return any(fits(t, goal) for t in build(0, n))


def orders(lexicon, goal, on, waits=None):
    """All orders of the words of the lexicon {word: [types]}. A word that waits is put in front, wherever it combines."""
    good = {o for o in permutations(lexicon) if parse(tuple(tuple(lexicon[w]) for w in o), goal, on)}
    return {(waits, *(w for w in o if w != waits)) for o in good} if waits else good


def modifiers(n):
    return {str(n - 1 - i): [(f'l{i}', f'l{i + 1}')] for i in range(n - 1)} | {str(n): ['l0']}       # 1 is the outermost, n the innermost


def objects(lifted, adverbs=0):
    """V, its objects (lifted: a bool for each, the one that is wanted first comes first), and adverbs X, Y."""
    es = [f'e{i + 1}' for i in range(len(lifted))]
    end = [wants(tuple(es[i:]), 'l0') for i in range(len(es) + 1)]
    lex = {'V': [end[0]]} | {x: [(f'l{i}', f'l{i + 1}')] for i, x in enumerate('XY'[:adverbs])}
    for i, (e, up) in enumerate(zip(es, lifted)):
        rests = {wants(s, 'l0') for k in range(len(es) - i) for s in [tuple(es[i + 1:i + 1 + k])]} | {end[i + 1]}
        lex[f'O{i + 1}'] = [((e, r), r) for r in sorted(rests, key=str)] if up else [e]
    return lex


text = lambda os: ', '.join(sorted(' '.join(o) for o in os)) or 'none'


def facts(on):
    """{generalization: (does it hold, what was found)}"""
    out = {}
    three, four = orders(modifiers(3), 'l2', on), orders(modifiers(4), 'l3', on)
    out['Universal 20: 14 of 24 orders'] = len(four) == 14, f'{len(four)}'
    out['Verb clusters: no 2-1-3, 5 of 6 orders'] = ('2', '1', '3') not in three, f'{len(three)}'
    one = orders(objects([True], 1), 'l1', on)
    out["Holmberg's Generalization: no O X V"] = ('O1', 'X', 'V') not in one, text(one)
    out['A lifted object follows the verb'] = orders(objects([True]), 'l0', on) == {('V', 'O1')}, text(orders(objects([True]), 'l0', on))
    out['A clitic (simple type) precedes the verb'] = orders(objects([False]), 'l0', on) == {('O1', 'V')}, text(orders(objects([False]), 'l0', on))
    climb = orders(objects([False], 1), 'l1', on)
    out['Climbing: O X V with a clitic is derived'] = ('O1', 'X', 'V') in climb, text(climb)
    two = orders(objects([False, False]), 'l0', on)
    out['Two clitics have one order before the verb'] = len({o for o in two if o[2] == 'V'}) == 1, text(two)
    wait = orders(objects([False, False]), 'l0', on, 'V')
    out['Two clitics have the same order after a waiting verb'] = wait == {('V', 'O2', 'O1')}, text(wait)
    full = orders(objects([True, True]), 'l0', on)
    out['Two lifted objects have one order'] = full == {('V', 'O1', 'O2')}, text(full)
    split = orders(objects([True, True], 1), 'l1', on)
    out['Lifted objects keep their order around an adverb'] = not any(o.index('O2') < o.index('O1') for o in split), text(o for o in split if o.index('O2') < o.index('O1'))
    return out


if __name__ == '__main__':
    got = {name: facts(on) for name, on in LIMITS.items()}
    print(f'{"":54}' + ''.join(f'{x:8}' for x in LIMITS))
    for g in got['plain']:
        print(f'{g:54}' + ''.join(f'{"yes" if got[x][g][0] else "-":8}' for x in LIMITS))
    for x in LIMITS:
        print('\n' + x)
        for g, (_, found) in got[x].items():
            print(f'  {g}: {found}')
