"""Research for the second paper: do real noun phrase meanings support levels, and the ban on lowering? See ARROWS.md, finding 17.

Textbook meanings. Things are groups of atoms, written as frozensets, and a phrase means a set of groups.
  noun           all groups made of cats: cumulative, since two groups of cats together are a group of cats (number-neutral)
  adjective      small, of each member;  or heavy, of the group as a whole
  numeral        the groups with two members
  demonstrative  the one that is pointed at
Kinds of sets:  cumulative  closed under putting together;  quantized  no member is a proper part of another (Krifka);  single  at most one member

python3 narrowing.py"""
from itertools import chain, combinations, product

ATOMS = range(4)
GROUPS = [frozenset(c) for n in range(1, len(ATOMS) + 1) for c in combinations(ATOMS, n)]


def cumulative(p):
    return all(a | b in p for a in p for b in p)


def quantized(p):
    return not any(a < b for a in p for b in p)


def single(p):
    return len(p) <= 1


def each(atoms):
    return {g for g in GROUPS if g <= atoms}


def words(small, heavy, pointed):
    """Functions from sets to sets. heavy: a weight for each atom, and a group is heavy if it weighs three or more."""
    return {'A': lambda p: p & each(small), 'A of the group': lambda p: {g for g in p if sum(heavy[a] for a in g) >= 3},
            'Num': lambda p: {g for g in p if len(g) == 2}, 'Dem': lambda p: p & {pointed}}


def subsets(xs):
    xs = list(xs)
    return map(frozenset, chain.from_iterable(combinations(xs, n) for n in range(len(xs) + 1)))


def models():
    for cats, small, pointed in product(subsets(ATOMS), subsets(ATOMS), GROUPS):
        if len(cats) > 1:
            for heavy in ((1, 1, 1, 1), (3, 1, 1, 1), (2, 1, 2, 1)):
                yield each(cats), words(small, heavy, pointed)


def forget(p):
    """A numeral that lowers: from the groups of two cats back to all groups of cats. Everything that can be put together from the parts."""
    return each(frozenset().union(*p)) if p else set()


def pairs():
    """For each inner word x and outer word y: does the order ever matter, and can y still add something after x?"""
    names = ('A', 'A of the group', 'Num', 'Dem')
    matters, adds = set(), set()
    for noun, w in models():
        for x in names:
            inner = w[x](noun)
            for y in names:
                got = w[y](inner)
                if got != w[x](w[y](noun)):
                    matters.add((x, y))
                if got and got != inner:                                                        # not empty, and less than before
                    adds.add((x, y))
    return names, matters, adds


if __name__ == '__main__':
    checked = [(noun, w) for noun, w in models()]
    print(len(checked), 'models')
    print('Every word gives a part of what it takes:', all(f(noun) <= noun for noun, w in checked for f in w.values()))
    kinds = {'the noun': lambda n, w: n, 'A N': lambda n, w: w['A'](n), 'heavy N': lambda n, w: w['A of the group'](n), 'Num N': lambda n, w: w['Num'](n), 'Dem Num N': lambda n, w: w['Dem'](w['Num'](n))}
    for name, f in kinds.items():
        print(f'  {name:10}', *(k.__name__ for k in (cumulative, quantized, single) if all(k(f(*m)) for m in checked)))
    two = [(noun, w['Num'](noun)) for noun, w in checked]
    print('A numeral that lowers has a meaning: from Num N back to N', all(forget(t) == noun for noun, t in two), '; is this a part of what it takes?', any(forget(t) <= t for _, t in two))
    print('Can a part of a quantized set be cumulative, with more than one member?',
          any(cumulative(q) and len(q) > 1 for p in {frozenset(t) for _, t in two} for q in subsets(p)))
    names, matters, adds = pairs()
    print('Does the order of two words ever matter?', sorted(tuple(sorted(p)) for p in matters if p[0] <= p[1]) or 'no')
    print('Can the outer word add anything?')
    for x in names:
        print(f'  after {x:15}', {y: (x, y) in adds for y in names if y != x})
