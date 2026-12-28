"""Research for the second paper: movement as shared parts. See ARROWS.md, finding 111. This tests it.

Axiom 6 of finding 108 says that things share parts only if one is part of the other. Here, a complete thing can also be taken more than once, if

EXT        what takes it does not have it already. A thing is given by its words, so that would not make anything new
FIRST      it was heard before everything that takes it
OPEN       after the first time, it is only taken inside what something that has it is still waiting for
ISLAND     whatever a closed domain shares with the rest, the smallest complete thing around the domain also has outside of it. What it does not share is an unbroken string in any case

C takes the filler, and then a clause that has the filler in it. The types are stipulated, and with them, which domains are closed: adjuncts, subjects, conjuncts, embedded
questions, noun phrases with a clause in them, and the first of two bare objects.

SENTENCES  from the literature, with the judgments given there
REUSE      without domains, this is AK where a word lets what it has taken from the store be used again in what it asks for
SUPPOSING  if the filler is taken by C and once more, this is AK where C asks for x ~> s, a clause with a gap, as in finding 109
MARKS      the orders of the noun phrase that Adger's (2025) marks give without movement

python3 shared_parts.py [seconds] [seed]
python3 shared_parts.py tex > ../paper/parts_sentences.tex     the sentences as a table, for the paper"""
import random
import sys
import time
from collections import Counter
from itertools import combinations, product

import parts_and_time as p
import right_rule
from at_once import functor
from boxes import is_box

ALL = ('ext', 'first', 'open', 'island')
top = lambda s: s.bit_length() - 1                                                      # things are sets of words, written as the digits of a number. This is the last word
within = lambda x, y: x & ~y == 0


def complete(t):
    while is_box(t):
        t = t[1]
    return not functor(t)


def span(s):
    """All the words from its first to its last."""
    return (1 << top(s) + 1) - (s & -s)


def next_word(f, a, stuck):
    """Axiom 7 for a thing that consists of f, and of a, which f lacks. stuck: a lacks something too."""
    return within((1 << top(a) + 1) - (1 << top(f) + 1), a) if top(a) > top(f) else not stuck


def chart(words, on=ALL, last=False):
    """Everything that can be made from the words if things can share complete parts: {(thing, type): structures}. A structure has a part (f, a, type of f) for each thing that
    consists of f and of a, and ('[]', s, type) for each domain. ('has', x, s) is the type of an s that has x in it, and in the lexicon, x is the thing that comes with the first argument.
    last: what is shared can also come last, as in shared_last.py. Then it need not be complete, and nothing can be said about axiom 7 before the whole structure is there."""
    made, todo, done = {}, [], []

    def add(s, t, x):
        if x not in made.setdefault((s, t), set()):
            made[s, t].add(x)
            todo.append((s, t, x))
            if is_box(t):
                add(s, t[1], x | {('[]', s, t)})

    def taken(x):
        return {a for f, a, t in x if f != '[]' and (last or complete(t[0]))}

    def combine(f, t, x, a, u, y):
        want, gives = t
        if want[0] == 'has':
            if want[2] != u or not within(want[1], a) or want[1] not in taken(y):
                return
        elif want != u:
            return
        if within(f, a) or not (last or next_word(f, a, functor(u))) or within(a, f) and ('ext' in on or a not in taken(x)):
            return
        if f & a and not within(a, f):                                                  # what they share are things that both of them have taken
            both = 0
            for z in taken(x) & taken(y):
                both |= z if within(z, f & a) else 0
            if both != f & a:
                return
        if functor(gives) and gives[0][0] == 'has' and gives[0][1] is None:
            gives = (('has', a, gives[0][2]), gives[1])
        add(f | a, gives, x | y | {(f, a, t)})

    for i, t in enumerate(words):
        add(1 << i, t, frozenset())
    while todo:
        one = todo.pop()
        for two in done:
            for f, a in ((one, two), (two, one)):
                if functor(f[1]):
                    combine(*f, *a)
        done.append(one)
    return made


def smallest(d, parts):
    """The smallest complete things around d. There is only one, unless d or something that it is part of is shared."""
    around = {f | a for f, a, t in parts if within(d, f | a) and d != f | a and complete(t[1])}
    return [s for s in around if not any(within(o, s) and o != s for o in around)]


def good(x, on=ALL):
    """The conditions on what is shared, for a whole structure."""
    parts, domains = [y for y in x if y[0] != '[]'], [y[1] for y in x if y[0] == '[]']
    if len({(f, t) for f, _, t in parts}) < len(parts):                                  # a functor is used once
        return False
    takers = {}
    for f, a, _ in parts:
        takers.setdefault(a, set()).add(f)
    shared = {a: sorted(fs, key=lambda f: (max(top(f), top(a)), f)) for a, fs in takers.items() if len(fs) > 1}
    for z, fs in shared.items():
        if 'first' in on and any(top(z) > top(f) for f in fs):
            return False
        if 'open' in on and not all(any(within(z, g) and within(f | z, a) and top(g) < max(top(f), top(z)) for g, a, _ in parts) for f in fs[1:]):
            return False
    for d in domains:
        inside = [z for z, fs in shared.items() if within(z, d) and z != d and any(not within(f | z, d) for f in fs)]
        own = d
        for z in inside:
            own &= ~z
        if span(own) != own:
            return False
        if 'island' in on and not all(any(within(f | z, s) and not within(f | z, d) for f in shared[z]) for z in inside for s in smallest(d, parts)):
            return False
    return True


def structures(words, goal, on=ALL):
    return [x for x in chart(words, on).get(((1 << len(words)) - 1, goal), ()) if good(x, on)]


