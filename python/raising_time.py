"""Finding 120, second part. The readings of raising sentences, from parts and from when they are heard (paper/raising_parts.tex).

names.py has the same conditions, but as meanings that are applied to each other. Here, nothing is computed from meanings. A reading of a structure (raising_parts.py) is a choice of two things in it:
CLOSED     where the function of an indefinite is closed
SEEN       where its noun is interpreted
Both are around something that lacks at most a subject, or around the word that uses the phrase. The phrase is used by the words that do not pass it on.

in time    neither is around something that was over when the phrase was heard
in order   the function is not closed around more than what the noun is interpreted around, and the phrase is not used outside of either
scope      of a quantifier: the word that it takes, or that takes it, and what the two of them go on to take
bound      a quantifier binds a pronoun in the noun if the noun is interpreted in the scope of the quantifier, and the quantifier was heard before the phrase was used
names      a name in the noun is bad if its referent was heard before the phrase, or is there in the same way as a quantifier that can bind

python3 raising_time.py"""
from functools import lru_cache

import names
import parts_and_time
from ak_raising import EXP, M, OBJ, P, Q
from raising import W

LATE = (Q, 't')                                                                         # lacks a subject with its verb in front: is someone
V = W('o', P)                                                                           # a verb with an object that lacks nothing
# a word: what it is called, its type, and what it does. 'over': it has scope, 'who': it is a person (or a variable), 'uses': it uses the subject
quantifier = lambda q, who: (q, Q, {'over': q, 'who': who, 'variable': True})
seem, seem_to = ('seem', M, {'over': 'seem', 'world': True}), ('seem to', W(EXP, M), {'over': 'seem', 'world': True})
shout_to = ('shout to', W(EXP, M), {'uses': True})
every = lambda who, t: ('every', t, {'over': 'every', 'who': who, 'variable': True})
to = lambda who: ('to ' + who, EXP, {'who': who})
to_self = ('to self', EXP, {'uses': True})
verb = lambda v: (v, P, {'uses': True})
verb_with = lambda v, t=W(OBJ, P): (v, t, {'uses': True})
hope = lambda who: (who + ' hopes', M, {'over': 'hope', 'world': True, 'who': who})
person = lambda who: (who, 's', {'who': who})
noun = lambda n, pronoun=None, has=(), f=True, t='s': (n, t, {'noun': (pronoun, frozenset(has), f)})
how = lambda w: (w, W(P, W(Q, 't')), {})
is_ = ('is', W('s', Q), {})
D = 'David'

SENTENCES = {
    'Someone seems to win': [noun('person'), seem, verb('win')],
    'Someone seems to seem to win': [noun('person'), seem, seem, verb('win')],
    'A soldier seems to Napoleon to die in every battle': [noun('soldier'), seem_to, to('Napoleon'), verb_with('die in'), every('b', OBJ)],
    'A soldier seems to himself to die in every battle': [noun('soldier'), seem_to, to_self, verb_with('die in'), every('b', OBJ)],
    'Every coin seems to land heads': [quantifier('every', 'x'), seem, verb('land heads')],
    'Nobody seems to win': [quantifier('no', 'x'), seem, verb('win')],
    'Someone from his class seems to every professor to be a genius': [noun('from the class', 'y'), seem_to, every('y', EXP), verb('genius')],
    'His father seems to every boy to be a genius': [noun('father', 'y', f=False), seem_to, every('y', EXP), verb('genius')],
    'Someone from his class shouted to every professor to be careful': [noun('from the class', 'y'), shout_to, every('y', EXP), verb('careful')],
    'His father wrote to every boy to be a genius': [noun('father', 'y', f=False), shout_to, every('y', EXP), verb('genius')],
    'Someone from his class praised everyone': [noun('from the class', 'y'), verb_with('praise'), every('y', OBJ)],
    'Someone from his class seems to have praised everyone': [noun('from the class', 'y'), seem, verb_with('praise'), every('y', OBJ)],
    'A student of his seems to David to be at the party': [noun('student', D), seem_to, to(D), verb('at the party')],
    'No candidate submitted a paper he had written': [quantifier('no', 'c'), verb_with('submit', V), noun('paper', 'c', t='o')],
    "A student of David's seems to him to be at the party": [noun('student', has=[D]), seem_to, to(D), verb('at the party')],
    "David's father seems to him to be a genius": [noun('father', has=[D], f=False), seem_to, to(D), verb('genius')],
    "A student of David's shouted to him to be careful": [noun('student', has=[D]), shout_to, to(D), verb('careful')],
    'He praised David': [person(D), verb_with('praise', V), noun('David', has=[D], f=False, t='o')],
    "He praised a student of David's": [person(D), verb_with('praise', V), noun('student', has=[D], t='o')],
    "He seems to have praised a student of David's": [person(D), seem, verb_with('praise', V), noun('student', has=[D], t='o')],
    'His father praised David': [person("David's father"), verb_with('praise', V), noun('David', has=[D], f=False, t='o')],
    'How many students who hate Anton does he hope will buy him a beer': [noun('students', has=['Anton']), hope('Anton'), verb('buy a beer')],
    'How likely to win is someone from New York': [how('how'), seem, verb('win'), is_, noun('from New York')],
    'See everyone, someone did': [how('-'), verb_with('see'), every('y', OBJ), is_, noun('person')],
    # not in names.py: the subject comes last
    'seem win someone': [seem, verb('win'), noun('person')],
}
LAST = 'seem win someone'


