"""Finding 72. Long passives, clitic climbing, scrambling and crossed control.

Finding 70 said that a verb like try passes on that its infinitive lacks an object, and that this gives the long passive. So do verbs with long passives
let clitics climb? TABLE is table 1 in Wurmbrand (2015), Restructuring cross-linguistically, on 24 languages: whether they have long object movement, and
clitic climbing or scrambling out of infinitives without tense (T) or with future (F) too.

A verb can pass on that one of these is lacking:
o   an argument of the verb's own. The passive and reflexives ask for it
w   a phrase that is lacking in some other way (findings 64 to 68)
e   a clitic (finding 55)

python3 long_passives.py"""
from itertools import chain, combinations

from meanings import meanings
from reciprocals import W
from voice import P, PASS, R, SOME, control, plain, read, show, trans

TABLE = {   # language: (long object movement, clitic climbing or scrambling)
    'Norwegian': (True, ''),
    'Brazilian Portuguese': (False, ''), 'English': (False, ''), 'French': (False, ''),
    'European Portuguese': (True, 'T'), 'Italian': (True, 'T'), 'Spanish': (True, 'T'), 'Takibakha Bunun': (True, 'T'), '?Acehnese': (True, 'T'),
    'Romanian (SE)': (False, 'T'),
    'Chamorro': (True, 'TF'), 'German': (True, 'TF'), 'Isbukun Bunun': (True, 'TF'), 'Kannada': (True, 'TF'), 'Mayrinax Atayal': (True, 'TF'), 'Japanese': (True, 'TF'),
    'Czech (SE)': (False, 'TF'), 'Dutch': (False, 'TF'), 'Mandarin': (False, 'TF'), 'Polish': (False, 'TF'), 'Tagalog': (False, 'TF'), 'Korean': (False, 'TF'),
    'Serbo-Croatian (SE)': (False, 'TF'), 'Slovenian (SE)': (False, 'TF'),
}


def counts():
    """(long object movement, any climbing or scrambling): how many languages"""
    out = {}
    for lom, cc in TABLE.values():
        out[lom, cc != ''] = out.get((lom, cc != ''), 0) + 1
    return out


# ---- what a verb passes on
LACKS = {c: W(c, P) for c in 'owe'}
TRY = lambda r: lambda o: lambda s: ('try', s, r(o)(s))
READ = lambda o: lambda s: ('read', s, o)
FRONT = lambda c: [(W(LACKS[c], P), lambda r: r({'w': 'book', 'e': 'it'}[c]))]        # a phrase that asks for a phrase that lacks it


def effects(passed):
    """What there is in a language where try passes on these, and nothing else. The infinitive can lack any of them"""
    tries = [(W(LACKS[c], LACKS[c]), TRY) for c in passed]
    reads = [(LACKS[c], READ) for c in 'owe']
    has = lambda first, want: any(want in {show(m('x')) for m in meanings([f, t, r], P)} for f in first for t in tries for r in reads)
    out = set()
    if has([(W(R, P), PASS[2])], 'try(someone, read(someone, x))'):
        out.add('long passive')
    if has(FRONT('w'), 'try(x, read(x, book))'):
        out.add('scrambling')
    if has(FRONT('e'), 'try(x, read(x, it))'):
        out.add('clitic climbing')
    return out


# ---- the passive on one verb or the other
FORWARD = (P, P, lambda p: lambda s: ('try', s, p(s)))
PASSES_ON = control('try')
V = trans('salvage')
SOMEONE, SUBJECT = ('try', SOME, ('salvage', SOME, 'x')), ('try', 'x', ('salvage', SOME, 'x'))
ORDERS = {  # string: (morphemes, whether someone tries is derived, whether the subject tries is derived)
    'reparieren versucht wurde: V try PASS (German)': ([V, 'try', PASS], True, False),
    'försöka bärga-s: try V-PASS (Swedish)': (['try', V, PASS], True, True),
    'försöka bli bärgad: try PASS V (Swedish)': (['try', PASS, V], False, True),
    'PASS-try PASS-V (Chamorro, Indonesian)': ([PASS, 'try', PASS, V], False, False),
    'V-PASS-try-PASS (Japanese)': ([V, PASS, 'try', PASS], False, False),
}


def readings(words):
    return set().union(*[read([t if w == 'try' else w for w in words], P, [plain]) for t in (FORWARD, PASSES_ON)])


def failures():
    wrong = []
    if len(TABLE) != 24 or counts() != {(True, False): 1, (False, False): 3, (True, True): 11, (False, True): 9}:
        wrong.append(('table', len(TABLE), counts()))
    name = {'o': 'long passive', 'w': 'scrambling', 'e': 'clitic climbing'}
    wrong += [(p, effects(p)) for p in subsets() if effects(p) != {name[c] for c in p}]
    for s, (words, someone, subject) in ORDERS.items():
        if readings(words) != {m for m, yes in ((SOMEONE, someone), (SUBJECT, subject)) if yes}:
            wrong.append((s, readings(words)))
    return wrong


def subsets():
    return [''.join(c) for c in chain(*[combinations('owe', n) for n in range(4)])]


if __name__ == '__main__':
    for (lom, cc), n in counts().items():
        print(f'long passive {"yes" if lom else "no":4} climbing or scrambling {"yes" if cc else "no":4} {n} languages')
    for p in subsets():
        print(f'passes on {p or "nothing":8}', ', '.join(sorted(effects(p))) or 'none')
    for s, (words, *_rest) in ORDERS.items():
        print(f'{s:50}', *map(show, readings(words)) or ['none'])
    print('wrong:', failures())
