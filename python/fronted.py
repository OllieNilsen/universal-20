"""Research for the second paper: fronted verbs in the system with domains. See ARROWS.md, finding 33.

The system of heights.py, with two changes:
  Front    D, G          becomes  D, ~(X -o A)^h, B => C    if G, X becomes A. D and the position (B, C, h) are as before. A is a domain or a nonfinite level.
                                                     X are arguments that are supposed, or nothing. So a fronted verb phrase can lack arguments
  Silent   D, ~A^h, E    becomes  D, E, A            if no bracket in E is higher than h. The silent phrase is put down, and all the usual rules apply to it
What a language can do with a silent phrase:
  kept     it can be put down anywhere, and wait like a spoken phrase
  at once  it is put down as soon as a word or a goal asks for it, and it cannot wait: it has to be used, or predict what it lacks

Arguments: <>e is a full noun phrase. e is a weak pronoun, which is no domain. It is negative, so a verb of type e -o p predicts it, and it can only meet a goal.
Levels: a letter for the verb form (f finite, m finite in a lower clause, p participle, i infinitive, l any) and a number, which grows with adverbs.

python3 fronted.py"""
from itertools import combinations, permutations

from heights import CLAUSE, CLOSED, SPEECH, dia

ARGUMENTS = ('e', 'd', 's')
VERBAL = 'lpi'                                                                                  # what can be fronted, apart from domains
is_level = lambda t: isinstance(t, str) and len(t) > 1 and t[1:].isdigit()
functor = lambda t: isinstance(t, tuple) and t[0] != '<>'
negative = lambda t: isinstance(t, str)


def same(a, b):
    return a == b or is_level(a) and is_level(b) and a[0] == b[0] and int(a[1:]) <= int(b[1:])


def end(t):
    return end(t[1]) if functor(t) else t


def frontable(t):
    return t[0] == '<>' or is_level(t) and t[0] in VERBAL


def topics(g, k, supposed=()):
    """The types of the list g as a topic: X -o A, if g and the supposed arguments X make an A."""
    if not supposed and any(i[0] in '[~' for i in g):
        return
    if len(g) == 1 and g[0][0] == 'f' and frontable(g[0][1]) and not (supposed and g[0][1][0] == '<>'):
        t = g[0][1]
        for x in reversed(supposed):
            t = (x, t)
        yield t
    if len(supposed) < 2:
        for x in k['suppose']:
            for n in set(active(x, g, k, False)):
                if not (n[-1] == ('f', x) or n[-1][0] in '~['):                                  # it has been used
                    yield from topics(n, k, (*supposed, x))


def front(states, k):
    out = set(states)
    for s in states if k['positions'] else ():
        start = max((i + 1 for i in range(len(s)) if s[i][0] == '['), default=0)
        if start < len(s):
            for t in set(topics(s[start:], k)):
                out |= {s[:start] + (('~', t, h), ('g', b, c)) for b, c, h in k['positions']}
    return out


def asks(s, i, t):
    """Is the silent phrase i asked for, by the last goal, or by t, which has just come?"""
    a, h = s[i][1], s[i][2]
    if any(x[0] == '[' and x[1] > h for x in s[i + 1:]):
        return False
    if t is not None:
        return functor(t) and same(a, t[0])
    return s[-1][0] == 'g' and same(end(a), s[-1][1])


def active(t, s, k, silent):
    """All lists after t has become active. silent: is t a silent phrase? If silent phrases are not kept, it cannot wait."""
    keep = k['keep']
    if not keep and functor(t):                                                                 # t asks for a silent phrase: it gets it at once
        for i in range(len(s) - 1, -1, -1):
            if s[i][0] == '~' and asks(s, i, t):
                yield from active(t[1], s[:i] + s[i + 1:], k, silent)
                return
    weak = t in ARGUMENTS and k['weak']
    if not (functor(t) and negative(t[0])) and not weak and not (silent and not keep):
        yield s + (('f', t),)
    if s and s[-1][0] == '[' and not functor(t) and t[0] != '<>' and not weak:
        yield from active(dia(t, s[-1][1]), s[:-1], k, False)
    if s and s[-1][0] == 'g' and same(t, s[-1][1]):
        yield from active(s[-1][2], s[:-1], k, False)
    i = len(s) - 1
    while i >= 0 and s[i][0] == 'g':
        i -= 1
    if i >= 0 and s[i][0] == 'f':
        found, rest = s[i][1], s[:i] + s[i + 1:]
        if functor(t) and same(found, t[0]):
            yield from active(t[1], rest, k, False)
        if functor(found) and same(t, found[0]) and not weak:
            yield from active(found[1], rest, k, False)
    if functor(t) and negative(t[0]):
        new = s + (('g', *t),)
        asked = [] if keep else [i for i in range(len(new)) if new[i][0] == '~' and asks(new, i, None)]
        if asked:
            yield from active(new[asked[-1]][1], new[:asked[-1]] + new[asked[-1] + 1:], k, True)
        else:
            yield new


