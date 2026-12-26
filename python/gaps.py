"""Research for the revision of the first paper: what was not yet tested in the system without words that wait. See ARROWS.md, finding 60.

CLITICS     a clitic asks for a phrase that lacks it. After an infinitive or an imperative, the verb asks for a phrase that lacks the verb (finding 58), and the clitics pass this on.
            A weak pronoun lacks something, and the verb asks for it. A verb wants its two pronouns in one order in every context.  first: wanted first, so it is the inner one
  lu        Corsican l- is asked for by the dative. The two then ask for one phrase that lacks both
  se        inherent se is not an argument but takes a phrase and gives one. Before the verb it may pass on the dative (never, may, must). After the verb it does not
VERBS       with two arguments, and with an adverb, in Dutch and German clusters (dutch.py)
HUNGARIAN   an object, and a subject between the infinitives (fronted_verbs.py)
NORWEGIAN   focus particles and particle phrases (next_word.py)

python3 gaps.py"""
from itertools import permutations, product

import clitic_orders
import corsican
import dutch
import fronted_verbs
import keeping
import me_se
import next_word
import strict_waiting
from strict_waiting import choices, strict

F, I = ('y', 'finite'), ('y', 'infinitive')                                             # what a verb gives before and after its clitics
P = lambda case: ('x', case)                                                            # a pronoun that is asked for
LU = ('x', 'lu')
no_verb = lambda t: ('v', t)
show = lambda found: sorted(' '.join(map(str, o)) for o in found)


def derived(types, goals):
    """All orders of the words that some choice of types gives."""
    return {o for o in permutations(types) if any(strict(c, g) for g in goals for c in choices([types[w] for w in o], g))}


# ---- clitics

def pronouns(first, last, after, weak=False, lu=False, x=False, before=True):
    """The types of a verb with two pronouns. after: may the verb come first? weak: the verb can ask for its pronouns. lu: the accusative has the form lu."""
    both = lambda r: (first, (last, r))
    hosts = [F] * before + [I] * after
    t = {'V': [both(r) for r in hosts], first: [], last: []}
    for r in hosts:
        t[first].append((both(r), (last, r)))
        t[last].append(((last, r), r))
    if after:
        rest = [I, (last, I)]
        t['V'] += [(no_verb(r), r) for r in rest]
        t[first] += [no_verb((last, I)), (no_verb(both(I)), no_verb((last, I)))]
        t[last] += [(no_verb((last, I)), no_verb(I))]
        if weak:
            t['V'].append((P(first), (P(last), I)))
            t[first].append(P(first))
            t[last].append(P(last))
    if lu:
        t['A'].append(LU)
        t['D'] += [(LU, (both(r), r)) for r in hosts] + [(LU, no_verb(I))] * after
    if x:                                                                               # X takes a phrase, whatever it lacks. After the verb it can also be the last word
        lacks = [r for h in hosts for r in (h, (last, h), both(h))]
        t['X'] = [(r, r) for r in lacks]
        if after:
            t['X'] += [(no_verb(r), no_verb(r)) for r in lacks] + [no_verb(both(I))]
    return t


def variety(name, clitics, data):
    """The settings that derive every order reported."""
    fits = []
    lu = any(r[0] == name for r in corsican.DATA)
    if name == 'Sartè':                                                                 # nn u, with the l- of lu (Savoia and Manzini, p. 391), is one word, as in corsican.py
        data = [o.replace('X ', '') for o in data]
    for (first, last), weak in product((clitics, clitics[::-1]), (False, True)):
        good = all(tuple(o.split()) in derived(pronouns(first, last, True, weak, lu, 'X' in o), (F, I)) for o in data)
        if good:
            fits.append((first + last, weak))
    return fits


def corsican_patterns():
    """The patterns of Savoia and Manzini by context and form that are not derived. After negation the verb is finite, so the order there has nothing to do with the verb."""
    bad = []
    for v, last, context, form, order, where in corsican.DATA:
        first = 'D' if last == 'A' else 'A'
        finite = context in corsican.FINITE or order[-1] == 'V'
        t = pronouns(first, last, not finite, lu=form != 'u')
        if tuple(order.split()) not in derived(t, (F, I)):
            bad.append((v, context, form, order))
    return bad


def se(passes, person=True):
    """Orders of se, a dative and a verb. person: can se pass on this dative before the verb?"""
    lack = lambda r: ('D', r)
    t = {'V': [lack(F), (no_verb(I), I)], 'D': [(lack(F), F), no_verb(I)], 'S': []}
    if passes != 'must':
        t['S'] += [(F, F), (no_verb(I), no_verb(I))]
    if passes != 'never':
        t['S'].append((lack(F), lack(F)))
    return derived(t, (F, I))


