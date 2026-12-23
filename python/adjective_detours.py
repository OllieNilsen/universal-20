"""Which assumptions leave exactly Cinque's 14 orders, and what does a cost on detouring the adjective buy?"""
from itertools import combinations

import numpy as np
from costs import rank
from derivations import all_derivations, for_web
from rivals import EXTRA, move, noun, no

CINQUE = move(False, noun, no)
DER = all_derivations()
FORMS = {o: {w: (f, x) for w, f, x, _ in s} for o, s in DER.items()}
key = {o: {(w, f if f != 'basic, hosts' else 'hosts ' + ''.join(sorted(b for t, _ in x for b, n in t if b in 'au')))
           for w, (f, x) in d.items()} for o, d in FORMS.items()}


def features(o):
    d = {w: f for w, (f, _) in FORMS[o].items()}
    lift = [f == 'lifted' for f in d.values()]
    skip = d['A'] == 'detoured' and 'hosts' not in d['Num'] and d['Num'] != 'detoured'
    return {'mixing': 0 < sum(lift) < 3, 'lifted A': d['A'] == 'lifted', 'detour': 'detoured' in d.values(),
            'detoured A': d['A'] == 'detoured', 'detoured Num': d['Num'] == 'detoured',
            'A not basic': d['A'] != 'basic', 'A passes a pronounced Num': skip}


def fit(rows, used):
    f = np.array([r['frequency'] for r in rows])
    a = np.array([[1] + [features(r['order'])[c] for c in used] for r in rows], float)
    def solve(a, f):
        b = np.zeros(a.shape[1]); b[0] = np.log(f.mean())
        for _ in range(60):
            m = np.exp(np.clip(a @ b, -20, 20))
            b = b + np.linalg.lstsq(a.T @ (a * m[:, None]), a.T @ (f - m), rcond=None)[0]
        return b
    b = solve(a, f); m = np.exp(a @ b)
    out = np.array([np.exp(a[i] @ solve(np.delete(a, i, 0), np.delete(f, i))) for i in range(len(f))])
    c = lambda x: np.corrcoef(rank(x), rank(f))[0, 1]
    return b[1:], c(m), c(out), 2 * np.sum(f * np.log(f / m) - (f - m)), m


if __name__ == '__main__':
    kinds = sorted(set().union(*key.values()) - {('A', 'basic'), ('Num', 'basic'), ('Dem', 'basic')})
    print('Word forms that can be dropped, one at a time:')
    for k in kinds:
        left = {o for o in DER if k not in key[o]}
        print(f"  {k[0]} {k[1]:10s} -> {len(left)}{'  = the 14' if left == CINQUE else ''}   loses {sorted(set(DER) - left)}")
    left = {o for o in DER if not features(o)['A passes a pronounced Num']}
    print('Condition "a waiting word may not pass a pronounced modifier":', len(left), left == CINQUE)
    rows = [r for r in for_web() if 'costs' in r]
    sets = [('mixing', 'lifted A', 'detour'), ('mixing', 'lifted A', 'detour', 'detoured A'),
            ('mixing', 'A not basic'), ('mixing', 'A not basic', 'detour'), ('mixing', 'A not basic', 'detoured Num'),
            ('mixing', 'lifted A', 'detour', 'A passes a pronounced Num')]
    for name, rr in (('16', rows), ('14', [r for r in rows if r['order'] in CINQUE])):
        print(f'\nOver {name} orders: fit, each order predicted from the rest, misfit')
        for u in sets:
            if name == '14' and 'A passes a pronounced Num' in u:
                continue
            w, rho, loo, dev, m = fit(rr, u)
            print(f"  {rho:.2f} {loo:5.2f} {dev:5.1f}  " + ', '.join(f'{n} x{np.exp(x):.2f}' for n, x in zip(u, w)))
            if name == '16':
                print('        ' + ', '.join(f"{r['order']}: predicted {p:.1f}, real {r['frequency']}" for r, p in zip(rr, m) if r['order'] in EXTRA))

    base = features
    det = [o for o in DER if base(o)['detour']]
    used, devs = ('mixing', 'lifted A', 'detour', 'detoured A'), []
    real = fit(rows, used)[3]
    for c in combinations(det, sum(base(o)['detoured A'] for o in det)):
        features = lambda o: {**base(o), 'detoured A': o in c}
        devs.append(fit(rows, used)[3])
    print(f'\nSeparate cost for detoured A: {sum(d <= real + 1e-9 for d in devs)} of {len(devs)} random splits do at least as well')
