"""Three kinds of nominals: Cardinaletti and Starke's (1999) strong, weak and clitic pronouns, and Greenberg's Universal 25.

The kinds are those of objects.py:
  strong   lexicon    (e -o o) -o o in the lexicon, like a full noun phrase
  weak     inference  a plain e, lifted over the verb by an inference
  clitic   never      a plain e, only an argument
Assumptions beyond the two rules:
  applied    what an inference has lifted is applied, and is never itself an argument. This is 'one lift' in typed_clauses.py, stated for all arguments
  words      and, only want the lifted type (e -o o) -o o. An entity cannot be coordinated (Partee and Rooth 1983: only types that end in a truth value can)
  scale      clitic < weak < strong, and in no language is a pronoun higher on the scale than a full noun phrase
  arguments  (a choice for each language) a phrase is not lifted to take an argument, as in Norwegian. Then a lifted object follows the verb

A counterexample to the match with their classes: Italian loro is weak for them, but follows an adverb after the verb, Non dirò mai loro tutto (their 53a).
Here that order needs a pronoun lifted in the lexicon, and such a pronoun is wrongly allowed in a coordination, *mai loro e loro (their 11b).

python3 deficiency.py"""
from itertools import product

import objects
from simple import tails, wants

SCALE = ('never', 'inference', 'lexicon')
NAME = dict(never='clitic', inference='weak', lexicon='strong')
VERB = ('e', 'l0')
LIFTED = (VERB, 'l0')
WORDS = dict(V=VERB, X=('l0', 'l1'), only=(LIFTED, LIFTED), **{'and': (LIFTED, (LIFTED, LIFTED))})
TYPE = dict(never='e', inference=((('weak', 'e'), 'l0'), 'l0'), lexicon=LIFTED)
FRAMES = ('V N', 'N V', 'V N X', 'V X N', 'N X V', 'X N V', 'V only N', 'V N and N', 'V X N and N')

# Judged by Øystein Nilsen after the program had excluded them: (sentence, good, string, kind of each N)
JUDGED = [("Jeg så 'n og Ola", 0, 'V N and N', ('inference', 'lexicon')), ("Jeg så bare 'n", 0, 'V only N', ('inference',))]


def marked(t):
    return isinstance(t, tuple) and (t[0] == 'weak' or marked(t[0]) or marked(t[1]))


def strip(t):
    return (strip(t[1]) if t[0] == 'weak' else (strip(t[0]), strip(t[1]))) if isinstance(t, tuple) else t


def derivable(sentence, kinds, applied=True, arguments=False):
    """Is there a derivation, with a nominal of kinds[i] for the i-th N? kinds may also be one kind for all."""
    words = sentence.split()
    kinds = iter([kinds] * len(words) if isinstance(kinds, str) else kinds)
    n, chart = len(words), {}
    for i, w in enumerate(words):
        chart[i, i + 1] = {TYPE[next(kinds)] if w == 'N' else WORDS[w]}
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            cell = chart[i, i + size] = set()
            for k in range(i + 1, i + size):
                for left, right in product(chart[i, k], chart[k, i + size]):
                    for f, g, lifted in ((right, left, False), (left, right, True)):
                        if not isinstance(f, tuple) or applied and marked(g):
                            continue
                        if lifted and (k > i + 1 or marked(f) or isinstance(g, str) and g == 'e' or arguments and words[i] == 'N'):
                            continue                                     # one word takes the phrase, and an entity is not lifted here
                        for s, x in tails(g):
                            if objects.fits(strip(x), strip(f[0])):
                                cell.add(wants(s, f[1]))
    return bool({'l0', 'l1'} & chart[0, n])


def table(**options):
    return {kind: [s for s in FRAMES if derivable(s, kind, **options)] for kind in SCALE}


def sides(kind, arguments):
    return {s for s in ('V N', 'N V') if derivable(s, kind, arguments=arguments)}


def universal_25(arguments):
    """[(pronoun, noun phrase, on the scale, can, dominant)] for the nine possible languages.
    can:      if a pronoun can follow the verb, a noun phrase can
    dominant: whichever orders a language settles on, there is no 'noun phrase V pronoun'"""
    out = []
    for pronoun, noun in product(SCALE, repeat=2):
        p, n = sides(pronoun, arguments), sides(noun, arguments)
        out.append((pronoun, noun, SCALE.index(pronoun) <= SCALE.index(noun), 'V N' not in p or 'V N' in n, not ('V N' in p and 'N V' in n)))
    return out



def universal_25_waiting(which, arguments=True):
    """The same for a verb that waits and lands in front of its objects. which: 'every object', or 'pronouns' only. Then what lands is first, whatever the kind."""
    out = []
    for pronoun, noun in product(SCALE, repeat=2):
        n = {'V N'} if which == 'every object' else sides(noun, arguments)
        out.append((pronoun, noun, SCALE.index(pronoun) <= SCALE.index(noun), 'V N' in n, 'N V' not in n))
    return out


if __name__ == '__main__':
    for applied in (True, False):
        print(f'\nWhere each kind can stand, {"with" if applied else "without"} the assumption that a phrase lifted by an inference is applied')
        rows = table(applied=applied)
        print(' ' * 13 + ''.join(f'{NAME[k]:8}' for k in SCALE))
        for s in FRAMES:
            print(f'{s:13}' + ''.join(f'{"yes" if s in rows[k] else "-":8}' for k in SCALE))
    print('\nJudgements')
    for sentence, good, string, kinds in JUDGED:
        print(f"  {'' if good else '*'}{sentence}: {'derived' if derivable(string, kinds) else 'not derived'}")
    print('\nUniversal 25: if the pronoun follows the verb, so does the noun phrase')
    for arguments in (True, False):
        print(f'  the verb does not wait, and a phrase is {"not " if arguments else ""}lifted to take an argument')
        for pronoun, noun, scale, can, dominant in universal_25(arguments):
            print(f'    pronoun {NAME[pronoun]:7} noun phrase {NAME[noun]:7} {"on the scale " if scale else "off the scale"} '
                  f'{"can follow: holds" if can else "can follow: FAILS"} | {"dominant order: holds" if dominant else "dominant order: FAILS"}')
    for which in ('every object', 'pronouns'):
        rows = universal_25_waiting(which)
        print(f'  the verb waits with {which}: a noun phrase can follow in {sum(r[3] for r in rows)} of 9, and in {sum(r[3] for r in rows if r[2])} of the 6 on the scale')