# ---------------------------------------------------------------------------- the sentences
# Only the reading that the judgment is about is tested. x is the filler. Every other noun phrase has a type of its own, so that only x can be shared, and so has the verb phrase of
# each clause: v1, v2 and so on. Otherwise, because could take the verb phrase that it is meant to modify.
x, b, m, e, n, N, v1, v2, v3 = 'x', 'b', 'm', 'e', 'n', ('p', 'n'), 'v1', 'v2', 'v3'
fin = lambda *t: t[0] if len(t) == 1 else (t[0], fin(*t[1:]))
closed, A, G, P, TO = lambda t: ('[]', t), lambda k: ('n', k), lambda o: (o, 'g'), lambda o: (o, 'p'), lambda o: (o, 'q')        # A is a determiner
V, SAY = lambda o, k=1: (o, f'v{k}'), lambda k=1: ('s', f'v{k}')                         # k: the clause that it is in
T, TT = lambda s, k=1: (f'v{k}', (s, 's')), lambda s, k=1: (f'v{k}', (s, closed('s')))   # tense, and tense in a conjunct
W, B = lambda k=1: ('g', closed((f'v{k}', f'v{k}'))), lambda k=1: ('s', closed((f'v{k}', f'v{k}')))      # without, because
WS, PRE, AND = ('g', closed(('s', 's'))), ('s', closed(('s', 's'))), fin('s', 's', 's')  # adjuncts to clauses, and
C, RC = ('x', (('has', None, 's'), 'r')), ('x', ('n', 'n'))                             # RC: who talks to _
WHO = [x, C, b, T(b)]
SENTENCES = {                                                                           # * is for *, ?? and ?*. + before the source: added after the conditions had been fixed. Sentences with the same types and judgments share a row
    'one gap': [
        ('papers that Bob rejected _', WHO + [V(x)], 'MSW 1a'),
        ('What did he say that Laura hid _', WHO + [SAY(), m, T(m, 2), V(x, 2)], 'H 16a'),
        ('Who did he say _ hid the rutabaga', WHO + [SAY(), T(x, 2), V(m, 2), m], '+H 16b, D 8'),
        ('Who did you offend _ without even talking to anyone', WHO + [V(x), W(), G(m), m], 'AM 4c, SD 10b, SU 1c'),
        ('*window that Bob left the room without closing _', WHO + [V(m), m, W(), G(x)], 'MSW 1c, AM 4b, SD 8, SU 1a'),
        ('*apple pie that we should reheat the tea before we serve _', WHO + [V(m), m, B(), e, T(e, 2), V(x, 2)], '+H 7'),
        ('*which paper you ate fried chicken for lunch after giving them comments on _', WHO + [V(m), m, W(), fin(e, 'k', 'g'), e, A('k'), N, P(x)], '+D 18a'),
        ('*Whose birthday did you cry because I forgot _', WHO + [v1, B(), m, T(m, 2), V(x, 2)], '+D 17a, 18b, 18c, H 12d'),
        ('*Who do pictures of _ scare you', [x, C, A(closed('k')), N, P(x), T('k'), V(m), m], 'D 17b'),
        ('*How many hotdogs did you hear a rumor that I managed to eat _', WHO + [V('k'), A(closed('k')), ('s', 'n'), m, T(m, 2), V(x, 2)], '+D 17c, H 12c'),
        ('*Which book do you know a man that likes _', WHO + [V('k'), A(closed('k')), n, RC], 'V 3a, H 12b'),
        ('*shrimp that they suspected that we might want _ was still possible', WHO + [SAY(), ('s', closed('k')), m, T(m, 3), V(x, 3), T('k', 2), v2], '+H 12e'),
        ('*Which book did you give a fan of _ some money', WHO + [fin('k', m, v1), A(closed('k')), N, P(x), m], 'AM 41a'),
        ('Which girl did you give someone a picture of _', WHO + [fin(m, 'k', v1), m, A('k'), N, P(x)], 'AM 41b'),
        ('*Which girl did you give _ a picture of Mary', WHO + [fin(x, 'k', v1), A('k'), N, P(m), m], '+AM 42a'),
        ('Which book did you give a fan of Harry Potter _', WHO + [fin('k', x, v1), A(closed('k')), N, P(m), m], 'AM 42b'),
        ('Which girl did you give a picture of _ to someone', WHO + [fin('k', 'q', v1), A('k'), N, P(x), TO(m), m], 'AM 45a'),
        ('Which book did you give some money to a fan of _', WHO + [fin(e, 'q', v1), e, TO('k'), A('k'), N, P(x)], 'AM 45b'),
        ('Which book did you give _ to someone', WHO + [fin(x, 'q', v1), TO(m), m], 'AM 46a'),
        ('Which friend did you give some money to _', WHO + [fin(e, 'q', v1), e, TO(x)], 'AM 46b'),
        ('Which player would you trade me _ for LeBron', WHO + [fin(m, x, 'q', v1), m, TO(e), e], '+AM 81a'),
        ('Which player would you trade me LeBron for _', WHO + [fin(m, e, 'q', v1), m, e, TO(x)], '+AM 81b'),
        ('*Who were friends of _ insulted by their boss', [x, C, A(closed('k')), N, P(x), T('k'), ('q', v1), TO(m), m], '+AM 110a'),
        ('Who were your friends insulted by _', [x, C, 'k', T('k'), ('q', v1), TO(x)], '+AM 110b')],
    'a gap in an adjunct': [
        ('papers that Bob rejected _ without reading _', WHO + [V(x), W(), G(x)], 'MSW 1d, AM 4a, D 19a, SD 10a, SU 1b'),
        ('Who did you tell _ about our idea in order to impress _', WHO + [fin(x, 'q', v1), TO(m), m, W(), G(x)], '+D 19b'),
        ('which paper I should read _ before giving you comments on _', WHO + [V(x), W(), fin(m, 'k', 'g'), m, A('k'), N, P(x)], '+D 19c'),
        ('shrimp that they threw _ away because nobody wanted _', WHO + [V(x), B(), m, T(m, 2), V(x, 2)], '+H 9, D 19d'),
        ('apple pie that we should reheat _ before we serve _ to the guests', WHO + [V(x), B(), m, T(m, 2), fin(x, 'q', v2), TO(e), e], '+H 1'),
        ('What movies did Mary claim she liked _ in order to get you to see _', WHO + [SAY(), m, T(m, 2), V(x, 2), W(), G(x)], 'D 6a'),
        ('the guy that they said they will hire _ if I criticize _ publicly', WHO + [SAY(), m, T(m, 2), V(x, 2), B(2), e, T(e, 3), V(x, 3)], '+D 6b'),
        ('book that I bought _ because my friend recommended _ after reading _', WHO + [V(x), B(), m, T(m, 2), V(x, 2), W(2), G(x)], 'AM 12, H 14c'),
        ('shrimp that they threw _ out because they burned _ while frying the tortillas', WHO + [V(x), B(), m, T(m, 2), V(x, 2), W(2), G(e), e], 'H 14a'),
        ('*book that I bought _ because my friend had a revelation after reading _', WHO + [V(x), B(), m, T(m, 2), v2, W(2), G(x)], 'AM 9b'),
        ('*shrimp that they threw _ out because they burned their fingers while frying _', WHO + [V(x), B(), m, T(m, 2), V(e, 2), e, W(2), G(x)], '+H 14b'),
        ('*shrimp that they threw _ away after sulking because nobody wanted _', WHO + [V(x), W(), 'g', ('s', closed(('g', 'g'))), m, T(m, 2), V(x, 2)], '+H 10d'),
        ('*shrimp that they threw _ away without consulting the person who brought _', WHO + [V(x), W(), G('k'), A(closed('k')), n, RC], 'H 10b, D 21, SD 20b'),
        ('*shrimp that they threw _ away without confirming the rumor that we hated _', WHO + [V(x), W(), G('k'), A(closed('k')), ('s', 'n'), m, T(m, 2), V(x, 2)], '+H 10c'),
        ('*shrimp that they threw _ away without asking why Joni wanted _', WHO + [V(x), W(), G('k'), ('s', closed('k')), m, T(m, 2), V(x, 2)], '+H 10a'),
        ('*shrimp that they threw _ away despite suspecting that we might want _ was still possible',
         WHO + [V(x), W(), ('s', 'g'), ('s', closed('k')), m, T(m, 3), V(x, 3), T('k', 2), v2], '+H 10e'),
        ('shrimp that they threw _ away after discovering _ had gone bad', WHO + [V(x), W(), ('s', 'g'), T(x, 2), v2], '+H 17a, D 34d'),
        ('the student everyone thinks _ is clever because John said _ was clever', WHO + [SAY(), T(x, 2), v2, B(), m, T(m, 3), SAY(3), T(x, 4), 'v4'], '+D 34a'),
        ('*the person that you consulted _ because you thought _ understood the problem', WHO + [V(x), B(), m, T(m, 2), SAY(2), T(x, 3), V(e, 3), e], '+D 34b'),
        ('Who did you avoid _ after Mary said _ is a jerk', WHO + [V(x), B(), m, T(m, 2), SAY(2), T(x, 3), v3], '+D 34c, 36'),
        ('*Who did you slap _ because _ ate your lunch', WHO + [V(x), B(), T(x, 2), V(m, 2), m], '+D 7, 28'),
        ('*Who did you slap _ because unfortunately _ ate your lunch', WHO + [V(x), B(), ('s', 's'), T(x, 2), V(m, 2), m], '+D 41'),
        ('*Who did you say _ is a jerk because _ ate your lunch', WHO + [SAY(), T(x, 2), v2, B(), T(x, 3), V(m, 3), m], '+D 30, 40'),
        ('Who did you praise _ to the sky after criticizing _ in order to surprise _', WHO + [V(x), W(), G(x), W(), G(x)], 'SD 25a'),
        ('Who did you praise _ to the sky after criticizing him in order to surprise the poor man', WHO + [V(x), W(), G(m), m, W(), G(e), e], 'SD 25b'),
        ('Who did you praise _ to the sky after criticizing _ in order to surprise him', WHO + [V(x), W(), G(x), W(), G(e), e], 'SD 25c'),
        ('*Who did you praise _ to the sky after criticizing him in order to surprise _', WHO + [V(x), W(), G(m), m, W(), G(x)], 'SD 25d'),
        ('note which unless we destroy _ _ will ruin our relationship', [x, C, PRE, b, T(b, 2), V(x, 2), T(x), V(m), m], 'AM 58a, D 38a'),
        ('a man who whenever I meet _ _ looks old', [x, C, PRE, b, T(b, 2), V(x, 2), T(x), v1], '+AM 58b'),
        ('who, despite nobody liking _ at all, _ is probably gonna get promoted', [x, C, ('h', closed(('s', 's'))), m, fin(x, m, 'h'), T(x), v1], '+D 38b'),
        ('What food, if you eat a lot of _ before bed, _ might prevent you from sleeping well', [x, C, PRE, b, T(b, 2), V('k', 2), A('k'), N, P(x), T(x), V(m), m], '+D 38c'),
        ('Which pictures, once Mary finally approved of _, did John put _ into circulation', [x, C, PRE, m, T(m, 2), V(x, 2), b, T(b), V(x)], 'H 60c'),
        ('Which famous linguists do you consider _ smarter than most friends of _', WHO + [('c', v1), (x, 'c'), ('k', closed(('c', 'c'))), A('k'), N, P(x)], '+AM 123, 124'),
        ('someone who Sue finds it easier to defend _ than to emulate _', WHO + [('i', v1), ('g', 'i'), G(x), ('i', closed((v1, v1))), ('g', 'i'), G(x)], '+AM 122a'),
        ("Nancy Reagan, I've seen more pictures of _ than I've read books about _", WHO + [V('k'), A('k'), N, P(x), B(), m, T(m, 2), V('l', 2), A('l'), N, P(x)], '+AM 122b'),
        ('*Which senator did you persuade _ to borrow which car after putting a bomb in _', WHO + [fin(x, 'i', v1), ('g', 'i'), G('y'), 'y', W(), G('y')], '+AM 103a'),
        ('Which senator did you persuade _ to borrow which car after getting an opponent of _ to put a bomb in _',
         WHO + [fin(x, 'i', v1), ('g', 'i'), G('y'), 'y', W(), fin('k', 'i', 'g'), A('k'), N, P(x), ('g', 'i'), G('y')], '+AM 103b')],
    'the gap of a subject': [
        ('*Who _ offended Sally without her even talking to _', [x, C, T(x), V(m), m, W(), G(x)], 'AM 6'),
        ('*the person who _ claimed she was lonely in order to get you to visit _', [x, C, T(x), SAY(), m, T(m, 2), v2, W(), G(x)], 'AM 7a'),
        ('the person who I claimed _ was lonely in order to get you to visit _', WHO + [SAY(), T(x, 2), v2, W(), G(x)], 'AM 7b, D 26a'),
        ('who you found out _ likes cats after talking to _ about animals', WHO + [SAY(), T(x, 2), V(m, 2), m, W(), G(x)], '+D 26b, 26c'),
        ('*the person who _ fired me because I insulted _', [x, C, T(x), V(m), m, B(), e, T(e, 2), V(x, 2)], 'D 24b, 24c'),
        ('*Which articles _ got filed by John without him reading _', [x, C, T(x), v1, W(), G(x)], 'D 24a'),
        ('*I forget who _ filed which article without reading _', [x, C, T(x), V(m), m, W(), G(m)], '+AM 102'),
        ('Mary, who _ runs too fast for me to keep up with _', [x, C, T(x), v1, WS, G(x)], '+AM 114b')],
    'a gap in the subject': [
        ('breach that a report about _ made _ public', [x, C, A(closed('k')), N, P(x), T('k'), V(x)], 'MSW 1e, AM 1b, 3, 24a, 27a, 27d, 48a, 106, D (i)'),
        ('a man who anyone who talks to _ usually likes _', [x, C, A(closed('k')), n, RC, T('k'), V(x)], 'AM 24b, 25, 27c'),
        ('What did the attempt to repair _ ultimately damage _', [x, C, ('i', closed('k')), ('g', 'i'), G(x), T('k'), V(x)], '+AM 27b'),
        ('Which picture did every boy who saw _ say Mary liked _', [x, C, A(closed('k')), n, RC, T('k'), SAY(), m, T(m, 2), V(x, 2)], '+H 61'),
        ('Who were friends of _ insulted by _', [x, C, A(closed('k')), N, P(x), T('k'), ('q', v1), TO(x)], '+AM 110c'),
        ('Who did the brother of _ seem to _ to be having a difficult time', [x, C, A(closed('k')), N, P(x), T('k'), fin('q', 'i', v1), TO(x), ('g', 'i'), 'g'], '+AM 112b')],
    'a gap in an object': [
        ('Which girl did you give a picture of _ to _', WHO + [fin('k', 'q', v1), A('k'), N, P(x), TO(x)], 'AM 2a, 36b, 51a, 62a, 63a, 67'),
        ('Which friend did you give a picture of _ with a nice frame to _', WHO + [fin('k', 'q', v1), A('k'), N, P(x), ('n', 'n'), TO(x)], '+AM 59a'),
        ('Which book did you give _ to a fan of _', WHO + [fin(x, 'q', v1), TO('k'), A('k'), N, P(x)], 'AM 51b, 62b, 63b'),
        ('*Which book did you give a fan of _ _', WHO + [fin('k', x, v1), A(closed('k')), N, P(x)], 'AM 2b, 36a, 52a, 74a, 76b'),
        ('*Which book did you give a fan of _ with long hair _', WHO + [fin('k', x, v1), A(closed('k')), N, P(x), ('n', 'n')], '+AM 59b'),
        ('*Which girl did you give _ a picture of _', WHO + [fin(x, 'k', v1), A('k'), N, P(x)], '+AM 52b'),
        ('Which book did you give a fan of _ a signed copy of _', WHO + [fin('k', 'l', v1), A(closed('k')), N, P(x), A('l'), N, P(x)], 'AM 71'),
        ('Which book did you give the author of _ _ as a gift', WHO + [fin('k', 'c', v1), A(closed('k')), N, P(x), (x, 'c')], 'AM 74b, 76a, 77a'),
        ('Which cult leader did you persuade followers of _ to abandon _', WHO + [fin('k', 'i', v1), A('k'), N, P(x), ('g', 'i'), G(x)], 'AM 72a, 113, MSW 1f'),
        ('Who did you tell friends of _ that Mary had met _', WHO + [fin('k', 's', v1), A('k'), N, P(x), m, T(m, 2), V(x, 2)], 'AM 72b'),
        ('Who did you tell _ that we were going to vote for _', WHO + [fin(x, 's', v1), m, T(m, 2), V(x, 2)], 'AM 116, 117'),
        ('*Which player would you trade a fan of _ _ for Kobe', WHO + [fin('k', x, 'q', v1), A(closed('k')), N, P(x), TO(m), m], '+AM 82b'),
        ('Which player would you trade a fan of _ LeBron for _', WHO + [fin('k', m, 'q', v1), A(closed('k')), N, P(x), m, TO(x)], '+AM 82c'),
        ('*who you told an awful rumor about _ to every friend of _', WHO + [fin('k', 'q', v1), A('k'), N, P(x), TO('l'), A('l'), N, P(x)], '+D (iib)'),
        ('*the guy who it seems to every student of _ that I told a very mean joke about _', [x, C, fin('q', 's', 's'), TO('l'), A('l'), N, P(x), m, T(m), V('k'), A('k'), N, P(x)], '+D (iia)')],
    'across the board': [
        ('Which book does Peter like _ and Susan hate _', [x, C, b, TT(b), V(x), AND, m, TT(m, 2), V(x, 2)], 'V 1, 2a, 5b, 5c, 6b, SD 7'),
        ('*Which book does Peter like _ and Susan hate Moby Dick', [x, C, b, TT(b), V(x), AND, m, TT(m, 2), V(e, 2), e], 'V 2b, SD 5b'),
        ('*Which book does Peter like Moby Dick and Susan hate _', [x, C, b, TT(b), V(e), e, AND, m, TT(m, 2), V(x, 2)], 'V 2c, SD 5a'),
        ('*Which book do you know a man that likes _ and a woman that hates _', WHO + [V('o'), A(closed('k')), n, RC, fin('k', 'l', closed('o')), A(closed('l')), n, RC], 'V 3b'),
        ('Peter likes, and Susan hates, this book', [b, TT(b), V(x), AND, m, TT(m, 2), V(x, 2), x], '+V 4'),
        ('Which book did you say that Peter likes _ and Susan hates _', WHO + [SAY(), m, TT(m, 2), V(x, 2), AND, e, TT(e, 3), V(x, 3)], '+V 5a, 6a, 20'),
        ('What did Peter buy _ last week and throw away _ yesterday', WHO + [(x, closed(v2)), fin(v2, v3, v1), (x, closed(v3))], '+V 6c, 7a'),
        ('Which famous scientist did Peter read a book by _ and a newspaper article about _', WHO + [V('o'), A(closed('k')), N, P(x), fin('k', 'l', 'o'), A(closed('l')), N, P(x)], '+V 6d'),
        ('Which man did you say _ bought a new car and _ sold his boat', WHO + [SAY(), TT(x, 2), V(m, 2), m, AND, TT(x, 3), V(e, 3), e], '+V 8a, 22'),
        ('*Who did you meet _ and _', WHO + [V('o'), fin(x, x, 'o')], '+V 16a'),
        ('*Who did you say Peter likes _ and _ hates Susan', WHO + [SAY(), m, TT(m, 2), V(x, 2), AND, TT(x, 3), V(e, 3), e], '+V 17a'),
        ('*a woman who _ hates Susan and Peter likes _', [x, C, TT(x), V(m), m, AND, b, TT(b, 2), V(x, 2)], '+V 17b'),
        ('*a man who Bill saw _ and _ likes Mary', [x, C, b, TT(b), V(x), AND, TT(x, 2), V(m, 2), m], '+V 18a'),
        ('the man who John likes _ and we hope _ will win', [x, C, b, TT(b), V(x), AND, m, TT(m, 2), SAY(2), T(x, 3), v3], '+V 18b'),
        ('some parts that I enjoyed _ and _ were very suspenseful', [x, C, b, TT(b), V(x), AND, TT(x, 2), v2], '+V 19'),
        ('Wie heb jij _ geld geleend en _ kleren gegeven', [x, C, b, m, fin(m, x, closed(v2)), fin(v2, v3, v1), e, fin(e, x, closed(v3)), T(b)], '+V 21a'),
        ('Which book do you think that Peter said he bought _ and that Susan claimed she actually read _',
         WHO + [SAY(), m, TT(m, 2), SAY(2), 'f', T('f', 3), V(x, 3), AND, e, TT(e, 4), SAY(4), 'h', T('h', 5), V(x, 5)], '+V 23'),
        ('Which book do you think Peter bought _ and Susan claimed she actually read _', WHO + [SAY(), m, TT(m, 2), V(x, 2), AND, e, TT(e, 3), SAY(3), 'h', T('h', 4), V(x, 4)], '+V 24a'),
        ('Which book do you think that Peter said he bought _ and that Susan actually read _', WHO + [SAY(), m, TT(m, 2), SAY(2), 'f', T('f', 3), V(x, 3), AND, e, TT(e, 4), V(x, 4)], '+V 24b'),
        ('*Which book do you think Peter bought _ and Susan knows a man who actually read _', WHO + [SAY(), m, TT(m, 2), V(x, 2), AND, e, TT(e, 3), V('k', 3), A(closed('k')), n, RC], '+V 24c'),
        ('*Which book do you think that Peter knows a man who bought _ and that Susan actually read _',
         WHO + [SAY(), m, TT(m, 2), V('k', 2), A(closed('k')), n, RC, AND, e, TT(e, 3), V(x, 3)], '+V 24d'),
        ('*Who did Bill lose business because he hired _ and Mary praise _ a lot', [x, C, b, TT(b), v1, B(), m, T(m, 2), V(x, 2), AND, e, TT(e, 3), V(x, 3)], '+V 25a, SD 12a'),
        ('Who did Bill praise _ a lot and Mary lose business because she hired _', [x, C, b, TT(b), V(x), AND, m, TT(m, 2), v2, B(2), e, T(e, 3), V(x, 3)], '+V 25b, SD 12b')],
    'objects before their verbs': [
        ('dass sie Hans ohne _ zu umarmen begrüßt hat', [b, x, W(), G(x), V(x), T(b)], 'SU 2a, SD 1a'),
        ('*dass sie ohne _ zu umarmen Hans begrüßt hat', [b, W(), G(x), x, V(x), T(b)], 'SU 2b, SD 1b'),
        ('*dass sie Hans begrüßt hat ohne _ zu umarmen', [b, x, V(x), T(b), W(), G(x)], 'SU 7b'),
        ('*dass sie Hans um _ zu begrüßen umarmt hat', [b, x, W(), G(x), V(x), T(b)], '+SU 9a'),
        ('*Hans hat Maria geküsst ohne _ anzuschauen', [b, T(b), x, V(x), W(), G(x)], 'SD 7a'),
        ('Wen hat sie _ begrüßt ohne _ zu umarmen', [x, C, b, V(x), T(b), W(), G(x)], 'SU 8, 9c, SD 48a'),
        ('*Welche Frau hat Hans _ begrüßt ohne _ zu helfen', [x, C, b, V(x), T(b), W(), G('dat')], '+SD 48b, 48c'),
        ('Welchen Artikel hast du ohne _ zu lesen _ abgeheftet', [x, C, b, W(), G(x), V(x), T(b)], 'A 3, SU 9b'),
        ('*weil mich da ein Bild _ von _ vor gewarnt hat', [m, x, A(closed('k')), N, P(x), TO(x), fin('q', m, v1), T('k')], 'SD 7b'),
        ('*das Buch welches jeder der _ liest _ bewundert', [x, C, A(closed('k')), n, RC, V(x), T('k')], 'SD 7c'),
        ('dass er dem Kind das Buch anstatt _ _ zu leihen verkaufte', [b, 'y', x, W(), fin(x, 'y', 'g'), fin(x, 'y', v1), T(b)], '+SD 3b'),
        ('dass er sich anstatt _ um Maria zu kümmern mit Büchern beschäftigte', [b, 'y', W(), 'q', fin('q', 'y', 'g'), 'q2', fin('q2', 'y', v1), T(b)], '+SD 3a, SU 3'),
        ('dass er sich um Maria kümmert und mit Büchern beschäftigt', [b, 'y', 'q', fin('q', 'y', b, closed('s')), AND, 'q2', fin('q2', 'y', b, closed('s'))], '+SD 4a, SU 4a'),
        ('dass er dem Kind das Buch erst lieh und dann verkaufte', [b, 'y', x, fin(x, 'y', b, closed('s')), AND, fin(x, 'y', b, closed('s'))], '+SD 4b'),
        ('*He saw Mary and kissed _', [b, fin(x, b, closed('s')), x, AND, fin(x, b, closed('s'))], '+SD 6b, 8b'),
        ('Hans hat Maria erst lange angesehen und dann leidenschaftlich geküsst', [b, T(b), x, (x, closed(v2)), fin(v2, v3, v1), (x, closed(v3))], '+SD 8c'),
        ('*Hans sah Maria ohne _ zu küssen lange an', [b, fin(x, v2, b, 's'), x, W(2), G(x), v2], '+SD 9b'),
        ('Peter hat die Gäste ohne _ anzuschauen einander vorgestellt', [b, T(b), x, W(), G(x), m, fin(m, x, v1)], '+SD 2')],
    'no filler': [
        ('*John filed a bunch of articles without reading _', [b, T(b), V(x), x, W(), G(x)], 'SD 9a, 11a, 11b'),
        ('*We should reheat the apple pie before we serve _', [b, T(b), V(x), x, B(), m, T(m, 2), V(x, 2)], '+H 6'),
        ('*The apple pie should be reheated before we serve _ to the guests', [x, T(x), v1, B(), m, T(m, 2), fin(x, 'q', v2), TO(e), e], '+H 102'),
        ('*Mary runs too fast for me to keep up with _', [x, T(x), v1, WS, G(x)], '+AM 114a'),
        ('Bob rejected without reading all papers about linguistics', [b, T(b), V(x), W(), G(x), x], 'MSW p. 11')]}
