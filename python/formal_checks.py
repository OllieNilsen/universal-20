"""The results of the formal paper (paper/formal.tex), checked one by one, with fixed samples.

This program only has the rules of the paper, and shares no code with the others. Each check stops with an error if anything is wrong.

    AK             the rules in table 1
    listener       the listener of section 3, for theorem 1
    conditions     (i) and (ii) of theorem 2
    follows_proof  the induction in the proof of theorem 2, step by step

python3 formal_checks.py [name of a check ...]      (all of them at the same time: about half a minute)"""
import random
import sys
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial
from multiprocessing import Pool


def F(*types):
    """F(a, b, c) is a -o (b -o c)."""
    return types[0] if len(types) == 1 else ('-o', types[0], F(*types[1:]))


def functor(t):
    return t[0] == '-o' and len(t) == 3


def box(t):
    return ('box', t)


def boxed(t):
    return t[0] == 'box' and len(t) == 2


def bag(types):
    return tuple(sorted(types, key=repr))


def splits(kept):
    return {(tuple(t for t, s in zip(kept, side) if s), tuple(t for t, s in zip(kept, side) if not s)) for side in product((True, False), repeat=len(kept))}


class AK:
    """Search for proofs. domains: the types with a box that Domain may use. store_functors: functors can be kept. take_out: and can ask later on."""

    def __init__(self, domains=(), store_functors=False, take_out=False):
        self.domains, self.store_functors, self.take_out = domains, store_functors, take_out
        self.proves = lru_cache(None)(self._proves)
        self.uses = lru_cache(None)(self._uses)

    def _proves(self, kept, words, goal):
        """kept ; words |- goal"""
        if not words and kept == (goal,):                                                             # End
            return True
        if words and self.uses(kept, words[0], words[1:], goal):                                      # Hear
            return True
        if self.take_out and any(functor(t) and self.asks(kept[:i] + kept[i + 1:], t, words, goal) for i, t in enumerate(kept)):
            return True
        # Domain. A domain that takes all the words is left out if it is itself the goal, since that leads nowhere
        return any(self.uses(kept, d[1], words[i:], goal) and self.proves((), words[:i], d) for d in self.domains for i in range(1, len(words) + 1))

    def _uses(self, kept, t, words, goal):
        """kept ; [t] words |- goal"""
        if not kept and not words and t == goal:                                                      # Fit
            return True
        if functor(t) and self.asks(kept, t, words, goal):
            return True
        return (not functor(t) or self.store_functors) and self.proves(bag(kept + (t,)), words, goal)  # Keep

    def asks(self, kept, t, words, goal):                                                             # Ask
        return any(self.proves(k1, words[:i], t[1]) and self.uses(k2, t[2], words[i:], goal) for k1, k2 in splits(kept) for i in range(len(words) + 1))


def orders(ak, types, goal):
    """The orders of words 1, 2, ... For each word, a list of types."""
    return {o for o in permutations(range(1, len(types) + 1)) if any(ak.proves((), choice, goal) for choice in product(*(types[w - 1] for w in o)))}


def patterns(order):
    """The 2-1-3 patterns in an order."""
    return [t for t in combinations(order, 3) if t[1] < t[0] < t[2]]


def text(order):
    return ''.join(map(str, order))


# Theorem 1

