"""Research for the second paper: only the noun and the verb are marked, and a phrase inherits the mark. See ARROWS.md, finding 36.

The logic: the non-associative Lambek calculus with a diamond and these structural rules, written A |- B:
  Drop         <>A |- A                              the mark need not be used
  Double       <>A |- <><>A                          it can be used again
  Inherit      <>A * B |- <>(A * B)                  and  B * <>A |- <>(B * A)
  Rebracket    <>A * (B * C) |- (<>A * B) * C
  Displace     <>A * (B * C) |- B * (<>A * C)
In the lexicon, only N and V have a <>. An argument has a <> of its own kind, which is not inherited by what the argument is in.

The program goes from a structure in which every functor is next to its argument to those that it proves something about: from the right sides of the rules to
the left sides. By Inherit, Double and Drop, a part of the structure counts as marked if there is a marked head in it, not counting the heads of arguments.

A tree is a word, (left, right), or ('arg', tree). A word is (name, is it a marked head).

python3 heads.py"""
from itertools import permutations

import base_orders
import boxes
import brackets
import displacement
from boxes import same

is_word = lambda t: isinstance(t[1], bool)


def inherits(t, from_arguments=False):
    if is_word(t):
        return t[1]
    if t[0] == 'arg':
        return from_arguments
    return inherits(t[0], from_arguments) or inherits(t[1], from_arguments)


def marked(t, from_arguments=False):
    return t[0] == 'arg' or inherits(t, from_arguments)


def steps(t, rebracket=True, more=False):
    """One use of Displace or Rebracket, anywhere in the tree. more: a phrase also inherits the mark of an argument in it."""
    if is_word(t):
        return
    if t[0] == 'arg':
        for r in steps(t[1], rebracket, more):
            yield 'arg', r
        return
    left, right = t
    if not is_word(right) and right[0] != 'arg' and marked(right[0], more):                           # B (A C) gives A (B C)
        yield right[0], (left, right[1])
    if rebracket and not is_word(left) and left[0] != 'arg' and marked(left[0], more):                # (A B) C gives A (B C)
        yield left[0], (left[1], right)
    for r in steps(left, rebracket, more):
        yield r, right
    for r in steps(right, rebracket, more):
        yield left, r


def string(t):
    return (t[0],) if is_word(t) else string(t[1]) if t[0] == 'arg' else string(t[0]) + string(t[1])


def base(words):
    """All (type, tree) of these words, with every functor next to its argument. A boxed type is closed, and then it is an argument."""
    memo = {}

    def go(part):
        if part not in memo:
            out = set()
            if len(part) == 1:
                w, = part
                t, m = words[w]
                out.add((t, ('arg', (w, False)) if t in base_orders.ARGUMENTS else (w, m)))
            items = sorted(part)
            for bits in range(1, 2 ** len(items) - 1):
                one = frozenset(w for i, w in enumerate(items) if bits >> i & 1)
                for f, x in ((f, x) for f in go(one) for x in go(part - one)):
                    if boxes.functor(f[0]) and same(x[0], f[0][0]):
                        t = f[0][1]
                        for tree in ((f[1], x[1]), (x[1], f[1])):
                            out.add((t[1], ('arg', tree)) if boxes.is_box(t) else (t, tree))
            memo[part] = out
        return memo[part]
    return go(frozenset(words))


def orders(lexicon, goal, heads, rebracket=True, more=False):
    """heads: the words with a <> in the lexicon."""
    todo = [tree for t, tree in base({w: (t, w in heads) for w, t in lexicon.items()}) if same(t, goal)]
    seen = set(todo)
    while todo:
        for r in steps(todo.pop(), rebracket, more):
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return {string(t) for t in seen}


def named(lexicon):
    """The same lexicon, with strings for names."""
    return {str(w): t for w, t in lexicon.items()}


def compare(lexicon, goal, heads, rebracket=True):
    lexicon = named(lexicon)
    return orders(lexicon, goal, heads, rebracket), displacement.orders(lexicon, goal, displacement.MARKED['whatever does not lack a level'])


CASES = {
    '3 words': (*base_orders.projection(3), {'3'}), '4 words': (*base_orders.projection(4), {'4'}), '5 words': (*base_orders.projection(5), {'5'}),
    'adverb, verb, object': (*base_orders.ARGUMENT, {'V'}),
    'two verbs with a name each': (*base_orders.CLUSTER, {'V2'}),
    'adverb, verb, [Dem Num A N]': (boxes.translate(brackets.CASES['adverb, verb, [Dem Num A N]'][0]), 'l1', {'V', 'N'}),
    'adverb, think, [tense, verb, [Dem Num N]]': (boxes.translate(brackets.NESTED[0]), 'l1', {'think', 'v', 'N'}),
}
# a verb that takes a noun phrase, and then wants a level: with its noun phrase it contains a noun, but it still lacks a level
LET = {'X': ('l1', 'l2'), 'let': ('d', ('l0', 'l1')), 'D': 'd', 'V': 'l0'}


if __name__ == '__main__':
    print('Only the noun and the verb are marked: orders, those of displacement.py, and are they the same?')
    for name, (lexicon, goal, heads) in CASES.items():
        got, before = compare(lexicon, goal, heads)
        print(f'  {name}:', len(got), len(before), got == before, *([' '.join(o) for o in sorted(got ^ before)][:6]))
    for text, heads in (('nothing', ()), ('only the highest word', {'1'}), ('the second lowest', {'3'}), ('the noun and the word above it', {'3', '4'}), ('all', {'1', '2', '3', '4'})):
        got = orders(named(base_orders.projection(4)[0]), 'l3', heads)
        print(f'Four words, marked: {text}:', len(got), 'without 2-1-3:', all(base_orders.avoids_213(tuple(map(int, o))) for o in got))
    print('Without Rebracket:', [len(orders(named(c[0]), c[1], h, False)) for c, h in ((base_orders.projection(3), {'3'}), (base_orders.projection(4), {'4'}), (base_orders.projection(5), {'5'}))])
    got, before = compare(LET, 'l2', {'V'})
    print('X, let, D, V:', len(got), len(before), got == before)
    print('  if the mark of an argument is inherited too, more:', sorted(' '.join(o) for o in orders(LET, 'l2', {'V'}, more=True) - got))