OWN = [                                                                                 # not from the literature
    ('*papers that Bob left the room', WHO + [V(m), m]),
    ('*Bob rejected _ (himself)', [b, T(b), V(b)]),
    ('*Bob left after hitting _ (himself)', [b, T(b), v1, W(), G(b)]),
    ('*Mary told Bob that Sue hates _ (Bob)', [b, T(b), fin(x, 's', v1), x, m, T(m, 2), V(x, 2)]),
    ('*Mary gave Bob a picture of _ (Bob)', [b, T(b), fin(x, 'k', v1), x, A('k'), N, P(x)]),
    ('*Mary gave Bob a picture of _ (Mary)', [b, T(b), fin(x, 'k', v1), x, A('k'), N, P(b)]),
    ('*the man who _ said that Mary likes _', [x, C, T(x), SAY(), m, T(m, 2), V(x, 2)]),
    ('*The papers were rejected without reading _', [x, T(x), v1, W(), G(x)]),
    ('*The papers were rejected without reading _, if the participle takes them', [x, (v1, 's'), V(x), W(), G(x)]),
    ('Bob left the room without closing the window', [b, T(b), V(m), m, W(), G(x), x]),
    ('He saw Mary and kissed John', [b, fin(x, b, closed('s')), x, AND, fin(m, b, closed('s')), m])]
