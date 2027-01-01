"""Objects, verbs and adverbs on the axioms of parts_and_time.py. See ARROWS.md, finding 114, and paper/parts.tex, section 6. A verb lacks its objects, and an adverb lacks the verb with none, some
or all of them.

Neeleman (2015) calls the word order facts here the opposite of Universal 20: adverbs are free where the object precedes the verb, but do not come between a verb and an object that follows it.
If the adverb is 1, the verb 2 and the object 3, the order that is excluded is 2-1-3, as in Universal 20, where it is *A Dem N.

FOLLOWS    once the verb has been heard, the objects that have not been heard follow at once, in the order in which the verb takes them
PRECEDES   what precedes the verb: any order if the objects are complete. If they lack the verb phrase, and adverbs do so too, the shuffles of two hierarchies, as in Dutch (Neeleman 2015: 15-18)
FRONT      a verb that lacks a phrase in which it is missing can have adverbs after it, and then they come in the order of the hierarchy
MIXED      if arguments lack such a phrase as well, what follows the verb are the same shuffles, as in Norwegian (Nilsen 2003: (189))
HEAVY      if an adjunct clause takes a smaller verb phrase than a sentence adverb, and only a heavy object makes up one that is this small, an ordinary object does not follow the adjunct
NOUNS      a noun that lacks its argument, like a Hebrew noun in the construct state, has nothing between the two if it comes first. If the argument takes the noun, an adjective can come in between
HOLMBERG   an object that lacks something does not precede the verb. One that lacks the verb phrase precedes an adverb before the verb only if the adverb can take the verb without it

python3 objects_and_adverbs.py"""
from itertools import combinations, permutations, product

import judgements
import parts_and_time as p

KINDS = {'C': 'complete', 'W': 'lacks something that it does not get', 'R': 'lacks the verb phrase'}
ORDERS = ['A V O', 'A O V', 'V O A', 'O A V', 'O V A', 'V A O']                         # 1-2-3, 1-3-2, 2-3-1, 3-1-2, 3-2-1 and 2-1-3


def nouns():
    """The orders that begin with the noun, if it lacks its argument, if the argument takes it, with or without its adjective, and if the argument takes it and cannot be left out."""
    noun, lacks = {'N': ['n'], 'A': [('n', 'a')]}, {'N': [('c', 'n')], 'A': [('n', 'a')], 'C': ['c']}
    choices = {'lacks': (lacks, 'a'), 'lacks one of two': ({**lacks, 'P': [('a', 'p')]}, 'p'), 'taken first': ({'N': ['m'], 'A': [('n', 'a')], 'C': [('m', 'n')]}, 'a'),
               'taken last': ({**noun, 'C': [('a', 'p')]}, 'p'), 'left out': ({'N': ['m'], 'A': [('n', 'a')]}, 'a')}
    return {name: sorted(''.join(o) for o in p.orders(lexicon, goal) if o[0] == 'N') for name, (lexicon, goal) in choices.items()}


def grammar(kinds, adverbs, levels):
    """kinds: what each object is like, in the order in which the verb takes them. levels: how many objects the verb can have when an adverb takes it."""
    asks = [f'o{i}' if k != 'W' else (f'x{i}', f'o{i}') for i, k in enumerate(kinds, 1)]
    verb = ['v']                                                                        # its types with no object, with one, and so on
    for a in reversed(asks):
        verb.insert(0, (a, verb[0]))
    lexicon = {'V': [verb[0]], **{f'O{i}': [asks[i - 1] if k != 'R' else (verb[i - 1], verb[i])] for i, k in enumerate(kinds, 1)}}
    return {**lexicon, **{f'A{a}': [(verb[j], verb[j]) for j in levels] for a in range(1, adverbs + 1)}}, 'v'


def follow_at_once(order):
    """Are the objects after the verb right after it, in the order in which it takes them?"""
    after = order[order.index('V') + 1:]
    objects = [w for w in after if w[0] == 'O']
    return list(after[:len(objects)]) == sorted(objects)


def grammars():
    """One to three objects of each kind, and one or two adverbs that are high, low or free."""
    for m, adverbs in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 1)):
        for kinds in product(KINDS, repeat=m):
            for levels in ([m], range(m), range(m + 1)):
                yield kinds, adverbs, levels