def put_down(states, k):
    """If silent phrases can be kept: put them down, or not."""
    out, todo = set(states), list(states)
    while k['keep'] and todo:
        s = todo.pop()
        for i in range(len(s)):
            if s[i][0] == '~' and not any(x[0] == '[' and x[1] > s[i][2] for x in s[i + 1:]):
                for r in active(s[i][1], s[:i] + s[i + 1:], k, True):
                    if r not in out:
                        out.add(r)
                        todo.append(r)
    return out


def step(types, states, k, most, brackets, gap=None):
    """gap: the word stands for a silent phrase of this height, so it cannot be in a higher bracket."""
    new = set()
    for s in states:
        openings = [()]
        for _ in range(most - sum(i[0] == '[' for i in s)):
            openings += [(*o, ('[', h)) for o in openings for h in brackets if (*o, ('[', h)) not in openings]
        for o in openings:
            for q in put_down({s + o}, k):
                for t in types if gap is None or not any(x[0] == '[' and x[1] > gap for x in q) else ():
                    new |= set(active(t, q, k, False))
    return put_down(front(new, k), k)


def heights_in(t):
    return set() if isinstance(t, str) else {t[2]} | heights_in(t[1]) if t[0] == '<>' else heights_in(t[0]) | heights_in(t[1])


def setting(positions=(), keep=True, suppose=(), weak=False):
    return dict(positions=positions, keep=keep, suppose=suppose, weak=weak)


def is_done(s, goal):
    return len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal)


