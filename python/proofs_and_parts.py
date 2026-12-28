"""Research for the second paper: the Ask-or-Keep calculus (AK), the axioms of finding 108, and the parts of Adger (2025), compared. See ARROWS.md, finding 110. This tests it.

ONE TO ONE     each structure that satisfies the axioms has exactly one proof in AK, if Fit is only for functors
CONNECTION     axiom 7 holds for a string and for the same string read backwards if and only if nothing has a hole and no argument lacks anything
SHORT AXIOM    as long as something lacks a part, whatever is heard is part of it. In Adger's terms, 'it' is the word that asks, with all its parts.
               With complete arguments, this is axiom 7 if each word gets one part. If some get more, a word with its first part has to be a thing of its own
SHARING        without axiom 6, a phrase can be part of two things, so one phrase can fill two gaps

python3 proofs_and_parts.py [seconds] [seed]"""
import random
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

import equivalence
import parts_and_time as p
import right_rule
from at_once import boxes_in, functor
from boxes import is_box


def proofs(words, goal, fit_all=False):
    """Every proof in AK, as the set of things that it makes: (f, a, type of f) for what consists of f and of a, which f lacks, and ('[]', s, type) for a finished domain.
    What is in use or has been kept is (type, words, things), so that two noun phrases are told apart. fit_all: Fit for all types, as in the formal paper."""
    @lru_cache(None)
    def prove(kept, i, j, goal):                                                        # kept ; words i to j |- goal
        if i == j:                                                                      # End
            return [x for x in kept if len(kept) == 1 and x[0] == goal]
        out = []
        for box in set().union(*map(boxes_in, words[i:j])):                             # Domain
            for k in range(i + 1, j + 1):
                if k < j or kept or box[1] == goal:                                     # if nothing else is left, what the domain gives has to be the goal
                    out += [y for _, s, x in prove((), i, k, box) for y in use((box[1], s, x | {('[]', s, box)}), kept, k, j, goal)]
        return out + use((words[i], frozenset({i}), frozenset()), kept, i + 1, j, goal)  # Hear

    @lru_cache(None)
    def use(f, kept, i, j, goal):
        t, s, x = f
        out = [f] if t == goal and not kept and i == j and (fit_all or functor(t)) else []      # Fit
        if not functor(t):                                                              # Keep
            return out + prove(tuple(sorted((*kept, f), key=repr)), i, j, goal)
        for m in range(2 ** len(kept)):                                                 # Ask
            mine, rest = (tuple(y for k, y in enumerate(kept) if m >> k & 1 == side) for side in (1, 0))
            for k in range(i + (not mine), j + 1):                                      # nothing is made from no words at all
                out += [y for _, a, z in prove(mine, i, k, t[0]) for y in use((t[1], s | a, x | z | {(s, a, t)}), rest, k, j, goal)]
        return out
    return [x for _, _, x in prove((), 0, len(words), goal)]


def structures(words, goal):
    """The structures that satisfy the axioms, as sets of the same kind."""
    @lru_cache(None)
    def make(s):
        out = [(words[min(s)], frozenset())] if len(s) == 1 else []
        for k in range(1, len(s)):
            for f in map(frozenset, combinations(sorted(s), k)):
                out += [(t[1], x | y | {(f, s - f, t)}) for t, x in make(f) if functor(t) for u, y in make(s - f) if u == t[0]]
        for t, x in out:                                                                # out grows, as in p.structures
            if is_box(t) and p.self_connected(s):
                out.append((t[1], x | {('[]', s, t)}))
        return out
    seven = lambda x: p.next_word([(f, a, functor(t[0])) for f, a, t in x if f != '[]'], len(words))
    return [x for t, x in make(frozenset(range(len(words)))) if t == goal and seven(x)]


def same(words, goal):
    """The number of structures. Fails if they are not the same as the proofs, each of them once."""
    found = structures(words, goal)
    assert len(set(found)) == len(found) and Counter(proofs(words, goal)) == Counter(found), words
    return len(found)