def listener(kept, words, goal, in_use=None):
    """Open arguments are (what is asked for, what is then in use, how much had been kept, how much is out of reach). What has been kept is in the order in which it was kept.
    begin: the domains that can still be started. Each of them needs a box in the type of some word, which is then used up."""
    @lru_cache(None)
    def go(kept, stack, in_use, i, begin):
        want, then, before, reach = stack[-1]
        def supplied(kept, stack):
            if len(kept) > stack[-1][2]:                                                              # something is left that was kept later
                return False
            if len(stack) == 1:
                return not kept and i == len(words)
            return go(kept, stack[:-1], stack[-1][1], i, begin)
        if in_use:
            return (in_use == want and supplied(kept, stack)
                    or functor(in_use) and go(kept, stack + ((in_use[1], in_use[2], len(kept), reach),), None, i, begin)
                    or not functor(in_use) and go(kept + (in_use,), stack, None, i, begin))
        for j in range(reach, len(kept)):
            if kept[j] == want and supplied(kept[:j] + kept[j + 1:], tuple((w, t, b - (b > j), r) for w, t, b, r in stack)):
                return True
        if i < len(words) and go(kept, stack, words[i], i + 1, begin):
            return True
        return i < len(words) and any(go(kept, stack + ((d, d[1], len(kept), len(kept)),), None, i, begin[:j] + begin[j + 1:]) for j, d in enumerate(begin) if d not in begin[:j])
    boxes = lambda t: (t,) if boxed(t) else boxes(t[1]) + boxes(t[2]) if functor(t) else ()
    return go(tuple(kept), ((goal, None, len(kept), 0),), in_use, 0, bag(d for t in (*words, *([in_use] if in_use else ())) for d in boxes(t)))


ATOMS = 'abc'
DOMAINS = tuple(box(t) for t in (*ATOMS, F('a', 'b'), F('b', 'c')))


def random_type(depth=2):
    r = random.random()
    if not depth or r < .5:
        return random.choice(ATOMS)
    return random.choice(DOMAINS) if r < .6 else F(random_type(depth - 1), random_type(depth - 1))


def waiting(t):
    return not functor(t)


def make(goal, size):
    """kept and words, put together by means of the rules, so that there is a proof of kept ; words |- goal."""
    r = random.random()
    if waiting(goal) and (r < .3 or size <= 0):                                                       # End
        return (goal,), ()
    kept, t, words = make_use(goal, size - 1)
    if box(t) in DOMAINS and r > .6:                                                                  # Domain
        inner = make_closed(box(t), size - 1)
        if inner:
            return kept, inner + words
    return kept, (t,) + words                                                                         # Hear


