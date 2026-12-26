"""Do pronouns precede what wants them more often than nouns do? Counts from Universal Dependencies.

If functors follow, a pronoun that is only an argument precedes the verb, and a noun phrase that is lifted may follow it. So pronouns should be found
after the verb no more often than nouns. If functors preceded, it would be the other way around. Without either principle, there is no expectation.

  object     personal pronoun or noun that is the object of a verb: the share that follows the verb
  possessor  personal or possessive pronoun, or noun, that is the possessor of a noun: the share that follows the noun
  adposition personal pronoun or noun with an adposition: the share that follows the adposition
Relative and interrogative pronouns, reflexives, and nouns with an interrogative or relative word are left out. "short" is a noun without any other
words of its own (an adposition does not count), and "name" is a proper name of that kind. These are compared because short phrases tend to come early.

python3 pronoun_order.py count ud-treebanks.tgz > ../data/pronoun_order.csv     (needs the release from https://hdl.handle.net/11234/1-5787)
python3 pronoun_order.py                                 the comparison
python3 pronoun_order.py wals path/to/wals/cldf          possessive affixes and the order of noun and genitive (WALS 57A, 86A)

Limits: a pronoun that is an affix is only counted if the treebank makes it a word of its own (Amharic, Akkadian, Arabic, but not, say, Persian
throughout), so the corpora leave out many bound pronouns. The sample is also mostly Indo-European."""
import csv
import os
import re
import sys
import tarfile
from collections import Counter, defaultdict
from multiprocessing import Pool

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'pronoun_order.csv')
KINDS = ('pronoun', 'noun', 'short', 'name')
MARKERS = {'case', 'punct'}


def sentences(text):
    for block in text.split('\n\n'):
        rows = [l.split('\t') for l in block.split('\n') if l and l[0] != '#']
        rows = [r for r in rows if len(r) == 10 and r[0].isdigit()]
        if rows:
            yield rows


def count(text):
    """Counter of (relation, kind, follows), and for noun possessors with an adposition, of the adposition as well."""
    out = Counter()
    for rows in sentences(text):
        at = {r[0]: i for i, r in enumerate(rows)}
        below = defaultdict(list)
        for r in rows:
            below[r[6]].append(r)
        for i, r in enumerate(rows):
            if r[6] not in at:
                continue
            head, h, rel, feats = rows[at[r[6]]], at[r[6]], r[7].split(':')[0], r[5]
            wh = lambda f: re.search(r'PronType=[^|]*(Int|Rel)', f)
            if wh(feats) or any(wh(c[5]) for c in below[r[0]]):
                continue
            own = [c for c in below[r[0]] if c[7].split(':')[0] not in MARKERS]
            if r[3] in ('NOUN', 'PROPN'):
                kinds = ['noun'] + ['short'] * (not own) + ['name'] * (not own and r[3] == 'PROPN')
            elif (r[3] == 'PRON' and ('PronType=Prs' in feats or 'PronType' not in feats) or 'Poss=Yes' in feats) and 'Reflex=Yes' not in feats:
                kinds = ['pronoun'] if 'PronType=Prs' in feats or 'Poss=Yes' in feats else ['untyped']
            else:
                continue
            if rel == 'obj' and head[3] == 'VERB' and 'Poss=Yes' not in feats:
                out.update(('object', k, i > h) for k in kinds)
            case = [c for c in below[r[0]] if c[7].split(':')[0] == 'case' and c[3] == 'ADP']
            if head[3] in ('NOUN', 'PROPN') and (rel == 'nmod' or rel == 'det' and 'Poss=Yes' in feats or rel == 'amod' and 'Poss=Yes' in feats):
                if 'noun' in kinds:
                    mark = 'plain' if not case and ('Case=Gen' in feats or r[7] == 'nmod:poss' or 'Case=' not in feats) else case[0][2].lower() if len(case) == 1 else None
                    if r[7] == 'nmod:poss':
                        mark = 'plain'
                    if mark:
                        out.update(('possessor/' + mark, k, i > h) for k in kinds)
                elif 'Poss=Yes' in feats or not case:
                    out.update(('possessor', k, i > h) for k in kinds)
            if len(case) == 1 and 'Poss=Yes' not in feats:
                out.update(('adposition', k, i > at[case[0][0]]) for k in kinds)
    return out


def job(item):
    return item[0], count(item[1])


def read(path):
    with tarfile.open(path) as t:
        for m in t:
            if m.name.endswith('.conllu'):
                yield m.name.split('/')[1][3:].split('-')[0].replace('_', ' '), t.extractfile(m).read().decode('utf-8')