def random_strings(seconds, seed, higher, box):
    """higher: how often words can want functors. box: how often words can complete domains."""
    random.seed(seed)
    end = time.time() + seconds
    while time.time() < end:
        words = equivalence.words_for('a', random.randint(2, 6), random.random() < higher, random.random() < box)
        if str(words).count('[]') <= 2:                                                 # more of them take too long
            random.shuffle(words)
            yield tuple(words)


def two_boxes(t):
    """With a second box in front of each box."""
    return ('[]', ('[]', two_boxes(t[1]))) if is_box(t) else tuple(map(two_boxes, t)) if functor(t) else t


def one_to_one(seconds, seed=0):
    """Strings, structures, and proofs if Fit is for all types. Every fifth string has two boxes in the place of one."""
    got = []
    for k, words in enumerate(random_strings(seconds, seed, .8, .5)):
        words = tuple(map(two_boxes, words)) if k % 5 == 0 else words
        got.append((same(words, 'a'), len(proofs(words, 'a', fit_all=True))))
    return len(got), sum(s for s, _ in got), sum(q for _, q in got)


def lexicons():
    """The same for all orders with the lexicons of the corollaries. The strings of types, and the structures."""
    strings = [(t, goal) for lexicon, goal in p.LEXICONS.values() for o in permutations(lexicon) for t in product(*(lexicon[w] for w in o))]
    return len(strings), sum(same(*x) for x in strings)


def backwards(structure, n):
    turn = lambda s: frozenset(n - 1 - i for i in s)
    return [(turn(f), turn(a), stuck) for f, a, stuck in structure]


def connection(seconds, seed=0):
    """Strings without domains. The structures, those with axiom 7, and those with 7 in both directions."""
    count = Counter()
    for words in random_strings(seconds, seed, .5, 0):
        for s in p.structures(words, 'a'):
            one, other = p.next_word(s, len(words)), p.next_word(backwards(s, len(words)), len(words))
            assert (one and other) == all(p.self_connected(f | a) and not stuck for f, a, stuck in s), (words, s)
            count.update({'structures': 1, '7': one, 'both': one and other})
    return tuple(count.values())


def directions(n):
    """How many orders of a hierarchy of n words have axiom 7, and how many have it in both directions."""
    lexicon, goal = p.hierarchy(n)
    found = [s for o in permutations(lexicon) for s in p.structures(tuple(lexicon[w][0] for w in o), goal) if p.next_word(s, n)]
    return len(found), sum(p.next_word(backwards(s, n), n) for s in found)


def objects(structure, n):
    """In Adger's terms: each word with its parts, in the order in which it asks for them. The whole is the word that asked, and not a new thing."""
    asks, parts = {frozenset({i}): i for i in range(n)}, {i: [] for i in range(n)}
    for f, a, _ in sorted(structure, key=lambda x: len(x[0] | x[1])):
        parts[asks[f]].append(a)
        asks[f | a] = asks[f]
    return parts


def short_axiom(structure, n, curried):
    """As long as something lacks a part, whatever is heard is part of it. curried: a word with its first part is a thing of its own, which lacks the second, and so on."""
    for w, parts in objects(structure, n).items():
        thing, heard = {w}, w
        for a in parts if curried else [frozenset().union(*parts)] if parts else []:
            thing |= a
            if any(now + 1 not in thing for now in range(heard, max(a))):
                return False
            heard = max(heard, max(a))
    return True


def with_parts(seconds, seed=0):
    """Strings where all arguments are complete. The structures, those where some word has several parts, and those of them where the short axiom without currying lets in too much."""
    count = Counter()
    for words in random_strings(seconds, seed, 0, .5):
        n = len(words)
        for s in p.structures(words, 'a'):
            seven, short, several = p.next_word(s, n), short_axiom(s, n, False), max(map(len, objects(s, n).values())) > 1
            assert short_axiom(s, n, True) == seven and (short == seven or several and short), (words, s)
            count.update({'structures': 1, 'several': several, 'too much': short != seven})
    return tuple(count.values())


