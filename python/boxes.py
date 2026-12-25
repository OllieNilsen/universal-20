"""Research for the second paper: the domain is stated on the word that completes it, with a box. See ARROWS.md, finding 34.

In brackets.py, the word that takes a domain says so: think is <>k -o l0. Here, the word that completes it says so: that is m -o []k, and think is k -o l0.
The rules are those of brackets.py, with one instead of Close:
  Unlock    D, [, []A    becomes  D, A               <>[]A |- A in Moortgat's logic. A bracket can be removed in no other way
Two kinds of atoms: levels (a letter and a number), which are negative, and arguments (d, k, names), which are positive. A box is negative, as always in focused proofs.
Only what is negative is predicted.

python3 boxes.py"""
from itertools import permutations

import brackets
from brackets import OPEN, same

ARGUMENTS = ('d', 'k', 'a1', 'a2')


def box(a):
    return ('[]', a)


def is_box(t):
    return isinstance(t, tuple) and t[0] == '[]'


def functor(t):
    return isinstance(t, tuple) and t[0] != '[]'


def negative(t, positive=ARGUMENTS):
    return is_box(t) or isinstance(t, str) and t not in positive


def arrive(t, s, positive=ARGUMENTS):
    """All (list, names of rules) after a phrase t has been put at the end of the list s."""
    if not (functor(t) and negative(t[0], positive)):
        yield s + (('f', t),), ()
    if s and s[-1] == OPEN and is_box(t):
        for r, how in arrive(t[1], s[:-1], positive):
            yield r, ('Unlock', *how)
    if s and s[-1][0] == 'g' and same(t, s[-1][1]):
        for r, how in arrive(s[-1][2], s[:-1], positive):
            yield r, ('Meet', *how)
    i = len(s) - 1
    while i >= 0 and s[i][0] == 'g':
        i -= 1
    if i >= 0 and s[i][0] == 'f':
        found, rest = s[i][1], s[:i] + s[i + 1:]
        if functor(t) and same(found, t[0]):
            for r, how in arrive(t[1], rest, positive):
                yield r, ('Take', *how)
        if functor(found) and same(t, found[0]):
            for r, how in arrive(found[1], rest, positive):
                yield r, ('Lift', *how)
    if functor(t) and negative(t[0], positive):
        yield s + (('g', *t),), ('Predict',)


def next_word(t, s, most, positive=ARGUMENTS):
    for n in range(most - sum(i == OPEN for i in s) + 1):
        for r, how in arrive(t, s + (OPEN,) * n, positive):
            yield r, ('Open',) * n + ('Word',) + how


def orders(lexicon, goal, most, positive=ARGUMENTS):
    """most: how many brackets can be open at the same time."""
    out = set()

    def go(o, states):
        if len(o) == len(lexicon):
            if any(len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                new = {r for s in states for r, _ in next_word(lexicon[w], s, most, positive)}
                if new:
                    go((*o, w), new)
    go((), {()})
    return out


def show(t):
    return t if isinstance(t, str) else f'□{show(t[1])}' if is_box(t) else f'({show(t[0])} ⊸ {show(t[1])})'


def show_list(s):
    return ', '.join('[' if i == OPEN else show(i[1]) if i[0] == 'f' else f'{show(i[1])} ⇒ {show(i[2])}' for i in s)


def proof(words, lexicon, goal, most):
    """The first proof that is found: a line for each word."""
    def go(k, s, lines):
        if k == len(words):
            return lines if len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) else None
        for r, how in next_word(lexicon[words[k]], s, most):
            done = go(k + 1, r, [*lines, (words[k], show_list(r), ', '.join(how))])
            if done:
                return done
    return go(0, (), [])


def translate(lexicon, goal=None):
    """From brackets.py. No word wants a diamond any more, and a word that makes an argument out of a level gives a box."""
    def plain(t):
        return t if isinstance(t, str) else plain(t[1]) if t[0] == '<>' else (plain(t[0]), plain(t[1]))

    def boxed(t):
        t = plain(t)
        return (t[0], box(t[1])) if functor(t) and t[1] in ARGUMENTS else t
    return {w: boxed(t) for w, t in lexicon.items()}