OTHER_TYPES = [                                                                         # bad sentences that are derived if a word has another type
    ('*Which articles _ got filed without him reading _, if the participle takes its object', [x, C, (v1, 's'), V(x), W(), G(x)]),
    ('*Who _ offended Sally without her even talking to _, if the adjunct is one of the clause', [x, C, T(x), V(m), m, WS, G(x)])]
ROWS = [(kind, *row) for kind, rows in SENTENCES.items() for row in rows]


def derives(words, on=ALL):
    return bool(structures(tuple(words), 'r' if C in words else 's', on))


def supposed(words):
    """Is it derived without sharing if C asks for x ~> s, a clause with one gap? See finding 109."""
    return right_rule.prover()(((('~', x, 's'), 'r'), *words[2:]) if C in words else tuple(words), 'r' if C in words else 's')


def right(name, words, on=ALL):
    return derives(words, on) != name.startswith('*')


def results(on=ALL, rows=ROWS):
    """The rows that come out wrong."""
    return [row for row in rows if not right(row[1], row[2], on)]


# ---------------------------------------------------------------------------- what depends on the types
VERB_PHRASES = [f'v{k}' for k in range(1, 6)]
adjunct = lambda t: functor(t) and is_box(t[1]) and functor(t[1][1]) and t[1][1][0] == t[1][1][1]        # without, because


