"""Research for the second paper: the two stores and the sequents derive the same. See ARROWS.md, finding 45, for the proof. This tests it with random types.

python3 equivalence.py [seconds]"""
import random
import sys
import time

import at_once
import holmberg_at_once
from at_once import functor
from two_stacks import derives


def weight(t):
    """How many complete phrases a type brings along, less what it uses up."""
    return weight(t[1]) if t[0] in ('!', '[]') and isinstance(t, tuple) else 1 if isinstance(t, str) else weight(t[1]) - weight(t[0])


def never_negative(t):
    """No functor in this type uses up more than it brings along."""
    return isinstance(t, str) or (t[0] in ('!', '[]') and never_negative(t[1])) or functor(t) and weight(t) >= 0 and never_negative(t[0]) and never_negative(t[1])


def some_type(depth):
    return random.choice('abc') if not depth or random.random() < .5 else (some_type(depth - 1), some_type(depth - 1))


def words_for(goal, n, higher, box):
    """Words made by taking a goal apart, so that many of them can be put together. Then their order is changed."""
    if n == 1:
        return [goal]
    k = random.randint(1, n - 1)
    a = some_type(2) if higher else random.choice('abc')
    own = lambda t: ('[]', t) if box and random.random() < .4 else t         # these words are a domain
    return words_for(own(a), k, higher, box) + words_for(own((a, goal)), n - k, higher, box)


def lexicon(kind):
    words = words_for('a', random.randint(3, 5 if kind == 'box' else 6), kind == 'higher', kind == 'box')
    if str(words).count('[]') > 2:                                              # more of them take too long
        return lexicon(kind)
    random.shuffle(words)
    return tuple(('!', t) if functor(t) and random.random() < .15 else t for t in words)


NESTED = (('[]', ('a', ('[]', 'a'))), ('[]', 'c'), ('c', ('[]', 'a')), 'a', ('a', ('[]', ('a', 'a'))))        # five domains, some of them in others


def compare(kind, seconds, seed=0):
    """higher: words can want functors. box: words can complete domains."""
    random.seed(seed)
    old = holmberg_at_once.proves if kind == 'higher' else at_once.proves
    more = {'suppose': False} if kind == 'higher' else {}
    end, n, yes, light, lost = time.time() + seconds, 0, 0, 0, 0
    while time.time() < end:
        words = lexicon(kind)
        a, b = old((), words, 'a', **more), derives(words, 'a', bag=True, tidy=True)
        assert a == b, (words, a, b)
        stack = derives(words, 'a', tidy=True)
        assert a or not stack, words
        n, yes = n + 1, yes + a
        if a and not any('[]' in str(t) or '!' in str(t) for t in words) and all(map(never_negative, words)):
            light += 1
            assert stack, words
        lost += a and not stack
        old.cache_clear()
    return n, yes, light, lost


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for kind in ('plain', 'higher', 'box'):
        print('%s: %d strings of words, %d derived, the same in both; %d with no negative weight, all derived with two stacks; %d derived only if the haves are in no order' % (kind, *compare(kind, seconds)))
