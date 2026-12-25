"""Research for the second paper: a numeral is a domain of its own. See ARROWS.md, finding 41.

The rules are those of at_once.py. The type [](n0 -o n1) is that of a domain that gives a numeral.

python3 own_domain.py"""
from at_once import orders

NUM = ('n0', 'n1')
box = lambda t: ('[]', t)
PHRASE = {'Dem': ('n1', 'd'), 'N': 'n0'}
ONE = {**PHRASE, 'three': NUM}                                  # part of the noun phrase
ALONE = {**PHRASE, 'three': box(NUM)}                           # a domain with one word
GIVEN = {**PHRASE, 'three': box(('!', NUM))}                    # what the domain gives can wait
TWO = {**PHRASE, 'twenty': ('u', box(NUM)), 'three': 'u'}       # twenty completes the domain
OPEN = {**TWO, 'twenty': ('u', NUM)}                          # the same without a box
OUTSIDE = {'Dem': ('n2', 'd'), 'twenty': ('n1', 'n2'), 'three': NUM, 'N': 'n0'}      # 'on twenty' is a modifier of its own
FOUR = {'Dem': ('n2', 'd'), 'Num': ('n1', 'n2'), 'A': NUM, 'N': 'n0'}
MODIFIERS = {**FOUR, 'Num': box(('n1', 'n2')), 'A': box(NUM)}


def split(found):
    return {o for o in found if abs(o.index('twenty') - o.index('three')) > 1}


if __name__ == '__main__':
    for name, lexicon, waiting in (('three, in the noun phrase', ONE, ()), ('the same, and it can wait', ONE, ('three',)), ('three, a domain', ALONE, ()),
                                   ('a domain that gives a numeral that can wait', GIVEN, ()), ('twenty three', TWO, ()), ('twenty three, and twenty can wait', TWO, ('twenty',))):
        got = orders(lexicon, 'd', waiting)
        print(f'{name}: {len(got)}', 'three Dem N:', ('three', 'Dem', 'N') in got, *(('split:', len(split(got))) if lexicon is TWO else ()))
    for name, lexicon, goal in (('no box', OPEN, 'n1'), ('a modifier of its own', OUTSIDE, 'n2')):
        small = {w: t for w, t in lexicon.items() if w != 'Dem'}
        print(f'{name}, split:', *(' '.join(p) for p in sorted(split(orders(small, goal)))), '| with Dem:', *(' '.join(p) + ',' for p in sorted(split(orders(lexicon, 'd')))))
    print('Num and A are domains, the same orders:', orders(MODIFIERS, 'd') == orders(FOUR, 'd'), len(orders(FOUR, 'd')))