def uncorrected(words):
    """The types before I corrected them, after I had seen some results. The verb phrases of all clauses had the same type, so that an adjunct could share the one that it modifies, and in V 3b,
    the noun phrase with both conjuncts was not closed."""
    return tuple('v' if t in VERB_PHRASES else 'o' if t == closed('o') else uncorrected(t) if isinstance(t, tuple) else t for t in words)


def head(s, made):
    """The word that s is built around. What modifies something is not."""
    while s in made:
        f, a, t = made[s]
        s = a if t[0] == t[1] else f
    return top(s)


def to_clauses(words):
    """Is it derived if one or more of its adjuncts modify the whole clause, and not its verb phrase?"""
    adjuncts = {i: t[1][1][0] for i, t in enumerate(words) if adjunct(t) and t[1][1][0] in VERB_PHRASES}
    for some in (s for k in range(1, len(adjuncts) + 1) for s in combinations(adjuncts, k)):
        for y in structures(tuple((t[0], closed(('s', 's'))) if i in some else t for i, t in enumerate(words)), 'r' if C in words else 's'):
            made = {f | a: (f, a, t) for f, a, t in y if f != '[]'}
            if all(any(t == ('s', 's') and head(f, made) == i and words[head(a, made)][0] == adjuncts[i] for f, a, t in made.values()) for i in some):      # it has to be the same clause
                return True
    return False