def table(path):
    total = defaultdict(Counter)
    with Pool() as pool:
        for language, c in pool.imap_unordered(job, read(path)):
            total[language] += c
    for language, c in sorted(total.items()):
        typed = any(k[1] == 'pronoun' for k in c)                        # a language that never marks PronType: use all its pronouns
        marks = Counter()
        for (rel, kind, _), n in c.items():
            if rel.startswith('possessor/') and kind == 'noun' and rel != 'possessor/plain':
                marks[rel] += n
        genitive = {'possessor/plain'} | {m for m, n in marks.most_common(1) if n > sum(marks.values()) / 4}   # of, de, di ...: the commonest by far
        for relation in ('object', 'possessor', 'adposition'):
            for kind in KINDS:
                got = [sum(n for (rel, k, f), n in c.items() if f == follows and (k == kind or kind == 'pronoun' and not typed and k == 'untyped')
                           and (rel == relation or relation == 'possessor' and kind != 'pronoun' and rel in genitive)) for follows in (False, True)]
                yield language, relation, kind, *got


if __name__ == '__main__' and sys.argv[1:2] == ['count']:
    w = csv.writer(sys.stdout, lineterminator='\n')
    w.writerow(('language', 'relation', 'kind', 'before', 'after'))
    w.writerows(table(sys.argv[2]))


GROUPS = {                                                                # only for the languages where pronouns and nouns differ by half or more
    'Romance': 'French Middle_French Old_French Catalan Spanish Italian Ligurian Romanian Galician Portuguese', 'Greek': 'Greek', 'Albanian': 'Albanian',
    'Slavic': 'Bulgarian Serbian Croatian Slovenian Pomak Czech Slovak Polish Russian Ukrainian Belarusian Upper_Sorbian', 'Baltic': 'Latvian Lithuanian',
    'Germanic': 'English German Dutch Afrikaans Low_Saxon', 'Celtic': 'Welsh Breton Irish Manx Scottish_Gaelic', 'Semitic': 'Amharic Akkadian',
    'Cushitic': 'Beja', 'Egyptian-Coptic': 'Coptic', 'Atlantic': 'Wolof', 'English creole': 'Naija', 'Greek (Cappadocian)': 'Cappadocian'}
GROUP = {l.replace('_', ' '): g for g, ls in GROUPS.items() for l in ls.split()}


def shares(relation, kind='noun', least=50, path=FILE):
    """{language: (share of pronouns that follow, share of nouns that follow)}, for languages with at least `least` of each."""
    got = defaultdict(dict)
    with open(path) as f:
        for r in csv.DictReader(f):
            if r['relation'] == relation:
                got[r['language']][r['kind']] = int(r['before']), int(r['after'])
    return {l: tuple(k[x][1] / sum(k[x]) for x in ('pronoun', kind)) for l, k in got.items() if min(sum(k['pronoun']), sum(k[kind])) >= least}


def summary():
    for relation in ('object', 'possessor', 'adposition'):
        for kind in ('noun', 'short', 'name'):
            s = shares(relation, kind)
            for margin in (.05, .5):
                early = [l for l, (p, n) in s.items() if n - p >= margin]
                late = [l for l, (p, n) in s.items() if p - n >= margin]
                print(f'{relation:10} {kind:6} {len(s)} languages, by {margin:.0%}: pronouns earlier {len(early)}, later {len(late)}')
                if margin == .5 and kind == 'noun':
                    for name, ls in (('earlier', early), ('later', late)):
                        print(f'    {name}:', '; '.join(f'{g} {n}' for g, n in Counter(GROUP.get(l, l + "?") for l in ls).most_common()) or 'none')


def wals(folder):
    read = lambda f: csv.DictReader(open(os.path.join(folder, f), encoding='utf-8'))
    code, genus = {r['ID']: r['Name'] for r in read('codes.csv')}, {r['ID']: r['Genus'] or r['ID'] for r in read('languages.csv')}
    v = defaultdict(dict)
    for r in read('values.csv'):
        v[r['Parameter_ID']][r['Language_ID']] = code.get(r['Code_ID'])
    for order in ('Genitive-Noun', 'Noun-Genitive'):
        for affix in ('Possessive prefixes', 'Possessive suffixes'):
            ls = [l for l in v['57A'] if v['57A'][l] == affix and v['86A'].get(l) == order]
            print(f'{order}, {affix.lower()}: {len(ls)} languages, {len({genus[l] for l in ls})} genera')


if __name__ == '__main__' and len(sys.argv) == 1:
    summary()
if __name__ == '__main__' and sys.argv[1:2] == ['wals']:
    wals(sys.argv[2])
