"""Tuples next to lifting (FORMAL.md). A word may have two pieces, each with an ordinary type: a silent one where it combines,
and a pronounced one higher up. The one lifting rule applies to pieces, and does not know which are silent.
Pieces are numbered 1 (outermost) to n (the head)."""
from itertools import combinations, permutations

from derivations import frequencies
from open_lifting import avoids_213, derive, reductions

NP = ['Dem', 'Num', 'A', 'N']


def spoken(n, silent):
    """Every order of the pronounced pieces, from all derivations over n pieces. Checks the types."""
    out = set()
    for o in permutations(range(1, n + 1)):
        if avoids_213(o):
            types = sum((t for _, t in derive(o, n)[0]), ())
            assert ((n - 1, 0),) in reductions(types)
            out.add(tuple(x for x in o if x not in silent))
    return out


def raised(moves):
    """Noun phrase orders when each word in moves is pronounced higher: {word: the word it lands just above}."""
    pieces = [(w, False) if w in moves else (w, True) for w in NP]                # (word, pronounced)
    for w, above in moves.items():
        pieces.insert(next(i for i, (x, _) in enumerate(pieces) if x == above), (w, True))
    n = len(pieces)
    silent = {i + 1 for i, (_, p) in enumerate(pieces) if not p}
    return {' '.join(pieces[i - 1][0] for i in o) for o in spoken(n, silent)}


def two_series(pairs):
    """Cross-serial dependencies with one waiting phrase. Each verb is added together with its own argument: the verb to the
    main phrase, the argument to the waiting one, before it (lifted) or after it (basic). The same choice for every pair."""
    out = {}
    for v_first in (False, True):
        for a_first in (False, True):
            verbs, args = [], []
            for i in range(pairs, 0, -1):
                verbs, args = ([f'V{i}'] + verbs if v_first else verbs + [f'V{i}']), ([f'A{i}'] + args if a_first else args + [f'A{i}'])
            for lands_first in (False, True):
                name = f"verbs {'lifted' if v_first else 'basic'}, arguments {'lifted' if a_first else 'basic'}, waiting phrase {'taken by a lift' if lands_first else 'follows'}"
                out[name] = ' '.join(args + verbs if lands_first else verbs + args)
    return out


def clause(order, hierarchy):
    """Where can the silent pieces (in brackets) stand? All derivable orders of pieces that sound like `order`."""
    number = {p: i for i, p in enumerate(hierarchy, 1)}
    silent = [p for p in hierarchy if p.startswith('(')]
    found = []
    for places in permutations(range(len(hierarchy)), len(silent)):
        o = dict(zip(places, silent))
        rest = iter(order)
        full = [o[i] if i in o else next(rest) for i in range(len(hierarchy))]
        if avoids_213([number[p] for p in full]):
            found.append(' '.join(full))
    return found


if __name__ == '__main__':
    for n in range(2, 7):                                    # Lemma: silent pieces do not change what can be pronounced
        for size in range(1, n):
            for silent in combinations(range(1, n + 1), size):
                rest = [x for x in range(1, n + 1) if x not in silent]
                assert spoken(n, set(silent)) == {o for o in permutations(rest) if avoids_213(o)}
    print('Lemma checked for up to 6 pieces')
    freq = {o: int(r['languages']) for o, r in frequencies().items()}
    base = raised({})
    print(len(base), 'orders without tuples,', sum(freq[o] for o in base), 'languages')
    union = set(base)
    for w in NP[1:]:
        for above in NP[:NP.index(w)]:
            got = raised({w: above})
            union |= got
            print(f'{w} pronounced above {above}: {len(got)} orders, {sum(freq[o] for o in got)} languages. New:', ', '.join(f'{o} ({freq[o]})' for o in freq if o in got - base))
    print('Any one of these:', len(union), 'orders')
    print('\nThree pairs, one waiting phrase')
    for name, o in two_series(3).items():
        print(f'  {o}   {name}')
    print('\nClauses')
    H = ['kysset', 'har', 'jeg', 'ikke', 'henne', '(kysset)']
    for o in ('kysset har jeg henne ikke', 'kysset har jeg ikke henne'):
        print(' ', o, '->', clause(o.split(), H))
    print('  jeg har henne ikke kysset ->', clause('jeg har henne ikke kysset'.split(), ['jeg', 'har', 'ikke', 'henne', 'kysset']))
    print('  Ola har jeg ikke sett ->', clause('Ola har jeg ikke sett'.split(), ['Ola', 'har', 'jeg', 'ikke', '(Ola)', 'sett']))
    print('  kysset tror jeg ikke at han har henne ->', clause('kysset tror jeg ikke at han har henne'.split(), ['kysset', 'tror', 'jeg', 'ikke', 'at', 'han', 'har', 'henne', '(kysset)']))
