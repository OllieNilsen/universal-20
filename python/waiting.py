"""One statement about waiting, tested on every use of it in the paper.

  complete   a phrase can only land when it is a level: nothing that it wants is missing
  places     each language has some levels that are landing places. All that waits in the phrase is pronounced first
  steps      a step of the hierarchy (a word that wants a level: a modifier, an auxiliary, a higher verb) only waits for a place in the clause edge, f or c.
             Anything else may wait for any place: arguments, lifted objects, and the innermost word
A phrase is (type, waiting, main). A waiting word is written with its kind. Two rules as in the paper, One step, and arguments in order (plain.py).

python3 waiting.py"""
from itertools import permutations

from open_lifting import avoids_213
from plain import fits, modifiers
from simple import tails, wants

ALL = ('complete', 'steps')
EDGE = ('f', 'c')


def orders(lexicon, goal, places, chain, on=ALL, waits=None, most=9, must=(), exact=False, lift=True):
    """All orders. lexicon {word: type}; chain: the levels, lowest first; places: {level: level it becomes} where a phrase lands;
    waits: the words that may wait (None: all); must: those that have to; most: how many words can wait together;
    exact: a lower level does not count as the landing place;
    lift: a phrase in which something waits can be lifted."""
    rank = {l: i for i, l in enumerate(chain)}
    fit = lambda a, b: a == b or a in rank and b in rank and rank[a] <= rank[b] if isinstance(a, str) and isinstance(b, str) else a == b
    step = lambda t: isinstance(t, tuple) and t[0] in rank
    end = lambda t: t if isinstance(t, str) else end(t[1])
    words = list(lexicon)
    table, full = {}, (1 << len(words)) - 1

    def add(mask, item):
        cell = table.setdefault(mask, set())
        if item in cell:
            return
        cell.add(item)
        t, w, m = item
        if not w:
            return
        for place, new in places.items():
            low = end(t) if 'complete' not in on else t
            if low in rank and (low == place if exact else fit(low, place)) and (place in EDGE or 'steps' not in on or not any(step(lexicon[x]) for x in w)):
                s = next(s for s, x in tails(t) if x == low)
                add(mask, (wants(s, new if rank[new] > rank[low] else low), (), w + m))
    for i, w in enumerate(words):
        if w not in must:
            add(1 << i, (lexicon[w], (), (w,)))
        if waits is None or w in waits or w in must:
            add(1 << i, (lexicon[w], (w,), ()))
    single = {1 << i for i in range(len(words))}
    for mask in range(1, full + 1):
        sub = (mask - 1) & mask
        while sub:
            for ft, fw, fm in list(table.get(sub, ())):
                if not isinstance(ft, tuple):
                    continue
                for gt, gw, gm in list(table.get(mask ^ sub, ())):
                    if len(fw + gw) > most:
                        continue
                    for s, x in tails(gt):
                        if fit(x, ft[0]) and (ft[0] in rank or not any(isinstance(a, str) and a not in rank for a in s)):
                            t = wants(s, ft[1])
                            add(mask, (t, gw + fw, gm + fm))                                     # basic
                            if sub in single and ft == lexicon[words[sub.bit_length() - 1]] and ft[0] in rank and (lift or not gw):
                                add(mask, (t, fw + gw, fm + gm))                                 # lifted
            sub = (sub - 1) & mask
    return {m for t, w, m in table.get(full, ()) if not w and isinstance(t, str) and fit(t, goal)}


def noun_phrase(on=ALL, places=('l0', 'l1', 'l2', 'l3')):
    lex = {w: t[0] for w, t in modifiers(4).items()}
    return orders(lex, 'l3', {p: p for p in places}, ('l0', 'l1', 'l2', 'l3'), on)


def cluster(n, waits, only_last=False):
    """V1 ... Vn, each with an argument (only_last: only Vn has one, O). waits: the arguments always wait, and land before the finished cluster, or they never wait."""
    chain = tuple(f'v{i}' for i in range(n, 0, -1))
    own = lambda i: (f'a{i}', f'v{i}') if not only_last or i == n else f'v{i}'
    lex = {f'V{i}': (f'v{i + 1}', own(i)) if i < n else own(n) for i in range(1, n + 1)}
    args = {f'A{i}': f'a{i}' for i in range(1, n + 1) if not only_last or i == n}
    out = orders(lex | args, 'v1', {'v1': 'v1'} if waits else {}, chain, waits=set(args), must=set(args) if waits else ())
    return out


# Lexicons with v-type verbs that want their object, e -o o. Levels: o, adverb a, subject s, finite clause f, finished clause c
LEVELS = 'o a s f c'.split()
SEE, UP = ('e', 'o'), (('e', 'o'), 'o')
NORWEGIAN = {'så': SEE, 'sett': SEE, "'n": UP, 'Ola': UP, 'ikke': ('o', 'a'), 'jeg': ('a', 's'), 'har': ('s', 'f'), 'at': ('s', 'c')}


def norwegian(places, on=ALL):
    """The ten core sentences of pairs.py: those that come out wrong. One word waits. A weak pronoun may, too."""
    import pairs
    return [s for good, s in pairs.CORE if (tuple(s.split()) in orders({w: NORWEGIAN[w] for w in s.split()}, 'c', places, LEVELS, on, most=1)) != bool(good)]


def clitics(on=ALL, places=('o',)):
    """dare 'give' waits. It wants the accusative first."""
    return orders({'dare': ('e', ('d', 'o')), 'lo': 'e', 'me': 'd'}, 'o', {p: p for p in places}, LEVELS, on, waits=(), must={'dare'})


if __name__ == '__main__':
    show = lambda os: ', '.join(sorted(' '.join(o) for o in os))
    print('noun phrase:', len(noun_phrase()), 'orders, all without 2-1-3:', all(avoids_213(tuple(map(int, o))) for o in noun_phrase()), '; if modifiers may wait:', len(noun_phrase(('complete',))))
    for on in (ALL, ('steps',)):
        print('Italian infinitive', on, show(clitics(on)))
    for name, places in (('clause edge only', {'f': 'c'}), ('and above adverbs', {'f': 'c', 'a': 'a'})):
        print('Norwegian,', name, 'wrong:', norwegian(places))
    print('Norwegian, steps never wait:', [s for s in ['ikke har jeg sett Ola'] if tuple(s.split()) not in orders({w: NORWEGIAN[w] for w in s.split()}, 'c', {'f': 'c'}, LEVELS, ALL, set(s.split()) - {'ikke'}, 1)])
    dutch = {'ik': ('a', 's'), 'boek': 'e', 'niet': ('o', 'a'), 'gelezen': SEE, 'heb': ('s', 'f')}
    for p in ((), ('a',)):
        print('Dutch, places', p, show(o for o in orders(dutch, 'f', {x: x for x in p}, LEVELS, ALL, {'boek'}, 1) if o[0] == 'ik' and o.index('heb') == 4 or 0))
    for n in (2, 3):
        for waits in (True, False):
            print(n, 'verbs, arguments', 'wait:' if waits else 'do not wait:', len(cluster(n, waits)), show(cluster(n, waits)))
    for waits in (True, False):
        print('one object, three verbs,', 'waits:' if waits else 'does not wait:', show(cluster(3, waits, True)))
