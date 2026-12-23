"""French and Italian clitics with the rules of the paper. Clitics are plain arguments (e accusative, d dative), so they come before the verb.

A clitic is never lifted. Noun phrases, and French moi, are. A verb can keep an argument open past an auxiliary (climbing).
Italian infinitives and French imperatives wait: (verb ; main part). They land in front of their clitics, which keep their order.
Two assumptions are taken from the literature on clitics:
  one_host   all clitics of a verb are taken together, by a verb that can host them (Kayne 1991; Manzini and Pescarini 2022)
  blocking   negation, and in French also vouloir, does not pass on the argument of a clitic (Kayne 1989, Solà 2002)
Conditions 1 and 2 of weak_pronouns.py also hold: no phrase is lifted to take a noun phrase, and a phrase is lifted to take an auxiliary.
clitics='lift' is the alternative in which clitics are lifted over an infinitive or imperative, instead of the verb waiting."""
from functools import cache

from simple import tails, wants

V, G = ('e', 'o'), ('e', ('d', 'o'))                          # see, give: give wants the accusative first
FULL = [(V, 'o'), (G, ('d', 'o'))]
LEVELS = 'oanfcm'
ITALIAN = dict(
    types={'lo': ['e'], 'me': ['d'], 'mi': ['d'], 'vedo': [V], 'dà': [G], 'vedere': [V], 'dare': [G], 'visto': [V], 'dato': [G], 'Maria': FULL, 'libro': FULL,
           'più': [('o', 'a')], 'non': [('a', 'n'), ('f', 'm')], 'voglio': [('n', 'f')], 'vuole': [('n', 'f')], 'ho': [('n', 'f')], 'ha': [('n', 'f')]},
    hosts={'vedo', 'dà', 'voglio', 'vuole', 'ho', 'ha'}, waits={'vedere', 'dare'}, high={'non', 'voglio', 'vuole', 'ho', 'ha'}, blocks={'non'})
FRENCH = dict(
    types={'le': ['e'], 'me': ['d'], 'vois': [V], 'vu': [V], 'voir': [V], 'donne': [G], 'donne!': [G], 'Marie': FULL, 'moi': [(('d', 'o'), 'o')],
           'pas': [('o', 'a')], 'ai': [('a', 'f')], 'veux': [('a', 'f')], 'je': [('f', 'c')], 'il': [('f', 'c')]},
    hosts={'vois', 'voir', 'donne', 'ai', 'veux'}, waits={'donne!'}, high={'ai', 'veux', 'je', 'il'}, blocks={'veux'})

GOOD = {'it': ['vedo Maria', 'lo vedo', 'non lo vedo', 'non lo vedo più', 'non vedo Maria', 'lo ho visto', 'non lo ho visto', 'non lo ho più visto', 'ho visto Maria',
               'voglio vedere lo', 'lo voglio vedere', 'non voglio vedere lo', 'non lo voglio vedere', 'voglio non vedere lo', 'voglio vedere Maria', 'vedere lo',
               'non vedere lo più', 'me lo dà', 'non me lo dà', 'me lo ha dato', 'vuole dare me lo', 'me lo vuole dare', 'mi dà libro', 'vuole dare mi libro', 'mi vuole dare libro'],
        'fr': ['je vois Marie', 'je le vois', 'je vois pas Marie', 'je le vois pas', 'je ai vu Marie', 'je le ai vu', 'je le ai pas vu', 'je ai pas vu Marie',
               'je veux le voir', 'je veux pas le voir', 'je veux voir Marie', 'pas le voir', 'il me le donne', 'il me le donne pas', 'donne! le moi', 'donne! me le']}