def by_words(words):
    """Moortgat, Sadrzadeh and Wijnholds (2020) let words like without and and do the copying. Is it derived if the filler can only be in two things when they are put together by C, by a word that
    heads an adjunct, or by one that joins two conjuncts?"""
    copies = lambda t: t in (C, AND, fin('v2', 'v3', 'v1'), fin('k', 'l', 'o'), fin('k', 'l', closed('o')), fin(x, x, 'o')) or adjunct(t)

    def fine(y):
        made = {f | a: (f, a) for f, a, _ in y if f != '[]'}
        has = lambda s: s == 1 or s in made and any(map(has, made[s]))
        word = lambda s: word(made[s][0]) if s in made else words[top(s)]
        return all(copies(word(f)) for f, a in made.values() if has(f) and has(a))
    return any(map(fine, structures(tuple(words), 'r')))


def table():
    """The sentences in LaTeX. + is for derived, and results that are wrong are in brackets."""
    for kind, rows in SENTENCES.items():
        print(f'\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{{kind[0].upper() + kind[1:]}}}}}\\\\*')
        for name, words, source in rows:
            text = name.lstrip('*').replace(' _', '~\\gap{}')
            marks = [('$+$' if got else '$-$') if got != name.startswith('*') else ('[$+$]' if got else '[$-$]') for got in (derives(words), supposed(words))]
            print(f"{'{*}' if name[0] == '*' else ''}&{text}&{source.replace('+', '$^{+}$')}&{'&'.join(marks)}\\\\")


