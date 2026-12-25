"""Research for the second paper: one property, "can be kept", instead of a list of things that are only predicted. See ARROWS.md, finding 14.

A small prover, one word at a time. Words have types, and the prover does not know which word it is looking at. What has just come, or has just been put
together, is active. It has to be used at once:
  meet    if the last thing in the list is a goal that it fits, it meets it
  take    a functor takes what it wants, if that has been put down
  predict a functor makes a goal of what it wants
If none of these is done, it has to be put down:
  keep    only a phrase of the finite verb is kept. It can then be taken later, also past goals. It is no longer one if an adverb or a nonfinite verb is in it
  wait    anything else is put down only if it still wants something, or at the very end. The next word has to take it
A silent phrase becomes active as soon as there is a goal that asks for it, and it cannot be put down at all.

Types. ('fn', wants, result): wants is a tuple of n, d, e (subject, indirect and direct object), c (a clause with C), or a slot for a phrase. ('lift', x) takes
something that wants an x next. Phrase: ('p', level, form, has a subject, kept). form says which auxiliary selects it.
Composition: a particle phrase takes a verb that still wants an object. The result can only be a topic, and takes no arguments (closed).

python3 keeping.py"""
from itertools import permutations

from incremental_norwegian import SETS
from topics import BAGS, SENTENCES, describe, second

CASE = {'S': 'n', 'I': 'd', 'O': 'e'}
FRAMES = ((), ('d',), ('e',), ('d', 'e'))


def fits(t, want):
    if isinstance(want, str) or isinstance(t, str):
        return t == want
    return t[0] == 'p' and t[1] < want[1] and want[2] in (None, t[2]) and want[3] in (None, t[3])


def result(r, x):
    """The type that a functor gives when its last argument is x."""
    kind = r[0]
    if kind == 'p':
        return r
    if kind == 'adverb':
        return ('p', r[1], x[2], x[3], False)
    if kind == 'subject':
        return ('p', x[1], x[2], True, False)
    if kind == 'finite':                                                                        # the finite auxiliary adds no level, and the phrase is kept if it was
        return ('p', max(x[1], 20), 'main', True, x[4])
    if kind == 'nonfinite':
        return ('p', r[1], r[2], x[3], False)
    return r[1]                                                                                 # C


def give(f, x):
    return ('fn', f[1][1:], f[2]) if len(f[1]) > 1 else result(f[2], x)


def kept(t):
    return t[0] == 'p' and t[4] or t[0] == 'fn' and (t[2][0] == 'p' and t[2][4] or t[2][0] == 'finite')


def goal(f, items, spoken):
    """The goal that a functor makes. An adverb or a subject passes on what the goal below asks for."""
    want = f[1][0]
    if want[0] == 'slot' and items and items[-1][0] == 'goal' and items[-1][1][0] == 'slot' and f[2][0] in ('adverb', 'subject'):
        below = items[-1][1]
        want = ('slot', want[1], want[2] or below[2], want[3] if want[3] is not None else below[3])
    return ('goal', want, f, spoken)


def asked(silent, want):
    """Does this goal ask for the silent phrase? A verb phrase is asked for by the auxiliary that selects it."""
    if silent is None:
        return False
    if isinstance(silent, str) or isinstance(want, str):
        return silent == want
    end = silent[2] if silent[0] == 'fn' else silent
    return want[2] == end[2] and fits(end, want)