BAD = {'it': ['vuole dare libro mi', 'vuole mi dare libro', 'vedo lo', 'non vedo lo', 'vedo non lo', 'vedo più lo', 'ho visto lo', 'voglio lo vedere', 'lo vedere', 'vedere più lo',
              'ho lo visto', 'Maria vedo', 'Maria ho visto', 'lo non vedo', 'lo non ho visto', 'lo voglio non vedere', 'lo me dà', 'lo me ha dato', 'vuole dare lo me',
              'vuole me lo dare', 'me vuole dare lo', 'lo vuole dare me', 'dà me lo', 'me dà lo'],
       'fr': ['je vois le', 'je vois pas le', 'je ai vu le', 'je ai pas vu le', 'je Marie vois', 'je Marie ai vu', 'je Marie ai pas vu', 'je ai Marie vu',
              'je le pas vois', 'je ai le vu', 'je ai pas le vu', 'le je vois', 'le je ai vu', 'je le veux voir', 'je veux voir le', 'il le me donne']}
EXTRA = ['je pas le vois']                                    # bad, but derived: a finite verb must precede the adverb, as in Norwegian


def derivable(sentence, language, one_host=True, blocking=True, clitics='wait'):
    x, words = {'it': ITALIAN, 'fr': FRENCH}[language], tuple(sentence.split())
    types, clitic, noun = x['types'], lambda w: x['types'][w][0] in ('e', 'd'), lambda w: w in ('Maria', 'libro', 'Marie', 'moi')
    fits = lambda a, b: a == b or isinstance(a, str) and isinstance(b, str) and a in LEVELS and b in LEVELS and LEVELS.index(a) <= LEVELS.index(b)
    follow = lambda t, f: {wants(s, f[1]) for s, y in tails(t) if fits(y, f[0])}      # t, then the functor f

    @cache
    def waiting(verb, main):
        """Types of (verb ; main)."""
        out = set() if main else set(types[verb])
        if main and clitic(main[0]) and clitics == 'wait':                            # an argument comes first in the main part
            out |= {t[1] for t in waiting(verb, main[1:]) if isinstance(t, tuple) and t[0] == types[main[0]][0]}
        if main and clitic(main[-1]) and clitics == 'lift':
            out |= {t[1] for t in waiting(verb, main[:-1]) if isinstance(t, tuple) and t[0] == types[main[-1]][0]}
        if main and noun(main[-1]):
            out |= {r for t in waiting(verb, main[:-1]) for f in types[main[-1]] for r in follow(t, f)}
        return frozenset(out)

    @cache
    def build(i, j):
        if j - i == 1:
            return frozenset(types[words[i]])
        out = set(waiting(words[i], words[i + 1:j])) if words[i] in x['waits'] else set()   # the verb lands
        for k in range(i + 1, j):
            rest = next((w for w in words[k:j] if not clitic(w)), None)
            for left in build(i, k):
                for right in build(k, j):
                    if isinstance(right, tuple) and not (j - k == 1 and words[k] in x['high']):                       # basic
                        if left not in ('e', 'd'):
                            out |= follow(left, right)
                        elif not (j - k == 1 and rest in x['waits']) and (rest in x['hosts'] or not one_host):
                            out |= {right[1]} if right[0] == left else set()
                    open_clitic = isinstance(right, tuple) and right[0] in ('e', 'd')
                    if one_host and open_clitic and any(map(clitic, words[k:j])) or blocking and open_clitic and words[i] in x['blocks']:
                        continue
                    if k == i + 1 and isinstance(left, tuple) and not noun(words[i]) and words[i] in x['high'] | {'più', 'pas'} and right not in ('e', 'd'):
                        out |= {wants(s, left[1]) for s, y in tails(right) if fits(y, left[0])}                         # lifted
        return frozenset(out)
    return any(isinstance(t, str) and t in LEVELS for t in build(0, len(words)))


def report(language, **options):
    return [s for s in GOOD[language] if not derivable(s, language, **options)], [s for s in BAD[language] if derivable(s, language, **options)]


if __name__ == '__main__':
    for language in ('it', 'fr'):
        print(language, len(GOOD[language]), 'good,', len(BAD[language]), 'bad')
        for clitics in ('wait', 'lift'):
            for one_host in (False, True):
                for blocking in (False, True):
                    lost, wrong = report(language, one_host=one_host, blocking=blocking, clitics=clitics)
                    print(f'  {clitics}, one host {one_host}, blocking {blocking}: good but lost {lost}, bad but derived {wrong}')