# ---------------------------------------------------------------------------- the same in the logic
WORDS = ['a', 'b', *product('ab', repeat=2), ('a', ('b', 'a')), ('b', ('a', 'b')), ('a', ('a', 'b')), ('b', ('b', 'a')), ('a', ('b', 'b')), (('a', 'b'), 'a'), (('b', 'a'), 'b'), (('b', 'b'), ('a', 'b'))]


def reuse(words, goal, variant=None):
    """AK, without domains, where a word lets what it has taken from the store be used again in what it asks for. All structures.
    A thing is (type, words, parts, what it has taken from the store, also inside its arguments). variant: 'never' is AK as it is. In 'asked', what a word has asked for can be used again as well."""
    def prove(again, kept, i, j, goal):
        if i == j:                                                                      # End. Something that is used again can also be all there is
            yield from (y for y in (kept if len(kept) == 1 else () if kept else again) if y[0] == goal)
        else:                                                                           # Hear
            yield from use((words[i], 1 << i, frozenset(), frozenset()), again, kept, i + 1, j, goal)

    def use(f, again, kept, i, j, goal):
        t, s, parts, had = f
        if not functor(t):                                                              # Keep
            yield from prove(again, (*kept, f), i, j, goal)
            return
        if t == goal and not kept and i == j:                                           # Fit
            yield f
        more = again if variant == 'never' else again | had
        for c in range(2 ** len(kept)):                                                 # Ask
            mine, rest = (tuple(y for k, y in enumerate(kept) if c >> k & 1 == side) for side in (1, 0))
            for k in range(i, j + 1):
                if k > i or mine or more:
                    for a in set(prove(more, mine, i, k, t[0])):
                        if not within(a[1], s) and not within(s, a[1]):
                            new = had | a[3] | ({a} if k == i or variant == 'asked' and complete(a[0]) else set())
                            yield from use((t[1], s | a[1], parts | a[2] | {(s, a[1], t)}, frozenset(new)), again, rest, k, j, goal)
    return {y[2] for y in prove(frozenset(), (), 0, len(words), goal)}


def compare(seconds, seed=0):
    """Random strings without domains. Strings, those derived, structures, those with sharing, strings that need sharing, and how often two wrong rules are noticed in every tenth string."""
    random.seed(seed)
    end, count = time.time() + seconds, Counter()
    while time.time() < end:
        words, goal = tuple(random.choices(WORDS, k=random.randint(2, 6))), random.choice('ab')
        found = set(structures(words, goal, ('ext', 'first', 'open')))
        assert reuse(words, goal) == found, (words, goal)
        plain = {y for y in found if len({a for _, a, _ in y}) == len(y)}
        assert len(plain) == sum(p.next_word(y, len(words)) for y in p.structures(words, goal)), (words, goal)       # without sharing, these are the structures of finding 108
        count.update(strings=1, derived=bool(found), structures=len(found), shared=len(found) - len(plain), needed=bool(found) and not plain)
        if count['strings'] % 10 == 0:
            count.update({variant: reuse(words, goal, variant) != found for variant in ('never', 'asked')})
    return tuple(count[k] for k in ('strings', 'derived', 'structures', 'shared', 'needed', 'never', 'asked'))


