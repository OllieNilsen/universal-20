"""Italian and French clitics if every word has its own direction (words.py): the counterpart of romance.py.

verb          takes noun phrases on the right
clitic        takes a verb phrase that still wants it on the right; the accusative first, since the verb wants it first
auxiliary, voglio, veux, non, je   on the right, and pass on what is still wanted
pas, più      a finite verb phrase, or one whose verb has waited, on the left; a nonfinite one on the right
Italian infinitives and French imperatives wait, and land before their clitics. One host and blocking are the same assumptions as in romance.py."""
from functools import cache

from romance import BAD, EXTRA, FRENCH, GOOD, ITALIAN

CLITIC = {'lo': 'e', 'le': 'e', 'me': 'd', 'mi': 'd'}
NOUN = {'Maria': 'e', 'libro': 'e', 'Marie': 'e', 'moi': 'd'}
VERB = {'vedo': 'e', 'vedere': 'e', 'visto': 'e', 'vois': 'e', 'voir': 'e', 'vu': 'e', 'dà': 'ed', 'dare': 'ed', 'dato': 'ed', 'donne': 'ed', 'donne!': 'ed'}
FINITE, NONFINITE = {'vedo', 'dà', 'vois', 'donne'}, {'vedere', 'dare', 'visto', 'dato', 'voir', 'vu'}
ABOVE = {'voglio', 'vuole', 'ho', 'ha', 'ai', 'veux'}
FULL = {'je', 'il'}


def derive(sentence, language, one_host=True, blocking=True):
    x, words = {'it': ITALIAN, 'fr': FRENCH}[language], tuple(sentence.split())

    @cache
    def build(i, j):
        """{(what is still wanted, finite?, has the verb waited?, has it a subject?, closed: a clitic has been added)}"""
        out, w = set(), words[i]
        if j - i == 1 and w in VERB:
            out.add((VERB[w], w in FINITE or w == 'donne!', False, False, False))
        if w in x['waits']:                                                                    # (verb ; clitics)
            c = [CLITIC.get(v) for v in words[i + 1:j]]
            if c in (['e'], ['d'], ['d', 'e']) and set(c) <= set(VERB[w]) and (c != ['d'] or 'e' in VERB[w]):
                out.add((''.join(a for a in VERB[w] if a not in c), w == 'donne!', True, False, True))
        if j - i < 2:
            return out
        for want, fin, waited, subject, closed in build(i + 1, j):
            passes = not (want and closed and one_host)
            if w in CLITIC and want[:1] == CLITIC[w] and not subject:
                host = next(v for v in words[i + 1:] if v not in CLITIC)
                if (host in x['hosts'] or not one_host) and passes | (words[i + 1] in CLITIC):
                    out.add((want[1:], fin, waited, subject, True))
            if w in ABOVE and not fin and not subject and passes and not (want and blocking and w in x['blocks']):
                out.add((want, True, False, False, False))
            if w == 'non' and not subject and passes and not (want and blocking):
                out.add((want, fin, waited, False, closed))
            if w in FULL and fin and not subject:
                out.add((want, fin, waited, True, closed))
            if w in ('pas', 'più') and not fin and passes:
                out.add((want, fin, waited, False, closed))
        w = words[j - 1]
        for want, fin, waited, subject, closed in build(i, j - 1):
            if w in NOUN and NOUN[w] in want:
                out.add((want.replace(NOUN[w], ''), fin, waited, subject, closed and want != NOUN[w]))
            if w in ('pas', 'più') and (fin or waited):
                out.add((want, fin, waited, subject, closed))
        return out
    return any(not s[0] for s in build(0, len(words)))


def wrong(language, **k):
    return [s for s in GOOD[language] if not derive(s, language, **k)] + ['*' + s for s in BAD[language] + EXTRA * (language == 'fr') if derive(s, language, **k)]


if __name__ == '__main__':
    for language in ('it', 'fr'):
        n = len(GOOD[language] + BAD[language] + EXTRA * (language == 'fr'))
        print(language, n - len(wrong(language)), 'of', n, wrong(language), '| without one host', wrong(language, one_host=False), '| without blocking', wrong(language, blocking=False))
