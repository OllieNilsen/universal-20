"""What is left to assume if functors follow, if they precede, or if each word has its own side?

For each area there is a set of orders that should be derived, and no others. The program tries every choice of types for the words and every set of
conditions, and prints the smallest sets of conditions that work. The areas are small: a verb V, an object O (or two), and one or two modifiers X above it.

A step joins a functor F: x -o y and a phrase G: s -> x. It is of one of two kinds, seen from the modifier or verb and what it combines with:
  direct   F is the functor by its own type
  lifted   G is lifted over F in the derivation
follow:  direct G F, lifted F G.     precede: direct F G, lifted G F.     sides: direct F G or G F as F's own type says, never lifted in the derivation.
A word can also be lifted in the lexicon. It is then a functor like any other.

One word is assumed throughout, since the noun phrase needs it: what precedes the phrase it applies to is a single word (in a lifted step if functors
follow, in a direct step if they precede or have sides). An object has a simple type e, or is a functor: 'lifted' over the verb, (e -o o) -o o, or 'high',
(e -o y) -o y for any level y, which is what a clitic is if functors precede. More conditions:
  level       a phrase is lifted in the derivation only over a word that wants a level. With one word, this is One step
  entity      weaker: only an object e is not lifted in the derivation
  object      an object that is a functor does not take a verb phrase directly in front of it (follow: lifted step) or after it (precede: direct step)
  adjacent    a verb phrase is not lifted over a single object that is a functor
An object can also be 'marked': lifted, but its open argument is not passed on (One lift in the paper). This is a property of the word, so it is a choice of type.

python3 systems.py"""
from functools import cache
from itertools import combinations, permutations, product

from open_lifting import avoids_213
from simple import tails, wants

CONDITIONS = ('level', 'entity', 'object', 'adjacent')
E, VERB, LIFTED = 'e', ('e', 'l0'), (('e', 'l0'), 'l0')
# words with types, the orders that should be derived, and those that should not (None: all others). S is a low subject, which takes a verb that wants its object
# and gives one. X2 is the finite auxiliary: kysset har jeg 'a ikke, *kysset har jeg ikke 'a.
AREAS = {
    'noun phrases': (('X3', 'X2', 'X1', 'N'), None, None),
    'full objects': (('X1', 'V', 'O'), {'V O X1', 'V X1 O', 'X1 V O'}, None),
    'weak pronouns': (('X1', 'V', 'O'), {'V O X1', 'X1 V O'}, None),
    'weak pronouns left by a fronted verb': (('X2', 'X1', 'S', 'V', 'O'), {'V X2 S O X1'}, {'V X2 S X1 O'}),
    'clitics, prefixes, adjectival participles': (('X1', 'V', 'O'), {'O V X1', 'O X1 V', 'X1 O V'}, None),
}


def fits(a, b):
    return a == b or isinstance(a, str) and isinstance(b, str) and a[0] == b[0] == 'l' and int(a[1:]) <= int(b[1:])


