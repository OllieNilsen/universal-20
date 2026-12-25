"""Research for the second paper: topics in Norwegian by hypothetical reasoning. See ARROWS.md, finding 12.

A main clause is a topic and a clause that lacks it. A topic of type A supposes a silent A, (A -o clause) -o topic clause. A can be a subject, an object, or the
phrase of a main verb with some of its arguments still missing: kysset, of type e -o l0. A main clause has one topic, whatever it is.

  silent     the silent A is used as soon as a word looks for it, and it is never found on its own. So nothing that takes something it finds can take it
  weak       a weak pronoun is an entity that is only predicted. It has no mark
  full       a full object is lifted over a verb that has been found: (e -o l0) -o l0
  looking    a verb looks for its next argument when it comes, spoken or silent, and when it has got the one before. A phrase made by composition does not
Still assumed: the finite verb comes second (order), and three conditions
  second     a finite main verb does not directly meet the goal of an adverb, unless it is a focus particle
  strict     no step of the hierarchy comes after a spoken nonfinite verb, or after a phrase that already has a step in it
  (A particle phrase takes a bare verb that does not want a subject any more, or any phrase of the hierarchy that is complete, directly before it, as in Kysset har jeg 'a ikke på kinnet)
  particle   a full object does not come after a particle phrase

T is a verb like tror (think), which wants a subject and a clause with C (at). So the silent phrase can be used in a lower clause.

python3 topics.py"""
from itertools import permutations

from incremental_norwegian import ENTITY, FRAMES, SETS

KEPT = ('second', 'strict', 'particle')
ALL = frozenset(KEPT)

# A state is (items, silent). Items: ('v', wants, level, after: False, 'nonfinite' or True (has a step in it), looking, bare); ('goal', wanted, given, adverb kind)
# silent: None, ('n',), ('d',), ('e',) or ('F', what the fronted phrase still wants)


def last(items):
    return next((i for i in range(len(items) - 1, -1, -1) if items[i][0] != 'goal'), None)


def meet(v, items, silent):
    """v has been found: it takes the silent argument, meets goals, or, if it is a clause with C, is taken by a verb that wants one."""
    if v[1] and silent == (v[1][0],):
        yield from meet(('v', v[1][1:], *v[2:]), items, None)
        return
    yield items + (v,), silent
    if v[1]:
        return
    if items and items[-1][0] == 'goal' and v[2] != 'c' and v[2] < items[-1][1]:
        given = items[-1][2]
        yield from meet(('v', (), v[2] if given is None else given, True, False, False), items[:-1], silent)
    if v[2] == 'c' and (i := last(items)) is not None and items[i][1] == ('c',):
        yield from meet(('v', (), *items[i][2:4], False, False), items[:i] + items[i + 1:], silent)