def orders(lexicon, goal, most, k, brackets=None):
    out, brackets = set(), brackets or set().union(*(heights_in(t) for t in lexicon.values()))

    def go(o, states):
        if len(o) == len(lexicon):
            if any(is_done(s, goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                new = step([lexicon[w]], states, k, most, brackets)
                if new:
                    go((*o, w), new)
    go((), {()})
    return out


# 1. Silent phrases can be kept: all orders
MAIN = ('l5', 'main', CLAUSE)
SUPPOSED = (dia('d'),)
SETS = {
    'one clause': ({'X': ('l1', 'l2'), 'Aux': ('l0', 'l1'), 'V': (dia('d'), 'l0'), 'D': 'd'}, 1),
    'one clause, N Dem': ({'Aux': ('l0', 'l1'), 'V': (dia('d'), 'l0'), 'N': 'n0', 'Dem': ('n0', 'd')}, 1),
    'finite lower clause': ({'V1': (dia('k', CLAUSE), 'l0'), 'that': ('m1', 'k'), 'Aux2': ('l0', 'm1'), 'V2': (dia('d'), 'l0'), 'D': 'd'}, 2),
    'the same, too high': ({'V1': (dia('k', SPEECH), 'l0'), 'that': ('m1', 'k'), 'Aux2': ('l0', 'm1'), 'V2': (dia('d'), 'l0'), 'D': 'd'}, 2),
}


def phrases(words, most):
    """Everything that can be fronted: (its words, its type, its orders). Found by putting a supposed argument among the words, in any place that is
    not in a domain, and taking it out again."""
    heights = set().union(*map(heights_in, words.values()))
    goals = {t for w in words.values() for t in parts(w)}
    goals = {t for t in goals if frontable(t)} | {dia(t, h) for t in goals if t in ARGUMENTS + ('k',) for h in heights if dia(t, h) in goals}
    for n in range(1, len(words) + 1):                                                          # the whole clause can be a topic, with nothing after it
        for part in combinations(words, n):
            for x in (None, *SUPPOSED):
                for t in goals:
                    if not (x and t[0] == '<>'):
                        own = gapped({w: words[w] for w in part}, x, t, most, heights, 0) if x else orders({w: words[w] for w in part}, t, most, setting(), heights)
                        if own:
                            yield part, (x, t) if x else t, own


def parts(t):
    return {t} if isinstance(t, str) else {t} | parts(t[1]) if t[0] == '<>' else parts(t[0]) | parts(t[1])


def gapped(words, t, goal, most, brackets, height):
    """The orders of the words with a word of type t among them, not in a domain higher than height, and then without it."""
    out = set()
    for o in permutations((*words, 'gap')):
        states = {()}
        for w in o:
            states = step([words.get(w, t)], states, setting(), most, brackets, height if w == 'gap' else None)
        if any(is_done(s, goal) for s in states):
            out.add(tuple(w for w in o if w != 'gap'))
    return out


def expected(words, most, position=MAIN):
    """First a phrase that can be fronted, in one of its own orders. Then an order of the clause with a word of its type in it, without that word."""
    heights = set().union(*map(heights_in, words.values()))
    out = set()
    for part, t, own in phrases(words, most):
        out |= {o + rest for o in own for rest in gapped({w: x for w, x in words.items() if w not in part}, t, position[0], most, heights, position[2])}
    return out


# 2. Norwegian: silent phrases are used at once
def polymorphic(f):
    return [f(x, i) for x in 'fmpi' for i in (0, 1)]


def norwegian(w, lower):
    """The types of a word. lower: is it in a clause with at?"""
    form = {'har': 'p', 'vil': 'i'}
    if w in form:
        x = form[w]
        return [(x + str(i), (dia('s'), 'm' + str(i))) for i in (0, 1)] if lower else [(dia('s'), (x + str(i), 'f' + str(i))) for i in (0, 1)]
    if w == 'ha':
        return [('p' + str(i), 'i' + str(i)) for i in (0, 1)]
    one = [(a, 'p0') for a in ('e', dia('e'))]
    two = [(a, (b, 'p0')) for a in ('d', dia('d')) for b in ('e', dia('e'))]
    return {'kysset': one, 'gitt': two, 'gitt-P': two, 'kysset-P': one, 'ikke': [(x + '0', x + '1') for x in 'fmpi'], 'jeg': [dia('s')], 'Per': [dia('s')],
            'tror': [(dia('s'), (dia('k', CLAUSE), 'f0'))], 'at': [('m1', 'k')],
            'Marit': [dia('e')], 'boka': [dia('e')], 'Ola': [dia('d')], "'a": ['e'], 'den': ['e'], "'n": ['e'], 'henne': ['d']}[w]


JUDGED = (  # fronted verbs in the data (without focus particles and parasitic gaps). -P: with a particle phrase, taken as part of the verb
    ("kysset har jeg 'a ikke", 1, '157a'), ("kysset har jeg ikke 'a", 0, '157b'), ("kysset-P har jeg 'a ikke", 1, '4a'), ("gitt-P har jeg henne den ikke", 1, '6'),
    ("gitt henne har jeg den ikke", 1, '7b, without the particle phrase'), ("gitt den har jeg henne ikke", 0, '7a, without the particle phrase'),
    ('kysset-P har jeg Marit ikke', 0, 'fn7'), ('gitt henne har jeg boka ikke', 0, 'judged later'), ('kysset vil jeg ikke ha Marit', 0, 'judged later'),
    ('gitt Ola har jeg den ikke', 1, 'judged later'), ("'n har jeg ikke kysset", 0, 'judged later, a weak pronoun as topic'))
PREDICTED = (("kysset vil jeg ikke ha 'a", 1), ("kysset vil jeg 'a ikke ha", 0), ("kysset tror jeg ikke at Per har 'a", 1), ("kysset tror jeg 'a at Per ikke har", 0),
             ("kysset tror jeg at Per ikke har Marit", 0), ("ha vil jeg ikke kysset 'a", 0), ("Marit har jeg ikke kysset", 1), ("kysset Marit har jeg ikke", 1), ("kysset 'a har jeg ikke", 1),
             ("ha kysset 'a vil jeg ikke", 1), ("ha kysset vil jeg 'a ikke", 1), ("ha kysset vil jeg ikke 'a", 0))
NORWEGIAN = ('f5', 'main', SPEECH)


ENTITIES = ('e', 'd', dia('e'), dia('d'))


def good(sentence, keep=False, suppose=ENTITIES):
    words, k = sentence.split(), setting((NORWEGIAN,), keep, suppose, weak=True)
    states = {()}
    for i, w in enumerate(words):
        states = step(norwegian(w, 'at' in words[:i]), states, k, 1, {CLAUSE})
    return any(is_done(s, 'main') for s in states)


if __name__ == '__main__':
    print('Silent phrases can be kept')
    for name, (words, most) in SETS.items():
        found, wanted = orders(words, 'main', most, setting((MAIN,), suppose=SUPPOSED)), expected(words, most)
        print(f'  {name}: {len(found)} orders with a topic. The expected ones: {found == wanted}', *([sorted(found - wanted)[:5], sorted(wanted - found)[:5]] if found != wanted else ()))
    print('Norwegian: silent phrases are used at once')
    for s, g, *n in (*JUDGED, *PREDICTED):
        print('  ', '' if good(s) == bool(g) else 'WRONG', '*' * (not g) + s, *n)
    everything = [(s, g) for s, g, *_ in (*JUDGED, *PREDICTED)]
    print('Wrong if silent phrases can be kept:', [s for s, g in everything if good(s, keep=True) != bool(g)])
    print('Wrong if levels can be supposed as well:', [s for s, g in everything if good(s, suppose=(*ENTITIES, 'p0', 'p1')) != bool(g)])
