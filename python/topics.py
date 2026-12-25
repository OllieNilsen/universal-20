"""Research for the second paper: topics in Norwegian by hypothetical reasoning. See ARROWS.md, finding 12.

A main clause is a topic and a clause that lacks it. A topic of type A supposes a silent A, (A -o clause) -o topic clause. A can be a subject, an object, or the
phrase of a main verb with some of its arguments still missing: kysset, of type e -o l0. A main clause has one topic, whatever it is.

  silent     the silent A is used as soon as a word looks for it, and it is never found on its own. So nothing that takes something it finds can take it
  weak       a weak pronoun is an entity that is only predicted. It has no mark
  full       a full object is lifted over a verb that has been found: (e -o l0) -o l0
  looking    a verb looks for its next argument when it comes, spoken or silent, and when it has got the one before. A phrase made by composition does not
  second     two demands, following Nilsen (2003). The verbal projection of a main clause has to begin with its finite verb. The clause has a position in front
             of it that has to be filled, by a topic or a wh-phrase. The first demand is the goal fin, and three types bear on it:
               finite verb  fin          focus particle  fin -o fin          adverb  level -o level, or f -o f, where f is the type of a focus particle
             An adverb gives a level, or a focus particle, but never a finite verb. So it can stand before the finite verb only if a focus particle follows
             The demands are independent:  main clause: both;  yes/no question: only the first;  wh-clause under a verb: only the second;  C: neither
  predicted  a phrase of the hierarchy is only predicted, unless it is the finite verb with its arguments. So once a nonfinite verb has come, or a phrase
             with a step in it, nothing can come but its own arguments until it has met its goal. This is what silent phrases and weak pronouns are like, too

Two conditions can be switched off: predicted, and
  (A particle phrase takes a bare verb that does not want a subject any more, or any phrase of the hierarchy that is complete, directly before it,
  as in Kysset har jeg 'a ikke på kinnet)
  particle   a full object does not come after a particle phrase

T is a verb like tror (think), which wants a subject and a clause with C (at). So the silent phrase can be used in a lower clause.

python3 topics.py"""
from itertools import permutations

from incremental_norwegian import ENTITY, FRAMES, SETS

KEPT = ('second', 'predicted', 'particle')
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
    blocked = 'predicted' in on and found and found[3]

    def hierarchy(level, kind=None, predicts=True):
        if blocked:
            return
        if predicts:
            yield items + (('goal', level, level, kind),), silent
        if found and not found[1] and found[2] != 'c' and found[2] < level:
            yield from meet(('v', (), level, True, False, False), rest, silent)
    if w == 'C':
        yield items + (('goal', 40, 'c', None),), silent
    elif w == 'T':
        yield from meet(('v', ('n', 'c'), 10, False, True, True), items, silent)
    elif w == 'v9':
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


def second(words):
    """The verbal projection has to begin with the finite verb. Returns False if something else is found first."""
    clause = words[:words.index('C')] if 'C' in words else words
    finite = min((w for w in clause if w[0] == 'v' and w != 'v9'), default='T' if 'T' in clause else 'v9')
    goal = 'fin'
    for w in clause:
        if goal == 'fin' and w == finite:
            return True
        if w[0] not in 'af':
            return False
        goal = 'fin' if w[0] == 'f' else 'f'                                                    # fin -o fin wants fin;  f -o f wants a focus particle
    return False


def finish(rest, silent, on):
    clauses = describe(rest)
    if silent == ('n',) and clauses[0][1] and rest[0] != 'C':                                   # the finite auxiliary looks for the subject, which is there, silently
        silent = None
    elif rest[0] != 'C' and clauses[0][1] and not any(w[0] == 'S' for w in rest):
        return False
    return any(left is None and len(items) == 1 and items[0][0] == 'v' and not items[0][1] for items, left in run(rest, clauses, {((), silent)}, on))


def derives(words, on=ALL):
    """A main clause, or a clause with C."""
    words = list(words)
    if words[0] == 'C':
        return finish(words, None, on)
    return any(finish(words[n:], silent, on) for n, silent in topics(words, on) if 'second' not in on or second(words[n:]))


def question(words, on=ALL):
    """A yes/no question: the verbal projection alone."""
    return second(words) and finish(list(words), None, on)


def wh_clause(words, on=ALL):
    """A clause under a verb like lure (wonder), without its wh-phrase, which is an object: a silent object, and no demand on the finite verb."""
    return finish(['C', *words], ('e',), on)


def wrong(data, on=ALL):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in data if derives(w, on) != bool(g)]


BAGS = ('x v9 S O a2 a4', 'S v9 Ow a2 a4', 'S v1 a4 v9 O', 'x v1 S a4 v9 Ow', 'v9 v1 S a4 Ow', 'C S a4 v9 O', 'C S a4 v9 Ow', 'S v9 I O a4', 'S v1 a4 v9 I O',
        'x v9 S I O a2 a4', 'S f3 v9 a4 O', 'x f3 v9 S Ow a4', 'v9 Iw v1 S O a4', 'x v9 S Iw Ow', 'C S f3 a4 v9 O', 'S v1 a4 a5 v9 Ow', 'C a4 v1 S v9 O',
        'x v1 a4 S v2 v9 O', 'S v9 I Ow a4', 'S v1 v9 Iw Ow a4', 'v9 v1 S I O a4', 'v9 v1 S Iw O a4', 'v9 v1 S a4 a5 Ow', 'v9 v1 S a4 v2 Ow', 'v9 v1 S a4 v2 O',
        'S v1 a4 v9 O P', 'S v1 a4 v9 Ow P', 'C S a4 v9 O P', 'x v9 S Ow a4 P', 'x v9 S O a4 P', 'S f3 a4 v1 v9', 'O a2 f3 v1 S v9')
