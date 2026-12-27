"""Research for the second paper: what the stricter rule for marked functors does to the results of the formal paper. See ARROWS.md, finding 57.

STRICT     a functor with a mark, F!, is not kept. If it does not ask, the next word has to take it:  D ; [F!] (F! -o C), W |- B   if   D ; [C] W |- B
LIFTED     there is no mark and no rule for it. The verb also has the type (v -o C) -o C, where v is an atom that no word gives. So it asks for the phrase that takes it
The first is tested against the main theorem with one more condition, and against cut. The second needs neither, since it is a lexicon for the system without marks.
ROMANCE, NORWEGIAN     the lexicons of climbing.py and next_word.py, with every mark replaced in this way

python3 strict_waiting.py [seconds]"""
import random
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

import climbing
import next_word
import taken_only
from at_once import functor, marked
from one_theorem import can_be_heard, chain, random_tree, subtrees, types


def strict(words, goal):
    """The listener, with the strict rule."""
    @lru_cache(None)
    def go(haves, needs, i):
        if not needs:
            return not haves and i == len(words)
        for j, h in enumerate(haves):
            if h == needs[-1][0] and meet(haves[:j] + haves[j + 1:], tuple((w, t, b - (b > j)) for w, t, b in needs), i):
                return True
        return i < len(words) and hear(words[i], haves, needs, i + 1)

    def meet(haves, needs, i):
        want, then, base = needs[-1]
        return len(haves) <= base and (go(haves, needs[:-1], i) if then is None else hear(then, haves, needs[:-1], i))

    def hear(t, haves, needs, i):
        if needs and t == needs[-1][0] and meet(haves, needs, i):
            return True
        if isinstance(t, str):
            return go(haves + (t,), needs, i)
        if marked(t):
            taken = i < len(words) and functor(words[i]) and words[i][0] == t and hear(words[i][1], haves, needs, i + 1)
            return taken or hear(t[1], haves, needs, i)
        return not marked(t[0]) and go(haves, needs + ((t[0], t[1], len(haves)),), i)                 # what wants a marked functor cannot ask for it

    return go((), ((goal, None, 0),), 0)


def directly_before(order, tree, marks):
    """The new condition: what is marked is the first argument of its mother, and its last word comes directly before her."""
    at = {w: i for i, w in enumerate(order)}
    last = lambda t: max(at[s[0]] for s in subtrees(t))
    return all(j == 0 and last(a) == at[t[0]] - 1 for t in subtrees(tree) for j, a in enumerate(t[1]) if a[0] in marks)


def main_theorem(seconds, seed=0, marked_share=.35):
    random.seed(seed)
    end, n, heard, with_marks = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        size = random.randint(3, 6)
        tree = random_tree(size)
        marks = [w for w in range(1, size) if random.random() < marked_share]
        stuck = [w for w in range(1, size) if w not in marks and random.random() < .3]
        t = types(tree, (), marks, stuck)
        for o in random.sample(list(permutations(range(size))), min(60, len(list(permutations(range(size)))))):
            want = can_be_heard(o, tree, stuck=stuck) and directly_before(o, tree, marks)
            assert strict(tuple(t[w] for w in o), 'a0') == want, (tree, marks, stuck, o, want)
            n, heard, with_marks = n + 1, heard + want, with_marks + (want and bool(marks))
    return n, heard, with_marks


def cut():
    """A string of the type of a word that takes a marked functor cannot replace the word."""
    verb = ('!', ('o', 's'))
    taker = (verb, 'c')
    first, second = ('x', taker), 'x'
    return strict((verb, taker), 'c'), strict((first, second), taker), strict((verb, first, second), 'c')


def random_cut(seconds, seed=0):
    """Replace a word w by a string of its type: a word that wants an atom p and gives that type, and then p. How often this is fine, and how often not, if w takes a marked functor and if it does not."""
    random.seed(seed)
    end, count = time.time() + seconds, Counter()
    while time.time() < end:
        size = random.randint(3, 5)
        tree = random_tree(size)
        marks = [w for w in range(1, size) if random.random() < .4]
        t = types(tree, (), marks)
        takers = {s[0] for s in subtrees(tree) for a in s[1] if a[0] in marks}
        for o in permutations(range(size)):
            if strict(tuple(t[w] for w in o), 'a0'):
                w = random.choice(o)
                new = tuple(x for v in o for x in ((('p', t[w]), 'p') if v == w else (t[v],)))
                assert strict((('p', t[w]), 'p'), t[w])
                count['takes a marked functor' if w in takers else 'other', strict(new, 'a0')] += 1
    return dict(count)