def se_settings():
    out = {}
    for key, (good, bad, _) in me_se.DATA.items():
        out[key] = [p for p in ('never', 'may', 'must') if good <= set(show(se(p))) and not bad & set(show(se(p)))]
    return out


# ---- verb clusters

def cluster(n, order, adverb=False, complete=False):
    """All orders with verbs 1 ... n and the arguments in order, the first of them wanted first. adverb: X is above the whole cluster, and passes on what it lacks.
    complete: can the clause wait? If it cannot, it lacks something as well, like the smaller phrases."""
    X, lex = dutch.lexica(n, order)
    arguments, r = {}, X[1]
    lacks = [r]
    for a in order:
        arguments[a] = [(r, r[1])]
        r = r[1]
        lacks.append(r)
    verbs = list(lex)
    words = {**arguments, **{i: list(dict.fromkeys(l[i - 1] for l in verbs)) for i in range(1, n + 1)}}
    if adverb:
        words['X'] = [(r, r) for r in lacks]
    if not complete:
        lack = lambda t: ('z', 'v1') if t == 'v1' else t if isinstance(t, str) else tuple(map(lack, t))
        words = {w: [lack(t) for t in ts] for w, ts in words.items()}
    return derived(words, ('v1' if complete else ('z', 'v1'),))


def final_over_final(n):
    """Orders of 1 > ... > n if no phrase is complete, and a word that asks for what is below it cannot then ask for what is above it."""
    X, lex = dutch.lexica(n, None)
    lack = lambda t: ('z', t) if isinstance(t, str) else tuple(map(lack, t))
    out = set()
    for types in lex:
        if any(t[0] == X[i + 1] and t[1] != X[i] for i, t in enumerate(types[:-1], 1)):
            continue
        words = [lack(t) for t in types]
        out |= {o for o in permutations(range(1, n + 1)) if strict(tuple(words[w - 1] for w in o), ('z', 'v1'))}
    return out


# ---- Hungarian

def with_object(clause, n=5):
    """The lowest verb wants an object. It is passed on, and the finite verb asks for it at the end. The object lacks something."""
    E = ('x', 'object')
    old = {fronted_verbs.L(i): (E, ('z', f'l{i}')) for i in range(1, n + 1)}
    swap = lambda t: old[t] if t in old else t if isinstance(t, str) else (swap(t[0]), swap(t[1]))
    t = {w: [swap(x) for x in types] for w, types in fronted_verbs.lexicon(n, True, clause).items()}
    t['O'] = [E]
    return orders_of(t, ('z', 'l1'), clause)


def with_subject(clause='nonneutral', n=5):
    """The subject takes a phrase and gives one that has a subject. The verbs above it hand this on."""
    L, S = fronted_verbs.L, lambda i: ('z', f's{i}')
    t = fronted_verbs.lexicon(n, True, clause)
    for i in range(1, n):
        t[i] = t[i] + [(S(i + 1), S(i))]
    t['S'] = [(L(i), S(i)) for i in range(2, n + 1)]
    return orders_of(t, S(1), clause)


def with_place(clause, n=5):
    """A phrase like 'in the room' instead of the prefix. It asks for its own verb, but not for the verbs above it."""
    t = fronted_verbs.lexicon(n, True, clause)
    own = [t for i in range(1, n) for t in ((fronted_verbs.L(i + 1), fronted_verbs.L(i)),)]
    t[n] = [x for x in t[n] if not (x[0] == own[n - 2] and x[1][0] in own)]
    return orders_of(t, fronted_verbs.L(1), clause)


def orders_of(t, goal, clause):
    found = {o for o in permutations(t) if any(strict(c, goal) for c in choices([t[w] for w in o], goal))}
    return {o for o in found if clause == 'nonneutral' or o[0] != 1}


# ---- Norwegian

