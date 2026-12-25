"""Research for the second paper: the base orders in the Lambek calculus with Moortgat's diamond and box, and one structural rule. See ARROWS.md, finding 35.

FORMULAS  atoms;  A -o B, written ('o', A, B), short for (B/A) & (A\\B): one arrow, on either side;  <>[]A, written ('m', A)
SEQUENTS  a list of formulas and of <[]A>, the structure that <>[]A gives.   list |- atom
RULES     read from the conclusion to the premise, as in proof search. Every rule but the last is one of the usual logical ones
  Axiom         A |- A
  <> left       D, <>[]A, E |- C      from   D, <[]A>, E |- C
  [] left       D, <[]A>, E |- C      from   D, A, E |- C
  -o left       D, A -o B, G, E |- C  from   G |- A  and  D, B, E |- C.   The same with G before A -o B
  Displacement  D, <[]A>, B, E |- C   from   D, B, <[]A>, E |- C,         if E is not empty. Only what has a diamond, and only to the left of where it belongs
  Domain        D, G, E |- C          from   G |- []d A  and  D, A, E |- C.   []d A, written ('b', A), is a second box, with a diamond of its own. That diamond
                                             is the bracket around the words of G, and displacement does not go through it. This is Unlock in finding 34
The list is associative. There are no goals, no stack, no polarity, and nothing about time. Arguments of functors are atoms here, so no right rules are needed.

python3 displacement.py"""
from functools import lru_cache
from itertools import permutations

import base_orders
import boxes
import brackets
from boxes import same

functor = lambda t: isinstance(t, tuple) and t[0] == 'o'


@lru_cache(None)
def proves(items, goal, right=False, words=True):
    """right: displacement in the other direction as well. words: these are still the words as they come. Brackets are around words, so they are chosen first."""
    items = tuple(('<', t[1]) if isinstance(t, tuple) and t[0] == 'm' else t for t in items)
    if len(items) == 1 and (isinstance(items[0], str) or items[0][0] == 'b'):
        if items[0] == goal or isinstance(goal, str) and isinstance(items[0], str) and same(items[0], goal):
            return True
    return words and any(proves(p, goal, right) for p in domains(items, right, goal)) or any(proves(p, goal, right, False) for p in premises(items, right))


def results(t):
    """The boxes for domains that t can give."""
    return {t} if t[0] == 'b' else results(t[2]) if t[0] == 'o' else results(t[1]) if t[0] in 'm<' else set()


def domains(items, right, goal):
    for b in set().union(*(results(t) for t in items if isinstance(t, tuple))):
        for i in range(len(items)):
            for j in range(i + 1, len(items) + 1):
                if not (goal[0] == 'b' and j - i == len(items)) and proves(items[i:j], b, right):
                    yield items[:i] + (b[1],) + items[j:]


def premises(items, right):
    for i, t in enumerate(items):
        if isinstance(t, tuple) and t[0] == '<':
            yield items[:i] + (t[1],) + items[i + 1:]
            for j in range(i + 2, len(items)):
                yield items[:i] + items[i + 1:j] + (t[1],) + items[j:]                          # displaced, and then the box is used where it belongs
            for j in range(i) if right else ():
                yield items[:j] + (t[1],) + items[j:i] + items[i + 1:]
        elif functor(t):
            for j in range(i + 2, len(items) + 1):
                if proves(items[i + 1:j], t[1], right, False):
                    yield items[:i] + (t[2],) + items[j:]
            for j in range(i):
                if proves(items[j:i], t[1], right, False):
                    yield items[:j] + (t[2],) + items[i + 1:]


LEVEL = lambda t: isinstance(t, str) and t not in base_orders.ARGUMENTS


def translate(t, marked):
    """A pair (A, B) is A -o B, and boxes.box is the box for a domain, which is closed before it can be displaced. Every phrase that marked allows gets <>[], in the lexicon and as the result of a functor. What is wanted is never marked."""
    if boxes.is_box(t):
        return ('b', translate(t[1], marked))
    new = t if isinstance(t, str) else ('o', t[0], translate(t[1], marked))
    return ('m', new) if marked(t) else new


def lacks_level(t):
    return isinstance(t, tuple) and not boxes.is_box(t) and (LEVEL(t[0]) or lacks_level(t[1]))


MARKED = {
    'nothing': lambda t: False,
    'complete phrases': lambda t: isinstance(t, str),
    'whatever does not lack a level': lambda t: not lacks_level(t),
    'the same, but not arguments': lambda t: not lacks_level(t) and t not in base_orders.ARGUMENTS,
    'everything': lambda t: True,
}


def orders(lexicon, goal, marked, right=False):
    words = {w: translate(t, marked) for w, t in lexicon.items()}
    return {o for o in permutations(words) if proves(tuple(words[w] for w in o), goal, right)}


CASES = (*map(base_orders.projection, (3, 4, 5)), base_orders.ARGUMENT, base_orders.CLUSTER)

FINITE = {'A1': 'a1', 'A2': 'a2', 'V1': ('k', ('a1', 'l0'))}

if __name__ == '__main__':
    base = [base_orders.orders(*c) for c in CASES]
    print('base_orders.py:', [len(b) for b in base])
    for name, marked in MARKED.items():
        got = [orders(*c, marked) for c in CASES]
        print(f'marked: {name}:', [len(g) for g in got], 'the same orders:', [g == b for g, b in zip(got, base)])
        for g, b in zip(got[3:], base[3:]):
            if g != b and len(g ^ b) < 9:
                print('    more', sorted(' '.join(o) for o in g - b), 'fewer', sorted(' '.join(o) for o in b - g))
    free = MARKED['whatever does not lack a level']
    print('Six words:', orders(*base_orders.projection(6), free) == {p for p in permutations(range(1, 7)) if base_orders.avoids_213(p)})
    print('Domains, compared with boxes.py:')
    for name, (lexicon, goal, most) in (*brackets.CASES.items(), ('adverb, think, [tense, verb, [Dem Num N]]', brackets.NESTED)):
        lexicon = boxes.translate(lexicon)
        got, before = orders(lexicon, goal, free), boxes.orders(lexicon, goal, most)
        print(f'  {name}:', len(got), len(before), got == before)
    print('Two verbs with names over a finite clause, without and with an adverb: orders, and those with the lower clause in pieces')
    for adverb in ({}, {'X': ('l0', 'l1')}):
        for clause in ('k', boxes.box('k')):
            got = orders({**FINITE, 'V2': ('a2', clause), **adverb}, 'l1', free)
            print('  ', 'with' if clause != 'k' else 'no', 'box:', len(got), boxes.split(got, ('A2', 'V2')))
    print('Both directions:', [len(orders(*c, MARKED['whatever does not lack a level'], True)) for c in CASES[:4]])