def orders(words, direction, on, objects=('plain',), sides=None):
    """All orders. objects: the types that O can have. sides: for each word with an argument, the sides on which it takes it ('L', 'R')."""
    n = len(words)
    goal = f'l{sum(w[0] == "X" for w in words)}'

    def types(w):
        if w == 'N':
            return ['l0']
        if w[0] == 'X':
            return [(f'l{int(w[1]) - 1}', f'l{w[1]}')]
        if w == 'S':
            return [(VERB, VERB)]
        return [VERB] if w == 'V' else [t for k in objects for t in dict(plain=[E], lifted=[LIFTED], marked=[LIFTED], high=[((E, f'l{i}'), f'l{i}') for i in range(len(words) - 1)])[k]]
    table = {1 << i: {(t, (w,), w == 'O' and t != E, w) for t in types(w)} for i, w in enumerate(words)}   # type, string, is a lifted object still open?, whose slot
    for mask in range(1, 1 << n):
        cell = table.setdefault(mask, set())
        sub = (mask - 1) & mask
        while sub:
            for ft, fs, fo, fh in table.get(sub, ()):
                if not isinstance(ft, tuple):
                    continue
                for gt, gs, go, gh in table.get(mask ^ sub, ()):
                    for s, x in tails(gt):
                        if not fits(x, ft[0]):
                            continue
                        still = go and bool(s)
                        if still and 'marked' in objects:
                            continue
                        item = lambda string: (wants(s, ft[1]), string, still, fh if not s else gh)
                        single, bare = len(fs) == 1, fo and len(fs) == 1
                        if direction == 'sides':
                            if 'R' in sides[fh] and single:
                                cell.add(item(fs + gs))
                            if 'L' in sides[fh]:
                                cell.add(item(gs + fs))
                            continue
                        blocked = 'entity' in on and x == E or 'level' in on and not isinstance(ft[0], str) or 'level' in on and ft[0] == E
                        blocked = blocked or bare and 'adjacent' in on and direction == 'precede'
                        kept = not (bare and 'object' in on)
                        if direction == 'follow':
                            cell.add(item(gs + fs))
                            if single and not blocked and kept:
                                cell.add(item(fs + gs))
                        else:
                            if single and kept:
                                cell.add(item(fs + gs))
                            if not blocked:
                                cell.add(item(gs + fs))
            sub = (sub - 1) & mask
    return {' '.join(s) for t, s, _, _ in table[(1 << n) - 1] if isinstance(t, str) and fits(t, goal)}


def right(area, direction, on, kinds, sides=None):
    """Are the good orders derived, and none of the bad ones?"""
    words, good, bad = AREAS[area]
    got = orders(words, direction, on, kinds, sides)
    if good is None:
        good = {' '.join(p) for p in permutations(words) if avoids_213([words.index(w) + 1 for w in p])}
    return good <= got and not got & bad if bad else good == got


KINDS = [('plain',), ('lifted',), ('marked',), ('high',), ('plain', 'lifted'), ('plain', 'marked'), ('plain', 'high')]


@cache
def choices(area, direction, on):
    """The types of the object, and the sides of the words, that work under these conditions."""
    words = AREAS[area][0]
    out = []
    for k in KINDS if 'O' in words else KINDS[:1]:
        takers = [w for w in words if w != 'N' and not (w == 'O' and k == ('plain',))]
        for v in product(*(('LR',) if w[0] == 'X' else ('L', 'R', 'LR') for w in takers)) if direction == 'sides' else [()]:
            if right(area, direction, on, k, dict(zip(takers, v))):
                out.append((k, {w: x for w, x in zip(takers, v) if w[0] != 'X'}))
    return out


def smallest(areas, direction):
    """The smallest sets of conditions under which every one of the areas has a choice that works."""
    for size in range(len(CONDITIONS) + 1):
        out = [c for c in combinations(CONDITIONS, size) if all(choices(a, direction, c) for a in areas)]
        if out:
            return out
    return []


def place(direction, kind, sides=None):
    """Where can an object of this kind stand, with only a verb? For Universal 25."""
    return orders(('V', 'O'), direction, ('level',), (kind,), sides)


if __name__ == '__main__':
    print('Object and verb, with one word + level:', {d: {k: sorted(place(d, k)) for k in ('plain', 'lifted')} for d in ('follow', 'precede')})
    print('With sides, a plain object:', {v: sorted(place('sides', 'plain', {'V': v})) for v in 'LR'}, '\n')
    show = lambda c: ' + '.join(('one word', *c))
    for area in AREAS:
        print(f'\n{area}')
        for direction in ('follow', 'precede', 'sides'):
            for c in smallest([area], direction) or print(f'  {direction:8} no choice works') or []:
                print(f'  {direction:8} {show(c):32}', '; '.join(f"{' or '.join(k)} {v or ''}" for k, v in choices(area, direction, c)))
    print('\nOne set of conditions for all areas')
    for direction in ('follow', 'precede', 'sides'):
        for c in smallest(AREAS, direction) or print(f'  {direction:8} none') or []:
            print(f'  {direction:8} {show(c)}')
            for area in list(AREAS)[1:]:
                print(f'           {area:42}', '; '.join(f"{' or '.join(k)} {v or ''}" for k, v in choices(area, direction, c)))