def cluster(finite, verb=None, clause=box('k'), adverb=False):
    """Two verbs with a name each, and an adverb of the higher clause. verb: what the higher verb wants, if it is not what it should be."""
    return orders({'A1': 'a1', 'A2': 'a2', 'V1': (verb or ('k' if finite else 'l1'), ('a1', 'l0')), 'V2': ('a2', clause if finite else 'l1'),
                   **({'X': ('l0', 'l1')} if adverb else {})}, 'l1', 2)


def split(found, inner):
    return sum(not brackets.in_one_piece(o, inner) for o in found)


def substituted(outer, goal, parts, most):
    """Orders of the outer words, with each argument that is a phrase as one word, and then an order of that phrase in its place. parts: {word: orders}"""
    out = orders(outer, goal, most)
    for w, inner in parts.items():
        out = {o[:o.index(w)] + i + o[o.index(w) + 1:] for o in out for i in inner}
    return out


# a verb with two noun phrases, and one with a noun phrase and a finite clause
TWO = ({'X': ('l0', 'l1'), 'V': ('d', ('k', 'l0')), 'N': 'n0', 'Dem': ('n0', box('d')), 'v': 'm0', 'that': ('m0', box('k'))}, 'l1', 1)


if __name__ == '__main__':
    print('The cases of brackets.py: orders, and are they the same?')
    for name, (lexicon, goal, most) in (*brackets.CASES.items(), ('adverb, think, [tense, verb, [Dem Num N]]', brackets.NESTED)):
        found = orders(translate(lexicon), goal, most)
        print(f'  {name}:', len(found), found == brackets.orders(lexicon, goal, most))
    for finite in (False, True):
        print('  Two verbs with names,', 'finite:' if finite else 'infinitive:', len(cluster(finite)), cluster(finite) == brackets.cluster(finite), '; in pieces:', split(cluster(finite), ('A2', 'V2')))
    found = orders(*TWO)
    wanted = substituted({'X': ('l0', 'l1'), 'V': ('d', ('k', 'l0')), 'D': 'd', 'K': 'k'}, 'l1', {'D': orders({'N': 'n0', 'Dem': ('n0', 'd')}, 'd', 0), 'K': orders({'v': 'm0', 'that': ('m0', 'k')}, 'k', 0)}, 0)
    print('A verb with a noun phrase and a finite clause:', len(found), '; each domain as one word, then its own orders:', found == wanted)
    print('What does the work: orders in which the lower finite clause is in pieces. With two verbs and two names, and with an adverb added')
    for text, verb, clause in (('no box at all', 'k', 'k'), ('a box, and a verb that wants k', 'k', box('k')), ('a box, and a verb that wants []k', box('k'), box('k')),
                               ('no box, and the clause is a level', 'm0', 'm0')):
        counts = [cluster(True, verb, clause, adverb) for adverb in (False, True)]
        print(f'  {text}:', *(f'{split(c, ("A2", "V2"))} of {len(c)}' for c in counts))
    lexicon, goal, most = {'X': ('l0', 'l1'), 'V': ('d', 'l0'), 'D': 'd'}, 'l1', 0
    print('If arguments were negative too: ', sorted(' '.join(o) for o in orders(lexicon, goal, most, ())), ', and not:', sorted(' '.join(o) for o in orders(lexicon, goal, most) - orders(lexicon, goal, most, ())))
    words, lexicon = 'X V N Dem A', {'X': ('l0', 'l1'), 'V': ('d', 'l0'), 'N': 'n0', 'A': ('n0', 'n1'), 'Dem': ('n1', box('d'))}
    print(f'\nA proof of {words}:')
    for w, line, how in proof(words.split(), lexicon, 'l1', 1):
        print(f'  {w:4}  ⊢  {line:45} {how}')
