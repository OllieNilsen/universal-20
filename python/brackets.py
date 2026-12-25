"""Research for the second paper: domains in the logic, as types with a diamond. See ARROWS.md, finding 28.

TYPES     atoms;  B -o A, written (B, A);  <>A, a domain, written dia(A).
SEQUENTS  words |- list.  The list has phrases (types), goals B => A ("give me a B, and I will give an A"), and opening brackets.
RULES     (D is any list, G has only goals, and nothing in a rule goes across a bracket)
  Word      D                       becomes  D, A                  if the next word is an A
  Open      D                       becomes  D, [
  Close     D, [, A                 becomes  D, <>A
  Take      D, B, G, B -o A         becomes  D, G, A               the functor comes last
  Lift      D, B -o A, G, B         becomes  D, G, A               the argument comes last. (This is what B gives if it is lifted to (B -o A) -o A)
  Predict   D, B -o A               becomes  D, B => A             if B is negative
  Meet      D, B => A, B            becomes  D, A
Polarity: <>B is positive, as always in focused proofs, where it goes with the product. The levels are negative. A word that wants something negative does
not wait: it takes it or predicts it. A string is a C if it takes the empty list to the list C.

python3 brackets.py"""
from itertools import permutations

import domains
from incremental import fits
from open_lifting import avoids_213

OPEN = ('[',)


def dia(a):
    return ('<>', a)


def is_dia(t):
    return isinstance(t, tuple) and t[0] == '<>'


def functor(t):
    return isinstance(t, tuple) and t[0] != '<>'


def same(a, b):
    return a == b or isinstance(a, str) and isinstance(b, str) and fits(a, b)


def negative(t):
    return isinstance(t, str)


def arrive(t, s, waiting=False):
    """All (list, names of rules) after a phrase t has been put at the end of the list s."""
    if waiting or not (functor(t) and negative(t[0])):
        yield s + (('f', t),), ()
    if s and s[-1] == OPEN and not functor(t):
        for r, how in arrive(dia(t), s[:-1], waiting):
            yield r, ('Close', *how)
    if s and s[-1][0] == 'g' and same(t, s[-1][1]):
        for r, how in arrive(s[-1][2], s[:-1], waiting):
            yield r, ('Meet', *how)
    i = len(s) - 1
    while i >= 0 and s[i][0] == 'g':
        i -= 1
    if i >= 0 and s[i][0] == 'f':
        found, rest = s[i][1], s[:i] + s[i + 1:]
        if functor(t) and same(found, t[0]):
            for r, how in arrive(t[1], rest, waiting):
                yield r, ('Take', *how)
        if functor(found) and same(t, found[0]):
            for r, how in arrive(found[1], rest, waiting):
                yield r, ('Lift', *how)
    if functor(t) and negative(t[0]):
        yield s + (('g', *t),), ('Predict',)


def next_word(t, s, most, waiting=False):
    """All (list, rules) after a word of type t, with any number of brackets opened before it."""
    for n in range(most - sum(i == OPEN for i in s) + 1):
        for r, how in arrive(t, s + (OPEN,) * n, waiting):
            yield r, ('Open',) * n + ('Word',) + how


def orders(lexicon, goal, most, waiting=False):
    """most: how many brackets can be open at the same time."""
    out = set()

    def go(o, states):
        if len(o) == len(lexicon):
            if any(len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                new = {r for s in states for r, _ in next_word(lexicon[w], s, most, waiting)}
                if new:
                    go((*o, w), new)
    go((), {()})
    return out


def show(t):
    return t if isinstance(t, str) else f'◇{show(t[1])}' if is_dia(t) else f'({show(t[0])} ⊸ {show(t[1])})'


def show_list(s):
    return ', '.join('[' if i == OPEN else show(i[1]) if i[0] == 'f' else f'{show(i[1])} ⇒ {show(i[2])}' for i in s)


def proof(words, lexicon, goal, most):
    """The first proof that is found: a line for each word."""
    def go(k, s, lines):
        if k == len(words):
            return lines if len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) else None
        for r, how in next_word(lexicon[words[k]], s, most):
            done = go(k + 1, r, [*lines, (words[k], show_list(r), ', '.join(how))])
            if done:
                return done
    return go(0, (), [])


