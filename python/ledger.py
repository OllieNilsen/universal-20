"""What does each Norwegian condition do? For every bad sentence, the smallest sets of conditions that exclude it (typed_clauses.py).

The single word half of One step is built into typed_clauses.py, so "the types" includes it here. plain.py tests the two halves separately.
python3 ledger.py"""
from multiprocessing import Pool

import typed_clauses
from judgements import D, DISCUSSED, GAPS, NEW, PREDICTED

ALL = D + NEW + GAPS + PREDICTED + DISCUSSED


def job(x):
    name, good, words = x
    return name, good, typed_clauses.derivable(words) if good else typed_clauses.excluded_by(words)


def ledger():
    """(wrong, excluded by the types and the frame, {condition: the sentences that only it excludes, or that need it together with others})"""
    with Pool() as pool:
        done = pool.map(job, ALL, 1)
    bad = {n: e for n, good, e in done if not good}
    return ([n for n, good, e in done if not e], [n for n, e in bad.items() if e == [()]],
            {c: [n for n, e in bad.items() if e and all(c in s for s in e)] for c in typed_clauses.CONDITIONS})


if __name__ == '__main__':
    wrong, types, by = ledger()
    print(f'{len(ALL)} sentences, {sum(not g for _, g, _ in ALL)} bad; wrong: {wrong}')
    print(f'{len(types)} are excluded by the types and the verb-second frame:', types)
    for c, names in by.items():
        print(f'{c:10} is needed for {len(names)}: {", ".join(names)}')
