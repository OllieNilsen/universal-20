"""How strong are the two rules of simple.py? See FORMAL.md, "Power"."""
from itertools import product

from simple import parse

V0 = 'v'
LEX = {'V0': 'v', 'Va': ('v', ('a', 'v')), 'V#': ('v', ('#', 'v')), 'Aa': 'a', 'A#': '#'}


def accepts(words):
    lex = {(i, w): LEX[w] for i, w in enumerate(words)}
    return any(t == 'v' for t, _ in parse(list(lex), lex))


def candidate(counts):
    """A# Aa^n0 (V# A# (Va Aa)^ni)... V# Va^nk V0. The first and the last block, and one block for each turn of the queue."""
    first, *turns, last = counts
    return ['A#'] + ['Aa'] * first + sum((['V#', 'A#'] + ['Va', 'Aa'] * n for n in turns), []) + ['V#'] + ['Va'] * last + ['V0']


def queue(words):
    """The same language by a queue, read from the right: a verb joins at the back, an argument is served at the front."""
    q = []
    for w in reversed(words[:-1]):
        if w[0] == 'V':
            q.append(w[1])
        elif not q or q.pop(0) != w[1]:
            return False
    return not q and words[-1] == 'V0'


if __name__ == '__main__':
    for length in range(1, 8):
        agree = all(accepts(list(w) + ['V0']) == queue(list(w) + ['V0']) for w in product(['Va', 'V#', 'Aa', 'A#'], repeat=length)) if length < 6 else None
        if agree is not None:
            print('all strings of', length, 'words before V0: grammar = queue:', agree)
    for blocks in (2, 3, 4):
        print(blocks, 'blocks, accepted sizes:', [c for c in product(range(3), repeat=blocks) if accepts(candidate(c))])