step = domains.step
NP = {'N': 'n0', 'A': step('n', 1), 'Num': step('n', 2)}
# the same words as in domains.py: (lexicon, goal, brackets, the case there)
CASES = {
    'adverb, verb, [Dem Num A N]': ({'X': step('l', 1), 'V': (dia('d'), 'l0'), **NP, 'Dem': ('n2', 'd')}, 'l1', 1),
    'auxiliary, adverb, verb, [Dem A N]': ({'Aux': step('l', 2), 'X': step('l', 1), 'V': (dia('d'), 'l0'), 'N': 'n0', 'A': step('n', 1), 'Dem': ('n1', 'd')}, 'l2', 1),
    'adverb, think, [tense, auxiliary, adverb, verb]': ({'X': step('l', 1), 'think': (dia('k'), 'l0'), 'v': 'm0', 'x': step('m', 1), 'aux': step('m', 2), 't': ('m2', 'k')}, 'l1', 1),
}
NESTED = ({'X': step('l', 1), 'think': (dia('k'), 'l0'), 't': ('m0', 'k'), 'v': (dia('d'), 'm0'), 'N': 'n0', 'Num': step('n', 1), 'Dem': ('n1', 'd')}, 'l1', 2)


def cluster(finite):
    """Two verbs with a name each. Names are domains."""
    return orders({'A1': 'a1', 'A2': 'a2', 'V1': (dia('k') if finite else 'l1', (dia('a1'), 'l0')), 'V2': (dia('a2'), 'k' if finite else 'l1')}, 'l0', 2)


def in_one_piece(o, inner):
    at = [o.index(w) for w in inner]
    return max(at) - min(at) + 1 == len(at)


def noun(n, waiting=False):
    return orders({n: 'n0', **{n - i: (f'n{i - 1}', f'n{i}') for i in range(1, n)}}, f'n{n - 1}', 0, waiting)


if __name__ == '__main__':
    good = lambda n: {p for p in permutations(range(1, n + 1)) if avoids_213(p)}
    print('Noun phrases of 2 to 5 words:', [len(noun(n)) for n in (2, 3, 4, 5)], 'No 213:', all(noun(n) == good(n) for n in (2, 3, 4, 5)))
    print('If a word that wants a level can also wait:', sorted(noun(3, True) - good(3)))
    for name, case in CASES.items():
        got = orders(*case)
        print(f'{name}:', len(got), 'the same as in domains.py:', got == domains.orders(*domains.CASES[name][:2]))
    got = orders(*NESTED)
    print('adverb, think, [tense, verb, [Dem Num N]]:', len(got), 'the same as in domains.py:', got == domains.nested()[0])
    for finite in (False, True):
        got = cluster(finite)
        print('Two verbs with names, the lower clause', 'finite:    ' if finite else 'infinitive:', len(got), 'orders; in pieces:', sum(not in_one_piece(o, ('A2', 'V2')) for o in got), '; Dutch A1 A2 V1 V2:', ('A1', 'A2', 'V1', 'V2') in got)
    for words, case in (('N Dem A', None), ('X V N Dem A', CASES['auxiliary, adverb, verb, [Dem A N]'])):
        lexicon, goal, most = ({'N': 'n0', 'A': step('n', 1), 'Dem': ('n1', 'd')}, 'd', 0) if case is None else ({k: v for k, v in case[0].items() if k != 'Aux'}, 'l1', 1)
        print(f'\nA proof of {words}:')
        for w, line, how in proof(words.split(), lexicon, goal, most):
            print(f'  {w:4}  ⊢  {line:45} {how}')