def lifted(n, k):
    """Types for 1 > ... > n, where k can precede higher words. It asks for a phrase i, i < k, that lacks it, (v -o l_i) -o l_i. The words in that phrase give complete phrases without k, m_j,
    and i, at the top, gives v -o l_i. So no phrase but this one is a functor, and k has the usual lifted type."""
    t = {i: [(f'l{i + 1}', f'l{i}') if i < n else f'l{n}'] for i in range(1, n + 1)}
    for i in range(1, k):
        lacks = ('v', f'l{i}')
        t[k].append((lacks, f'l{i}'))
        t[i].append((f'm{i + 1}', lacks))
        if i > 1:
            t[i].append((f'm{i + 1}', f'm{i}'))
    t[k + 1].append((f'l{k + 2}', f'm{k}') if k + 1 < n else f'm{k}')                    # phrase k without k is phrase k + 1
    return t


def lifted_trees(n, k):
    """The same as trees: phrase i without k is the only daughter of k, and it cannot wait."""
    for i in range(1, k):
        tree = None
        for j in range(n, i - 1, -1):
            if j != k:
                tree = (j, [tree] if tree else [])
        tree = (k, [tree])
        for j in range(i - 1, 0, -1):
            tree = (j, [tree])
        yield tree, (i,)


def lifted_orders(n, k):
    t = lifted(n, k)
    return {o for o in permutations(range(1, n + 1)) if any(strict(c, 'l1') for c in product(*(t[w] for w in o)))}


def corollary(n):
    """Corollary 6 for n words: the types of the paper with the strict rule, and the lifted types."""
    orders = list(permutations(range(1, n + 1)))
    plain = {o for o in orders if can_be_heard(o, chain(n))}
    for k in range(1, n):
        target, row = {o for o in orders if taken_only.only_two(o, k)}, ''
        by_trees = plain | {o for o in orders if any(can_be_heard(o, t, stuck=s) for t, s in lifted_trees(n, k))}
        if n < 6:
            row = ', the types of the paper with the strict rule %d' % len(taken_only.chain(n, k, at_once=True))
            assert lifted_orders(n, k) == by_trees, (n, k, lifted_orders(n, k) ^ by_trees)
        assert target <= by_trees, (n, k, sorted(target - by_trees)[:5])
        more = by_trees - target                                                        # each has b a k, with a < b < k: words that are higher than k, before it and in the wrong order
        assert all(any(b != k and c == k for b, a, c in combinations(o, 3) if a < b < c) for o in more)
        assert all(b == k or c == k for o in more for b, a, c in combinations(o, 3) if a < b < c)
        print(f'{n} words, {k} waits: none waits {len(plain)}, corollary 6 {len(target)}{row} | lifted: all of these and {len(more)} more', *sorted(more)[:2])


def lacking(n, k):
    """The types of the formal paper. k asks for a phrase i that lacks it, (v -o l_i) -o l_i. All the phrases from i to k that lack k have a type of the same form, v -o l_j, so none of them can wait."""
    lack = lambda j: ('v', f'l{j}')
    t = {i: [(f'l{i + 1}', f'l{i}') if i < n else f'l{n}'] for i in range(1, n + 1)}
    for i in range(1, k):
        t[k].append((lack(i), f'l{i}'))
        t[i].append((lack(i + 1), lack(i)))
    t[k + 1].append((f'l{k + 2}', lack(k)) if k + 1 < n else lack(k))
    return t


def lacking_trees(n, k):
    for tree, (i,) in lifted_trees(n, k):
        yield tree, [j for j in range(i, k + 2) if j != k]


def hierarchical(o, k):
    """The corollary: k is the 2 of every 2-1-3, and if i is the highest 1, then i ... k - 1 and k + 1 come in this order."""
    patterns = [(b, a) for b, a, c in combinations(o, 3) if a < b < c]
    if not patterns:
        return True
    down = [*range(min(a for _, a in patterns), k), k + 1]
    return all(b == k for b, _ in patterns) and all(o.index(a) < o.index(b) for a, b in zip(down, down[1:]))


def verb_corollary(n):
    """The corollary for n words, and Holmberg's Generalization with the verb and the object at the bottom."""
    orders, counts = list(permutations(range(1, n + 1))), []
    plain = {o for o in orders if can_be_heard(o, chain(n))}
    for k in range(2, n):
        found = plain | {o for o in orders if any(can_be_heard(o, t, stuck=s) for t, s in lacking_trees(n, k))}
        assert found == {o for o in orders if hierarchical(o, k)}, (n, k)
        if n < 6:
            t = lacking(n, k)
            assert found == {o for o in orders if any(strict(c, 'l1') for c in product(*(t[w] for w in o)))}, (n, k)
        counts.append(len(found))
    split = lambda o: any(o.index(n) < o.index(a) < o.index(n - 1) for a in range(1, n - 1))
    bad = [sum(split(o) and any(can_be_heard(o, t, stuck=s) for t, s in trees(n, n - 1)) for o in orders) for trees in (lacking_trees, lifted_trees)]
    return len(plain), counts, bad


