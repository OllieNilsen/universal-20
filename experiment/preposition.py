"""Materials for a test of whether prepositions stop manners but not individuals (ABAR.md, section 13; PREPOSITION.md).
python3 preposition.py          writes lists.csv (four lists, each speaker sees one)
python3 preposition.py power    how often a true effect of a given size would be found"""
import csv, random, statistics, sys
# verb phrase before 'at', preposition, embedded clause without object, noun (plural), manner as answer, individuals as answer
ITEMS = [
    ('håper du', 'på', 'de behandler', 'gjestene', 'gjester', 'høflig', 'De fra Bergen'),
    ('er du sikker', 'på', 'de behandler', 'hundene', 'hunder', 'snilt', 'De minste'),
    ('ble dere enige', 'om', 'dere skulle formulere', 'brevene', 'brev', 'høflig', 'De til naboene'),
    ('er du redd', 'for', 'de behandler', 'pasientene', 'pasienter', 'dårlig', 'De eldste'),
    ('drømte du', 'om', 'sjefen behandlet', 'kundene', 'kunder', 'frekt', 'De fra Oslo'),
    ('er du glad', 'for', 'de behandlet', 'kattene', 'katter', 'forsiktig', 'De yngste'),
    ('er du stolt', 'av', 'barna behandlet', 'naboene', 'naboer', 'vennlig', 'De i første etasje'),
    ('håper du', 'på', 'de pakker', 'glassene', 'glass', 'forsiktig', 'De fra bestemor'),
]
FILLERS = [  # what one expects, question and answer
    ('good', 'Hvordan tror du at de behandlet gjestene? – Høflig.'), ('good', 'Hvilke bøker sa du at hun hadde lest? – De nye.'),
    ('good', 'Når tror du at toget kommer? – Klokka fem.'), ('good', 'Hvem håper du at de velger? – Kari.'),
    ('bad', 'Hvilke gjester gikk du fordi de behandlet dårlig? – De fra Bergen.'), ('bad', 'Hvordan gikk du fordi de behandlet gjestene? – Dårlig.'),
    ('bad', 'Hvem tror du at kommer ikke han? – Per.'), ('bad', 'Hvilke bøker sa du at hun hadde lest dem ikke? – De nye.'),
]
CELLS = [(wh, p) for wh in ('manner', 'individual') for p in (False, True)]


def question(item, wh, p):
    verb, prep, clause, the, plural, manner, which = item
    at = f'{prep} at' if p else 'at'
    return f'Hvordan {verb} {at} {clause} {the}? – {manner.capitalize()}.' if wh == 'manner' else f'Hvilke {plural} {verb} {at} {clause} {manner}? – {which}.'


def statement(item, p):
    verb, prep, clause, the, _, manner, _ = item
    *v, subject = verb.split() if verb.split()[-1] in ('du', 'dere') else (verb.split()[0], *verb.split()[2:], verb.split()[1])
    return f"{'Jeg' if subject == 'du' else 'Vi'} {' '.join(v)} {prep + ' at' if p else 'at'} {clause.replace('dere', 'vi')} {the} {manner}."


def lists():
    rows = []
    for l in range(4):
        rng = random.Random(l)
        trials = [(f'item{i + 1}', *CELLS[(i + l) % 4], question(x, *CELLS[(i + l) % 4])) for i, x in enumerate(ITEMS)] + [('filler', kind, '', q) for kind, q in FILLERS]
        while True:                                                       # no two test items in the same condition in a row
            rng.shuffle(trials)
            if all(a[0] == 'filler' or a[1:3] != b[1:3] for a, b in zip(trials, trials[1:])): break
        rows += [(l + 1, n + 1, 'question', *t) for n, t in enumerate(trials)]
        rows += [(l + 1, len(trials) + i + 1, 'statement', f'item{i + 1}', '', p, statement(x, p)) for i, x in enumerate(ITEMS) for p in [(i + l) % 2 == 0]]
    return rows


def power(effect, speakers, runs=1500):
    """How often the interaction is found (|t| > 2.04, over speakers). Assumes noise of 1.4 points, and speakers and items that differ by 0.6 in the effect."""
    found = 0
    for r in range(runs):
        rng = random.Random(r); by_item = [rng.gauss(0, .6) for _ in ITEMS]; d = []
        for s in range(speakers):
            mine, total = effect + rng.gauss(0, .6), 0
            for i in range(8):
                wh, p = CELLS[(i + s) % 4]
                total += (1 if (wh == 'manner') != p else -1) * rng.gauss(0, 1.4) / 2 - (((mine + by_item[i]) / 2) if (wh == 'manner' and p) else 0)
            d.append(total)
        found += abs(statistics.mean(d) / (statistics.stdev(d) / speakers ** .5)) > 2.04
    return found / runs


if __name__ == '__main__':
    if 'power' in sys.argv:
        for e in (0, 1, 1.5, 2): print(e, {n: round(power(e, n), 2) for n in (16, 24, 32, 48)})
    else:
        with open(__file__.replace('preposition.py', 'lists.csv'), 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows([('list', 'place', 'part', 'item', 'wh', 'preposition', 'text')] + lists())
        for x in ITEMS:
            for c in CELLS: print(question(x, *c))
            print(statement(x, False), '|', statement(x, True), '\n')