def act(t, items, silent, fresh, spoken=True, keeping=True):
    """All states (items, silent) after t has become active. fresh: is the last thing in the list something that has to be taken now?"""
    again = dict(spoken=spoken, keeping=keeping)
    if items and items[-1][0] == 'goal' and not fresh and t[0] != 'fn' and t[0] != 'lift' and fits(t, items[-1][1]):
        yield from act(give(items[-1][2], t), items[:-1], silent, False, items[-1][3], keeping)     # it is silent if the functor was
    i = next((i for i in range(len(items) - 1, -1, -1) if items[i][0] == 'put'), None)
    if i is not None:
        x, rest, direct = items[i][1], items[:i] + items[i + 1:], i == len(items) - 1
        near = direct or kept(x) or not keeping
        if t[0] == 'lift' and x[0] == 'fn' and x[1][0] == t[1] and near:
            yield from act(give(x, t[1]), rest, silent, False, **again)
        if t[0] == 'fn' and len(t[1]) == 1 and t[2][0] == 'adverb' and x[0] == 'p' and fits(x, t[1][0]) and near and (kept(x) or not keeping):
            yield from act(give(t, x), rest, silent, False, **again)
        if t[0] == 'modifier' and direct:
            if x[0] == 'p' and 'complete' in t:
                yield from act(x, rest, silent, False, **again)
            if x[0] == 'fn' and x[1][-1] in ('d', 'e') and x[1][0] != 'n' and ('open' in t or 'gap' in t and 'e' in x[1]):
                yield rest + (('put', ('closed', *x[1:])),), silent
    if fresh or t[0] in ('lift', 'modifier'):
        return
    if t[0] == 'fn':
        g = goal(t, items, spoken)
        if asked(silent, g[1]):
            yield from act(silent, items + (g,), None, False, False, keeping)
        else:
            yield items + (g,), silent
    if not spoken and t == silent:
        return
    if spoken or t[0] == 'p':
        if t[0] in ('fn', 'p'):
            yield items + (('put', t),), silent


def lexicon(w, clause):
    """The types of a word. clause: (does it start with C, its auxiliaries, does it have a main verb)"""
    embedded, aux, main = clause
    top = 'C' if embedded else 'main'
    form = {a: aux[i - 1] if i else top for i, a in enumerate(aux)}
    if w == 'v9':
        if aux or embedded:
            return [('fn', f, ('p', 10, aux[-1] if aux else top, False, False)) if f else ('p', 10, aux[-1] if aux else top, False, False) for f in FRAMES]
        return [('fn', ('n', *f), ('p', 10, 'main', True, True)) for f in FRAMES]
    if w == 'T':
        return [('fn', ('n', 'c'), ('p', 10, 'main', True, True))]
    if w[0] == 'v':
        if form[w] == 'main':
            return [('fn', ('n', ('slot', 40, w, False)), ('finite',)), ('fn', (('slot', 40, w, True),), ('finite',))]
        return [('fn', (('slot', 20 - int(w[1:]), w, False),), ('nonfinite', 20 - int(w[1:]), form[w]))]
    if w[0] in 'af':
        h = 30 - int(w[1:])
        return [('fn', (('slot', h, None, None),), ('adverb', h))]
    if w == 'C':
        return [('fn', (('slot', 40, 'C', True),), ('clause', x)) for x in (('lift', 'c'), ('p', 40, 'root', True, False))]
    if w in 'PUG':
        return [{'P': ('modifier', 'complete', 'open'), 'U': ('modifier', 'complete'), 'G': ('modifier', 'gap')}[w]]
    if w[-1] == 'w':
        return [CASE[w[0]]]
    return [('lift', CASE[w[0]])] + [('fn', (('slot', 40, None, False),), ('subject',))] * (w == 'S')


def run(words, clauses, silent, keeping=True):
    states = {((), silent)}
    for w, c in zip(words, clauses):
        new = set()
        for items, s in states:
            fresh = bool(items) and items[-1][0] == 'put' and not kept(items[-1][1])
            for t in lexicon(w, c):
                new |= set(act(t, items, s, fresh and keeping, keeping=keeping))
        states = {(i, s) for i, s in new if all(x[0] == 'goal' or x[1][0] != 'p' or not keeping or kept(x[1]) or len(i) == 1 for x in i)}    # a complete phrase is put down only at the end
    return states