def without_marks(lexicon):
    """The lexicon of climbing.py without marks. A marked F becomes F, or (v -o C) -o C for each C that some word gives when it takes F. What takes F takes the atom v."""
    takers, found = {}, [t for ts in lexicon.values() for t in ts]
    while found:
        t = found.pop()
        if isinstance(t, tuple):
            if marked(t[0]) and t[1] not in takers.setdefault(t[0], []):
                takers[t[0]].append(t[1])
            found += [x for x in t if isinstance(x, tuple)]

    @lru_cache(None)
    def forms(t):
        if isinstance(t, str):
            return (t,)
        if marked(t):
            lifts = tuple(((f'v{t[1]}', c), c) for g in takers.get(t, ()) for c in forms(g))
            return forms(t[1]) + lifts
        want = (f'v{t[0][1]}',) if marked(t[0]) else (t[0],)
        return tuple((w, c) for w in want for c in forms(t[1]))
    return {w: list(dict.fromkeys(f for t in ts for f in forms(t))) for w, ts in lexicon.items()}


def uses(t):
    """A word can be used after any number of its arguments: what it then gives, and what it has taken."""
    taken = ()
    while True:
        yield t, taken
        if isinstance(t, str):
            return
        t, taken = t[1], taken + (t[0],)


def choices(rows, goal):
    """All choices of a type for each word where what is given is just what is wanted. This only leaves out choices that cannot be derived in any order."""
    rows = [[(t, g, w) for t in r for g, w in uses(t)] for r in rows]
    while True:
        gives, wants = [{g for _, g, _ in r} for r in rows], [{x for _, _, w in r for x in w} for r in rows]
        others = lambda sets, i, x: any(x in s for j, s in enumerate(sets) if j != i)
        fewer = [[u for u in r if (u[1] == goal or others(wants, i, u[1])) and all(others(gives, i, x) for x in u[2])] for i, r in enumerate(rows)]
        if fewer == rows:
            break
        rows = fewer

    def sums(part):
        out = {(): {()}}
        for r in part:
            new = {}
            for total, chosen in out.items():
                for t, g, w in r:
                    c = Counter(dict(total))
                    c[g] += 1
                    c.subtract(w)
                    new.setdefault(tuple(sorted(((k, v) for k, v in c.items() if v), key=repr)), set()).update(x + (t,) for x in chosen)
            out = new
        return out
    left, right = sums(rows[:len(rows) // 2]), sums(rows[len(rows) // 2:])
    for total, chosen in left.items():
        need = Counter({k: -v for k, v in total})
        need[goal] += 1
        rest = right.get(tuple(sorted(((k, v) for k, v in need.items() if v), key=repr)), ())
        yield from {x + y for x in chosen for y in rest}


def without_marks_derives(words, lexicon, goals):
    return any(strict(c, g) for g in goals for c in choices([lexicon[w] for w in words], g))


def romance(language):
    """Every order of the words of every string in climbing.py: how many there are, and where the lexicon without marks differs from the one with marks."""
    marks = {'it': climbing.ITALIAN, 'fr': climbing.FRENCH}[language]
    lexicon, judged = without_marks(marks), climbing.romance.GOOD[language] + climbing.romance.BAD[language]
    orders = [o for bag in sorted({tuple(sorted(x.split())) for x in judged}) for o in sorted(set(permutations(bag)))]
    return len(orders), [o for o in orders if climbing.derivable(' '.join(o), language) != without_marks_derives(o, lexicon, climbing.GOALS[language])]


def norwegian(part=0, of=1):
    """The judgements of next_word.py that the lexicon without marks gets wrong."""
    wrong, data = [], next_word.data()[part::of]
    for name, good, words in data:
        words, embedded = next_word.clause(words)
        found = False
        if embedded or words[0] == min(w for w in words if w[0] == 'v'):
            types, goals = next_word.lexicon(words, embedded)
            both = without_marks({**types, 'goal': [goals] if embedded else goals})
            found = without_marks_derives(words, both, both['goal'])
        if found != good:
            wrong.append(name)
    return len(data), wrong


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 5
    print('main theorem without marks, as in the formal paper: %d orders, %d derived. Right each time' % main_theorem(seconds, marked_share=0)[:2])
    print('main theorem with the new condition: %d orders, %d derived, %d of them with marks. Right each time' % main_theorem(seconds))
    print('cut: with the word %s, the string has its type %s, with the string %s' % cut())
    print('cut with random types:', random_cut(seconds))
    for n in range(3, 7):
        corollary(n)
    for n in range(3, 8):
        print(n, 'words. No verb asks: %d orders; the verb k = 2, 3 ... asks: %s; object, adverb, verb: %d, and %d if the phrase without the verb is complete' % ((lambda a, b, c: (a, b, *c))(*verb_corollary(n))))
    print('without marks: Italian', romance('it'), 'French', romance('fr'), 'Norwegian', norwegian())
