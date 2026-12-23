"""French weak pronouns: never lifted, so they are only arguments and precede the verb (functors follow). Noun phrases are lifted.

The verb keeps its argument open past pas and the auxiliary, so je l'ai pas vu is derived without waiting (ne is left out).
Condition 1 of weak_pronouns.py holds: no phrase is lifted to take a noun phrase. Too much is still allowed (EXTRA)."""
from simple import tails, wants

V = ('e', 'o')
LEXICON = {'je': ('f', 'c'), 'le': 'e', 'vois': V, 'vu': V, 'Marie': (V, 'o'), 'pas': ('o', 'a'), 'ai': ('a', 'f')}
LEVELS = 'oasfc'
GOOD = ['je vois Marie', 'je le vois', 'je vois pas Marie', 'je le vois pas', 'je ai vu Marie', 'je le ai vu', 'je le ai pas vu', 'je ai pas vu Marie']
BAD = ['je vois le', 'je vois pas le', 'je ai vu le', 'je ai pas vu le', 'je Marie vois', 'je Marie ai vu', 'je Marie ai pas vu', 'je ai Marie vu']
EXTRA = ['je pas le vois', 'je le pas vois', 'je ai le vu', 'je ai pas le vu', 'le je vois', 'le je ai vu']      # bad, but derived


def stands_for(have, want):
    return have == want or have in LEVELS and want in LEVELS and LEVELS.index(have) <= LEVELS.index(want) if isinstance(have, str) and isinstance(want, str) else have == want


def derivable(sentence):
    words = sentence.split()
    n, basic = len(words), set(LEXICON.values())
    chart = {(i, i + 1): {LEXICON[w]} for i, w in enumerate(words)}
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = set()
            for k in range(i + 1, i + size):
                for left in chart[i, k]:
                    for right in chart[k, i + size]:
                        if isinstance(right, tuple):                                             # basic
                            cell |= {wants(s, right[1]) for s, x in tails(left) if stands_for(x, right[0])}
                        lifted = right != 'e' and left != LEXICON['Marie']                       # no lifted pronoun; condition 1
                        if isinstance(left, tuple) and left in basic and lifted:
                            cell |= {wants(s, left[1]) for s, x in tails(right) if stands_for(x, left[0])}
    return 'c' in chart[0, n]


if __name__ == '__main__':
    for name, group in (('good', GOOD), ('bad', BAD), ('bad, but derived', EXTRA)):
        print(name, {s: derivable(s) for s in group})
