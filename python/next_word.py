"""Research for the revision of the first paper: Norwegian clauses where a verb that waits is taken by the next word. See ARROWS.md, finding 56.

All types are full types, and derives(at_once=True) of taken_only.py is the listener. Adverbs a1 > a2 > ... as in taken_only.py.

THE FINITE VERB in a main clause has a mark, and so has what it becomes. It lacks its subject and its objects, in this order, and it has room for adverbs below some level.
  open   !(s -o !(o -o ...))   it can ask for its next argument, or wait
  held   the same behind a last atom that only a word that asks for it knows: it can only be taken. This is what an adverb gives
ADVERBS   take it with room for them, open or held, and give it with room for what is lower. This is their ordinary type, l5 -o l4, composed with what lacks an l4: passing on
FULL NOUN PHRASES  are asked for, or take a held verb that lacks them, and give an open one.  WEAK PRONOUNS are only asked for
AUXILIARIES have no objects. The first nonfinite verb takes them, open or held, and nothing can take what it gives
REVERSED  a finite verb can also want two weak objects in the reverse order, and then gives something held that only an adverb takes (2b)
Embedded clauses are those of taken_only.py. Nothing waits in them.

python3 next_word.py"""
import sys
from itertools import permutations, product

import taken_only
from taken_only import BAGS, CASE, clause, data, derives

BOTTOM = 99
WEAK = {'S': ('x', 'sw'), 'I': ('x', 'iw'), 'O': ('x', 'ow')}                           # only used for the reversed order
must = lambda t: ('!', t)
done = lambda *name: ('y', ' '.join(map(str, name)))                                    # it lacks something, as every phrase here


def verb(lacks, room, end, held):
    """What a finite verb is when it still lacks these arguments and has room for adverbs from this level on. end: main, or the auxiliary's name."""
    if held:
        return must(('held', done(end, room, *lacks)))
    return must((CASE[lacks[0]], verb(lacks[1:], room, end, False))) if lacks else must(done(end, room))


def lexicon(words, embedded, weak_take=False, reverse=True):
    if embedded:
        return taken_only.lexicon(words, True)
    verbs, adverbs = sorted(w for w in words if w[0] == 'v'), sorted(int(w[1:]) for w in words if w[0] == 'a')
    objects = [c for c in 'IO' if any(w[0] == c for w in words)]
    finite, rest, main = verbs[0], verbs[1:], len(verbs) == 1
    arguments = ['S'] + (objects if main else [])
    end, rooms = finite, [0] + adverbs
    after = [arguments[i:] for i in range(len(arguments) + 1)]
    types = {finite: [verb(arguments, 0, end, False)]}
    if reverse and main and len(objects) == 2:
        types[finite].append(must((CASE['S'], (WEAK['O'], (WEAK['I'], must(('held', done('reversed'))))))))
    for w in words:
        if w[0] == 'a':
            k = int(w[1:])
            types[w] = [(verb(m, j, end, h), verb(m, k, end, True)) for m in after for j in rooms if j < k for h in (False, True)]
            types[w] += [(must(('held', done('reversed'))), verb([], k, end, True))]
        elif w[0] in CASE:
            c = w[0]
            types[w] = [CASE[c]] + ([WEAK[c]] if w[-1] == 'w' else [])
            if w[-1] != 'w' or weak_take:
                types[w] += [(verb(m, j, end, True), verb(m[1:], j, end, False)) for m in after if m[:1] == [c] for j in rooms]
    below = done('end')
    for i, v in reversed(list(enumerate(rest))):                                       # nonfinite verbs, the lowest first
        phrase = below if i < len(rest) - 1 else None
        full = lambda result: taken_only_row([CASE[c] for c in objects], result) if phrase is None else (done(rest[i + 1]), result)
        types[v] = [full(done(v))]
        if i == 0:
            types[v] += [(verb([], j, end, h), full(done('end'))) for j in rooms for h in (False, True)]
    goals = [done('end')] if rest else [verb([], j, end, h) for j in rooms for h in (False, True)]
    return types, goals


def taken_only_row(wants, result):
    return (wants[0], taken_only_row(wants[1:], result)) if wants else result


def judge(words, **k):
    words, embedded = clause(words)
    if not embedded and words[0] != min(w for w in words if w[0] == 'v'):
        return False
    types, goals = lexicon(words, embedded, **k)
    goals = [goals] if embedded else goals
    return search(words, types, goals)


def search(words, types, goals):
    """All choices of types, without those where a word would have to take a verb that is not there. The words go from left to right, so few choices are left."""
    choices = [[]]
    for w in words:
        fit = lambda before, t: not (before and isinstance(t[0], tuple) and t[0][0] == '!') or t[0] in gives(before)
        choices = [c + [t] for c in choices for t in types[w] if fit(c, t)]
    return any(derives(tuple(c), g, at_once=True) for c in choices for g in goals)


def gives(types):
    """Everything with a mark that the words so far can become."""
    out, todo = set(), list(types)
    while todo:
        t = todo.pop()
        if isinstance(t, tuple):
            if t[0] == '!':
                out.add(t)
                todo.append(t[1])
            else:
                todo.append(t[1])
    return out


def compare(bag):
    w = bag.split()
    found = [o for o in permutations(w) if (o[0] == w[0] if w[0] in 'xC' else o[0] == 'S') and (w[0] == 'C' or o[1] == min(x for x in w if x[0] == 'v'))]
    return {o for o in found if judge(o)}, {o for o in found if taken_only.judge(o)}


if __name__ == '__main__':
    for k in ({}, {'reverse': False}, {'weak_take': True}):
        print(len(data()), 'judgements', *k.items(), 'wrong:', *((n, '*' * (not g) + ' '.join(w)) for n, g, w in data() if judge(w, **k) != g))
    for bag in BAGS + ('x v9 S Iw Ow a4', 'x v9 S I Ow a4'):
        here, before = compare(bag)
        print(f'{bag}: {len(here)}, taken_only.py {len(before)}', *(f'| {name}: ' + ', '.join(' '.join(o) for o in sorted(d)) for name, d in (('more', here - before), ('fewer', before - here)) if d))
