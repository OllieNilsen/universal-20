"""Every modifier has one type, which follows the phrase. An order with a modifier in front comes from
lifting the phrase: the phrase takes the modifier, instead of the modifier taking the phrase.

    red    n0^r n1               needs a noun on its left
    books  n0  ->  n1^r n0^rr n1     lifted: needs such an adjective on its left

The result of a lifted phrase can be lifted again. Lifting belongs to the word that completes the phrase,
so only the last simple type of a word changes. It is a lexical rule: the free pregroup rules do not give it,
because it changes the order.
"""
from itertools import combinations, permutations, product

from derivations import all_derivations, for_web, show
from grammar import R, T, WORDS, con
from published_rankings import AN2023
from stops import features

UP = {v: k for k, v in R.items()}


def lifts(t):
    """The type itself, and each way to lift its result so that it takes one or more further modifiers."""
    k = next((i for i, (b, n) in enumerate(t) if n == 0 and b in R), None)
    if k is None:
        return [(0, t)]
    level, out = R[t[k][0]], []
    for size in range(4 - level):
        for levels in combinations(range(level + 1, 4), size):
            new = tuple(x for j in levels for x in ((UP[j], 1), (UP[j - 1], 2))) + ((UP[levels[-1]] if levels else t[k][0], 0),)
            out.append((size, t[:k] + new + t[k + 1:]))
    return out


BASIC = {'N': T('n0'), 'A': T('n0^r n1'), 'Num': T('n1^r n2'), 'Dem': T('n2^r n3')}
FORMS = {w: [('', ((t, (w,)),), n) for n, t in lifts(BASIC[w])] for w in WORDS}
WAIT = {'A': 'a', 'Num': 'u'}
HOSTS = {'A': [], 'Num': ['a'], 'Dem': ['a', 'u', 'u a', 'a u'], 'N': []}


def full_forms():
    out = {w: list(FORMS[w]) for w in WORDS}
    for w in WORDS:
        for h in HOSTS[w]:
            out[w] += [('hosts', ((t, (w,)),), n) for n, t in lifts(BASIC[w] + T(h))]
        if w in WAIT:
            out[w] += [('detoured', ((t, ()), (T(WAIT[w] + '^r'), (w,))), n) for n, t in lifts(BASIC[w])]
    return out


def reduce(t, memo={}):
    """Every type that t can contract to, itself included."""
    if t not in memo:
        memo[t] = {t}.union(*(reduce(c) for c in con(t)))
    return memo[t]


def plain():
    out = {}
    for order in permutations(WORDS):
        for choice in product(*(FORMS[w] for w in order)):
            if T('n3') in reduce(sum((e[0][0] for _, e, _ in choice), ())):
                out.setdefault(' '.join(order), set()).add(tuple((w, n) for w, (_, _, n) in zip(order, choice) if n))
    return out


def meet(t, u):
    """Join two types, cancelling outwards from where they meet. None if nothing cancels.
    (n1^r n0^rr inside a lifted noun could also cancel by itself. That is the case with no modifier.)"""
    k = 0
    while k < min(len(t), len(u)) and next(con((t[-1 - k], u[k])), None) is not None:
        k += 1
    return t[:len(t) - k] + u[k:] if k else None


def joins(e, phrase_first=False):
    """Move: join two pieces if something cancels where they meet.
    phrase_first: a modifier combines with the phrase before it picks up a waiting word."""
    for i, j in permutations(range(len(e)), 2):
        (t, s), (u, v) = e[i], e[j]
        if phrase_first and u[0][0] in WAIT.values() and any(b in R for x in (e[k][0] for k in range(len(e)) if k not in (i, j)) for b, _ in x):
            continue
        if (new := meet(t, u)) is not None:
            yield tuple(sorted(tuple(x for k, x in enumerate(e) if k not in (i, j)) + ((new, s + v),)))