SENTENCES = (('x v9 P S Ow a4', "Derfor kysset på kinnet jeg 'a ikke"), ('v9 v1 S Ow a4 P', "Kysset har jeg 'a ikke på kinnet"), ('x v9 S Ow a4 P', "Derfor kysset jeg 'a ikke på kinnet"), ('v9 v1 S a4 v2 Ow', "Kysset vil jeg ikke ha 'a"), ('v9 v1 S Ow a4 v2', "Kysset vil jeg 'a ikke ha"), ('v9 v1 S O a4 v2', 'Kysset vil jeg Marit ikke ha'),
             ('v9 O v1 S a4 P', 'Kysset Marit har jeg ikke på kinnet'), ('x v9 v1 S Ow a4', "Derfor kysset har jeg 'a ikke"),
             ('v9 T S a4 C S v1 Ow', "Kysset tror jeg ikke at Per har 'a"), ('v9 T S C S a4 v1 Ow', "Kysset tror jeg at Per ikke har 'a"),
             ('v9 T S C S v1 Ow a4', "Kysset tror jeg at Per har 'a ikke"), ('v9 T S Ow C S a4 v1', "Kysset tror jeg 'a at Per ikke har"), ('v9 T S C S a4 v1 O', 'Kysset tror jeg at Per ikke har Marit'),
             ('O T S a4 C S v1 v9', 'Marit tror jeg ikke at Per har kysset'), ('O T S C S a4 v9', 'Marit tror jeg at Per ikke kysset'), ('Ow T S C S a4 v9', "'a tror jeg at Per ikke kysset"),
             ('S T a4 C S v9 Ow', "Jeg tror ikke at Per kysset 'a"), ('v9 O T S C S a4 v1', 'Kysset Marit tror jeg at Per ikke har'))


def ranks(words):
    """The verbs, adverbs and particles of a clause as numbers, 1 for the highest: a finite auxiliary is above the adverbs in a main clause, and below them after C."""
    aux = sorted(w for w in words if w[0] == 'v' and w != 'v9')
    height = lambda w: 39 if words[0] != 'C' and w in aux[:1] else 10 if w == 'v9' else (20 if w[0] == 'v' else 30) - int(w[1:])
    steps = [w for w in words if w[0] in 'vaf']
    top = sorted(steps, key=height, reverse=True)
    return tuple(top.index(w) + 1 for w in steps)


PROJECTIONS = ('v9 S O a2 a4 a5', 'v1 S a2 a4 v2 v9', 'v1 S a4 v2 v9 O', 'v9 S f3 a4 O', 'C S a2 a4 v1 v9', 'C S a4 v1 v2 v9')


def projection(bag):
    """(bag, the orders of its verbs and adverbs in the verbal projection, are they all without 2-1-3)"""
    from open_lifting import avoids_213
    got = {ranks(o) for o in permutations(bag.split()) if (o[0] == 'C' and derives(o) if 'C' in bag else question(o))}
    return bag, sorted(got), all(map(avoids_213, got))


def verb_first(bag, topic):
    """Is a main clause with this topic a verb-first clause (a yes/no question) with one phrase taken out and put in front?
    (orders of the rest: in main clauses, in questions without the phrase)"""
    words = bag.split()
    main = {o[1:] for o in permutations(words) if o[0] == topic and derives(o)}
    questions = {tuple(w for w in o if w != topic) for o in permutations(words) if question(o)}
    return main, questions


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
    print('without predicted:', *(compare(b, ALL - {'predicted'})[2] for b in ('S v1 a4 v9 O', 'C S a4 v9 O', 'v9 v1 S a4 Ow')))
    for name, test, bag in (('Yes/no questions', question, 'v9 S Ow a4'), ('  with an auxiliary', question, 'v1 S a4 v9 Ow'), ('Wh-clauses under a verb', wh_clause, 'S a4 v1 v9')):
        print(name, [' '.join(o) for o in permutations(bag.split()) if test(o)])
    print('Verbs and adverbs in the verbal projection, without topics (1 is the highest):')
    for b in PROJECTIONS:
        print('  ', *projection(b))
    print('Main clauses and yes/no questions with the topic taken out:')
    for b in ('v9 S O a2 a4', 'v1 S a4 v9 O', 'v9 S I O a4', 'v9 S Ow a4', 'v1 S a4 v2 v9 Ow'):
        for t in (w for w in b.split() if w[0] in 'SIO' and w[-1] != 'w'):
            main, questions = verb_first(b, t)
            print('  ', b, t, len(main), len(questions), 'the same' if main == questions else (sorted(main - questions), sorted(questions - main)))
    print('Without second:', wrong(data, ALL - {'second'}))
    print('Compared with the first paper (orders in both, only here, only there):')
    with Pool(4) as pool:
        for row in pool.imap(compare, BAGS, 1):
            print('  ', *row, flush=True)