def topics(words):
    if words[0] == 'x':
        yield 1, None
    elif words[0] in ('S', 'I', 'O', 'Sw'):
        yield 1, CASE[words[0][0]]
    elif words[0] == 'v9':
        n = next((i for i, w in enumerate(words) if i and w[0] not in 'IOPGU'), len(words))
        aux = describe(words[n:])[-1][1] if n < len(words) else []
        if aux:
            for items, _ in run(words[:n], [(False, aux, True)] * n, None):
                if len(items) == 1 and items[0][0] == 'put':
                    t = items[0][1]                                                             # with a silent verb, the phrase of the finite verb is still one
                    end = lambda p: (*p[:4], True)
                    yield n, ('fn', t[1], end(t[2])) if t[0] in ('fn', 'closed') else end(t)


def derives(words, keeping=True):
    words = list(words)
    starts = [(0, None)] if words[0] == 'C' else [(n, s) for n, s in topics(words) if second(words[n:])]
    return any(s is None and len(items) == 1 and items[0][0] == 'put' and items[0][1][0] == 'p' and items[0][1][3]
               for n, silent in starts for items, s in run(words[n:], describe(words[n:]), silent, keeping))


def wrong(data, keeping=True):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in data if derives(w, keeping) != bool(g)]


def compare(bag, keeping=True):
    """(bag, orders in both, only here, only in topics.py)"""
    import topics as before
    w = bag.split()
    p = [o for o in permutations(w) if o[0] == w[0] or w[0] not in 'xC']
    a, b = {o for o in p if derives(o, keeping)}, {o for o in p if before.derives(o)}
    return bag, len(a & b), *([' '.join(o) for o in sorted(d)] for d in (a - b, b - a))


def noun_phrases(can_be_kept, names=('N', 'A', 'Num', 'Dem')):
    """The orders of a noun phrase if only the phrases of these words can be kept: 0 the bare noun, 1 the noun with its adjective, 2 with the numeral as well."""
    def after(t, items):                                                                        # t: a complete phrase, of this height
        if items and items[-1][0] == 'goal' and items[-1][1] == t + 1:
            yield from after(t + 1, items[:-1])
        if t in can_be_kept or t == len(names) - 1:
            yield items + (('put', t),)

    def orders(o):
        states = {()}
        for w in o:
            new = set()
            for items in states:
                if w:
                    new.add(items + (('goal', w),))
                    i = next((i for i in range(len(items) - 1, -1, -1) if items[i][0] == 'put'), None)
                    if i is not None and items[i][1] == w - 1:
                        new |= set(after(w, items[:i] + items[i + 1:]))
                else:
                    new |= set(after(0, items))
            states = new
        return (('put', len(names) - 1),) in states
    return {' '.join(names[w] for w in o) for o in permutations(range(len(names))) if orders(o)}


if __name__ == '__main__':
    import topics as before
    from multiprocessing import Pool
    for name, data in SETS.items():
        print(f'{name}: {len(data) - len(wrong(data))} of {len(data)}', wrong(data))
    print('If everything can be kept:', len(wrong([d for s in SETS.values() for d in s], False)), 'wrong', wrong([d for s in SETS.values() for d in s], False))
    print('Different from topics.py:', [w for s, w in SENTENCES if derives(s.split()) != before.derives(s.split())])
    with Pool(4) as pool:
        for row in pool.imap(compare, BAGS, 1):
            print('  ', *row, flush=True)
    print('Orders added if everything can be kept:')
    for b in ('S v1 a4 v9 O', 'C S a4 v9 O', 'S v9 Ow a2 a4', 'v9 v1 S a4 Ow'):
        print('  ', compare(b, False)[::2])
    print('Noun phrases, by which phrases can be kept:')
    for k in ((), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)):
        print('  ', [('N', 'N with A', 'N with A and Num')[i] for i in k], len(noun_phrases(k)), sorted(noun_phrases(k)) if len(k) < 3 else '')
