"""Research for the second paper: can a word that lowers, n2 -o n1, be made contradictory? See ARROWS.md, findings 15 and 16.

One atom for each extended projection: n for nouns, v for verbs. Level i of the projection is n under i operators: (n, i), read "n, i steps later".
Interpretation: an atom has a height, 0, 1, 2, ... or INF, the number of stages at which it holds. One step later adds 1. An implication holds if the height of
its argument is at most that of its result. This is the simplest model of the logic with Lob's rule: if A one step later implies A, then A holds.

A lexicon is a list of words argument -> result. All of them have to hold. An atom with height INF holds without any word for it: a noun phrase without a noun.
A lexicon collapses if there is no interpretation in which every atom has a finite height.
('closed', n, i) as an argument: a projection that is finished. It holds only if it holds at every stage, and otherwise its height is 0.

python3 levels.py"""
from itertools import permutations, product

INF = float('inf')


def height(t, heights):
    if t[0] == 'closed':
        return INF if heights[t[1]] == INF else 0
    return heights[t[0]] + t[1]


def collapses(lexicon, most=8):
    """The atoms that hold in every interpretation of the lexicon, so without a word for them."""
    atoms = sorted({t[1] if t[0] == 'closed' else t[0] for w in lexicon.values() for t in w})
    good = [h for h in (dict(zip(atoms, x)) for x in product([*range(most), INF], repeat=len(atoms))) if all(height(a, h) <= height(b, h) for a, b in lexicon.values())]
    return [a for a in atoms if all(h[a] == INF for h in good)]


NOUN = {'A': (('n', 0), ('n', 1)), 'Num': (('n', 1), ('n', 2)), 'Dem': (('n', 2), ('n', 3))}
VERB = {'see': (('n', 3), ('v', 0)), 'have': (('v', 0), ('v', 1)), 'that': (('v', 1), ('v', 2))}
CLOSED = {'see': (('closed', 'n', 3), ('v', 0)), 'claim': (('closed', 'v', 2), ('n', 0))}
LEXICONS = {
    'A, Num, Dem': NOUN,
    'and a second adjective, n0 -> n0': {**NOUN, 'A2': (('n', 0), ('n', 0))},
    'and a numeral that lowers, n2 -> n1': {**NOUN, 'Num2': (('n', 2), ('n', 1))},
    'and a word that lowers by two, n3 -> n1': {**NOUN, 'X': (('n', 3), ('n', 1))},
    'nouns and verbs: see takes a noun phrase, n3 -> v0': {**NOUN, **VERB},
    'and a noun that takes a clause, claim: v2 -> n0': {**NOUN, **VERB, 'claim': (('v', 2), ('n', 0))},
    'the same, if finished projections are closed': {**NOUN, **VERB, **CLOSED},
    'the same, and a numeral that lowers': {**NOUN, **VERB, **CLOSED, 'Num2': (('n', 2), ('n', 1))},
}


def stacks(words, shift, most=4):
    """All ways of putting words on a noun, from the inside out, that end at the top or below it. shift: a word can apply at any later stage as well."""
    out = set()
    for size in range(most + 1):
        for o in product(words, repeat=size):
            at = 0
            for w in o:
                (_, a), (_, b) = words[w]
                if at > a and not shift:
                    break
                at = max(at, a) + b - a
            else:
                out.add(o)
    return out


def meanings(takes, gives, closed=False, stages=4, size=2):
    """What can a word mean that takes a phrase of level takes and gives one of level gives? Returns (number of meanings, how many of them use the argument).
    A phrase of level i is known only from stage i on. Before that, there is nothing to know (None). A meaning is a function for each stage, and what it says at
    a later stage has to agree with what it said before. closed: the argument is finished, and so is known from the start."""
    things = range(size)
    known = lambda level, stage: things if stage >= level else (None,)
    total = used = 0
    options = [[dict(zip(a, x)) for x in product(known(gives, k), repeat=len(a))] for k in range(stages) for a in [known(0 if closed else takes, k)]]
    for f in product(*options):
        earlier = lambda x, level, stage: x if stage >= level else None
        if all(earlier(f[k][x], gives, k - 1) == f[k - 1][earlier(x, 0 if closed else takes, k - 1)] for k in range(1, stages) for x in f[k]):
            total += 1
            used += len(set(f[-1].values())) > 1
    return total, used


if __name__ == '__main__':
    for name, lexicon in LEXICONS.items():
        got = collapses(lexicon)
        print(f'{name}:', f'collapses, {", ".join(got)} without a word for it' if got else 'fine')
    print('Words on a noun, from the inside out, at most four:')
    print('  A, Num, Dem:', sorted(stacks(NOUN, False), key=len))
    low = stacks({**NOUN, 'Num2': (('n', 2), ('n', 1))}, False)
    print('  with a numeral that lowers:', len(low), 'for example', [o for o in sorted(low, key=len) if len(set(o)) < len(o)][:4])
    print('  A, Num, Dem, if words can apply at a later stage:', len(stacks(NOUN, True, 3)), 'of', sum(3 ** k for k in range(4)), '; all orders of the three:', all(o in stacks(NOUN, True, 3) for o in permutations(NOUN)))
    print('Possible meanings of a word, and how many of them depend on what it takes (two different nouns, four stages):')
    for takes, gives, closed in ((0, 1, False), (1, 2, False), (1, 1, False), (0, 2, False), (2, 1, False), (3, 1, False), (3, 0, False), (3, 0, True)):
        print(f'   level {takes} -> level {gives}', '(closed)' if closed else '        ', meanings(takes, gives, closed))
