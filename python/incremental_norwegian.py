"""Research for the second paper: the Norwegian judgements, with proofs built one word at a time (incremental.py). See ARROWS.md.

Types. The main verb wants its arguments in the order subject, indirect object, object (embedding, so it cannot predict). A noun phrase is a functor: it takes the
verb that wants it next, if that is what was found last. An adverb, an auxiliary, C and a subject in a clause with an auxiliary are steps of the hierarchy.
Topics. The first word of a main clause can have a simple type: it is found, and waits for the verb. A weak pronoun has no simple type, so it is no topic.
A fronted verb is found, and waits for its objects.

Verb second (frame) is assumed: the finite verb comes after one topic or fronted phrase, adverbs can only come between if they are followed by a focus particle.

Conditions, each of which can be switched off:
  weak      a weak pronoun does not come directly after an adverb that is looking for its argument
  second    a finite main verb does not directly meet the goal of an adverb, unless it is a focus particle
  strict    no step of the hierarchy comes after a nonfinite verb, unless the verb is fronted, or follows a phrase that has a step in it. This is the strict
            mode of Hungarian, except that one step can follow a verb in front
  particle  a particle phrase does not combine with a verb that still wants its object, unless the verb is fronted
  stranded  a full object does not take a fronted verb
  topic     a weak pronoun is no topic

python3 incremental_norwegian.py"""
from itertools import combinations

from judgements import D, GAPS, NEW, PREDICTED

CONDITIONS = ('weak', 'second', 'strict', 'particle', 'stranded', 'topic')
ALL = frozenset(CONDITIONS)
ENTITY = {'S': 'n', 'I': 'd', 'O': 'e'}
FRAMES = [tuple(a for a in 'nde' if a in keep) for keep in ('', 'n', 'd', 'e', 'nd', 'ne', 'de', 'nde')]

# Items: ('v', wants, level, front, nonfinite) a verb or phrase; ('x', entity) a topic; ('goal', level wanted, level given, is it an adverb)


def meet(v, state):
    """v has been found. If it is complete and the last thing is a goal, it can meet it."""
    yield state + (v,)
    if state and state[-1][0] == 'goal' and not v[1] and v[2] < state[-1][1]:
        given = state[-1][2]
        yield from meet(('v', (), v[2] if given is None else given, v[3] and state[-1][3], True), state[:-1])
    if v[1] and state and (i := next((i for i in range(len(state) - 1, -1, -1) if state[i][0] != 'goal'), None)) is not None and state[i] == ('x', v[1][0]):
        yield from meet(('v', v[1][1:], *v[2:]), state[:i] + state[i + 1:])                 # it takes the topic


def last(state):
    return next((i for i in range(len(state) - 1, -1, -1) if state[i][0] != 'goal'), None)


def arrive(w, k, words, state, on):
    aux = sorted(x for x in words if x[0] == 'v' and x != 'v9')
    embedded, finite, front = words[0] == 'C', not aux and words[0] != 'C', words[0] == 'v9'
    i = last(state)
    found = state[i] if i is not None and state[i][0] == 'v' else None
    rest = state[:i] + state[i + 1:] if found else None

    past_goal = found and i < len(state) - 1                                           # a fronted phrase, which waits below the goals
    blocked = 'strict' in on and found and found[4] and not found[3]                    # after a nonfinite verb, or a phrase with a step in it

    def hierarchy(level, adverb=False):
        if not (blocked and (found[5:] or found[4] == 'nonfinite')):
            yield state + (('goal', level, level, adverb or front, w[0] if w[0] in 'af' or w[0] == 'v' and (embedded or w != aux[0]) else False),)
        if found and not found[1] and found[2] < level and not blocked and not ('strict' in on and (found[4] is True or found[3] and not adverb and not past_goal)):
            yield from meet(('v', (), level, False, True), rest)
    if w == 'x':
        yield state
    elif w == 'C':
        yield state + (('goal', 40, 40, False, False),)
    elif w == 'v9':
        if finite and 'second' in on and state and state[-1][0] == 'goal' and state[-1][4] == 'a':
            return
        for f in FRAMES:
            if finite or 'n' not in f:
                yield from meet(('v', f, 10, front and not finite, False if finite else 'nonfinite'), state)
    elif w[0] == 'v':
        yield from hierarchy(39 if w == aux[0] and not embedded else 20 - int(w[1:]))
    elif w[0] in 'af':
        yield from hierarchy(30 - int(w[1:]), True)
    elif w[0] == 'P' and found:
        if not found[1] or found[3] or 'particle' not in on:
            yield from meet(found, rest)
    elif w[0] in 'GU' and found:
        if (w[0] == 'G') == ('e' in found[1]):
            yield from meet(found, rest)
    elif w[0] in 'SIO':
        weak = w[-1] == 'w'
        if k == 0 and (not weak or 'topic' not in on or w[0] == 'S'):
            yield state + (('x', ENTITY[w[0]]),)
        if w[0] == 'S' and not finite:
            wanted = state[-1][1] if state and state[-1][0] == 'goal' else 40
            if not blocked and not any(g[0] == 'goal' and g[4] == 'v' for g in state):      # one place for the subject: above the nonfinite verbs
                yield state + (('goal', wanted, None, front, False),)
                if found and not found[1] and found[3] and past_goal:
                    yield from meet(('v', (), found[2], False, True), rest)
        if found and found[1][:1] == (ENTITY[w[0]],):
            past = state[-1][0] == 'goal' and state[-1][4] in ('a', 'f')
            if not (weak and past and 'weak' in on) and not (found[3] and not weak and k > 1 and 'v1' in words[:k] and 'stranded' in on):
                yield from meet(('v', found[1][1:], *found[2:]), rest)


