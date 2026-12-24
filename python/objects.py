"""Holmberg's Generalization as a corollary, and the order of clitics. An exhaustive check of the two propositions in the paper.

One verb V, its objects, and modifiers X1, X2, ... above them (adverbs, subjects, auxiliaries; X1 is the lowest).
An object is of one of three kinds:
  lexicon    lifted over the verb in the lexicon, (e -o o) -o o: full noun phrases
  inference  a plain e that has to be lifted over the verb by an inference: Norwegian weak pronouns
  never      a plain e that is only an argument: French and Italian clitics
Only the two rules of the paper are used, with composition past any number of open arguments. No conditions on Norwegian or Romance are assumed.
The verb never waits, or may wait and land anywhere. Objects never wait.

python3 objects.py"""
from itertools import permutations

from open_lifting import avoids_213
from simple import tails, wants

SIZES = ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (1, 4), (2, 3))
KINDS = ('lexicon', 'inference', 'never')


def level(i):
    return f'l{i}'                                            # l0 is the verb phrase with its objects (o in the paper)


def fits(have, want):
    return have == want or isinstance(have, str) and isinstance(want, str) and have[0] == want[0] == 'l' and int(have[1:]) <= int(want[1:])


def orders(kinds, k, verb_waits=False, any_result=False):
    """All orders of V, one object O1, O2, ... for each of the kinds (O1 is what the verb wants first), and X1 ... Xk.
    any_result: an object lifted by an inference can want any phrase that wants an e, (e -o y) -o y, and it can take a lifted phrase itself.
    The object still obeys Holmberg's Generalization, but the modifiers may come in orders with a 2-1-3 pattern."""
    n = len(kinds)
    frame = [level(0)]                                        # frame[i]: the verb phrase that still wants its last i objects
    for i in range(n, 0, -1):
        frame.append((f'e{i}', frame[-1]))
    frame.reverse()                                           # frame[i]: after i objects
    goal, words, start = level(k), set(), []
    names = ['V'] + [f'O{i + 1}' for i in range(n)] + [f'X{i + 1}' for i in range(k)]
    start.append([frame[0]])
    words.add(frame[0])
    for i, kind in enumerate(kinds):
        e = f'e{i + 1}'
        if kind == 'lexicon':
            start.append([(frame[i], frame[i + 1])])
            words.add((frame[i], frame[i + 1]))
        elif kind == 'never':
            start.append([e])
        else:
            results = [frame[i + 1]]                          # over the verb. The lifted type is not that of a word, so the object cannot take a lifted phrase
            if any_result:
                words.add((frame[i], frame[i + 1]))
                results += [level(j) for j in range(1, k + 1)]
                for m in range(i + 2, n + 1):
                    results += [(f'e{m}', y) for y in results]
            start.append([((e, y), y) for y in dict.fromkeys(results)])
    for i in range(k):
        start.append([(level(i), level(i + 1))])
        words.add((level(i), level(i + 1)))
    table, full = {}, (1 << len(names)) - 1

    def add(mask, item):
        cell = table.setdefault(mask, set())
        if item not in cell:
            cell.add(item)
            t, w, m = item
            if w:
                add(mask, (t, (), w + m))                     # the verb lands
    for i, types in enumerate(start):
        for t in types:
            add(1 << i, (t, (), (names[i],)))
            if verb_waits and i == 0:
                add(1, (t, ('V',), ()))
    for mask in range(1, full + 1):
        sub = (mask - 1) & mask
        while sub:
            for ft, fw, fm in list(table.get(sub, ())):
                if isinstance(ft, tuple):
                    for gt, gw, gm in list(table.get(mask ^ sub, ())):
                        for s, x in tails(gt):
                            if fits(x, ft[0]):
                                t = wants(s, ft[1])
                                add(mask, (t, gw + fw, gm + fm))                               # basic
                                plain = isinstance(gt, str) and gt[0] == 'e'                   # a plain e is not lifted here
                                if ft in words and not plain:                                  # lifted: one word
                                    add(mask, (t, fw + gw, fm + gm))
            sub = (sub - 1) & mask
    return {m for t, w, m in table.get(full, ()) if not w and isinstance(t, str) and fits(t, goal)}


def before(order, *names):
    places = [order.index(x) for x in names]
    return places == sorted(places)


def holmberg(order, objects, k):
    """If an object precedes a modifier, so does the verb."""
    return all(order.index('V') < order.index(f'X{j}') for i in range(1, objects + 1) for j in range(1, k + 1) if order.index(f'O{i}') < order.index(f'X{j}'))


def no_213(objects, k):
    """The orders without a 2-1-3 pattern: the verb is innermost, then the objects, then the modifiers."""
    number = {'V': objects + k + 1, **{f'O{i}': k + objects + 1 - i for i in range(1, objects + 1)}, **{f'X{j}': k + 1 - j for j in range(1, k + 1)}}
    return {p for p in permutations(number) if avoids_213([number[w] for w in p])}


if __name__ == '__main__':
    print('Two objects and no modifier:')
    for kind in KINDS:
        for waits in (False, True):
            print(f'  {kind:9}, verb {"may wait" if waits else "never waits":11}:', sorted(' '.join(o) for o in orders((kind, kind), 0, waits)))
    print('Lifted for any result:', all(holmberg(o, n, k) for n, k in SIZES for w in (False, True) for o in orders(('inference',) * n, k, w, any_result=True)),
          '(Holmberg);', sorted(' '.join(o) for o in orders(('inference',), 2, any_result=True) - no_213(1, 2)), 'have a 2-1-3 pattern')
    for n, k in SIZES:
        for kind in KINDS:
            for waits in (False, True):
                got = orders((kind,) * n, k, waits)
                objects = [f'O{i}' for i in range(1, n + 1)]
                print(f'{n} object(s), {k} modifier(s), {kind:9}, verb {"may wait" if waits else "never waits":11}: {len(got):3} orders;',
                      'Holmberg holds' if all(holmberg(o, n, k) for o in got) else 'Holmberg fails',
                      '| object always after V' if all(o.index('V') < o.index(x) for o in got for x in objects) else
                      '| object always before V' if all(o.index('V') > o.index(x) for o in got for x in objects) else '| either side of V',
                      '| = No 213' if got == no_213(n, k) else '| inside No 213' if got <= no_213(n, k) else '',
                      '' if n == 1 else '| always O2 O1' if all(before(o, 'O2', 'O1') for o in got) else '| always O1 O2' if all(before(o, 'O1', 'O2') for o in got) else '| O1 and O2 in either order')
                if (n, k) == (1, 1):
                    print('     ', sorted(' '.join(o) for o in got))
