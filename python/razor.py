"""What does each approach have to assume for the 14 orders? An assumption counts if dropping it changes which orders are derived.
An assumption or a choice is idle if dropping it, or making it the other way, gives the same orders.

python3 razor.py"""
from itertools import permutations

import directions
import rivals
from grammar import WORDS

D, U, A, N = WORDS
NUMBER = dict(zip(WORDS, (1, 2, 3, 4)))
ALL = set(permutations((1, 2, 3, 4)))
CINQUE = directions.orders(4)
num = lambda orders: {tuple(NUMBER[w] for w in o.split()) for o in orders}
every, none, noun = (lambda s: True), (lambda s: False), (lambda s: N in s)


def move(base, left, right):
    """base: the modifiers are merged before, after or on either side of what they modify."""
    trees = {N}
    for m in (A, U, D):
        trees = ({(m, t) for t in trees} if base != 'after' else set()) | ({(t, m) for t in trees} if base != 'before' else set())
        for _ in range(rivals.K):
            trees |= {(s, r) for t in trees for s, r in rivals.cut(t) if left(rivals.words(s))} | {(r, s) for t in trees for s, r in rivals.cut(t) if right(rivals.words(s))}
    return num({' '.join(rivals.words(t)) for t in trees})


def stack(depth=1, inner_first=True):
    """The words are heard one by one and put on a stack. They must leave it innermost first. depth: how far down a word may be taken from."""
    good, goal = set(), (4, 3, 2, 1) if inner_first else (1, 2, 3, 4)
    for o in ALL:
        todo, seen = [(0, (), 0)], set()
        while todo:
            i, st, k = s = todo.pop()
            if s in seen:
                continue
            seen.add(s)
            if k == 4:
                good.add(o)
                break
            if i < 4:
                todo.append((i + 1, st + (o[i],), k))
            for d in range(1, min(depth, len(st)) + 1):
                if st[-d] == goal[k]:
                    todo.append((i, st[:-d] + st[len(st) - d + 1:], k + 1))
    return good


ROWS = [
    ('Cinque 2005', lambda: move('before', noun, none), [
        ('no movement', lambda: move('before', none, none)),
        ('movement also to the right', lambda: move('before', noun, noun)),
        ('what moves need not contain the noun', lambda: move('before', every, none))], [
        ('no fixed base order (= Abels and Neeleman)', lambda: move('either', noun, none))]),
    ('Abels and Neeleman 2012', lambda: move('either', noun, none), [
        ('no movement', lambda: move('either', none, none)),
        ('movement also to the right', lambda: move('either', noun, noun)),
        ('what moves need not contain the noun', lambda: move('either', every, none))], []),
    ('Medeiros 2018', stack, [
        ('no stack: the words are heard innermost first', lambda: {(4, 3, 2, 1)}),
        ('a word may leave from anywhere in the stack', lambda: stack(4)),
        ('the outermost word leaves first', lambda: stack(1, False))], []),
    ('1. Functors follow', lambda: directions.orders(4), [
        ('no lifting', lambda: {(4, 3, 2, 1)}),
        ('no composition', lambda: directions.mixed(4, 'words')),
        ('functors on either side', lambda: directions.orders(4, limit='neither') | directions.orders(4, False, 'neither')),
        ('a lifted phrase takes phrases', lambda: directions.orders(4, limit='neither'))], [
        ('functors precede, limit on modifiers (= 2)', lambda: directions.orders(4, False, 'basic'))]),
    ('2. Functors precede', lambda: directions.orders(4, False, 'basic'), [
        ('no lifting', lambda: {(1, 2, 3, 4)}),
        ('no composition', lambda: directions.mixed(4, 'words')),
        ('functors on either side', lambda: directions.orders(4, limit='neither') | directions.orders(4, False, 'neither')),
        ('a modifier may be a phrase', lambda: directions.orders(4, False, 'neither'))], [
        ('functors follow, limit on lifted phrases (= 1)', lambda: directions.orders(4))]),
    ('3a. Each language chooses', lambda: directions.orders(4) | directions.orders(4, False, 'basic'), [
        ('no lifting', lambda: {(4, 3, 2, 1), (1, 2, 3, 4)}),
        ('no composition', lambda: directions.mixed(4, 'words')),
        ('functors on either side within a language', lambda: directions.orders(4, limit='neither') | directions.orders(4, False, 'neither')),
        ('no limit', lambda: directions.orders(4, limit='neither') | directions.orders(4, False, 'neither')),
        ('the limit does not change with the direction', lambda: directions.orders(4) | directions.orders(4, False))], [
        ('no choice (= 1 or 2)', lambda: directions.orders(4))]),
    ('3b. Each word chooses', lambda: directions.mixed(4, 'follow'), [
        ('all words choose the left', lambda: {(4, 3, 2, 1)}),
        ('no composition', lambda: directions.mixed(4, 'words')),
        ('a phrase of modifiers may precede (= Steedman 2020)', lambda: directions.mixed(4))], []),
]

if __name__ == '__main__':
    for name, f, drops, idle in ROWS:
        assert f() == CINQUE, name
        print(f'{name}: 14 orders, {len(drops)} assumptions')
        for what, g in drops:
            got = g()
            assert got != CINQUE, what
            print(f'    dropped or changed: {what:52} {len(got):3} orders, {len(got & CINQUE):2} of the 14')
        for what, g in idle:
            assert g() == CINQUE, what
            print(f'    idle:               {what}')