def follows():
    """FOLLOWS, for each of these grammars. Returns the number of grammars and of orders."""
    count = [0, 0]
    for kinds, adverbs, levels in grammars():
        words, goal = grammar(kinds, adverbs, levels)
        got = p.orders(words, goal)
        assert all(map(follow_at_once, got)), (kinds, levels, got)
        if set(kinds) == {'C'} and len(kinds) in levels:                                # PRECEDES, for complete objects
            assert {o for o in permutations(words) if o[-1] == 'V'} <= got, (kinds, levels)
        count = [count[0] + 1, count[1] + len(got)]
    return tuple(count)


def table():
    """The orders of an adverb, a verb and an object, for each kind of object, and for adverbs that take the finished phrase, the bare verb, or either."""
    short = lambda o: ' '.join(w[0] for w in o)
    return {(k, name): {short(o) for o in p.orders(*grammar(k, 1, levels))} for k in KINDS for name, levels in (('finished', [1]), ('bare', [0]), ('either', [0, 1]))}


def shuffles(*hierarchies):
    """Everything in one order, where each hierarchy keeps its own."""
    if len(hierarchies) == 1:
        return [tuple(hierarchies[0])]
    first, rest = hierarchies[0], shuffles(*hierarchies[1:])
    n = len(first) + len(rest[0])
    out = []
    for places in combinations(range(n), len(first)):
        for r in rest:
            one, two = iter(first), iter(r)
            out.append(tuple(next(one) if i in places else next(two) for i in range(n)))
    return out


def dutch(arguments=('S', 'IO', 'DO'), adverbs=('toen', 'snel'), final=True, derives=p.derivable):
    """The orders of a verb, arguments and adverbs that all lack a verb phrase. The type of a verb phrase says how many of each it has. From the highest to the lowest.
    final: no smaller verb phrase is complete, so what takes it is heard before it. Each word takes what the types let it take in one of the shuffles, so it is enough to try these."""
    m, n = len(arguments), len(adverbs)
    phrase = lambda j, k: f'v{j}{k}' if (j, k) == (m, n) or not final else ('x', f'v{j}{k}')
    got = set()
    for scope in shuffles(arguments, adverbs):                                          # from the highest to the lowest
        types, j, k = {'V': phrase(0, 0)}, 0, 0
        for w in reversed(scope):
            now, (j, k) = phrase(j, k), (j + (w in arguments), k + (w in adverbs))
            types[w] = (now, phrase(j, k))
        got |= {o for o in permutations(types) if derives(tuple(types[w] for w in o), phrase(m, n))}
    return got


def front():
    """FRONT, for objects that lack something, as in Norwegian, and can also be a verb phrase without its verb, and for those that cannot. X1 is lower than X2."""
    between = lambda o: any(o.index('V') < o.index(w) < o.index('O') for w in o if w[0] == 'X')
    out = {}
    for name, objects in (('full', [p.WEAK, ('v', 'l0')]), ('weak', [p.WEAK])):
        for n in (1, 2):
            out[name, n] = sorted(' '.join(o) for o in p.orders(*p.clause(n, objects, (p.WEAK, 'l0'))) if between(o))
    return out


def norwegian(arguments=('S', 'IO', 'DO'), adverbs=('ikke', 'lenger'), orders=None, derives=p.derivable):
    """MIXED. A finite verb that lacks a phrase in which it is missing, and arguments and adverbs that do so too, apart from the lowest, which makes up such a phrase by itself.
    The types say how many arguments and adverbs the phrase has, as in dutch(). orders: the ones to try. All of them if it is left out."""
    missing, got = lambda j, k: ('v', f'v{j}{k}'), set()
    for scope in shuffles(arguments, adverbs):
        types, j, k = {}, 0, 0
        for w in reversed(scope):
            now, (j, k) = missing(j, k), (j + (w in arguments), k + (w in adverbs))
            types[w] = (now, missing(j, k)) if types else missing(j, k)
        types['V'] = (missing(j, k), 's')
        got |= {o for o in orders or permutations(types) if derives(tuple(types[w] for w in o), 's')}
    return got