def arrive(w, items, silent, clause, on):
    """clause: (does it start with C, its auxiliaries, does it have a main verb)"""
    embedded, aux, main = clause
    i = last(items)
    found, rest = (items[i], items[:i] + items[i + 1:]) if i is not None else (None, None)
    past_goal = found and i < len(items) - 1
    blocked = 'strict' in on and found and found[3]

    def hierarchy(level, kind=None, predicts=True):
        if predicts and not (blocked and found[3] == 'nonfinite'):
            yield items + (('goal', level, level, kind),), silent
        if found and not found[1] and found[2] != 'c' and found[2] < level and not blocked:
            yield from meet(('v', (), level, True, False, False), rest, silent)
    if w == 'C':
        yield items + (('goal', 40, 'c', None),), silent
    elif w == 'T':
        yield from meet(('v', ('n', 'c'), 10, False, True, True), items, silent)
    elif w == 'v9':
        if not aux and not embedded and 'second' in on and items and items[-1][3] == 'a':
            return
        for f in FRAMES:
            if not aux and not embedded or 'n' not in f:
                yield from meet(('v', f, 10, 'nonfinite' if aux or embedded else False, True, True), items, silent)
    elif w[0] == 'v':
        level = 39 if w == aux[0] and not embedded else 20 - int(w[1:])
        if main or w != aux[-1]:
            yield from hierarchy(level, 'v' if embedded or w != aux[0] else None)
        elif silent and silent[0] == 'F':                                                       # it looks for the verb phrase, which is there, silently
            if w == aux[0] and not embedded:
                yield items + (('v', ('n', 'F'), 20, False, True, False),), silent
            else:
                yield from meet(('v', silent[1], level, 'nonfinite', True, False), items, None)
    elif w[0] in 'af':
        yield from hierarchy(30 - int(w[1:]), w[0])
    elif w[0] == 'P' and found and not past_goal and 'n' not in found[1] and (found[5] or not found[1] and found[2] != 'c'):  # it takes what is directly before it: x -o x
        yield from meet((*found[:4], False, 'particle' not in on), rest, silent)
    elif w[0] in 'GU' and found:
        if (w[0] == 'G') == ('e' in found[1]):
            yield from meet((*found[:4], False, found[5]), rest, silent)
    elif w[0] in 'SIO':
        weak = w[-1] == 'w'
        if w[0] == 'S' and (embedded or aux and (main or aux[0] != aux[-1])) and not blocked and not any(g[0] == 'goal' and g[3] == 'v' for g in items):
            yield items + (('goal', items[-1][1] if items and items[-1][0] == 'goal' else 40, None, None),), silent
        if found and found[1][:1] == (ENTITY[w[0]],) and (not past_goal and found[4] if weak else found[5] or w[0] == 'S'):
            wants, v = found[1][1:], found
            if wants == ('F',):                                                                 # now the auxiliary looks for the verb phrase
                yield from meet(('v', silent[1], v[2], False, True, False), rest, None)
            else:
                yield from meet(('v', wants, *v[2:4], True, v[5]), rest, silent)


def run(words, clauses, states, on):
    for w, c in zip(words, clauses):
        states = {n for items, silent in states for n in arrive(w, items, silent, c, on)}
    return states


def describe(words):
    """For each word, its clause: (does it start with C, its auxiliaries, does it have a main verb)."""
    starts = [0, *(i for i, w in enumerate(words) if w == 'C' and i), len(words)]
    out = []
    for a, b in zip(starts, starts[1:]):
        part = words[a:b]
        out += [(part[:1] == ['C'], sorted(w for w in part if w[0] == 'v' and w != 'v9'), 'v9' in part or 'T' in part)] * (b - a)
    return out


def topics(words, on):
    """Every way to start: (number of words in the topic, the silent phrase)."""
    if words[0] == 'x':
        yield 1, None
    elif words[0][0] in 'SIO' and (words[0][-1] != 'w' or words[0][0] == 'S'):
        yield 1, (ENTITY[words[0][0]],)
    elif words[0] == 'v9':
        n = next((i for i, w in enumerate(words) if i and w[0] not in 'IOPGU'), len(words))
        for items, _ in run(words[:n], [(False, ['v1'], True)] * n, {((), None)}, on):
            if len(items) == 1:
                yield n, ('F', items[0][1])


def order(words):
    """Verb second, in a clause whose topic has been taken off."""
    finite = next((i for i, w in enumerate(words) if w[0] in 'vT'), None)
    if finite is None or words[finite] not in ('v9', 'T', min(w for w in words[:words.index('C') if 'C' in words else None] if w[0] in 'vT')):
        return False
    return all(w[0] in 'af' for w in words[:finite]) if words[finite] in ('v9', 'T') else finite == 0


def derives(words, on=ALL):
    words = list(words)
    starts = [(0, None)] if words[0] == 'C' else [t for t in topics(words, on) if order(words[t[0]:])]
    for n, silent in starts:
        rest = words[n:]
        clauses = describe(rest)
        if silent == ('n',) and clauses[0][1]:                                                  # the finite auxiliary looks for the subject, which is there, silently
            silent = None
        elif words[0] != 'C' and clauses[0][1] and not any(w[0] == 'S' for w in rest):
            continue
        for items, left in run(rest, clauses, {((), silent)}, on):
            if left is None and len(items) == 1 and items[0][0] == 'v' and not items[0][1]:
                return True
    return False


def wrong(data, on=ALL):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in data if derives(w, on) != bool(g)]


