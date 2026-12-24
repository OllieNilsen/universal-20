"""Two arrows: can the limit on lifting be derived in a multimodal type logic (after Moortgat 1997)?

This is for a second paper, and work in progress. A full, if small, prover, with no rules for lifting or composition.

Two phrases are put together in one of two ways: 'o' (loose) and '*' (tight). Every functor follows its argument: A \\\\o B and A \\\\* B want an A in front of them.
A word can carry a key: box(T) can be used as T only inside brackets <...>, and the brackets are put around single words.
  projecting arrow   A => B  =  box(A \\\\o B)    a step of the hierarchy: demonstratives, adverbs, auxiliaries
  embedding arrow    A -> B  =  A \\\\o B         a verb and its object
Two structural rules (what is below the line can be used wherever what is above it can):
  Regroup   (A o B) o C       Swap   A o <m>
            -----------              -------
            A o (B o C)              <m> * A

python3 arrows.py"""
from functools import cache
from itertools import permutations

from open_lifting import avoids_213

# types: 'l0' (levels), 'e', ('\\', mode, A, B), ('box', A).  structures: a type, (left, mode, right), ('<>', structure)
under = lambda a, b, mode='o': ('\\', mode, a, b)
box = lambda a: ('box', a)
key = lambda t: ('<>', t)
pair = lambda s: isinstance(s, tuple) and len(s) == 3 and s[1] in ('o', '*') and s[0] != '\\'
RULES = ('regroup', 'swap')


def above(s, rules, tight):
    """Structures from which s follows by one structural rule, applied at the root."""
    if pair(s):
        a, m, bc = s
        if 'regroup' in rules and m == 'o' and pair(bc) and bc[1] == 'o':
            yield (a, 'o', bc[0]), 'o', bc[2]
        if 'swap' in rules and m == ('*' if tight else 'o') and a[0] == '<>':
            yield bc, 'o', a


def inside(s, f):
    """Apply f at every place in s."""
    yield from f(s)
    if pair(s):
        for x in inside(s[0], f):
            yield x, s[1], s[2]
        for x in inside(s[2], f):
            yield s[0], s[1], x
    elif isinstance(s, tuple) and s[0] == '<>':
        for x in inside(s[1], f):
            yield '<>', x


@cache
def sources(s, rules, tight):
    seen, todo = {s}, [s]
    while todo:
        for x in inside(todo.pop(), lambda y: above(y, rules, tight)):
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return frozenset(seen)


def atom(a, b):
    return a == b or a[0] == b[0] == 'l' and int(a[1:]) <= int(b[1:])


@cache
def proves(s, goal, rules=RULES, tight=True):
    """Cut-free search. tight: Swap leaves the tight mode behind."""
    if isinstance(goal, tuple):                                       # the rules for goals can always be used first
        return proves((goal[2], goal[1], s), goal[3], rules, tight) if goal[0] == '\\' else proves(key(s), goal[1], rules, tight)

    def use(x):
        if pair(x) and isinstance(x[2], tuple) and x[2][0] == '\\' and x[2][1] == x[1] and proves(x[0], x[2][2], rules, tight):
            yield x[2][3]
        if x[0] == '<>' and isinstance(x[1], tuple) and x[1][0] == 'box':
            yield x[1][1]
    for t in sources(s, rules, tight):
        if isinstance(t, str):
            if atom(t, goal):
                return True
        elif any(proves(x, goal, rules, tight) for x in inside(t, use)):
            return True
    return False


@cache
def trees(words):
    if len(words) == 1:
        return words
    return tuple((a, m, b) for k in range(1, len(words)) for a in trees(words[:k]) for b in trees(words[k:]) for m in ('o', '*'))


def orders(lexicon, goal, rules=RULES, tight=True):
    """All orders of the words that have some structure that proves the goal."""
    return {' '.join(p) for p in permutations(lexicon) if any(proves(t, goal, rules, tight) for t in trees(tuple(lexicon[w] for w in p)))}


step = lambda i: key(box(under(f'l{i - 1}', f'l{i}')))
VERB = under('e', 'l0')
X = {'X': step(1)}
CASES = {                                                             # an object, and the orders that are found
    'clitic': ({**X, 'V': VERB, 'O': 'e'}, {'O V X', 'O X V', 'X O V'}),
    'full object': ({**X, 'V': VERB, 'O': under(VERB, 'l0')}, {'V O X', 'V X O', 'X V O'}),
    'weak pronoun': ({**X, 'V': VERB, 'O': under(VERB, 'l0', '*')}, {'V O X', 'X V O'}),
}


def noun(n, **k):
    """Orders of a noun and n - 1 modifiers, 1 = the highest."""
    return {tuple(map(int, o.split())) for o in orders({str(n): 'l0', **{str(n - i): step(i) for i in range(1, n)}}, f'l{n - 1}', **k)}


def reachable(n, phrases=False, result='*'):
    """The same orders of a noun and n - 1 modifiers, found by applying the rules forwards from the order where every functor follows. Much faster.
    phrases: Swap applies to any functor phrase, not only to a single word. result: the mode that Swap leaves behind."""
    def below(s):
        if pair(s) and s[1] == 'o':
            a, _, b = s
            if pair(a) and a[1] == 'o':
                yield a[0], 'o', (a[2], 'o', b)
            if phrases or not pair(b):
                yield b, result, a

    def leaves(s):
        return leaves(s[0]) + leaves(s[2]) if pair(s) else (s[1],)
    start = ('<>', n)
    for i in range(n - 1, 0, -1):
        start = (start, 'o', ('<>', i))
    seen, todo = {start}, [start]
    while todo:
        for x in inside(todo.pop(), below):
            if x not in seen:
                seen.add(x)
                todo.append(x)
    return {leaves(s) for s in seen}


if __name__ == '__main__':
    for phrases in (False, True):
        for result in '*o':
            print(f"Swap of {'phrases' if phrases else 'words  '}, leaving {'tight' if result == '*' else 'loose'}:", [len(reachable(n, phrases, result)) for n in (3, 4, 5)], 'orders of 3, 4 and 5 words')
    for n in (2, 3, 4):
        got = noun(n)
        print(n, 'words:', len(got), 'orders;', 'exactly those without 2-1-3' if got == {p for p in permutations(range(1, n + 1)) if avoids_213(p)} else sorted(got))
    print('without tight:', len(noun(3, tight=False)), 'of 6;', *(f'only {r}: {len(noun(4, rules=(r,)))}' for r in RULES), '(4 words)')
    for name, (lexicon, good) in CASES.items():
        got = orders(lexicon, 'l1')
        print(name, sorted(got), 'right' if got == good else f'should be {sorted(good)}')