@lru_cache(None)
def structures(types):
    return [s for s in parts_and_time.structures(types, 't') if parts_and_time.next_word(s, len(types))]


def path(words, structure):
    """From the whole down to the words that use the phrase, in the order of scope. Steps: ('around', thing), ('word', place)"""
    made = {f | a: (f, a) for f, a, _ in structure}
    z = next((i for i, (_, _, d) in enumerate(words) if 'noun' in d), None)
    out = []

    def head(x):
        while x in made:
            x = made[x][0]
        return min(x)

    def down(x):
        if x not in made:
            i = min(x)
            out.extend([('around', x), ('word', i)])
            return
        f, a = made[x]
        t = words[head(f)][1]
        if len(a) == 1 and not isinstance(words[min(a)][1], tuple):                     # a takes no part in scope: a noun phrase that lacks nothing
            if words[min(a)][1] == 'o' or min(a) != z:
                out.append(('around', x))
                if min(a) != z:
                    out.append(('word', min(a)))
                if f in made:
                    return down(f)
                out.append(('word', min(f)))
                return
            out.append(('around', x))
            return down(f)
        if t[0] == P and isinstance(t[1], tuple) and t[1] == W(Q, 't'):                  # how takes x, and then is someone: the scope is that of x
            out.append(('around', x))
            return down(made[f][1])
        out.append(('around', x))
        if t[0] == OBJ:                                                                  # praise takes everyone, which has scope over it
            out.append(('word', min(a)))
            return down(f)
        if f in made:                                                                    # seem to takes every professor, which has scope over it, and then the complement
            out.append(('word', min(made[f][1])))
        if words[head(f)][2].get('uses'):                                                # shout to uses the subject, so the function can be closed around it, below every professor
            out.append(('around', frozenset({head(f)})))
        out.append(('word', head(f)))
        down(a)
    down(frozenset(range(len(words))))
    return z, out


def readings(words, strict=False):
    """Pairs of a scope and the world of the noun, as in names.read()"""
    out = set()
    for structure in structures(tuple(t for _, t, _ in words)):
        z, steps = path(words, structure)
        what = lambda i: words[i][2]
        over = lambda stop=None: [(k, what(i)) for k, (kind, i) in enumerate(steps) if kind == 'word' and (stop is None or k < stop)]
        if z is None:
            out.add((' '.join(d['over'] for _, d in over() if 'over' in d), '-'))
            continue
        pronoun, has, f = what(z)['noun']
        object_of = next((min(f) for f, a, _ in structure if a == {z} and words[z][1] == 'o'), None)                         # an object is used by its own verb, and a subject by every word that does not pass it on
        first = next(k for k, (kind, i) in enumerate(steps) if kind == 'word' and (i == object_of if object_of is not None else what(i).get('uses')))
        used = max(z, steps[first][1])
        points = [k for k, (kind, x) in enumerate(steps) if kind == 'around' and k < first and max(x) >= z]                 # in time
        for seen in points:
            inside = [steps[k][1] for k, d in over(seen)]                                # the words that what the noun is interpreted around is inside of
            there = {what(i)['who'] for i in inside if 'who' in what(i) and i <= used}
            there |= {what(i)['who'] for i in range(z) if 'who' in what(i) and not what(i).get('variable')}
            if pronoun and pronoun not in there or has & there:
                continue
            world = next((what(i)['over'] for i in reversed(inside) if what(i).get('world')), 'here')
            for closed in [k for k in points if k >= seen] if f else [None]:             # in order
                between = [i for k, d in over(closed) for i in [steps[k][1]] if k > seen] if f else []
                if strict and any('over' in what(i) or 'who' in what(i) for i in between):
                    continue
                scope = [d['over'] for k, d in over(closed) if 'over' in d] + ['some'] * f + [d['over'] for k, d in over() if f and k > closed and 'over' in d] if f else [d['over'] for _, d in over() if 'over' in d]
                out.add((' '.join(scope), world))
    return out


def reported(name, strict):
    table = {**names.AGAIN, **names.NAMES, **{s: w(True) for s, w in names.TRAPPED.items()}}
    return names.read(table[name], strict)


def failures():
    """Sentences where the two programs differ"""
    return [(s, strict, got, want) for s, ws in SENTENCES.items() if s != LAST for strict in (True, False) if (got := readings(ws, strict)) != (want := reported(s, strict))]


if __name__ == '__main__':
    for s, ws in SENTENCES.items():
        print(f"{s:68} {'; '.join(f'{a or chr(45)} ({b})' for a, b in sorted(readings(ws))) or '*'}")
    print('different from names.py:', *failures() or ['none'], sep='\n    ')