def supposing(seconds, seed=0):
    """Random strings after a filler, 'b', and C, which asks for an a with this b in it. If the filler is taken once more, and nothing else is shared, the same strings are derived
    in AK if C asks for b ~> a. Strings, those derived in this way, and those that are only derived with more sharing."""
    random.seed(seed)
    prove, that, end, count = right_rule.prover(), ('b', (('has', None, 'a'), 'r')), time.time() + seconds, Counter()
    while time.time() < end:
        words = tuple(random.choices(WORDS, k=random.randint(1, 4)))
        found = [[a for _, a, _ in y] for y in structures(('b', that, *words), 'r', ('ext', 'first', 'open')) if (2, 1, that) in y]
        once = any(y.count(1) == 2 and len(set(y)) == len(y) - 1 for y in found)
        assert once == prove(((('~', 'b', 'a'), 'r'), *words), 'r'), words
        count.update(strings=1, once=once, more=bool(found) and not once)
    return count['strings'], count['once'], count['more']


# ---------------------------------------------------------------------------- Adger (2025)
def nested(structure, z):
    """In Adger's terms, where a whole is the word that has asked for its parts, and not a new thing: of any two things that have z in them, is one part of the other?"""
    word, whole = {}, {}
    for f, a, _ in sorted((y for y in structure if y[0] != '[]'), key=lambda y: (y[0] | y[1]).bit_count()):
        word[f | a] = word.get(f, f)
        whole[word[f | a]] = f | a
    return all(within(s, t) or within(t, s) for s, t in combinations([s for s in whole.values() if within(z, s)], 2))


def marks(both_ways=False):
    """The orders of the noun phrase, without movement. Dem, Num and A are 1 to 3. Each of them is a 2-part of a category in the extended projection of the noun, 4, and its mark * puts it before
    or after the rest of that projection. The noun is pronounced where the mark @ is, before the rest of the projection, and if both_ways, that can also be after it."""
    found = set()
    for at, before, first in product(range(4), product((True, False), repeat=3), (True, False) if both_ways else (True,)):
        order = ()
        for i in (3, 2, 1, 0):
            if at == i:
                order = (4, *order) if first else (*order, 4)
            if i:
                order = (i, *order) if before[i - 1] else (*order, i)
        found.add(order)
    return found


if __name__ == '__main__':
    if sys.argv[1:] == ['tex']:
        table()
        sys.exit()
    seconds, seed = float(sys.argv[1]) if len(sys.argv) > 1 else 5, int(sys.argv[2]) if len(sys.argv) > 2 else 0
    wrong = results()
    for kind, rows in SENTENCES.items():
        print(f'{kind}: {len(rows)}, {sum(not r[0].startswith("*") for r in rows)} of them good. Wrong:', *(f'{name} ({source})' for k, name, _, source in wrong if k == kind) or ['none'], sep='\n    ')
    early = [r for r in ROWS if r[3][0] != '+']
    print(f'all: {len(ROWS)}, right: {len(ROWS) - len(wrong)}. Those used to find the conditions: {len(early)}, right: {len(early) - len(results(rows=early))}')
    for on in [tuple(c for c in ALL if c != off) for off in ALL] + [()]:
        print('right without', *(sorted(set(ALL) - set(on)) if on else ['any condition']), ':', len(ROWS) - len(results(on)))
    good_ones = [(derives(words), supposed(words)) for _, name, words, _ in ROWS if name[0] != '*']
    bad_ones = [(derives(words), supposed(words)) for _, name, words, _ in ROWS if name[0] == '*']
    print(f'{len(good_ones)} good sentences: {sum(a for a, _ in good_ones)} derived with sharing, {sum(b for _, b in good_ones)} with a supposed gap.',
          f'{len(bad_ones)} bad ones: {sum(a for a, _ in bad_ones)} and {sum(b for _, b in bad_ones)}')
    first = [(kind, name, uncorrected(words), source) for kind, name, words, source in ROWS]
    print('right with the types before the corrections:', len(ROWS) - len(results(rows=first)), '| those used to find the conditions:', sum(right(*r[1:3]) for r in first if r[3][0] != '+'))
    more = [(name, source) for _, name, words, source in ROWS if not derives(words) and to_clauses(words)]
    print('derived as well if adjuncts can modify the whole clause:', *(f'{name} ({source})' for name, source in more), sep='\n    ')
    fillers = [(kind, derives(words) == by_words(words)) for kind, _, words, _ in ROWS if C in words]
    print('the same if words like without and and do the copying:', *(f'{kind}: {sum(s for k, s in fillers if k == kind)} of {sum(k == kind for k, _ in fillers)}' for kind in SENTENCES if kind in dict(fillers)), sep='\n    ')
    print('my own sentences are right:', all(right(*row) for row in OWN), '| with other types, these are derived:', [name for name, words in OTHER_TYPES if derives(words)])
    print('orders of who, C and see:', p.orders({'who': [x], 'C': [C], 'see': [(x, 's')]}, 'r', derives=lambda w, _: derives(w)), '| hierarchies of 3 to 5 words:',
          [len(p.orders(*p.hierarchy(k), derives=lambda w, g: bool(structures(w, g)))) for k in (3, 4, 5)])
    print('the same as AK with things that are used again: %d random strings, %d derived, %d structures, %d with sharing, %d strings that need it. Two wrong rules are noticed %d and %d times' % compare(seconds, seed))
    print('the same as AK with b ~> a, if the filler is used once: %d random strings, %d derived, and %d only with more sharing' % supposing(seconds, seed))
    gaps = [(name, all(nested(y, 1) for y in structures(tuple(words), 'r'))) for _, name, words, _ in ROWS if words[0] == x and C in words and derives(words)]
    one = {name for name, _ in gaps if name.count('_') == 1}
    print(f'in Adger\'s terms, everything that has the filler in it is nested in {sum(n for g, n in gaps if g in one)} of {len(one)} sentences with one gap, and with more gaps only in', [g for g, n in gaps if n and g not in one], 'of', len(gaps) - len(one))
    ours = p.orders(*p.hierarchy(4))
    for both_ways in (False, True):
        got = marks(both_ways)
        print('his marks', '* and @' if both_ways else '*', 'in both directions:', len(got), 'orders,', len(got & ours), 'of the 14. Not derived:', sorted(ours - got), '| not among the 14:', sorted(got - ours))
