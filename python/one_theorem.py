"""Research for the second paper: one condition on dependency trees behind Universal 20, waiting words and domains. See ARROWS.md, finding 50, for the proof. This tests it.

A tree is (word, its arguments from first to last). An order can be heard with a tree if, for every word w and each argument of w, all words between w and the last
word of the argument belong to that argument or an earlier one of w, and if the argument cannot wait, its last word comes after w. A finished domain also has to be an
unbroken string. What cannot wait is a functor without a mark: a phrase that lacks something, or a word that is asked for by the phrase it would take.

python3 one_theorem.py [seconds]"""
import random
import sys
import time
from itertools import permutations, product

import holmberg_at_once
import taken_only
import who_lacks
from two_stacks import derives

rest = lambda t: [w for a in t[1] for w in span(a)]
span = lambda t: [t[0], *rest(t)]


def can_be_heard(order, tree, domains=(), stuck=()):
    """The condition. domains: words whose phrases are finished domains. stuck: words whose phrases cannot wait."""
    at = {w: i for i, w in enumerate(order)}

    def good(t):
        seen, places = set(), [at[w] for w in span(t)]
        if t[0] in domains and max(places) - min(places) >= len(places):
            return False
        for a in t[1]:
            seen |= set(span(a))
            last = max(at[w] for w in span(a))
            if a[0] in stuck and last < at[t[0]] or any(order[i] not in seen for i in range(at[t[0]] + 1, last)):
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


def types(tree, domains=(), marks=(), stuck=()):
    """A type for each word. marks: words without arguments that are functors with a mark, which their mother asks for. stuck: words whose phrases are functors without a mark."""
    out = {}

    def result(w):
        return ('!', (f'x{w}', f'y{w}')) if w in marks else (f'x{w}', f'y{w}') if w in stuck else f'a{w}'

    def go(t):
        r = ('[]', result(t[0])) if t[0] in domains else result(t[0])
        for a in reversed(t[1]):
            r = (result(a[0]), r)
            go(a)
        out[t[0]] = r
    go(tree)
    return out


def compare(kind, seconds, seed=0):
    """kind: plain, marks, stuck or domains. Trees and orders tried, and how many can be heard."""
    random.seed(seed)
    end, trees, orders, heard = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        n = random.randint(3, 6 if kind != 'domains' else 5)
        tree = random_tree(n)
        leaves = [w for w in range(1, n) if not next(s for s in subtrees(tree) if s[0] == w)[1]]
        domains = random.sample(range(1, n), random.randint(1, 2)) if kind == 'domains' else ()
        marks = [w for w in leaves if random.random() < .5] if kind in ('marks', 'stuck') else ()
        stuck = [w for w in range(1, n) if w not in marks and random.random() < .4] if kind == 'stuck' else ()
        t, all_ = types(tree, domains, marks, stuck), list(permutations(range(n)))
        for o in random.sample(all_, min(60, len(all_))):
            words, want = tuple(t[w] for w in o), can_be_heard(o, tree, domains, stuck)
            got = [derives(words, 'a0', bag=True, tidy=True)] if kind not in ('marks', 'stuck') else [taken_only.derives(words, 'a0', late=True)]
            assert got == [want], (tree, domains, marks, stuck, o, got, want)
            orders, heard = orders + 1, heard + want
        trees += 1
    return trees, orders, heard


def grammar(kinds):
    """The tree and the phrases that cannot wait, when phrase i + 1 is complete, lacks something, or asks for word i. See who_lacks.py."""
    n = len(kinds) + 1
    tree, stuck = (n, []), set()
    for i in range(n - 1, 0, -1):
        if kinds[i - 1] == 'asking':
            tree = (tree[0], tree[1] + [(i, [])])
            stuck.add(i)
        else:
            if kinds[i - 1] == 'lacking':
                stuck.add(tree[0])
            tree = (i, [tree])
    return tree, stuck


def holmberg(adverbs, waits):
    """All orders of adverbs, a verb and an object, for each kind of object. The adverbs are X1 > X2 ..."""
    words = [f'X{i}' for i in range(1, adverbs + 1)] + ['V', 'O']

    def under(tree):
        for x in reversed(words[:-2]):
            tree = (x, [tree])
        return tree
    wants, asks = under(('V', [('O', [])])), under(('O', [('V', [])]))
    kinds = {'complete': [(wants, ())], 'weak': [(wants, 'O')], 'asks': [(asks, () if waits else 'V')]}
    kinds['full'] = kinds['weak'] + kinds['asks']
    return {k: {o for o in permutations(words) if any(can_be_heard(o, t, stuck=s) for t, s in v)} for k, v in kinds.items()}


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
    for kind in ('plain', 'marks', 'stuck', 'domains'):
        print('%s: %d trees, %d orders, %d of them can be heard. The condition is right each time' % (kind, *compare(kind, seconds)))
    for n in range(2, 6):
        for kinds in product(who_lacks.KINDS, repeat=n - 1):
            tree, stuck = grammar(kinds)
            assert {o for o in permutations(range(1, n + 1)) if can_be_heard(o, tree, stuck=stuck)} == holmberg_at_once.orders(who_lacks.grammar(kinds), 'c'), kinds
    for waits in (False, True):
        print('verb', 'can wait:' if waits else 'cannot wait:', {k: sorted(' '.join(o) for o in v) for k, v in holmberg(1, waits).items()})
    for n in range(3, 8):
        orders = list(permutations(range(1, n + 1)))
        plain = {o for o in orders if can_be_heard(o, chain(n))}
        assert plain == {o for o in orders if taken_only.only_two(o, None)}
        for w in range(1, n):
            assert plain | {o for o in orders if can_be_heard(o, chain(n, w))} == {o for o in orders if taken_only.only_two(o, w)}
        print(n, 'words:', len(plain), 'orders if none waits; if one waits, it is the 2 of every 2-1-3')
