"""Research for the second paper: Universal 20 orders within domains, and never across them. See ARROWS.md, finding 27.

THE SYSTEM. A domain is a phrase of one of the types in ARGUMENTS (complete.py): a noun phrase with a determiner, a finite clause, a name. This is stipulated.
The proof is built one word at a time, with a list of what has been found and what is still wanted (goals).
  1  A word takes what it wants if that was found last. It can reach it past goals.
  2  If it wants something that is not a domain, it can also predict it: this becomes a goal. A goal is met when it is the last thing in the list.
  3  A domain can be lifted: it takes the word that wants it.
  4  A domain is finished only when everything that was reached past a goal has met that goal.
CLAIM. Each domain comes in one piece. Its own words come in the No 213 orders, with the domains inside it as single words.

python3 domains.py"""
from itertools import permutations, product
from math import prod

from complete import ARGUMENTS, arrive, goals
from incremental import fits
from open_lifting import avoids_213


def orders(lexicon, goal, arguments=ARGUMENTS):
    """Words can have several types, given as a list."""
    out = set()

    def go(o, states):
        if len(o) == len(lexicon):
            if any(len(s) == 2 and s[1][0] == 'f' and fits(s[1][1], goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                types = lexicon[w] if isinstance(lexicon[w], list) else [lexicon[w]]
                new = {n for s in states for t in types for n in arrive(t, goals(s), s, arguments)}
                if new:
                    go((*o, w), new)
    go((), {(('g', goal, None, 0),)})
    return out


def lift(x, verb):
    """The two types of a domain x under a verb x -o y."""
    return [x, ((x, verb), verb)]


def top(level, x, verb):
    """The word that finishes a domain."""
    return [(level, t) for t in lift(x, verb)]


def step(h, i):
    return (f'{h}{i - 1}', f'{h}{i}')


NP = {'N': 'n0', 'A': step('n', 1), 'Num': step('n', 2)}
# name: (all the words, the goal, the words of each inner domain, the lexicon of the highest domain with the inner one as a single word O)
CASES = {
    'adverb, verb, [Dem Num A N]': (
        {'X': step('l', 1), 'V': ('d', 'l0'), **NP, 'Dem': top('n2', 'd', 'l0')}, 'l1', ('N', 'A', 'Num', 'Dem'),
        {'X': step('l', 1), 'V': ('d', 'l0'), 'O': lift('d', 'l0')}),
    'auxiliary, adverb, verb, [Dem A N]': (
        {'Aux': step('l', 2), 'X': step('l', 1), 'V': ('d', 'l0'), 'N': 'n0', 'A': step('n', 1), 'Dem': top('n1', 'd', 'l0')}, 'l2', ('N', 'A', 'Dem'),
        {'Aux': step('l', 2), 'X': step('l', 1), 'V': ('d', 'l0'), 'O': lift('d', 'l0')}),
    'adverb, verb, [Dem Num A A2 N]': (
        {'X': step('l', 1), 'V': ('d', 'l0'), 'N': 'n0', 'A2': step('n', 1), 'A': step('n', 2), 'Num': step('n', 3), 'Dem': top('n3', 'd', 'l0')}, 'l1', ('N', 'A2', 'A', 'Num', 'Dem'),
        {'X': step('l', 1), 'V': ('d', 'l0'), 'O': lift('d', 'l0')}),
    'adverb, think, [tense, auxiliary, adverb, verb]': (
        {'X': step('l', 1), 'think': ('k', 'l0'), 'v': 'm0', 'x': step('m', 1), 'aux': step('m', 2), 't': top('m2', 'k', 'l0')}, 'l1', ('v', 'x', 'aux', 't'),
        {'X': step('l', 1), 'think': ('k', 'l0'), 'O': lift('k', 'l0')}),
}


def check(words, goal, inner, outer):
    """(orders found, orders expected if the claim is right, the same?). inner is given from the lowest word to the highest."""
    n = len(inner)
    inside = [tuple(inner[n - i] for i in p) for p in permutations(range(1, n + 1)) if avoids_213(p)]
    expected = {tuple(y for w in o for y in (i if w == 'O' else (w,))) for o in orders(outer, goal) for i in inside}
    found = orders(words, goal)
    return len(found), len(expected), found == expected


def nested():
    """X think [t v [Dem Num N]]: a noun phrase in a finite clause in a clause. Compared with what is expected from each domain by itself."""
    words = {'X': step('l', 1), 'think': ('k', 'l0'), 't': top('m0', 'k', 'l0'), 'v': ('d', 'm0'), 'N': 'n0', 'Num': step('n', 1), 'Dem': top('n1', 'd', 'm0')}
    noun = [tuple(('Dem', 'Num', 'N')[i - 1] for i in p) for p in permutations((1, 2, 3)) if avoids_213(p)]
    clause = orders({'t': ('m0', 'k'), 'v': ('d', 'm0'), 'O': lift('d', 'm0')}, 'k')
    main = orders({'X': step('l', 1), 'think': ('k', 'l0'), 'O': lift('k', 'l0')}, 'l1')
    fill = lambda o, x: tuple(y for w in o for y in (x if w == 'O' else (w,)))
    return orders(words, 'l1'), {fill(m, fill(c, n)) for m, c, n in product(main, clause, noun)}, (len(main), len(clause), len(noun))


def cluster(infinitive, domain=False):
    """Two verbs with a name each. The lower one is an infinitive of some height, or a domain."""
    under = 'k' if domain else infinitive
    rest = ('a1', 'l0')
    return orders({'A1': 'a1', 'A2': 'a2', 'V1': (under, rest), 'V2': [('a2', t) for t in (['k', (('k', rest), rest)] if domain else [infinitive])]}, 'l0')


if __name__ == '__main__':
    for name, case in CASES.items():
        print(f'{name}: found {{}}, expected {{}}, the same: {{}}'.format(*check(*case)))
    found, expected, sizes = nested()
    print('adverb, think, [tense, verb, [Dem Num N]]: found', len(found), ', expected', prod(sizes), sizes, ', the same:', found == expected)
    words, goal, inner, _ = CASES['adverb, verb, [Dem Num A N]']
    print('The first one, if a noun phrase is not a domain:', len(orders({**words, 'Dem': ('n2', 'd')}, goal, 'ak')))
    for i in ('l0', 'l1', 'l5'):
        print(f'Clusters with an infinitive of height {i}, under a verb that gives l0:', sorted(map(' '.join, cluster(i))))
    print('With a finite clause:', sorted(map(' '.join, cluster(None, True))))
