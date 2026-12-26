"""Research for the second paper: a word that waits cannot act, it can only be taken. See ARROWS.md, finding 49.

The stores are those of two_stacks.py, with one rule less. A kept word with a mark, !(A -o B), cannot open its need later. It is a have like any other, and is used
when something asks for it: !(A -o B) -o C takes it at once, if it is there. So a full object has two types: it is what the verb wants, and it can ask for a verb that waits. A weak pronoun only has the first one.

LEVELS     adverbs > auxiliaries > the main verb. A phrase of level i lacks something (y), and so it follows the word above it
PLAIN      an object as the verb wants it: x -o d, it lacks something as well
MAIN       in a main clause, the finite verb has a mark, and so has what is left of it when it has got an argument
The clause begins with the finite verb. A topic before it is left out, and a subject in this position counts as one that comes directly after the verb.

python3 taken_only.py"""
from functools import lru_cache
from itertools import combinations, permutations, product

import keeping
from at_once import functor, marked

bare = lambda t: t[1] if marked(t) else t
CASE = {'S': 's', 'I': ('xi', 'i'), 'O': ('xo', 'o')}


def suits(have, want):
    """What has a mark can do as something without one, but not the other way around."""
    return have == want or marked(have) and have[1] == want


def derives(words, goal, resume=False, late=False, at_once=False):
    """resume: a word that waits can also open its need later, as before. late: what asks for a waiting word can also be there before it.
    at_once: nothing can be asked for while a word with a mark waits, so the next word has to take it. See climbing.py."""
    @lru_cache(None)
    def go(haves, needs, i):
        if not needs:
            return not haves and i == len(words)
        for j, h in enumerate(haves):
            rest, older = haves[:j] + haves[j + 1:], tuple((w, t, b - (b > j)) for w, t, b in needs)
            if suits(h, needs[-1][0]) and meet(rest, older, i) or resume and functor(bare(h)) and hear(bare(h), rest, older, i):
                return True
        return i < len(words) and hear(words[i], haves, needs, i + 1)

    def meet(haves, needs, i):
        want, then, base = needs[-1]
        return len(haves) <= base and (go(haves, needs[:-1], i) if then is None else hear(then, haves, needs[:-1], i))

    def hear(t, haves, needs, i):
        if needs and suits(t, needs[-1][0]) and meet(haves, needs, i):
            return True
        if (marked(t) or isinstance(t, str)) and go(haves + (t,), needs, i):
            return True
        if not functor(bare(t)):
            return False
        want, then = bare(t)
        if marked(want) and not late:                                                  # it wants what has waited, so this has to be there already
            return any(h == want and hear(then, haves[:j] + haves[j + 1:], tuple((w, x, b - (b > j)) for w, x, b in needs), i) for j, h in enumerate(haves))
        return not (at_once and any(map(marked, haves))) and go(haves, needs + ((want, then, len(haves)),), i)

    return go((), ((goal, None, 0),), 0)


def level(i):
    return (f'y{i}', f'l{i}')


def lexicon(words, embedded):
    """The types of each word in a clause with these words, and what the clause is."""
    verbs = sorted(w for w in words if w[0] == 'v')                                    # v1 > v2 > ... > v9
    chain = sorted(w for w in words if w[0] == 'a') + verbs
    place = {w: i for i, w in enumerate(chain)}
    finite, main = verbs[0], verbs[-1]
    mark = (lambda t: t) if embedded else (lambda t: ('!', t))
    objects = [c for c in 'IO' if any(w[0] == c for w in words)]
    types, goal = {}, level(0)

    def verb(wants, result, m):
        """Every verb that the verb becomes, from the first argument to the last."""
        out = [m(result) if not wants or wants[-1] in CASE.values() else result]            # with a nonfinite verb in it, the phrase cannot wait
        for w in reversed(wants):
            out.append(m((w, out[-1])))
        return out[::-1]

    left = {}                                                                          # argument -> the waiting verb that it can ask for
    for w in chain:
        i = place[w]
        m = mark if w == finite else (lambda t: t)
        wants = (['s'] if w == finite and not embedded else []) + ([CASE[c] for c in objects] if w == main else [level(i + 1)])
        stages = verb(wants, level(i), m) if w[0] == 'v' else [(level(i + 1), level(i))]
        types[w] = [stages[0]]
        if w == finite and not embedded:
            left = dict(zip([repr(x) for x in wants], stages))
    ask = lambda a: [(left[repr(a)], left[repr(a)][1][1])] if repr(a) in left else []
    if not embedded and len(verbs) > 1:                                                # the phrase that the finite auxiliary wants can ask for it
        below = verbs[1]
        def swap(t, old, new):
            return new if t == old else (t[0], swap(t[1], old, new)) if functor(t) else t
        old = level(place[below])
        types[below] += [swap(types[below][0], old, new) if types[below][0] != old else new for new in ask(old)]
    for w in words:
        if w[0] in CASE:
            types[w] = [CASE[w[0]]] + ([] if w[-1] == 'w' else ask(CASE[w[0]]))
            if w[0] == 'S' and embedded:                                               # the subject comes first, on top of everything else
                types[w], goal = [(level(0), 'c')], 'c'
    return types, goal