def tupled(must_move=True, forms=None, first=False, phrase_first=False):
    """Add the words closest first, as in derivations.py. must_move: a possible cancellation may not wait.
    first: a waiting word must be picked up by the first pronounced modifier added after it."""
    out, forms = {}, forms or full_forms()
    for choice in product(*(forms[w] for w in ('N', 'A', 'Num', 'Dem'))):
        if first and choice[1][0] == 'detoured' and choice[2][0] == '':
            continue
        states = {choice[0][1]}
        for _, x, _ in choice[1:]:
            todo, done = [tuple(sorted(e + x)) for e in states], set()
            while todo:
                e = todo.pop()
                nxt = list(joins(e, phrase_first))
                todo += nxt
                if not (nxt and must_move):
                    done.add(e)
            states = done
        for e in states:
            if len(e) == 1 and e[0][0] == T('n3'):
                out.setdefault(' '.join(e[0][1]), set()).add(tuple((w, f, n) for w, (f, _, n) in zip(('N', 'A', 'Num', 'Dem'), choice)))
    return out


def cheapest():
    """For each of the 16 orders, the one derivation with the fewest lifts, step by step:
    word, how it combines, its type, the result, and how many modifiers its own lift takes."""
    forms, out, words = full_forms(), {}, ('N', 'A', 'Num', 'Dem')
    for choice in product(*(forms[w] for w in words)):
        e, steps = choice[0][1], [('N', '', choice[0][1], choice[0][1], choice[0][2])]
        for w, (form, x, n) in zip(words[1:], choice[1:]):
            last = max(sum(b in R for b, _ in t) for t, _ in e)
            e = tuple(sorted(e + x))
            while (new := next(joins(e, True), None)) is not None:
                e = new
            steps.append((w, form or ('goes first' if last > 1 else 'follows'), x, e, n))
        if len(e) == 1 and e[0][0] == T('n3'):
            order, lifts_used = ' '.join(e[0][1]), sum(n for *_, n in choice)
            out.setdefault(order, {}).setdefault(lifts_used, []).append(steps)
    best = {o: d[min(d)] for o, d in out.items()}
    assert all(len(b) == 1 for b in best.values())
    return {o: b[0] for o, b in best.items()}


def web_rows():
    """The rows of derivations.for_web, with these types and with the two costs."""
    found, rows = cheapest(), for_web()
    for row in rows:
        if 'steps' in row:
            f = features(row['order'])
            row['costs'] = [name for name, on in (('stopping', f['stop']), ('detour', f['detour'])) if on]
            row['steps'] = [[w, form, show(x), show(e), n] for w, form, x, e, n in found[row['order']]]
    return rows


if __name__ == '__main__':
    p = plain()
    print(len(p), 'orders without tuples')
    for order, ways in p.items():
        print(f'  {order:12s}', ways)
    old = set(all_derivations())
    for phrase_first, first in product((False, True), repeat=2):
        t = tupled(first=first, phrase_first=phrase_first)
        assert set(t) == set(tupled(False, first=first, phrase_first=phrase_first))    # waiting to cancel adds nothing
        print(f'\n{len(t)} orders with detours. Phrase before waiting word: {phrase_first}. First pronounced modifier picks up: {first}.')
        print('  against the 16:', 'added', sorted(set(t) - old), 'lost', sorted(old - set(t)))
        print("  Cinque's 14:", set(t) == set(AN2023), ' ways per order:', sorted({len(w) for w in t.values()}))
        print('  fewest lifts = modifiers before N:', all(min(sum(n for *_, n in x) for x in w) == o.split().index('N') for o, w in t.items()))
    print('\nThe derivation with the fewest lifts')
    for r in web_rows():
        if 'steps' in r:
            print(f"\n{r['order']}   costs: {', '.join(r['costs']) or 'none'}")
            for w, form, x, e, n in r['steps']:
                print(f"  {w:4s}{form:11s}{'lifted x' + str(n) if n else '':10s} {x}\n{'=':>26s} {e}")