def two_arguments(curried):
    """The orders that the short axiom gives for a verb that lacks an object, and then a subject."""
    derives = lambda words, goal: any(short_axiom(s, 3, curried) for s in p.structures(words, goal))
    return sorted(''.join(o) for o in p.orders({'V': [('o', ('s', 'c'))], 'O': ['o'], 'S': ['s']}, 'c', derives=derives))


def shared(words, goal, seven=True):
    """The structures without axiom 6: something can consist of two things that share words, if neither is part of the other. No domains."""
    @lru_cache(None)
    def make(s):
        out, parts = [(words[min(s)], frozenset())] if len(s) == 1 else [], [frozenset(c) for k in range(1, len(s)) for c in combinations(sorted(s), k)]
        for f, a in product(parts, repeat=2):
            if f | a == s and not f <= a and not a <= f:
                out += [(t[1], x | y | {(f, a, functor(u))}) for t, x in make(f) if functor(t) for u, y in make(a) if u == t[0]]
        return list(dict.fromkeys(out))
    return [x for t, x in make(frozenset(range(len(words)))) if t == goal and (not seven or p.next_word(x, len(words)))]


VERB, TENSE, WITHOUT = ('d', 'v'), ('v', ('e', 's')), ('v', ('v', 'v'))                 # Bob is an e, so that only objects can be shared
SHARES, SUPPOSES = ('d', ('s', 'r')), (('~', 'd', 's'), 'r')                            # that takes papers and a clause with papers in it, or a clause with a gap: d ~> s
GAPS = {                                                                                # after Moortgat, Sadrzadeh and Wijnholds (2020). Is there a filler, and what follows it?
    'papers that Bob rejected': (True, ('e', TENSE, VERB)),
    'papers that Bob rejected without reading them': (True, ('e', TENSE, VERB, WITHOUT, VERB, 'd')),
    'papers that Bob rejected without reading': (True, ('e', TENSE, VERB, WITHOUT, VERB)),
    'Bob rejected the papers without reading them': (False, ('e', TENSE, VERB, 'd', WITHOUT, VERB, 'd')),
    'Bob rejected the papers without reading': (False, ('e', TENSE, VERB, 'd', WITHOUT, VERB))}


def gaps():
    """For each example, whether it is derived if the gaps are shared, and if they are supposed."""
    prove = right_rule.prover()
    return {name: (bool(shared(('d', SHARES, *words), 'r')), prove((SUPPOSES, *words), 'r')) if filler else (bool(shared(words, 's')), prove(words, 's')) for name, (filler, words) in GAPS.items()}


def taken_again():
    """Can C take a clause, and then who, which is part of the clause already? Without 6 and 7, in any order"""
    return any(shared(o, 'r', seven=False) for o in permutations((('s', ('d', 'r')), 'd', ('d', 's'))))


if __name__ == '__main__':
    seconds, seed = float(sys.argv[1]) if len(sys.argv) > 1 else 5, int(sys.argv[2]) if len(sys.argv) > 2 else 0
    print('%d random strings, %d structures, each with one proof. With Fit for all types, %d proofs' % one_to_one(seconds, seed))
    print('the lexicons of the corollaries: %d strings of types, %d structures, each with one proof' % lexicons())
    print('%d structures, %d with axiom 7, %d with 7 in both directions, which are those without holes where no argument lacks anything' % connection(seconds, seed))
    for n in (3, 4, 5, 6):
        print(n, 'words of a hierarchy. Orders with axiom 7: %d, and in both directions: %d' % directions(n))
    print('%d structures with complete arguments, %d where a word has several parts. In %d of them, the short axiom lets in too much. With currying, never' % with_parts(seconds, seed))
    for curried in (False, True):
        print('V lacks O, and then S.', 'With' if curried else 'Without', 'currying:', *two_arguments(curried))
    for name, (share, suppose) in gaps().items():
        print(f'{name:50s} shared: {share!s:6} supposed: {suppose}')
    print('C can take who again, when it is part of its clause:', taken_again())