def clause(words):
    """A main clause without its topic, or an embedded clause without C."""
    words, embedded = list(words), words[0] == 'C'
    if words[0] in ('x', 'C'):
        words = words[1:]
    elif words[0][0] == 'S':
        words = [words[1], 'Sw', *words[2:]]                                           # the subject is the topic: it is there directly after the verb
    return words, embedded


def judge(words, **k):
    words, embedded = clause(words)
    if not embedded and words[0] != min(w for w in words if w[0] == 'v'):               # it begins with the finite verb
        return False
    types, goal = lexicon(words, embedded)
    return any(derives(t, goal, **k) for t in product(*(types[w] for w in words)))


def data():
    """Judgements on clauses without focus particles, particle phrases or fronted verbs and objects."""
    return [(n, bool(g), w) for part in keeping.SETS.values() for n, g, w in part if w[0] in ('x', 'C', 'S') and not any(z[0] in 'PUGfT' for z in w)]


def chain(n, waits, ask=True, **k):
    """The orders of 1 > ... > n where one word can wait, and the next one can ask for it."""
    types = {i: [(f'l{i + 1}', f'l{i}') if i < n else f'l{n}'] for i in range(1, n + 1)}
    waiting = ('!', types[waits][0])
    types[waits], up, after = [waiting], (waiting, f'l{waits}'), waits + 1
    if ask:
        types[after] = types[after] + [(f'l{after + 1}', up) if after < n else up]
    return {o for o in permutations(range(1, n + 1)) if any(derives(t, 'l1', **k) for t in product(*(types[i] for i in o)))}


def only_two(o, waits):
    """Is the waiting word the 2 of every 2-1-3?"""
    return all(b == waits for b, a, c in combinations(o, 3) if a < b < c)


BAGS = ('x v9 S Ow a4', 'x v9 S O a4', 'S v9 Ow a4', 'S v9 O a4', 'S v1 a4 v9 Ow', 'S v1 a4 v9 O', 'x v1 S a4 v9 Ow', 'x v1 S a4 v9 O', 'C S a4 v9 Ow', 'C S a4 v9 O', 'x v9 S I O a4',
        'x v9 S Iw O a4', 'x v9 S Ow a2 a4', 'x v9 S O a2 a4', 'x v1 S a4 v2 v9 O', 'S v1 a4 v9 I O', 'C S a4 v1 v9 O')


def compare(bag):
    """All orders that begin with a topic and the finite verb, or with C: those derived here, and in keeping.py."""
    w = bag.split()
    found = [o for o in permutations(w) if (o[0] == w[0] if w[0] in 'xC' else o[0] == 'S') and (w[0] == 'C' or o[1] == min(x for x in w if x[0] == 'v'))]
    return {o for o in found if judge(o)}, {o for o in found if keeping.derives(o)}


if __name__ == '__main__':
    for k in ({}, {'late': True}, {'resume': True}):
        print(len(data()), 'judgements', *k, 'wrong:', *((n, '*' * (not g) + ' '.join(w)) for n, g, w in data() if judge(w, **k) != g))
    for n in (3, 4, 5):
        print(n, 'words, one waits:', *((w, len(chain(n, w, ask=False)), len(chain(n, w))) for w in range(1, n)))
    for bag in BAGS:
        here, before = compare(bag)
        print(f'{bag}: {len(here)}, keeping.py {len(before)}', *(f'| {name}: ' + ', '.join(' '.join(o) for o in sorted(d)) for name, d in (('more', here - before), ('fewer', before - here)) if d))
