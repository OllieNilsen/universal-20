"""Research for the second paper: nouns with a criterion of identity (Geach, Gupta 1980, Baker 2003). See ARROWS.md, findings 18 and 19.

The domain is a set of stages: bits of the lives of things. A person on two flights is two passengers but one person.
  adjective   a set of stages. It says what is red, and not what counts as the same one
  noun        a set of stages, and a criterion: a partition of the whole domain into things, which says which stages are stages of the same thing
  numeral     counts the things, so it needs the criterion. It gives a set of groups, and a group is just the stages in it
  dem         gives one of the groups
A word that is not itself lexical brings no information about particular stages. So what it gives has to be invariant: if the stages are permuted in a way that
leaves alone what the word takes, then what it gives is left alone too (the usual notion of a logical word, from Tarski).

python3 individuation.py"""
from itertools import chain, combinations, permutations, product

STAGES = tuple(range(5))
PERMUTATIONS = [dict(zip(STAGES, p)) for p in permutations(STAGES)]


def subsets(xs):
    xs = sorted(xs)
    return map(frozenset, chain.from_iterable(combinations(xs, n) for n in range(len(xs) + 1)))


def partitions(xs):
    xs = tuple(xs)
    if not xs:
        yield frozenset()
        return
    for others in subsets(xs[1:]):
        for rest in partitions(x for x in xs[1:] if x not in others):
            yield rest | {others | {xs[0]}}


CRITERIA = list(partitions(STAGES))


def things(noun):
    """The things that a noun is true of: stages of the same thing go together."""
    where, criterion = noun
    return {c & where for c in criterion if c & where}


def numeral(n, noun):
    return frozenset(frozenset().union(*c) for c in combinations(things(noun), n))


def moved(x, p):
    return frozenset(moved(y, p) for y in x) if isinstance(x, frozenset) else p[x]


def recoverable(given, where):
    """The criteria for the stages in where that a word which is not lexical could give, if it only knows given."""
    same = [p for p in PERMUTATIONS if moved(given, p) == given and moved(where, p) == where]
    return [c for c in partitions(sorted(where)) if all(moved(c, p) == c for p in same)]


def trivial(c):
    return len(c) <= 1 or all(len(x) == 1 for x in c)


def lost(n):
    """After a numeral: are the things of the noun still recoverable? {number of things: (nouns for which they are, nouns for which they are not)}."""
    out = {}
    for noun in ((frozenset(STAGES), c) for c in CRITERIA):
        k = len(things(noun))
        if k >= n:
            back = frozenset(things(noun)) in recoverable(numeral(n, noun), noun[0])
            yes, no = out.get(k, (0, 0))
            out[k] = (yes + back, no + (not back))
    return out


# Events: each happens at a set of times. Aspect takes a set of events and gives a set of times.
EVENTS = {'sing1': {1, 2}, 'dance1': {1, 2}, 'sing2': {3}, 'dance2': {4}}


def aspect(kind, events):
    after = lambda e: set(range(max(EVENTS[e]) + 1, 6))
    return frozenset(chain.from_iterable({'progressive': EVENTS[e], 'perfect': after(e)}[kind] for e in events))


def back_to_events():
    """The sets of events that a word which is not lexical can give, if it knows only when things happen."""
    names = sorted(EVENTS)
    same = [dict(zip(names, p)) for p in permutations(names) if all(EVENTS[a] == EVENTS[b] for a, b in zip(names, p))]
    return [s for s in subsets(names) if all(frozenset(p[e] for e in s) == s for p in same)]


def properties(k):
    """The properties of groups of k things that a word can have if it is not lexical: the sets of groups that no permutation of the things changes."""
    groups = [g for g in subsets(range(k)) if g]
    orbits = {frozenset(frozenset(p[x] for x in g) for p in permutations(range(k))) for g in groups}
    return [frozenset(chain.from_iterable(c)) for c in subsets_of(orbits)]


def subsets_of(xs):
    xs = list(xs)
    return chain.from_iterable(combinations(xs, n) for n in range(len(xs) + 1))


def only_number(k):
    """Does each of these properties depend only on how many things there are in a group?"""
    return all(len({g in q for g in subsets(range(k)) if len(g) == n}) == 1 for q in properties(k) for n in range(1, k + 1))


if __name__ == '__main__':
    everything = frozenset(STAGES)
    print('One set of stages, counted by different criteria:', sorted({len(things((everything, c))) for c in CRITERIA}))
    print('Criteria that a word can give for a set of 2, 3, 4 stages, if it is not lexical:',
          [[sorted(map(sorted, c)) for c in recoverable(frozenset(range(k)), frozenset(range(k)))] for k in (2, 3, 4)])
    passenger = (everything, frozenset(map(frozenset, ({0}, {1}, {2}, {3}, {4}))))
    person = (everything, frozenset(map(frozenset, ({0, 1}, {2, 3}, {4}))))
    print('Passengers:', len(things(passenger)), '; persons:', len(things(person)))
    tall = frozenset({0, 1, 2})
    print('Tall passengers:', len(things((passenger[0] & tall, passenger[1]))), '; tall persons:', len(things((person[0] & tall, person[1]))))
    for n in (1, 2, 3):
        print(f'After the numeral {n}, by how many things there are: the criterion can be recovered, or not', lost(n))
    dem = {k: [len(recoverable(frozenset({g}), g)), all(trivial(c) for c in recoverable(frozenset({g}), g))] for g in subsets(STAGES) if g for k in [len(g)]}
    print('After a demonstrative, by the size of the group: criteria that can be given, and are they all trivial?', dem)
    print('Singing and dancing:', *(f'{k}: {sorted(aspect(k, {"sing1"}))} and {sorted(aspect(k, {"dance1"}))}' for k in ('progressive', 'perfect')))
    print('Back from times to events:', [sorted(s) for s in back_to_events()])
    for k in (3, 4, 5):
        print(f'Groups of {k} things: {len(properties(k))} properties for words that are not lexical; only about number:', only_number(k), '; about single things:', len({frozenset(g for g in q if len(g) == 1) for q in properties(k)}))
