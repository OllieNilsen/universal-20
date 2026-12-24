"""Three kinds of nominals: Cardinaletti and Starke's (1999) strong, weak and clitic pronouns, and Greenberg's Universal 25.

  strong   (e -o o) -o o in the lexicon: full noun phrases and stressed pronouns
  weak     the same type, but the argument is marked: it has to be supplied before anything else happens
  clitic   a plain e, only an argument
Assumptions beyond the two rules:
  steps      a lifted phrase takes one step of the hierarchy at a time: a single word that wants a level. So an e is never lifted by an inference, and a
             lifted object always follows the verb
  applied    a phrase whose marked argument is still open is never itself an argument. This is 'one lift' in typed_clauses.py, stated for all arguments
  words      and, only want a full noun phrase, (e -o o) -o o, which counts as a level, the highest one in the noun phrase. An entity cannot be coordinated
             (Partee and Rooth 1983: only types that end in a truth value can)
  lifted     for Universal 25: in no language are pronouns lifted while full noun phrases are plain

A counterexample to the match with their classes: Italian loro is weak for them, but follows an adverb after the verb, Non dirò mai loro tutto (their 53a).
Here that order needs a pronoun without the mark, and such a pronoun is wrongly allowed in a coordination, *mai loro e loro (their 11b).

python3 deficiency.py"""
from itertools import product

import objects
from simple import tails, wants

SCALE = ('clitic', 'weak', 'strong')
VERB = ('e', 'l0')
LIFTED = (VERB, 'l0')
WORDS = dict(V=VERB, X=('l0', 'l1'), only=(LIFTED, LIFTED), **{'and': (LIFTED, (LIFTED, LIFTED))})
TYPE = dict(clitic='e', weak=((('weak', 'e'), 'l0'), 'l0'), strong=LIFTED)
FRAMES = ('V N', 'N V', 'V N X', 'V X N', 'N X V', 'X N V', 'V only N', 'V N and N', 'V X N and N')

# Judged by Øystein Nilsen after the program had excluded them: (sentence, good, string, kind of each N)
JUDGED = [("Jeg så 'n og Ola", 0, 'V N and N', ('weak', 'strong')), ("Jeg så bare 'n", 0, 'V only N', ('weak',))]


def marked(t):
    return isinstance(t, tuple) and (t[0] == 'weak' or marked(t[0]) or marked(t[1]))


def strip(t):
    return (strip(t[1]) if t[0] == 'weak' else (strip(t[0]), strip(t[1]))) if isinstance(t, tuple) else t


def level(t):
    return isinstance(t, str) and t[0] == 'l' or t == LIFTED


def derivable(sentence, kinds, applied=True):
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
                        if lifted and (k > i + 1 or not level(f[0])):
                            continue                                     # one step: a single word that wants a level
                        for s, x in tails(g):
                            if objects.fits(strip(x), strip(f[0])):
                                cell.add(wants(s, f[1]))
    return bool({'l0', 'l1'} & chart[0, n])


def table(**options):
    return {kind: [s for s in FRAMES if derivable(s, kind, **options)] for kind in SCALE}


def sides(kind):
    return {s for s in ('V N', 'N V') if derivable(s, kind)}


def universal_25(waits=None):
    """[(pronoun, noun phrase, allowed by 'lifted', does Universal 25 hold)]. Each is lifted or plain; weak and strong do not differ here.
    waits: None, 'every object' or 'pronouns': the objects that the verb waits for. It lands in front of them, whatever their kind.
    It holds unless pronouns follow the verb and noun phrases precede it. Since each kind has one side, it holds for the dominant order too."""
    out = []
    for pronoun, noun in product(('clitic', 'strong'), repeat=2):
        p = {'V N'} if waits else sides(pronoun)
        n = {'V N'} if waits == 'every object' else sides(noun)
        out.append((pronoun, noun, (pronoun, noun) != ('strong', 'clitic'), not ('V N' in p and 'N V' in n)))
    return out


if __name__ == '__main__':
    for applied in (True, False):
        print(f'\nWhere each kind can stand, {"with" if applied else "without"} the assumption that a marked argument is supplied first')
        rows = table(applied=applied)
        print(' ' * 13 + ''.join(f'{k:8}' for k in SCALE))
        for s in FRAMES:
            print(f'{s:13}' + ''.join(f'{"yes" if s in rows[k] else "-":8}' for k in SCALE))
    print('\nJudgements')
    for sentence, good, string, kinds in JUDGED:
        print(f"  {'' if good else '*'}{sentence}: {'derived' if derivable(string, kinds) else 'not derived'}")
    print('\nUniversal 25: if the pronoun follows the verb, so does the noun phrase')
    for waits in (None, 'every object', 'pronouns'):
        print(f'  the verb {"waits with " + waits if waits else "does not wait"}')
        for pronoun, noun, allowed, holds in universal_25(waits):
            say = {'clitic': 'plain', 'strong': 'lifted'}
            print(f'    pronoun {say[pronoun]:6} noun phrase {say[noun]:6} {"" if allowed else "(excluded by the assumption) "}{"holds" if holds else "FAILS"}')