BAGS = ('x v9 S O a2 a4', 'S v9 Ow a2 a4', 'S v1 a4 v9 O', 'x v1 S a4 v9 Ow', 'v9 v1 S a4 Ow', 'C S a4 v9 O', 'C S a4 v9 Ow', 'S v9 I O a4', 'S v1 a4 v9 I O',
        'x v9 S I O a2 a4', 'S f3 v9 a4 O', 'x f3 v9 S Ow a4', 'v9 Iw v1 S O a4', 'x v9 S Iw Ow', 'C S f3 a4 v9 O', 'S v1 a4 a5 v9 Ow', 'C a4 v1 S v9 O',
        'x v1 a4 S v2 v9 O', 'S v9 I Ow a4', 'S v1 v9 Iw Ow a4', 'v9 v1 S I O a4', 'v9 v1 S Iw O a4', 'v9 v1 S a4 a5 Ow', 'v9 v1 S a4 v2 Ow', 'v9 v1 S a4 v2 O',
        'S v1 a4 v9 O P', 'S v1 a4 v9 Ow P', 'C S a4 v9 O P', 'x v9 S Ow a4 P', 'x v9 S O a4 P')
SENTENCES = (('x v9 P S Ow a4', "Derfor kysset på kinnet jeg 'a ikke"), ('v9 v1 S Ow a4 P', "Kysset har jeg 'a ikke på kinnet"), ('x v9 S Ow a4 P', "Derfor kysset jeg 'a ikke på kinnet"), ('v9 v1 S a4 v2 Ow', "Kysset vil jeg ikke ha 'a"), ('v9 v1 S Ow a4 v2', "Kysset vil jeg 'a ikke ha"), ('v9 v1 S O a4 v2', 'Kysset vil jeg Marit ikke ha'),
             ('v9 O v1 S a4 P', 'Kysset Marit har jeg ikke på kinnet'), ('x v9 v1 S Ow a4', "Derfor kysset har jeg 'a ikke"),
             ('v9 T S a4 C S v1 Ow', "Kysset tror jeg ikke at Per har 'a"), ('v9 T S C S a4 v1 Ow', "Kysset tror jeg at Per ikke har 'a"),
             ('v9 T S C S v1 Ow a4', "Kysset tror jeg at Per har 'a ikke"), ('v9 T S Ow C S a4 v1', "Kysset tror jeg 'a at Per ikke har"), ('v9 T S C S a4 v1 O', 'Kysset tror jeg at Per ikke har Marit'),
             ('O T S a4 C S v1 v9', 'Marit tror jeg ikke at Per har kysset'), ('O T S C S a4 v9', 'Marit tror jeg at Per ikke kysset'), ('Ow T S C S a4 v9', "'a tror jeg at Per ikke kysset"),
             ('S T a4 C S v9 Ow', "Jeg tror ikke at Per kysset 'a"), ('v9 O T S C S a4 v1', 'Kysset Marit tror jeg at Per ikke har'))


def compare(bag, on=ALL):
    """(bag, orders in both, only here, only in the first paper)"""
    import typed_clauses
    w = bag.split()
    p = [o for o in permutations(w) if o[0] == w[0] or w[0] not in 'xC']
    a, b = {o for o in p if derives(o, on)}, {o for o in p if typed_clauses.derive(list(o))}
    return bag, len(a & b), *([' '.join(o) for o in sorted(d)] for d in (a - b, b - a))


if __name__ == '__main__':
    from multiprocessing import Pool
    for name, data in SETS.items():
        print(f'{name}: {len(data) - len(wrong(data))} of {len(data)}', wrong(data))
    data = [d for s in SETS.values() for d in s]
    for c in KEPT:
        print(f'without {c}: more wrong', [x for x in wrong(data, ALL - {c}) if x not in wrong(data)])
    print('Predictions')
    for s, words in SENTENCES:
        print('  ', ' ' if derives(s.split()) else '*', words)
    print('without strict:', *(compare(b, ALL - {'strict'})[2] for b in ('S v1 a4 v9 O', 'C S a4 v9 O', 'v9 v1 S a4 Ow')))
    print('Compared with the first paper (orders in both, only here, only there):')
    with Pool(4) as pool:
        for row in pool.imap(compare, BAGS, 1):
            print('  ', *row, flush=True)