def make_use(goal, size):
    """The same for kept ; [t] words |- goal."""
    r = random.random()
    if size <= 0 or r < .2:                                                                           # Fit
        return (), goal, ()
    if r < .5:                                                                                        # Keep
        kept, words = make(goal, size - 1)
        if kept:
            i = random.randrange(len(kept))
            return kept[:i] + kept[i + 1:], kept[i], words
    a = random_type(1)                                                                                # Ask
    kept, words = make(a, size // 2)
    kept2, t, words2 = make_use(goal, size // 2)
    return kept + kept2, F(a, t), words + words2


def make_closed(goal, size):
    """Words that make the goal, with nothing kept, or None."""
    return next((words for kept, words in (make(goal, size) for _ in range(6)) if not kept), None)


def domains_in(*types):
    """The domains that occur in the types. No others can be made from them."""
    return tuple(sorted({d for t in types for d in ([t] if boxed(t) else domains_in(t[1], t[2]) if functor(t) else ())}, key=repr))


def proves(kept, words, goal, in_use=None):
    ak = AK(domains_in(*kept, *words, goal, *([in_use] if in_use else [])))
    return ak.uses(bag(kept), in_use, words, goal) if in_use else ak.proves(bag(kept), words, goal)


def small(kept, words):
    return len(kept) <= 3 and len(words) <= 6


def theorem_1(samples=40000):
    random.seed(1)
    n = proved = 0
    while n < samples:
        goal, t = random_type(1), None
        if random.random() < .5:
            kept, words = make(goal, 6)
        else:
            kept, t, words = make_use(goal, 6)
        if not small(kept, words):
            continue
        if random.random() < .5:                                                                      # in another order, there may not be a proof
            words = tuple(random.sample(words, len(words)))
        found = proves(kept, words, goal, t)
        assert found == listener(kept, words, goal, t), (kept, t, words, goal)
        n, proved = n + 1, proved + found
    return f'{n} sequents, {proved} with a proof, with and without a type in use. Proofs and the listener agree'


# Theorem 2. A tree is a dict from words to their daughters, in order. waits: the words whose phrase can wait

def random_tree(n):
    tree = {w: [] for w in range(n)}
    for w in range(1, n):
        mothers = tree[random.randrange(w)]
        mothers.insert(random.randint(0, len(mothers)), w)
    return tree, {w for w in tree if not w or random.random() < .6}


def below(tree, w):
    return {w}.union(*(below(tree, d) for d in tree[w]))


def tree_types(tree, waits, domain=None):
    """Each phrase has a type of its own. The type of a phrase that cannot wait is an arrow, and nothing gives what it wants."""
    gives = {w: f'a{w}' if w in waits else F(f'x{w}', f'a{w}') for w in tree}
    return {w: F(*(gives[d] for d in tree[w]), box(gives[w]) if w == domain else gives[w]) for w in tree}, gives


def conditions(tree, waits, order):
    at = {w: i for i, w in enumerate(order)}
    for w in tree:
        own = set()
        for d in tree[w]:
            own |= below(tree, d)
            last = max(at[x] for x in below(tree, d))
            if any(at[w] < at[x] < last and x not in own for x in order) or d not in waits and last < at[w]:
                return False
    return True


def follows_proof(tree, waits, order):
    """The proof that the conditions are sufficient, as a procedure."""
    u, *rest = order
    if not rest:
        return True
    if tree[u]:
        first = below(tree, tree[u][0])
        if set(rest[:len(first)]) != first or not follows_proof({w: tree[w] for w in first}, waits, rest[:len(first)]):
            return False
        return follows_proof({w: tree[u][1:] if w == u else tree[w] for w in tree if w not in first}, waits, [u] + rest[len(first):])
    return u in waits and follows_proof({w: [d for d in tree[w] if d != u] for w in rest}, waits, rest)


def some_orders(n, most):
    return list(permutations(range(n))) if factorial(n) <= most else [tuple(random.sample(range(n), n)) for _ in range(most)]


def theorem_2(trees=10000):
    random.seed(2)
    n = good = 0
    for _ in range(trees):
        tree, waits = random_tree(random.randint(2, 6))
        types, gives = tree_types(tree, waits)
        ak = AK()
        for order in some_orders(len(tree), 24):
            found = ak.proves((), tuple(types[w] for w in order), gives[0])
            assert found == conditions(tree, waits, order) == follows_proof(tree, waits, list(order)), (tree, waits, order)
            n, good = n + 1, good + found
    return f'{trees} trees of two to six words, {n} orders, {good} derived. The conditions and the induction in the proof agree with the search'


# Corollaries 3 to 5

def hierarchy(n):
    return [[F(f'l{i + 1}', f'l{i}')] for i in range(1, n)] + [[f'l{n}']]


def grammar(choices):
    """The type of each word, from the highest to the lowest. New atoms at each step."""
    words, wanted = [], 'goal'
    for i, choice in enumerate(choices):
        a, x = f'a{i}', f'x{i}'
        phrase = {'complete': a, 'lacks': F(x, a), 'asks': F(F(a, wanted), wanted)}[choice]
        words.append([F(a, wanted) if choice == 'asks' else F(phrase, wanted)])
        wanted = phrase
    return words + [[wanted]]


def corollaries_3_to_5():
    counts = []
    for n in range(2, 8):
        found = orders(AK(), hierarchy(n), 'l1')
        assert found == {o for o in permutations(range(1, n + 1)) if not patterns(o)}
        counts.append(len(found))
    for n in range(2, 6):
        found = {choices: orders(AK(), grammar(choices), 'goal') for choices in product(('complete', 'lacks', 'asks'), repeat=n - 1)}
        assert not any(patterns(o) for orders_ in found.values() for o in orders_)
        strict = [orders_ for choices, orders_ in found.items() if 'complete' not in choices]
        assert all(len(o) == 1 for o in strict) and len(set().union(*strict)) == len(strict) == 2 ** (n - 1)
        assert all(len(o) > 1 for choices, o in found.items() if 'complete' in choices)
    # If two modifiers have the same type, either of them can be the higher one
    assert len(orders(AK(), [[F('a', 'a')], [F('a', 'a')], ['a']], 'a')) == 6
    return f'hierarchies of two to seven words: {counts} orders. Grammars for up to five words: no 2-1-3, and one order each if no phrase is complete'


# Corollary 6

def verb_types(n, k):
    """The usual types, and those in section 6."""
    types = hierarchy(n)
    types[k - 1] += [F(F('v', f'l{i}'), f'l{i}') for i in range(1, k)]
    for i in range(1, k):
        types[i - 1].append(F(F('v', f'l{i + 1}'), 'v', f'l{i}'))
    types[k].append(F(f'l{k + 2}', 'v', f'l{k}') if k + 1 < n else F('v', f'l{k}'))
    return types


def corollary_6():
    def allowed(order, k):
        found = patterns(order)
        if not found:
            return True
        i = min(p[1] for p in found)
        chain = [order.index(w) for w in (*range(i, k), k + 1)]
        return all(p[0] == k for p in found) and chain == sorted(chain)
    counts = {}
    for n in range(3, 7):
        for k in range(2, n):
            found = orders(AK(), verb_types(n, k), 'l1')
            assert found == {o for o in permutations(range(1, n + 1)) if allowed(o, k)}
            counts[n, k] = len(found)
    more = {text(o) for o in orders(AK(), verb_types(4, 3), 'l1') if patterns(o)}
    assert more == {'3124', '1324', '3241'}
    assert (3, 1, 5, 2, 4) in orders(AK(), verb_types(5, 3), 'l1')
    return f'all choices of types: { {f"{n} words, k = {k}": c for (n, k), c in counts.items()} }'


# Corollary 7

def corollary_7(trees=2000):
    random.seed(7)
    n = good = 0
    for _ in range(trees):
        tree, waits = random_tree(random.randint(3, 6))
        d = random.choice([w for w in tree if w])
        inside = below(tree, d)
        types, gives = tree_types(tree, waits, d)
        ak = AK((box(gives[d]),))
        within = {w: tree[w] for w in inside}
        without = {w: [] if w == d else tree[w] for w in tree if w == d or w not in inside}
        for order in some_orders(len(tree), 24):
            places = [i for i, w in enumerate(order) if w in inside]
            whole = places[-1] - places[0] + 1 == len(places)
            expected = whole and conditions(within, waits, [w for w in order if w in inside]) and conditions(without, waits, [d if w in inside else w for i, w in enumerate(order) if i not in places[1:]])
            assert ak.proves((), tuple(types[w] for w in order), gives[0]) == expected, (tree, waits, d, order)
            n, good = n + 1, good + expected
    return f'{trees} trees with a domain in them, {n} orders, {good} derived. The string of the domain counts as one word'


# Corollaries 8 and 9. The adverbs are 1, ..., k - 1, the verb is k, and the object is k + 1, or k + 1 and k + 2 with k + 2 as its first argument

def clause(adverbs, objects, parts=False):
    k = adverbs + 1
    types = verb_types(k + 1, k)
    p = f'l{k}'
    usual = {'lacks': (F('x', 'o'), F(F('x', 'o'), p)), 'asks': (F(F('o', p), p), F('o', p))}
    types[k - 1] = types[k - 1][1:] + [usual[o][1] for o in objects if o in usual]
    gives = [usual[o][0] if o in usual else F('v', p) for o in objects]
    types[k] = [F('part', t) for t in gives] if parts else gives
    return types + [['part']] * parts, k


def corollaries_8_and_9():
    n = 0
    for adverbs in range(1, 4):
        for parts in (False, True):
            for objects in (['lacks'], ['asks'], ['lacks', 'verbless'], ['asks', 'verbless'], ['lacks', 'asks', 'verbless']):
                types, k = clause(adverbs, objects, parts)
                for order in orders(AK(), types, 'l1'):
                    verb = order.index(k)
                    words = [order.index(w) for w in range(k + 1, len(types) + 1)]
                    middle = [order.index(w) for w in range(1, k)]
                    assert not any(max(words) < x < verb for x in middle), order                      # 8: the last word of the object
                    if 'verbless' not in objects:
                        assert not any(verb < x < max(words) for x in middle), order                  # 9
                    n += 1
    # An object that is not a domain can be split: P X V H, where H is the head of the object, and P its argument
    types, k = clause(1, ['lacks'], True)
    assert (4, 1, 2, 3) in orders(AK(), types, 'l1')
    ola, k = clause(1, ['lacks', 'verbless'])
    pronoun, k = clause(1, ['lacks'])
    ola, pronoun = ({text(o) for o in orders(AK(), t, 'l1')} for t in (ola, pronoun))
    assert ola - pronoun == {'213'}
    return f'one to three adverbs: none of the {n} orders has the last word of the object, an adverb, and the verb, in this order'


# Section 2: what if functors could be kept?

def keeping_functors():
    kept = [len(orders(AK(store_functors=True), hierarchy(n), 'l1')) for n in (3, 4, 5)]
    used = [len(orders(AK(store_functors=True, take_out=True), hierarchy(n), 'l1')) for n in (3, 4)]
    assert kept == [5, 14, 42] and used == [6, 24]
    return f'if functors can only be kept: {kept}. If they can also ask later on: {used}'


# Theorem 10

def theorem_10(samples=10000):
    random.seed(10)
    n = [0, 0, 0, 0]
    for _ in range(samples):
        goal = random_type(1)
        kept, a, words = make_use(goal, 5)
        kept1, words1 = make(a, 4)
        if small(kept + kept1, words1 + words):                                                       # the lemma
            assert proves(kept + kept1, words1 + words, goal)
            n[0] += 1
        kept1, t, words1 = make_use(a, 4)
        if small(kept + kept1, words1 + words):                                                       # the lemma, with something in use
            assert proves(kept + kept1, words1 + words, goal, t)
            n[1] += 1
        kept, words = make(goal, 6)
        if words:                                                                                     # (a)
            i = random.randrange(len(words))
            inner = make_closed(words[i], 4)
            if inner and small(kept, words + inner):
                assert proves(kept, words[:i] + inner + words[i + 1:], goal)
                n[2] += 1
        if kept:                                                                                      # (b)
            kept1, words1 = make(kept[0], 4)
            if small(kept1 + kept[1:], words1 + words):
                assert proves(kept1 + kept[1:], words1 + words, goal)
                n[3] += 1
    f = F('a', 'c')
    assert not proves((), (f, F(f, 'b')), 'b') and AK(store_functors=True).proves((f,), (F(f, 'b'),), 'b')
    return 'the lemma: %d and, with something in use, %d pairs of proofs. (a): %d, (b): %d. All of them can be put together' % tuple(n)


# The appendix: the two operations

def displacement():
    def reduces(row, k):
        """row: the words that are left, with k for the phrase of k and everything below it."""
        if len(row) == 1:
            return k == 1
        i = row.index(k)
        for j in (i - 1, i + 1):
            if 0 <= j < len(row) and row[j] == k - 1 and reduces([w for w in row if w != k], k - 1):
                return True
        rest = row[:i] + row[i + 1:]
        return any(reduces_after_move(rest[:j] + [k] + rest[j:], k) for j in range(i + 1, len(rest)))

    def reduces_after_move(row, k):
        i = row.index(k)
        return any(0 <= j < len(row) and row[j] == k - 1 and reduces([w for w in row if w != k], k - 1) for j in (i - 1, i + 1))

    for n in range(2, 8):
        assert all(reduces(list(o), n) == (not patterns(o)) for o in permutations(range(1, n + 1)))
    return 'two to seven words: the orders that can be reduced are those without 2-1-3'


CHECKS = [theorem_1, theorem_2, corollaries_3_to_5, corollary_6, corollary_7, corollaries_8_and_9, keeping_functors, theorem_10, displacement]


def run(name):
    return name, globals()[name]()


if __name__ == '__main__':
    names = sys.argv[1:] or [c.__name__ for c in CHECKS]
    with Pool() as pool:
        for name, result in pool.imap_unordered(run, names, 1):
            print(f'{name}: {result}', flush=True)
