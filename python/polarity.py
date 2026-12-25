"""Research for the second paper: which types can be goals? See ARROWS.md, finding 9.

The system of incremental.py, with the choices made visible. In focused proof search (Andreoli 1992) an atomic type is positive or negative. If the argument
of a functor is positive, it must have been found already. If it is negative, it becomes a goal, which can be met by what has been found or by what comes.

  negative   the first letters of the atoms that are negative ('l': the levels, 'c': clauses, 'e': entities)
  compound   what a functor can do if it wants a functor (a lifted object wants a verb):
             'no': only take it;  'same': predict something of that type;  'suppose': suppose the argument, and predict the result (hypothetical reasoning)
  reach      a functor can take what was found last past a goal
Types: (x, y); ('box', x) as an argument: a goal for it is closed, so that nothing before it can be used until it is met;
(x, y, 'w') weak: takes only the very last thing, and so never predicts.

python3 polarity.py"""
from itertools import permutations, product

from incremental import fits
from open_lifting import avoids_213

BOX = 'box'
# items: ('f', type) found;  ('g', wanted, given, closed) a goal


def arrive(t, s, negative, compound, reach):
    k = negative, compound, reach
    yield s + (('f', t),)
    if s and s[-1][0] == 'g' and s[-1][2] is not None and fits(t, s[-1][1]):
        yield from arrive(s[-1][2], s[:-1], *k)
    if not isinstance(t, tuple):
        return
    x, y, weak = t[0], t[1], t[2:] == ('w',)
    closed = isinstance(x, tuple) and x[0] == BOX
    x = x[1] if closed else x
    for i in range(len(s) - 1, -1, -1):
        if s[i][0] == 'f':
            if fits(s[i][1], x):
                yield from arrive(y, s[:i] + s[i + 1:], *k)
            break
        if s[i][3] or not reach or weak:
            break
    if weak:
        return
    if isinstance(x, str):
        if x[0] in negative:
            yield s + (('g', x, y, closed),)
    elif compound == 'same':
        yield s + (('g', x, y, closed),)
    elif compound == 'suppose' and isinstance(x[1], str) and x[1][0] in negative:
        yield s + (('g', x[1], y, closed), ('f', x[0]))


def derives(types, goal, negative='lc', compound='no', reach=True):
    states = {(('g', goal, None, False),)}
    for t in types:
        states = {n for s in states for n in arrive(t, s, negative, compound, reach)}
    return any(len(s) == 2 and s[1][0] == 'f' and fits(s[1][1], goal) for s in states)


def orders(lexicon, goal, **k):
    return {o for o in permutations(lexicon) if derives([lexicon[w] for w in o], goal, **k)}


step = lambda i: (f'l{i - 1}', f'l{i}')
VERB = ('e', 'l0')
OBJECTS = {'plain': 'e', 'lifted': (VERB, 'l0'), 'marked': (VERB, 'l0', 'w')}


def noun(n, **k):
    return orders({n: 'l0', **{n - i: step(i) for i in range(1, n)}}, f'l{n - 1}', **k)


def objects(kind, **k):
    return {' '.join(o) for o in orders({'X': step(1), 'V': VERB, 'O': OBJECTS[kind]}, 'l1', **k)}


def topics(kind, over=('verb', 'clause'), **k):
    """A clause is a level of its own (c), and Fin is the word that makes one. The object can be lifted over the verb or over the clause."""
    out = set()
    for t in [t for n, t in (('verb', (VERB, 'l0')), ('clause', (('e', 'c1'), 'c2'))) if n in over]:
        t = t + (('w',) if kind == 'marked' else ())
        out |= {' '.join(o) for o in orders({'Fin': ('l1', 'c1'), 'X': step(1), 'V': VERB, 'O': t}, 'c1' if t[1] == 'l0' else 'c2', compound='suppose', **k)}
    return out


def clauses(box):
    """X think that V. The lower clause is C and V, and X belongs to the higher one."""
    return orders({'X': step(1), 'think': ((BOX, 'c'), 'l0') if box else ('c', 'l0'), 'C': ('m0', 'c'), 'V': 'm0'}, 'l1', negative='lcm')


def predicted_pronoun(adverbs):
    """The verb can predict its object. Compare the orders where the object follows the verb with those of a marked object."""
    adv = {f'X{i}': step(i) for i in range(1, adverbs + 1)}
    after = lambda os: {' '.join(o) for o in os if o.index('O') > o.index('V')}
    return [after(orders({**adv, 'V': VERB, 'O': OBJECTS[k]}, f'l{adverbs}', negative=n)) for k, n in (('plain', 'lce'), ('marked', 'lc'))]


if __name__ == '__main__':
    good = lambda n: {p for p in permutations(range(1, n + 1)) if avoids_213(p)}
    print('Noun phrases of 2 to 5 words')
    for negative, reach in product(('l', ''), (True, False)):
        print('  levels', 'negative' if negative else 'positive', '; reaching past a goal' if reach else '; no reaching', [len(noun(n, negative=negative, reach=reach)) for n in (2, 3, 4, 5)],
              'No 213' if noun(4, negative=negative, reach=reach) == good(4) else '')
    print('  no reaching, 3 words:', sorted(noun(3, reach=False)))
    print('Verb, object and adverb')
    for negative, compound in product(('l', 'le'), ('no', 'same', 'suppose')):
        print('  entities', 'negative' if 'e' in negative else 'positive', '; functors wanted:', compound, {k: sorted(objects(k, negative=negative, compound=compound)) for k in OBJECTS})
    print('Topics, with supposing:')
    for k in ('lifted', 'marked'):
        for over in ('verb', 'clause'):
            print('  ', k, 'over the', over, sorted(topics(k, (over,))))
    for box in (False, True):
        got = clauses(box)
        split = {' '.join(o) for o in got if abs(o.index('C') - o.index('V')) > 1}
        print('X think that V', 'with a box:' if box else 'without a box:', len(got), 'orders; with the lower clause split:', sorted(split))
    for x in (1, 2, 3):
        a, b = predicted_pronoun(x)
        print(x, 'adverbs: an object that the verb predicts', sorted(a) if x < 3 else len(a), 'the same as a weak pronoun' if a == b else ('weak pronoun', sorted(b)))
