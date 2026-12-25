"""Research for the second paper: a string that makes an A can stand wherever a word of type A can. See ARROWS.md, finding 48, for the proof. This tests it with random types.

python3 cut.py [seconds]"""
import random
import sys
import time

import at_once
import holmberg_at_once
from at_once import functor
from equivalence import words_for
from two_stacks import derives


def string(goal, kind):
    """A string of words that makes the goal, or None."""
    for _ in range(20):
        words = words_for(goal, random.randint(2, 4), kind == 'higher', kind == 'box')
        random.shuffle(words)
        words = tuple(('!', t) if functor(t) and random.random() < .2 else t for t in words)
        if str(words).count('[]') <= 2 and derives(words, goal, bag=True, tidy=True):
            return words


def compare(kind, seconds, seed=0):
    random.seed(seed)
    old, more = (holmberg_at_once.proves, {'suppose': False}) if kind == 'higher' else (at_once.proves, {})
    end, n, functors, waits = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        outer = string('a', kind)
        if not outer:
            continue
        i = random.randrange(len(outer))
        # sequents for plain and box have no Fit, so there the goal has to be complete
        if not (isinstance(outer[i], str) or kind == 'higher'):
            continue
        inner = string(outer[i], kind)
        if not inner or len(inner) == 1:
            continue
        whole = outer[:i] + inner + outer[i + 1:]
        assert derives(whole, 'a', bag=True, tidy=True) and old((), whole, 'a', **more), (outer, i, inner)
        if derives(outer, 'a', tidy=True) and derives(inner, outer[i], tidy=True):
            assert derives(whole, 'a', tidy=True), (outer, i, inner)
        n, functors, waits = n + 1, functors + functor(outer[i]), waits + ('!' in str(whole))
        old.cache_clear()
    return n, functors, waits


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for kind in ('plain', 'higher', 'box'):
        print('%s: %d words replaced by strings, %d of them functors; in %d cases some word can wait. All derived' % (kind, *compare(kind, seconds)))