def frame(words):
    """Verb second."""
    aux = [i for i, w in enumerate(words) if w[0] == 'v' and w != 'v9']
    if words[0] == 'C':
        return True
    if not aux:
        return words[0][0] in 'xSIO' and all(w[0] in 'af' for w in words[1:words.index('v9')])
    before = words[:min(aux, key=lambda i: words[i])]
    return len(before) == 1 and before[0][0] in 'xSIO' or before[:1] == ['v9'] and all(w[0] in 'IOPGU' for w in before[1:])


def derives(words, on=ALL):
    words = list(words)
    if not frame(words):
        return False
    states = {()}
    for k, w in enumerate(words):
        states = {s for state in states for s in arrive(w, k, tuple(words), state, on)}
    high_topic = {('x', 'n'), }
    return any(len(s) == 1 and s[0][0] == 'v' and not s[0][1] or len(s) == 2 and s[0] in high_topic and 'v1' in words and s[1][0] == 'v' and not s[1][1] for s in states)


SETS = {'the 51 from 2003': D, 'the 10 from 2005': NEW, 'parasitic gaps': GAPS, 'judged later': PREDICTED}


def wrong(data, on=ALL):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in data if derives(w, on) != bool(g)]


if __name__ == '__main__':
    for name, data in SETS.items():
        print(f'{name}: {len(data) - len(wrong(data))} of {len(data)}', wrong(data))
    data = D + NEW
    for c in CONDITIONS:
        print(f'without {c}:', len(new := [x for x in wrong(data, ALL - {c}) if x not in wrong(data)]), 'more wrong', new)
    print('with no conditions:', len(data) - len(wrong(data, frozenset())), 'of', len(data))
    import typed_clauses
    from itertools import permutations
    print('without strict, at jeg så Ola ikke:', derives('C S v9 O a4'.split(), ALL - {'strict'}), '; with it:', derives('C S v9 O a4'.split()))
    print('All orders, compared with the first paper:')
    for bag in ('x v9 S O a2 a4', 'S v9 Ow a2 a4', 'S v1 a4 v9 O', 'x v1 S a4 v9 Ow', 'O v1 S a4 v9', 'v9 v1 S a4 Ow', 'C S a4 v9 O', 'C S a4 v9 Ow', 'S v9 I O a4', 'S v1 a4 v9 I O', 'S v1 a4 v2 v9 Ow', 'v9 v1 S a4 v2 Ow'):
        first, *others = bag.split()
        sets = {o for o in permutations(bag.split()) if o[0] == first} if first in ('x', 'C') else set(permutations(bag.split()))
        a, b = {o for o in sets if derives(o)}, {o for o in sets if typed_clauses.derive(list(o))}
        print(f'  {bag:18} {len(a):3} {len(b):3} of {len(sets)}', 'the same' if a == b else f'only here: {[" ".join(o) for o in sorted(a - b)][:5]}  missing: {[" ".join(o) for o in sorted(b - a)][:5]}')
