"""Research for the second paper: no verb clusters across a finite clause, from the hierarchy alone? REFUTED: see ARROWS.md, finding 26.
If infinitives are bigger than participles, a participle over an infinitive lowers, but the two form clusters (participle() below).
The grammar that is kept is complete.py, where it is stipulated which phrases are closed.

There is no list of arguments here. Both clauses use the same levels: l0 for verb phrases, l1 with an adverb, l9 with finite tense.
A word climbs if what it gives is at least as high in the hierarchy as what it takes, and in the same hierarchy. Otherwise it lowers.
Only words that climb can predict. What a word that lowers takes is closed: nothing in it can have been taken across a goal that is still open.
A verb over an infinitive takes l0 and gives l0. A verb over a finite clause takes l9 and gives l0, since its own adverbs and tense come on top of it.

python3 finite.py"""
from itertools import permutations

from incremental import fits
from open_lifting import avoids_213


def height(t):
    """(hierarchy, level): l for clauses, n for noun phrases."""
    return (t[0], int(t[1:])) if isinstance(t, str) and t[0] in 'ln' else None


def final(t):
    """The phrase that a word builds in the end. A lifted phrase, (x -o y) -o y, counts as the x that it is."""
    while isinstance(t, tuple):
        t = t[0][0] if isinstance(t[0], tuple) else t[1]
    return t


def climbs(t):
    x, y = height(t[0]), height(final(t[1]))
    return x is not None and y is not None and x[0] == y[0] and x[1] <= y[1]


def arrive(t, over, s, rule):
    """rule: 'all' words can predict, only those that 'climb', or only those, and what is taken by the others is 'closed'."""
    lifted = isinstance(t, tuple) and isinstance(t[0], tuple) and not climbs(t[0])
    if rule == 'closed' and lifted and over:
        return
    yield s + (('f', t, over),)
    if s and s[-1][0] == 'g' and s[-1][2] is not None and fits(t, s[-1][1]) and not (rule == 'closed' and over > 1 and s[-1][4]):
        yield from arrive(s[-1][2], max(over - 1, 0) + s[-1][3], s[:-1], rule)
    if not isinstance(t, tuple):
        return
    x, y = t
    past = 0
    for i in range(len(s) - 1, -1, -1):
        if s[i][0] == 'f':
            if fits(s[i][1], x) and not (rule == 'closed' and not isinstance(x, tuple) and not climbs(t) and s[i][2]):
                yield from arrive(y, max(over, s[i][2], past), s[:i] + s[i + 1:], rule)
            break
        past += 1
    if height(x) is not None and (climbs(t) or rule == 'all'):
        yield s + (('g', x, y, over, not climbs(t)),)


def orders(lexicon, goal, rule='closed'):
    names, out = list(lexicon), set()

    def go(o, states):
        if not states:
            return
        if len(o) == len(names):
            if any(len(s) == 2 and s[1][0] == 'f' and fits(s[1][1], goal) for s in states):
                out.add(o)
            return
        for w in names:
            if w not in o:
                go((*o, w), {n for s in states for n in arrive(lexicon[w], 0, s, rule)})
    go((), {(('g', goal, None, 0, False),)})
    return out


def sentences(finite, adverb=False, rule='closed'):
    """V1 with a name A1 and a clause under it: V2 with a name A2, and finite tense (T2) if finite. An adverb X, which belongs to the higher clause."""
    out = set()
    under, top = 'l9' if finite else 'l0', 'l0'
    words = {'A1': 'a1', 'A2': 'a2', 'V1': (under, ('a1', 'l0')), 'V2': ('a2', 'l0'), **({'X': ('l2', 'l3')} if adverb else {})}
    if adverb:                                                                                 # only V1 gives what X wants
        words['V1'], words['X'], top = (under, ('a1', 'l2')), ('l2', 'l3'), 'l3'
    rest = words['V1'][1]
    for tense in [('l0', 'l9'), ('l0', (('l9', rest), rest))] if finite else [None]:
        out |= orders({**words, **({'T2': tense} if finite else {})}, top, rule)
    return out


def participle(infinitive, rule='closed'):
    """A participle V1 (which gives l0) over an infinitive V2 of the given height, each with a name."""
    return orders({'A1': 'a1', 'A2': 'a2', 'V1': (infinitive, ('a1', 'l0')), 'V2': ('a2', infinitive)}, 'l0', rule)


def with_object(adjective=False, rule='closed'):
    """An adverb X, a verb, and an object Dem (A) N. The verb takes the top of the noun's hierarchy, n3, and gives the bottom of its own."""
    top, out = 'n1' if adjective else 'n0', set()
    for dem in ((top, 'n3'), (top, (('n3', 'l0'), 'l0'))):
        out |= orders({'X': ('l0', 'l1'), 'V': ('n3', 'l0'), 'Dem': dem, 'N': 'n0', **({'A': ('n0', 'n1')} if adjective else {})}, 'l1', rule)
    return out


def split(o):
    at = [o.index(w) for w in ('A2', 'V2', 'T2') if w in o]
    return max(at) - min(at) + 1 != len(at)


def needs_lowering(tense=9):
    """If the verb over a finite clause climbs, can tense or an adverb still come on top of it? What it can give, for each possible type (l9 -> li)."""
    return {i: fits(f'l{i}', f'l{tense - 1}') for i in range(tense + 1)}


if __name__ == '__main__':
    print('What a verb over a finite clause (l9) can give, so that its own tense can take it:', [i for i, ok in needs_lowering().items() if ok])
    for adverb in (False, True):
        for finite in (False, True):
            got = {rule: sentences(finite, adverb, rule) for rule in ('all', 'climb', 'closed')}
            print('Over a finite clause' if finite else 'Over an infinitive  ', 'with an adverb' if adverb else '              ', {k: (len(g), sum(map(split, g))) for k, g in got.items()}, '(orders, how many are split)')
            if finite:
                print('    split:', {k: sorted(' '.join(o) for o in g if split(o))[:6] for k, g in got.items()})
    noun = orders({4: 'l0', **{4 - i: (f'l{i - 1}', f'l{i}') for i in (1, 2, 3)}}, 'l3')
    print('Noun phrases of four words:', len(noun), 'No 213:', noun == {p for p in permutations(range(1, 5)) if avoids_213(p)})
    print('Over an infinitive:', sorted(map(' '.join, sentences(False))))
    import complete
    for a in (False, True):
        print('An adverb, a verb and an object:', {k: (len(g), sum(map(complete.apart, g))) for k in ('all', 'climb', 'closed') for g in [with_object(a, k)]}, 'the same as with a list:', with_object(a) == complete.noun_phrase(True, True, a))
    print('A participle over an infinitive, of the same size, and bigger:', *(sorted(map(' '.join, participle(i))) for i in ('l0', 'l1')))