# (189) in Nilsen (2003), after therefore: gave, Jens, Kari and the chicken, and evidently (a1), not (a4) and any longer (a5). Is it good, and the order
NILSEN = {name: (bool(good), ('V', *words[2:])) for name, good, words in judgements.D if name.startswith('189')}


def nilsen():
    """Those that are allowed."""
    got = norwegian(('S', 'I', 'O'), ('a1', 'a4', 'a5'), [o for _, o in NILSEN.values()])
    return [name for name, (_, o) in NILSEN.items() if o in got]


def heavy():
    """HEAVY. A finite verb in front, aldri (never), an adjunct clause with uten (without), and an object. The verb is missing from x, a verb phrase without the object, from g, a small one with
    the object, and from h, a large one. The orders for an ordinary object, and for a heavy one, which can also be a small verb phrase without its verb."""
    x, g, h = ('v', 'x'), ('v', 'g'), ('v', 'h')
    words = {'V': [(h, 's')], 'aldri': [x, (x, x), (g, h), (h, h)], 'uten': [x, (g, h)]}
    return {name: sorted(' '.join(o) for o in p.orders({**words, 'O': [h, (x, h), *more]}, 's')) for name, more in (('ordinary', []), ('heavy', [g]))}


def holmberg():
    """HOLMBERG. For one and two adverbs: how many orders have the object before the verb, and how many have an adverb in between."""
    out = {}
    for kind, (name, levels), n in product('WR', (('finished', [1]), ('either', [0, 1])), (1, 2)):
        ov = [o for o in p.orders(*grammar(kind, n, levels)) if o.index('O1') < o.index('V')]
        out[kind, name, n] = len(ov), sum(any(o.index('O1') < o.index(w) < o.index('V') for w in o if w[0] == 'A') for o in ov)
    return out


def two_structures():
    """V O A has two structures if the object can also take a phrase in which the verb is missing: [V O] A, and V [O A], as in Larson (1988). V A O has none."""
    lexicon = {'V': [('o', 'c'), (('v', 'c'), 'c')], 'O': ['o', (('v', 'c1'), ('v', 'c'))], 'A': [('c', 'c'), (('o', 'c'), ('o', 'c')), ('v', 'c1')]}
    return {' '.join(o): sum(p.next_word(s, 3) for t in product(*(lexicon[w] for w in o)) for s in p.structures(t, 'c')) for o in permutations(lexicon)}


if __name__ == '__main__':
    print('FOLLOWS holds in %d grammars with %d orders' % follows())
    print(f"{'':52}", *(f'{o:6}' for o in ORDERS))
    for (k, name), got in table().items():
        print(f"{'object ' + KINDS[k]:44}{name:8}", *(f"{o if o in got else '-':6}" for o in ORDERS))
    got = dutch()
    print('PRECEDES, Dutch:', len(got), 'of the 720 orders of a verb, three arguments and two adverbs. They are the shuffles, with the verb last:',
          got == {(*s, 'V') for s in shuffles(('S', 'IO', 'DO'), ('toen', 'snel'))}, *(' '.join(o) for o in sorted(got)), sep='\n    ')
    print('FRONT, adverbs between the verb and an object that follows them:', front())
    got = norwegian()
    print('MIXED, Norwegian:', len(got), 'of 720 orders. They are the shuffles, with the verb first:', got == {('V', *s) for s in shuffles(('S', 'IO', 'DO'), ('ikke', 'lenger'))})
    print('    Nilsen (2003): good', *(n for n, (good, _) in NILSEN.items() if good), '| allowed', *nilsen(), '| orders of these words', len(shuffles('SIO', 'abc')))
    print('HEAVY, orders of a finite verb, never, an adjunct clause and an object:', heavy())
    print('NOUNS, orders of a noun, an adjective, an argument C and a prepositional phrase P, with the noun first:', nouns())
    print('HOLMBERG, orders with the object before the verb, and with an adverb in between:', *(f'object {KINDS[k]}, {n} adverb(s), {name}: {x}' for (k, name, n), x in holmberg().items()), sep='\n    ')
    print('structures if an object can take a phrase without the verb:', two_structures())
