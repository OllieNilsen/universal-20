"""Research for the second paper: one condition on dependency trees behind Universal 20, waiting words and domains. See ARROWS.md, finding 50, for the proof. This tests it.

A tree is (word, its arguments from first to last). An order can be heard with a tree if, for every word w and each argument of w, all words between w and the last
word of the argument belong to that argument or an earlier one of w. A finished domain also has to be an unbroken string.

python3 one_theorem.py [seconds]"""
import random
import sys
import time
from itertools import permutations

import taken_only
from two_stacks import derives

rest = lambda t: [w for a in t[1] for w in span(a)]
span = lambda t: [t[0], *rest(t)]


def can_be_heard(order, tree, domains=()):
    """The condition. domains: words whose phrases are finished domains."""
    at = {w: i for i, w in enumerate(order)}

    def good(t):
        seen, places = set(), [at[w] for w in span(t)]
        if t[0] in domains and max(places) - min(places) >= len(places):
            return False
        for a in t[1]:
            seen |= set(span(a))
            if any(order[i] not in seen for i in range(at[t[0]] + 1, max(at[w] for w in span(a)))):
                return False
        return all(map(good, t[1]))
    return good(tree)


def random_tree(n):
    """A random tree with the words 0 ... n - 1."""
    below = {i: [] for i in range(n)}
    for i in range(1, n):
        below[random.randrange(i)].append(i)
    build = lambda i: (i, [build(j) for j in random.sample(below[i], len(below[i]))])
    return build(0)


def types(tree, domains=(), marks=()):
    """A type for each word. marks: words without arguments that are functors with a mark, which their mother asks for."""
    out = {}

    def result(w):
        return ('!', (f'x{w}', f'y{w}')) if w in marks else f'a{w}'

    def go(t):
        r = ('[]', result(t[0])) if t[0] in domains else result(t[0])
        for a in reversed(t[1]):
            r = (result(a[0]), r)
            go(a)
        out[t[0]] = r
    go(tree)
    return out


def compare(kind, seconds, seed=0):
    """kind: plain, marks or domains. Trees and orders tried, and how many can be heard."""
    random.seed(seed)
    end, trees, orders, heard = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        n = random.randint(3, 6 if kind != 'domains' else 5)
        tree = random_tree(n)
        leaves = [w for w in range(1, n) if not next(s for s in subtrees(tree) if s[0] == w)[1]]
        domains = random.sample(range(1, n), random.randint(1, 2)) if kind == 'domains' else ()
        marks = [w for w in leaves if random.random() < .5] if kind == 'marks' else ()
        t, all_ = types(tree, domains, marks), list(permutations(range(n)))
        for o in random.sample(all_, min(60, len(all_))):
            words, want = tuple(t[w] for w in o), can_be_heard(o, tree, domains)
            got = [derives(words, 'a0', bag=True, tidy=True)] if kind != 'marks' else [taken_only.derives(words, 'a0', late=True)]
            assert got == [want], (tree, domains, marks, o, got, want)
            orders, heard = orders + 1, heard + want
        trees += 1
    return trees, orders, heard


def subtrees(t):
    return [t] + [s for a in t[1] for s in subtrees(a)]


def chain(n, waits=None):
    """1 > ... > n. If one word waits, the next one takes it as its last argument."""
    tree = (n, [(waits, [])] if waits == n - 1 else [])
    for i in range(n - 1, 0, -1):
        if i != waits:
            tree = (i, [tree] + ([(waits, [])] if i - 1 == waits else []))
    return tree


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for kind in ('plain', 'marks', 'domains'):
        print('%s: %d trees, %d orders, %d of them can be heard. The condition is right each time' % (kind, *compare(kind, seconds)))
    for n in range(3, 8):
        orders = list(permutations(range(1, n + 1)))
        plain = {o for o in orders if can_be_heard(o, chain(n))}
        assert plain == {o for o in orders if taken_only.only_two(o, None)}
        for w in range(1, n):
            assert plain | {o for o in orders if can_be_heard(o, chain(n, w))} == {o for o in orders if taken_only.only_two(o, w)}
        print(n, 'words:', len(plain), 'orders if none waits; if one waits, it is the 2 of every 2-1-3')