def norwegian(words):
    """next_word.py with a focus particle f and a particle phrase P. The particle is an adverb, or takes the clause that begins with the finite verb. Adverbs can precede only this."""
    embedded = words[0] == 'C'
    verb = min(w for w in words if w[0] == 'v')
    if not embedded:                                                                    # the clause without its topic. A subject that is the topic is there directly after the verb
        words = [w for x in words[1:] for w in ([x, 'Sw'] if x == verb and words[0] == 'S' else [x])]
    else:
        words = words[1:]
    plain = [w for w in words if w[0] not in 'fP']
    focus = next((w for w in words if w[0] == 'f'), None)
    if not embedded and any(w[0] not in 'af' for w in words[:words.index(verb)]):
        return False
    as_adverb = {focus: 'a' + focus[1:]} if focus else {}
    types, goals = next_word.lexicon([as_adverb.get(w, w) for w in words if w != 'P'], embedded)
    goals = [goals] if embedded else goals
    types.update({f: types[a] for f, a in as_adverb.items()})
    if 'P' in words:                                                                    # the main verb wants its objects first, and then the phrase
        PP = ('x', 'pp')
        def add(t):
            return (t[0], add(t[1])) if t[0] in next_word.CASE.values() or strict_waiting.marked(t[0]) else (PP, t)
        types['v9'] = [add(t) for t in types['v9']]
        types['P'] = [PP]
    if focus and not embedded and words[0] != verb:
        level, end = int(focus[1:]), 'under ' + focus
        inner, _ = next_word.lexicon([w for w in plain if w[0] != 'a' or int(w[1:]) > level], False)
        rename = lambda t: end if t == verb else tuple(map(rename, t)) if isinstance(t, tuple) else t.replace(verb + ' ', end + ' ') if isinstance(t, str) else t
        for w, ts in inner.items():
            types[w] = [rename(t) for t in ts]
        before = lambda i: ('y', f'before {i}')
        above = sorted((int(w[1:]) for w in plain if w[0] == 'a' and int(w[1:]) < level), reverse=True)
        types[focus] = [(rename(g[1]), before(level)) for g in goals]                    # the clause itself, not one that has to be taken
        for i in above:
            types[f'a{i}'] = [(before(j), before(i)) for j in [level, *above] if j > i]
        goals = [before(i) for i in [level, *above]]
    both = strict_waiting.without_marks({**types, 'goal': goals})
    return strict_waiting.without_marks_derives(words, both, both['goal'])


def norwegian_data():
    """The judgements with a focus particle or a particle phrase, but without a fronted verb or object."""
    return [(n, bool(g), w) for part in keeping.SETS.values() for n, g, w in part
            if w[0][0] not in 'vO' and not any(z[0] in 'GU' for z in w)]


if __name__ == '__main__':
    for weak in (False, True):
        print('The verb wants D, then A.', 'Weak or clitic:' if weak else 'Clitics:', show(derived(pronouns('D', 'A', True, weak), (F, I))))
    print('With lu, finite verb:', show(derived(pronouns('D', 'A', False, lu=True), (F,))))
    fits = {name: variety(name, c, data) for name, c, data, _ in clitic_orders.DATA if 'S' not in c}
    print(len(fits), 'varieties with D and A; not derived:', [n for n, f in fits.items() if not f], '| weak pronouns needed:', [n for n, f in fits.items() if f and all(w for _, w in f)])
    print('Corsican,', len(corsican.DATA), 'patterns; not derived:', corsican_patterns())
    print('se:', {p: show(se(p)) for p in ('never', 'may', 'must')})
    print('   settings', se_settings())
    print('Two verbs, V2 with two arguments:', show(cluster(2, ('a2', 'b2', 'a1'))))
    print('   both with two:', show(cluster(2, ('a2', 'b2', 'a1', 'b1'))))
    print('   an adverb above:', show(cluster(2, ('a2', 'a1'), adverb=True)), '| and if the clause can wait, also', show(cluster(2, ('a2', 'a1'), adverb=True, complete=True) - cluster(2, ('a2', 'a1'), adverb=True)), '| an adverb of V2 that it wants, like an argument:', show(cluster(2, ('a2', 'm2', 'a1')) | cluster(2, ('m2', 'a2', 'a1'))))
    for n in (3, 4):
        print('Final-over-Final,', n, show(final_over_final(n)))
    for clause in ('nonneutral', 'neutral', 'focus'):
        print('Hungarian, object,', clause, show(with_object(clause)))
    for clause in ('nonneutral', 'neutral', 'focus'):
        print('Hungarian, in the room,', clause, show(with_place(clause)))
    print('Hungarian, subject:', show(with_subject()))
    rows = norwegian_data()
    print('Norwegian:', len(rows), 'judgements, wrong:', [(n, '*' * (not g) + ' '.join(w)) for n, g, w in rows if norwegian(w) != g])
    print('   with f or P:', [(n, '*' * (not g) + ' '.join(w)) for n, g, w in rows if any(z[0] in 'fP' for z in w)])
