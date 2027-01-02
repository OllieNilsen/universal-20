"""python3 -m unittest -v    (about a minute, on all processors)"""
import io
import os
import unittest
from contextlib import redirect_stdout

import numpy as np
from collections import Counter
from itertools import combinations, permutations, product
from multiprocessing import Pool

import adjective_detours
import appendix
import arrows
import arrows_clusters
import arrows_rules
import directions
import discontinuous
import scattered
import flip
import application
import clauses
import climbing
import clitic_orders
import coding
import corsican
import crossing
import deficiency
import holmberg
import hungarian
import dutch
import equivalence
import formal_checks
import fronted
import heads
import holmberg_at_once
import memory
import next_word
import no_213
import own_domain
import taken
import two_stacks
import who_lacks
import zones
import heights
import incremental
import incremental_norwegian
import alternations
import at_once
import base_orders
import boxes
import brackets
import complete
import finite
import first_look
import counting_groups
import cut
import demonstratives
import displacement
import ak_raising
import raising_levels
import raising_parts
import raising_time
import one_level
import icelandic
import choice
import names
import derived_subjects
import domains
import individuation
import keeping
import lambek
import levels
import ledger
import lifting
import one_rule_clauses
import one_rule_costs
import one_rule_web
import open_lifting
from open_lifting import avoids_213
import pairs
import parts_and_time
import one_theorem
import empirical_examples
import fronted_verbs
import gaps
import antecedents
import bound
import irreflexive
import voice
import long_passives
import embedding
import object_levels
import leaving
import scope_islands
import icelandic_orders
import icelandic_scope
import one_type
import verb_first
import try_first
import ingenting
import own_time
import subjunctives
import lacking
import meanings
import reciprocals
import reflexives
import strict_waiting
import taken_only
import topics
import plain
import typed_clauses
import waiting
import waiting_tests
import weak_pronouns
import words
import words_romance
import participles
import polarity
import pronouns
import pieces
import right_rule
import proofs_and_parts
import shared_in_symbols
import shared_last
import shared_parts
import romance
import power
import me_se
import movement
import nanosyntax
import narrowing
import no_lowering
import nominal_order
import objects
import objects_and_adverbs
import precedence
import raising
import razor
import rivals
import simple
import stops
import systems
import williams_cat
import which_and_how
from costs import NAMES, fit
from derivations import all_derivations, frequencies
from grammar import WORDS, orders
from judgements import D, DISCUSSED, GAPS, NEW, PREDICTED


class NounPhrase(unittest.TestCase):
    def test_sixteen_orders_each_from_one_choice_of_forms(self):
        found = orders()
        self.assertEqual(len(found), 16)
        self.assertTrue(all(len(f) == 1 for f in found.values()))
        self.assertEqual(set(found), set(all_derivations()))
        self.assertEqual(set(found), set(orders(restrict=False)))

    def test_cinque_orders_plus_two(self):
        rank = {w: i for i, w in enumerate(WORDS)}
        def banned(o):   # middle ... highest ... lowest
            p = [rank[w] for w in o.split()]
            return any(p[j] < p[i] < p[k] for i in range(4) for j in range(i + 1, 4) for k in range(j + 1, 4))
        cinque = {o for o in frequencies() if not banned(o)}
        self.assertEqual(len(cinque), 14)
        self.assertEqual(set(orders()) - cinque, {'Num N Dem A', 'N Num Dem A'})
        self.assertLessEqual(cinque, set(orders()))

    def test_plain_pregroups_give_eight(self):
        plain = {o for o, s in all_derivations().items() if not any(f == 'detoured' for _, f, _, _ in s)}
        self.assertEqual(len(plain), 8)
        self.assertEqual(set(lambek.orders()), plain)

    def test_rivals_reach_the_same_sixteen(self):
        got = {name: f() for name, f in rivals.SYSTEMS}
        for name in ('Cinque', 'Abels & Neeleman', 'Medeiros'):
            self.assertEqual(got[name], adjective_detours.CINQUE)
        for name in (' + A alone moves right', ' + the same, but only after the noun'):
            self.assertEqual(got[name], set(orders()))

    def test_waiting_condition_leaves_fourteen(self):
        kept = {o for o in orders() if not adjective_detours.features(o)['A passes a pronounced Num']}
        self.assertEqual(kept, adjective_detours.CINQUE)

    def test_coverage(self):
        f = frequencies()
        self.assertEqual(sum(int(r['languages']) for r in f.values()), 576)
        self.assertEqual(sum(int(f[o]['languages']) for o in orders()), 571)

    def test_one_type_per_modifier(self):
        self.assertEqual(set(lifting.plain()), set(lambek.orders()))
        self.assertEqual(set(lifting.tupled()) - set(orders()), {'Dem A Num N'})
        self.assertEqual(set(lifting.tupled(phrase_first=True)), set(orders()))
        self.assertEqual(set(lifting.tupled(phrase_first=True, first=True)), adjective_detours.CINQUE)

    def test_cheapest_derivations(self):
        found = lifting.cheapest()
        self.assertEqual(set(found), set(orders()))
        for order, steps in found.items():
            words, f = order.split(), stops.features(order)
            self.assertEqual(sum(s[4] for s in steps), words.index('N'))
            self.assertEqual(any(s[1] == 'detoured' for s in steps), f['detour'])
            self.assertFalse(any(n < 0 for s in steps for t, _ in s[2] for _, n in t))    # no left adjoints

    def test_costs(self):
        w, rho, _ = fit(NAMES)
        self.assertEqual([round(x, 2) for x in w], [-0.94, -0.81, -1.71])
        self.assertEqual(round(rho, 2), 0.78)


class Arrows(unittest.TestCase):
    """arrows.py, for the second paper: two structural rules and two arrows instead of lifting, composition and the limit on lifting."""
    def test_noun_phrase(self):
        free = lambda n: {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)}
        for n in (2, 3, 4):
            self.assertEqual(arrows.noun(n), free(n))
        for n in (3, 4, 5, 6):
            self.assertEqual(arrows.reachable(n), free(n))

    def test_variants_of_swap(self):
        """Phrases that swap give the separable orders; a loose result gives all orders."""
        self.assertEqual([len(arrows.reachable(n, True)) for n in (3, 4, 5)], [6, 22, 90])
        self.assertEqual(set(permutations((1, 2, 3, 4))) - arrows.reachable(4, True), {(2, 4, 1, 3), (3, 1, 4, 2)})
        self.assertEqual(len(arrows.reachable(4, result='o')), 24)

    def test_objects(self):
        """The same orders as the grammar of the first paper, for a verb, an object of each kind and one or two adverbs."""
        verb = arrows.VERB
        kinds = {'plain': 'e', 'lifted': arrows.under(verb, 'l0'), 'marked': arrows.under(verb, 'l0', '*')}
        for adverbs in (('X1',), ('X2', 'X1')):
            for kind, t in kinds.items():
                got = arrows.orders({**{x: arrows.step(int(x[1])) for x in adverbs}, 'V': verb, 'O': t}, f'l{len(adverbs)}')
                self.assertEqual(got, systems.orders((*adverbs, 'V', 'O'), 'follow', ('level',), (kind,)), (adverbs, kind))
        for lexicon, good in arrows.CASES.values():
            self.assertEqual(arrows.orders(lexicon, 'l1'), good)

    def test_rules(self):
        """Of all sets of at most two rules, only Regroup and Swap give No 213."""
        good = {p for p in permutations((1, 2, 3, 4)) if open_lifting.avoids_213(p)}
        sets = [c for size in (1, 2) for c in combinations(arrows_rules.RULES, size) if arrows_rules.orders(4, c) == good]
        self.assertEqual(sets, [(('R', 'o', 'o', 'o', 'o'), ('W', 'o', '*'))])

    def test_clusters(self):
        for n in (2, 3, 4):
            got = arrows_clusters.clusters(n)
            self.assertEqual({tuple(w for w in o if w[0] == 'A') for o in got}, {tuple(f'A{i}' for i in range(1, n + 1))})
            self.assertEqual({tuple(int(w[1]) for w in o[n:]) for o in got if all(w[0] == 'A' for w in o[:n])},
                             {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})

    def test_hungarian(self):
        for n in (2, 3, 4, 5):
            for prefix in (True, False):
                for clause in hungarian.CLAUSES:
                    self.assertEqual(arrows_clusters.hungarian_orders(n, prefix, clause), hungarian.chain(n, prefix, clause), (n, prefix, clause))

    def test_incremental(self):
        for n in (2, 3, 4, 5, 6):
            self.assertEqual(incremental.noun(n), {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})
        for kind in incremental.OBJECTS:
            for x in (1, 2):
                paper = systems.orders((*(f'X{i}' for i in range(x, 0, -1)), 'V', 'O'), 'follow', ('level',), (kind,))
                self.assertEqual(incremental.objects(kind, x), paper, (kind, x))
        self.assertIn('V O X1', incremental.objects('plain', 1, everything=True))
        for n in (2, 3, 4):
            self.assertEqual(incremental.clusters(n), arrows_clusters.clusters(n))
        self.assertEqual(len(incremental.clusters(2, order='any')), 9)
        for n in (2, 3, 4, 5):
            for prefix in (True, False):
                self.assertEqual(incremental.hungarian(n, prefix, strict=True), hungarian.chain(n, prefix, 'nonneutral'))

    def test_polarity(self):
        good = {p for p in permutations((1, 2, 3, 4)) if open_lifting.avoids_213(p)}
        self.assertEqual(polarity.noun(4), good)
        self.assertEqual([len(polarity.noun(n, reach=False)) for n in (2, 3, 4, 5)], [2, 4, 8, 16])
        self.assertEqual(polarity.noun(4, negative=''), {(4, 3, 2, 1)})
        for x in (1, 2, 3):
            predicted, weak = polarity.predicted_pronoun(x)
            self.assertEqual(predicted, weak)
        self.assertNotIn('V X O', polarity.objects('plain', negative='lce'))
        self.assertTrue(all(o[0] == 'O' for o in polarity.topics('lifted', ('clause',))))
        self.assertEqual(polarity.topics('marked', ('clause',)), set())
        self.assertEqual([len(polarity.clauses(b)) for b in (False, True)], [14, 11])

    def test_pronouns(self):
        wrong = [w for _, g, w in pronouns.DATA if pronouns.predicted(w) != bool(g)]
        self.assertEqual(len(wrong), 6)
        self.assertEqual([w for w in wrong if w[0] != 'v9'], ['x v9 S Ow Iw a4'.split()])
        derived = {n for n, p, orders, _ in clitic_orders.DATA if len(orders) > 1 and not pronouns.missing(p, orders)}
        self.assertEqual(derived, {'Auvergne (Ambert)', 'Macà', 'Valencian'})

    def test_topics(self):
        self.assertEqual({n for data in topics.SETS.values() for n, _ in topics.wrong(data)}, {'2b+ikke'})
        for bag in ('x v9 S O a2 a4', 'S v9 Ow a2 a4', 'v9 v1 S a4 Ow', 'S v1 a4 v9 O', 'C S a4 v9 Ow', 'v9 Iw v1 S O a4'):
            self.assertEqual(topics.compare(bag)[2:], ([], []), bag)
        good = {words for s, words in topics.SENTENCES if topics.derives(s.split())}
        self.assertIn("Kysset tror jeg ikke at Per har 'a", good)
        self.assertIn("Kysset har jeg 'a ikke på kinnet", good)                             # judged good by Øystein Nilsen, if kissing is contrasted
        self.assertNotIn("Derfor kysset har jeg 'a ikke", good)
        self.assertNotIn("Derfor kysset på kinnet jeg 'a ikke", good)                         # judged ungrammatical by Øystein Nilsen
        self.assertNotIn("Kysset tror jeg 'a at Per ikke har", good)

    def test_icelandic_scope(self):
        self.assertEqual(icelandic_scope.failures(), [])

    def test_icelandic_orders(self):
        self.assertEqual(icelandic_orders.failures(), [])

    def test_one_type(self):
        self.assertEqual(one_type.failures(), [])

    def test_scope_islands(self):
        self.assertEqual(scope_islands.failures(), [])

    def test_leaving(self):
        self.assertEqual(leaving.failures(), [])

    def test_questions_and_topics(self):
        split = lambda s: s.split()
        self.assertTrue(topics.question(split("v9 S Ow a4")) and topics.question(split("v1 S a4 v9 Ow")) and topics.wh_clause(split("S a4 v1 v9")))
        self.assertFalse(topics.question(split("S v9 Ow a4")) or topics.wh_clause(split("v1 S a4 v9")))
        for bag, topic in (('v9 S O a2 a4', 'S'), ('v9 S O a2 a4', 'O'), ('v1 S a4 v9 O', 'O'), ('v9 S I O a4', 'I')):
            self.assertEqual(*topics.verb_first(bag, topic), (bag, topic))
        main, questions = topics.verb_first('v9 S Ow a4', 'S')
        self.assertEqual(questions - main, {('v9', 'a4', 'Ow')})
        for bag in topics.PROJECTIONS:
            self.assertTrue(topics.projection(bag)[2], bag)
        data = [d for x in topics.SETS.values() for d in x]
        self.assertEqual([n for n, _ in topics.wrong(data, topics.ALL - {'second'})], ['128b', '130b', '2b+ikke'])

    def test_keeping(self):
        self.assertEqual({n for data in keeping.SETS.values() for n, _ in keeping.wrong(data)}, {'2b+ikke'})
        different = [bag for bag in keeping.BAGS if keeping.compare(bag)[2:] != ([], [])]
        self.assertEqual(different, ['S f3 a4 v1 v9', 'O a2 f3 v1 S v9'])
        self.assertIn('C S v9 O a4', keeping.compare('C S a4 v9 O', False)[2])
        self.assertEqual(keeping.noun_phrases(()), {'Dem Num A N'})
        self.assertEqual(keeping.noun_phrases((0,)), {'Dem Num A N', 'Dem Num N A', 'Dem N Num A', 'N Dem Num A'})
        names = ('N', 'A', 'Num', 'Dem')
        self.assertEqual(keeping.noun_phrases((0, 1, 2)), {' '.join(names[4 - i] for i in p) for p in permutations(range(1, 5)) if open_lifting.avoids_213(p)})

    def test_levels(self):
        self.assertEqual([bool(levels.collapses(x)) for x in levels.LEXICONS.values()], [False, False, True, True, False, True, False, True])
        self.assertEqual(len(levels.stacks(levels.NOUN, False)), 8)
        self.assertEqual(len(levels.stacks({**levels.NOUN, 'Num2': (('n', 2), ('n', 1))}, False)), 47)
        self.assertTrue(set(permutations(levels.NOUN)) <= levels.stacks(levels.NOUN, True, 3))
        for takes, gives, size in product(range(4), range(4), (2, 3)):                         # a word can use what it takes only if it does not lower
            self.assertEqual(levels.meanings(takes, gives, size=size)[1] > 0, takes <= gives)
        self.assertGreater(levels.meanings(3, 0, closed=True)[1], 0)

    def test_narrowing(self):
        for noun, w in narrowing.models():
            two = w['Num'](noun)
            self.assertTrue(all(f(noun) <= noun for f in w.values()) and narrowing.cumulative(noun) and narrowing.quantized(two))
            self.assertEqual(narrowing.forget(two), noun)                                      # a numeral that lowers has a meaning, but it does not narrow
        names, matters, adds = narrowing.pairs()
        self.assertFalse(matters or any(x == 'Dem' for x, _ in adds))
        self.assertTrue({('A', 'Num'), ('Num', 'A')} <= adds)

    def test_individuation(self):
        for size in range(1, 6):                                                               # from a set alone, only trivial criteria
            where = frozenset(range(size))
            self.assertTrue(all(individuation.trivial(c) for given in (where, frozenset({where})) for c in individuation.recoverable(given, where)))
        for n in (1, 2, 3):                                                                    # lost if there are exactly n things, unless n is one
            for k, (yes, no) in individuation.lost(n).items():
                self.assertEqual(yes == 0, k == n > 1)
                self.assertTrue(yes == 0 or no == 0)
        for s in individuation.back_to_events():
            self.assertEqual('sing1' in s, 'dance1' in s)
        self.assertTrue(all(individuation.only_number(k) and len(individuation.properties(k)) == 2 ** k for k in (3, 4, 5)))

    def test_nominal_order(self):
        self.assertEqual([o for o, why in nominal_order.orders().items() if why is None], [('A', 'Num', 'Dem')])
        self.assertEqual(nominal_order.group_adjectives(), {'heavy together': True, 'tallest two and two tallest': True, 'every property of each thing': False})
        for names in (('N', 'A', 'Num', 'Dem'), ('N', 'A', 'A2', 'Num', 'Dem')):
            n = len(names)
            want = {' '.join(names[n - i] for i in p) for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)}
            swap = {'A': 'A2', 'A2': 'A'} if n == 5 else {}
            self.assertEqual(nominal_order.linear(names), want | {' '.join(swap.get(w, w) for w in s.split()) for s in want})

    def test_no_lowering(self):
        for what, noun, phrase in no_lowering.phrases():
            members = frozenset().union(*phrase)
            self.assertEqual(no_lowering.lowered(phrase), {members, frozenset()})
            self.assertTrue(what == 'demonstrative' or members == noun)
        self.assertGreater(len(no_lowering.lowered(no_lowering.heavy_pairs())), 2)

    def test_counting_groups(self):
        self.assertEqual(counting_groups.overlapping(3, 2, range(6)), {3, 4, 5, 6})
        for k in range(1, 7):
            for n in range(1, k + 1):
                self.assertEqual(bool(counting_groups.functional(n, range(k))), n in (1, k))
        for m, n in ((2, 2), (2, 3), (3, 2), (1, 5)):
            self.assertEqual(counting_groups.times(m, n, range(7)), counting_groups.groups(m * n, range(7)))

    def test_demonstratives(self):
        self.assertTrue(demonstratives.contradictions(demonstratives.small))
        self.assertFalse(demonstratives.contradictions(demonstratives.red))
        self.assertEqual(demonstratives.two_counts(), {1, 2, 3, 4, 5})
        self.assertEqual(demonstratives.same_or_nothing(), {frozenset(), frozenset({'g'})})

    def test_complete(self):
        splits = lambda *a: [sum(complete.split(o, a[0]) for o in complete.nested(*a)), len(complete.nested(*a))]
        self.assertEqual([splits(n, False) for n in (2, 3)], [[1, 3], [8, 12]])                # infinitives form clusters
        self.assertEqual([splits(n, True) for n in (2, 3)], [[0, 2], [0, 4]])                  # finite clauses do not
        self.assertEqual([splits(2, True, c, True) for c in (False, True)], [[1, 5], [0, 4]])  # with an adverb: the condition on crossing is needed
        self.assertEqual(complete.nested(2, False, True, True), complete.nested(2, False, False, True))
        self.assertFalse([o for o in complete.under('argument') if abs(o.index('C') - o.index('V')) > 1])
        self.assertIn(('X', 'think', 'C', 'V'), complete.under('argument'))
        for a in (False, True):                                                                # noun phrases as well: in one piece only if they are arguments
            self.assertTrue(any(map(complete.apart, complete.noun_phrase(False, True, a))))
            self.assertFalse(any(map(complete.apart, complete.noun_phrase(True, True, a))))
        noun = {4: 'l0', **{4 - i: complete.step(i) for i in (1, 2, 3)}}
        self.assertEqual(complete.orders(noun, 'l3'), {p for p in permutations(range(1, 5)) if open_lifting.avoids_213(p)})

    def test_finite(self):
        count = lambda got: (len(got), sum(map(finite.split, got)))
        self.assertEqual([count(finite.sentences(f, a)) for a in (False, True) for f in (False, True)], [(3, 1), (6, 0), (12, 5), (24, 0)])
        self.assertEqual([count(finite.sentences(True, True, r)) for r in ('all', 'climb')], [(43, 19), (30, 6)])
        self.assertTrue(all(finite.climbs((f'l{i}', f'l{j}')) == (i <= j) for i in range(10) for j in range(10)))
        self.assertFalse(any(ok and finite.climbs(('l9', f'l{i}')) for i, ok in finite.needs_lowering().items()))
        for a in (False, True):
            self.assertEqual(finite.with_object(a), complete.noun_phrase(True, True, a))
        dutch = ('A1', 'A2', 'V1', 'V2')                                                       # the counterexample: lost if the infinitive is bigger
        self.assertEqual([dutch in finite.participle(i) for i in ('l0', 'l1')], [True, False])

    def test_domains(self):
        for name, case in domains.CASES.items():
            if len(case[0]) < 7:                                                               # the largest takes three seconds: python3 domains.py
                self.assertTrue(domains.check(*case)[2], name)
        found, expected, _ = domains.nested()
        self.assertEqual(found, expected)
        dutch = ('A1', 'A2', 'V1', 'V2')
        self.assertTrue(all(dutch in domains.cluster(i) for i in ('l0', 'l1', 'l5')))
        self.assertNotIn(dutch, domains.cluster(None, True))

    def test_brackets(self):
        for n in (2, 3, 4):
            self.assertEqual(brackets.noun(n), {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})
        self.assertIn((2, 1, 3), brackets.noun(3, True))                                       # if a word that wants a level can wait
        for name, case in brackets.CASES.items():
            self.assertEqual(brackets.orders(*case), domains.orders(*domains.CASES[name][:2]), name)
        self.assertEqual(brackets.orders(*brackets.NESTED), domains.nested()[0])
        dutch = ('A1', 'A2', 'V1', 'V2')
        self.assertIn(dutch, brackets.cluster(False))
        self.assertTrue(all(brackets.in_one_piece(o, ('A2', 'V2')) for o in brackets.cluster(True)))

    def test_williams_cat(self):
        for n in (3, 4, 5, 6):
            orders = list(permutations(range(1, n + 1)))
            cat = {p for p in orders if williams_cat.in_cat(p)}
            self.assertEqual(cat, {p for p in orders if williams_cat.separable(p)})
            self.assertEqual(len(cat), williams_cat.schroeder(n))
            self.assertEqual(len(orders) - len(cat), williams_cat.EXCLUDED[n])
            self.assertLess({p for p in orders if open_lifting.avoids_213(p)}, cat)

    def test_nanosyntax(self):
        self.assertEqual(nanosyntax.no_aba(), (2541, True))
        self.assertTrue(nanosyntax.aba((0, 1, 0)))
        for lexicon, wrong in ((nanosyntax.FRENCH, [('FOUND', 'past')]), (nanosyntax.FRENCH_TABLE, [])):
            self.assertEqual([key for key, form in nanosyntax.TABLE.items() if nanosyntax.spell_out(
                nanosyntax.CELLS[key[1]], lexicon[key[0]], lexicon['endings']) != [form]], wrong)

    def test_heights(self):
        for name, good, case in heights.BOOK:
            self.assertEqual(heights.proof(*case) is not None, good, name)
        for finite, number in ((True, 40), (False, 10)):
            found, expected = heights.topics(finite, 'N Dem')
            self.assertEqual((len(found), found == expected), (number, True))
        for finite in (True, False):
            rest = heights.orders(heights.two_clauses(finite, 'name', 'd'), 'l5', 2)
            self.assertEqual(any(heights.pieces(o, ('S2', 'V2', 'that') if finite else ('S2', 'V2')) for o in rest), not finite)

    def test_heights_without_topics(self):
        """Without positions, the system is that of brackets.py."""
        def high(t):
            return t if isinstance(t, str) else heights.dia(high(t[1])) if t[0] == '<>' else (high(t[0]), high(t[1]))
        words, goal, most = brackets.CASES['auxiliary, adverb, verb, [Dem A N]']
        words = {w: t for w, t in words.items() if w != 'Aux'}
        self.assertEqual(heights.orders({w: high(t) for w, t in words.items()}, 'l1', most), brackets.orders(words, 'l1', most))

    def test_fronted(self):
        for name, (words, most) in fronted.SETS.items():
            found = fronted.orders(words, 'main', most, fronted.setting((fronted.MAIN,), suppose=fronted.SUPPOSED))
            self.assertEqual(found, fronted.expected(words, most), name)
        for sentence, good, *_ in (*fronted.JUDGED, *fronted.PREDICTED):
            self.assertEqual(fronted.good(sentence), bool(good), sentence)
        self.assertTrue(fronted.good("kysset har jeg ikke 'a", keep=True))
        self.assertTrue(fronted.good("ha vil jeg ikke kysset 'a", suppose=(*fronted.ENTITIES, 'p1')))

    def test_boxes(self):
        for lexicon, goal, most in (*brackets.CASES.values(), brackets.NESTED):
            self.assertEqual(boxes.orders(boxes.translate(lexicon), goal, most), brackets.orders(lexicon, goal, most))
        for finite in (False, True):
            self.assertEqual(boxes.cluster(finite), brackets.cluster(finite))
        split = lambda *a: boxes.split(boxes.cluster(True, *a), ('A2', 'V2'))
        self.assertEqual([split('k', 'k'), split('k', 'k', True), split(), split('k', boxes.box('k'), True), split(boxes.box('k'))], [0, 8, 0, 0, 4])

    def test_base_orders(self):
        cases = (*map(base_orders.projection, (3, 4, 5)), base_orders.ARGUMENT, base_orders.CLUSTER)
        for off, counts in ((None, (5, 14, 42, 6, 12)), ('goals', (6, 24, 120, 6, 12)), ('wait', (6, 22, 90, 6, 12)), ('past', (4, 8, 16, 4, 8)), ('levels', (4, 8, 16, 4, 8)),
                            ('arguments', (5, 14, 42, 5, 10)), ('found', (5, 14, 42, 6, 18)), ('meet', (5, 14, 42, 6, 14))):
            self.assertEqual(tuple(len(base_orders.orders(*c, base_orders.ALL - {off})) for c in cases), counts, off)
        for n in (4, 5):
            waiting = {p for p in permutations(range(1, n + 1)) if base_orders.avoids(p, base_orders.NO_WAIT)}
            self.assertEqual(base_orders.orders(*base_orders.projection(n), base_orders.ALL - {'wait'}), waiting)

    def test_displacement(self):
        free, complete = displacement.MARKED['whatever does not lack a level'], displacement.MARKED['complete phrases']
        for case in displacement.CASES[:4]:
            self.assertEqual(displacement.orders(*case, free), base_orders.orders(*case))
        for case in displacement.CASES[:3]:
            self.assertEqual(displacement.orders(*case, complete), base_orders.orders(*case))
        self.assertEqual(displacement.orders(*base_orders.CLUSTER, free), base_orders.orders(*base_orders.CLUSTER, base_orders.ALL - {'found'}))
        for marked, count in (('nothing', 8), ('everything', 24)):
            self.assertEqual(len(displacement.orders(*base_orders.projection(4), displacement.MARKED[marked])), count)
        self.assertEqual(len(displacement.orders(*base_orders.projection(4), free, True)), 24)
        lexicon, goal, most = brackets.NESTED
        self.assertEqual(displacement.orders(boxes.translate(lexicon), goal, free), boxes.orders(boxes.translate(lexicon), goal, most))

    def test_heads(self):
        for name, case in heads.CASES.items():
            got, before = heads.compare(*case)
            self.assertEqual(got, before, name)
        four = heads.named(base_orders.projection(4)[0])
        for marked, count in (('', 8), ('1', 8), ('3', 14), ('34', 18), ('1234', 24)):
            self.assertEqual(len(heads.orders(four, 'l3', set(marked))), count)
        self.assertTrue(heads.orders(heads.LET, 'l2', {'V'}) < heads.orders(heads.LET, 'l2', {'V'}, more=True))

    def test_taken(self):
        for name, (lexicon, goal, marked) in heads.CASES.items():
            self.assertEqual(taken.orders(lexicon, goal), heads.orders(heads.named(lexicon), goal, marked), name)
        six = {tuple(map(int, o)) for o in taken.orders(*base_orders.projection(6))}
        self.assertEqual(six, {p for p in permutations(range(1, 7)) if open_lifting.avoids_213(p)})
        four = base_orders.projection(4)
        self.assertEqual(taken.orders(*four, remnants=True) - taken.orders(*four), {tuple('3142'), tuple('3241')})
        self.assertNotIn(('V', 'X', 'D'), taken.orders(*base_orders.ARGUMENT, lift=False))

    def test_zones(self):
        for n in (3, 4, 5, 6):
            self.assertEqual(zones.orders(*base_orders.projection(n)), {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})
        for name, (lexicon, goal, _) in heads.CASES.items():
            if not name.endswith(' words'):
                self.assertEqual(zones.orders(lexicon, goal), taken.orders(lexicon, goal), name)
        for case in (*map(base_orders.projection, (3, 4, 5)), base_orders.ARGUMENT, base_orders.CLUSTER):
            self.assertEqual(zones.orders(*case, stack=True), base_orders.orders(*case))
        lexicon, goal, most = brackets.NESTED
        self.assertEqual(zones.orders(boxes.translate(lexicon), goal, stack=True), boxes.orders(boxes.translate(lexicon), goal, most))
        self.assertEqual(len(zones.orders(*base_orders.projection(4), keep_all=True)), 24)

    def test_at_once(self):
        for n in (3, 4, 5):
            lexicon, goal = base_orders.projection(n)
            self.assertEqual(at_once.orders(lexicon, goal), {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})
            for w in range(1, n):
                self.assertEqual(at_once.orders(lexicon, goal, (w,)), at_once.only_first(n, w))
        self.assertEqual(zones.orders(*base_orders.ARGUMENT) - at_once.orders(*base_orders.ARGUMENT), {('V', 'X', 'D')})
        nested = boxes.translate(brackets.NESTED[0])
        self.assertEqual(len(at_once.orders(nested, 'l1')), 125)
        self.assertEqual(at_once.orders(nested, 'l1', ('think', 'v')), zones.orders(nested, 'l1'))
        self.assertIn(tuple('har ikke kysset Marit'.split()), at_once.orders(at_once.CLAUSE, 'l2', ('har',)))

    def test_holmberg_at_once(self):
        h = holmberg_at_once
        found = lambda *a, **k: {''.join(o) for o in h.orders(*a, **k)}
        every = {''.join(p) for p in permutations('OVX')}
        plain, lifted, asked = ({'O': o, 'V': v, 'X': h.X} for o, v in h.TYPES.values())
        self.assertEqual(found(plain, 'l1'), every - {'VXO'})
        self.assertEqual(found(plain, 'l1', ('V',)), every)
        self.assertEqual(found(lifted, 'l1'), {'OVX', 'XOV'})
        self.assertEqual(found(lifted, 'l1', ('V',)), every - {'OXV'})
        self.assertEqual(found(lifted, 'l1', ('O',)), {'OVX', 'XOV', 'OXV'})
        self.assertEqual(found(asked, 'l1', suppose=False), {'VOX', 'XVO'})
        self.assertEqual(found(asked, 'l1', ('V',), suppose=False), {'VOX', 'XVO', 'VXO'})
        self.assertEqual(found(asked, 'l1'), {'VOX', 'XVO', 'OVX', 'XOV'})
        for waiting in ((), ('V',)):
            three = h.orders({'O': h.LIFTED, 'V': h.V, 'X': h.X, 'Y': h.Y, 'Z': h.Z}, 'l3', waiting)
            two = h.orders(h.TWO, 'l2', waiting)
            self.assertTrue(three and two)
            self.assertFalse(h.before_adverb(three, 'XYZ') | h.before_adverb(two, 'XY', 'IO'))

    def test_own_domain(self):
        o, moved = own_domain, ('three', 'Dem', 'N')
        plain = at_once.orders(o.ONE, 'd')
        self.assertEqual(at_once.orders(o.ALONE, 'd'), plain)
        self.assertEqual(at_once.orders(o.ONE, 'd', ('three',)) - plain, {moved})
        self.assertEqual(at_once.orders(o.GIVEN, 'd') - plain, {moved})
        two = at_once.orders(o.TWO, 'd')
        self.assertEqual((len(two), o.split(two)), (10, set()))
        self.assertEqual(at_once.orders(o.TWO, 'd', ('twenty',)), two)
        small = lambda lexicon: {w: t for w, t in lexicon.items() if w != 'Dem'}
        self.assertEqual(at_once.orders(small(o.OPEN), 'n1') - at_once.orders(small(o.TWO), 'n1'), {('three', 'N', 'twenty')})
        self.assertIn(('three', 'N', 'twenty'), at_once.orders(small(o.OUTSIDE), 'n2'))
        self.assertIn(('three', 'Dem', 'N', 'twenty'), at_once.orders(o.OPEN, 'd'))
        self.assertNotIn(('three', 'Dem', 'N', 'twenty'), at_once.orders(o.OUTSIDE, 'd'))
        self.assertEqual(at_once.orders(o.MODIFIERS, 'd'), at_once.orders(o.FOUR, 'd'))

    def test_who_lacks(self):
        w, found = who_lacks, lambda *a: {''.join(o) for o in holmberg_at_once.orders(*a)}
        for suppose in (False, True):
            for kind, still, waits in (('complete', 'OVX OXV VOX XOV XVO', 'OVX OXV VOX VXO XOV XVO'), ('lacking', 'VOX XVO', 'VOX VXO XVO'), ('asking', 'OVX XOV', 'OVX VOX VXO XOV XVO')):
                self.assertEqual(found(w.CLAUSE[kind], 'l1', (), suppose), set(still.split()))
                self.assertEqual(found(w.CLAUSE[kind], 'l1', ('V',), suppose), set(waits.split()))
        for n in (3, 4, 5):
            alone = [holmberg_at_once.orders(w.grammar(k), 'c') for k in product(w.KINDS[1:], repeat=n - 1)]
            self.assertEqual({len(g) for g in alone}, {1})
            self.assertEqual(set().union(*alone), w.side_by_side(n))
            every = {k: holmberg_at_once.orders(w.grammar(k), 'c') for k in product(w.KINDS, repeat=n - 1)}
            self.assertEqual(set().union(*every.values()), {p for p in permutations(range(1, n + 1)) if open_lifting.avoids_213(p)})
            self.assertTrue(all(len(g) > 1 for k, g in every.items() if 'complete' in k))
        self.assertEqual(holmberg_at_once.orders(w.grammar(('lacking', 'lacking', 'complete')), 'c'), {(1, 2, 3, 4), (1, 2, 4, 3), (1, 4, 2, 3), (4, 1, 2, 3)})

    def test_memory(self):
        m = memory
        lexicon, goal = base_orders.projection(3)
        self.assertEqual([m.loads([lexicon[w] for w in o], goal) for o in ((2, 1, 3), (2, 3, 1), (3, 1, 2))], [[3, 1, 0], [3, 2, 0], [2, 2, 0]])
        for n in (3, 4, 5, 6):
            case, every = base_orders.projection(n), set(permutations(range(1, n + 1)))
            self.assertEqual(m.orders(*case, m.one_stack), who_lacks.side_by_side(n))
            for stack in (False, True):
                self.assertEqual(m.orders(*case, m.two, stack=stack), {p for p in every if open_lifting.avoids_213(p)})
            if n < 6:
                self.assertEqual(m.orders(*case, m.two, free=True), every)
        self.assertEqual(m.orders(*base_orders.ARGUMENT, m.two, stack=True), at_once.orders(*base_orders.ARGUMENT))
        cluster, bag = m.orders(*base_orders.CLUSTER, m.two, stack=True), m.orders(*base_orders.CLUSTER, m.two)
        self.assertEqual((len(cluster), len(bag)), (14, 20))
        self.assertTrue({tuple('A1 A2 V1 V2'.split()), tuple('A1 A2 V2 V1'.split()), tuple('V1 A1 A2 V2'.split())} <= cluster)
        turned = {tuple('A2 A1 V1 V2'.split()), tuple('A2 A1 V2 V1'.split())}
        self.assertTrue(turned <= bag and not turned & cluster)

    def six_words(self, first):
        found = [holmberg_at_once.orders(who_lacks.grammar((first, *k)), 'c') for k in product(who_lacks.KINDS[1:], repeat=4)]
        self.assertEqual({len(g) for g in found}, {1})
        end = 0 if first == 'lacking' else -1           # the highest word comes first, or last
        self.assertEqual(set().union(*found), {o for o in who_lacks.side_by_side(6) if o[end] == 1})

    def test_who_lacks_six_lacking(self):
        self.six_words('lacking')

    def test_who_lacks_six_asking(self):
        self.six_words('asking')

    def test_two_stacks(self):
        t = two_stacks
        for name, (lexicon, goal, waiting) in t.CASES.items():
            if name not in ('two verbs with a name each', 'twenty three without a box'):
                self.assertEqual(t.orders(lexicon, goal, waiting), at_once.orders(lexicon, goal, waiting), name)

    def test_two_stacks_order(self):
        t = two_stacks
        for n in (3, 4):
            for kinds in product(who_lacks.KINDS, repeat=n - 1):
                self.assertEqual(t.orders(who_lacks.grammar(kinds), 'c'), holmberg_at_once.orders(who_lacks.grammar(kinds), 'c'), kinds)
        for lexicon in who_lacks.CLAUSE.values():
            for waiting in ((), ('V',)):
                self.assertEqual(t.orders(lexicon, 'l1', waiting), holmberg_at_once.orders(lexicon, 'l1', waiting))
        for name, tidy in (('two verbs with a name each', 10), ('twenty three without a box', 12)):
            lexicon, goal, _ = t.CASES[name]
            before, stacks = at_once.orders(lexicon, goal), t.orders(lexicon, goal)
            self.assertEqual((len(stacks), len(t.orders(lexicon, goal, tidy=True))), (14, tidy))
            self.assertEqual(t.orders(lexicon, goal, tidy=True), stacks & before)
            self.assertEqual(t.orders(lexicon, goal, bag=True, tidy=True), before)

    def test_equivalence(self):
        for kind in ('plain', 'higher', 'box'):                 # compare fails if there is a difference
            strings, derived, light, unordered = equivalence.compare(kind, 3, seed=1)
            self.assertTrue(strings > derived > 0 and light and unordered)
        self.assertTrue(at_once.proves((), equivalence.NESTED, 'a') and two_stacks.derives(equivalence.NESTED, 'a', bag=True, tidy=True))
        self.assertTrue(all(map(equivalence.never_negative, base_orders.projection(4)[0].values())))

    def test_parts_and_time(self):
        """The axioms derive the same as the calculus, and 7 and 8 are both needed."""
        p = parts_and_time
        self.assertTrue(p.usual_axioms(4))
        self.assertEqual([p.only_trees(n) for n in (2, 3, 4)], [(1, True), (3, True), (15, True)])
        strings, found = p.letter(1, seed=1)                                                    # the axioms in symbols. This fails if there is a difference
        self.assertTrue(strings > found > 0)
        strings, derived, domains, stuck = p.compare(3, seed=1)                                 # fails if there is a difference
        self.assertTrue(strings > derived > domains > 0 and stuck)
        for name, x in p.LEXICONS.items():
            self.assertEqual(p.orders(*x), p.orders(*x, derives=p.listener), name)
        for n, no_holes, axioms, without, changed in ((3, 4, 5, 6, 1), (4, 8, 14, 24, 6)):
            words = p.hierarchy(n)
            self.assertEqual((len(p.orders(*words, holes=False)), len(p.orders(*words)), len(p.orders(*words, without=(7,)))), (no_holes, axioms, without))
            self.assertEqual(p.pictures(n), (changed, changed))
        clause = p.LEXICONS['adverb, verb, [Dem A N]']
        self.assertEqual((len(p.orders(*clause)), len(p.orders(*clause, without=(8,)))), (25, 42))

    def test_right_rule(self):
        """What is supposed first costs cut or the orders of a hierarchy. What is supposed last costs neither, but then every word passes on."""
        r = right_rule
        for n, few, many in ((3, 5, 6), (4, 14, 22), (5, 42, 90)):
            found = [r.cut_or_not(n, where) for where in (None, 'last', 'first')]
            self.assertEqual([tuple(map(len, x)) for x in found], [(few, few), (few, few), (few, many)])
            self.assertEqual(found[2][1], set(filter(williams_cat.separable, permutations(range(1, n + 1)))))
        self.assertEqual([r.with_functors(n) for n in (3, 4)], [6, 24])
        self.assertEqual([len(r.lacking(n, where)) for where in ('first', 'last') for n in (3, 4, 5)], [2, 5, 14, 1, 1, 1])
        new = {where: {(name, o) for name, x in r.LEXICONS.items() for o in r.orders(*x, derives=r.prover(where)) ^ r.orders(*x)} for where in ('first', 'last')}
        self.assertEqual(new, {'first': {('a verb in front, word 3 of 4', (3, 1, 4, 2)), ('full object, 2 adverbs', ('V', 'X2', 'O', 'X1'))}, 'last': set()})
        for n, k in ((4, 3), (5, 3)):
            got, want = r.verbs(n, k, 'last')
            self.assertEqual(got, want)
        last, domain = r.prover('last'), (('d', 'l0'), ('a', ('[]', 'd')), ('n', 'a'))
        self.assertTrue(last((*domain, 'n'), 'l0') and not last(('n', *domain), 'l0') and not last(domain, ('n', 'l0')))
        self.assertTrue(r.cuts('first', 'plain', 1.5)[2])                                       # cut is lost
        for kind in ('plain', 'box', 'arrows'):
            tried, functors, lost = r.cuts('last', kind, 1.5)
            self.assertTrue(tried > functors > 0 == lost)
        self.assertEqual([r.clitics(x, 'last') for x in ('it', 'fr')], [([], ['lo voglio non vedere', 'lo me dà', 'lo me ha dato']), ([], ['je le veux voir', 'il le me donne'])])

    def test_proofs_and_parts(self):
        """The structures that satisfy the axioms are the proofs. Axiom 7 in both directions is that nothing has a hole. The shorter axiom needs currying."""
        q = proofs_and_parts
        strings, structures, more = q.one_to_one(2, seed=1)                                     # these three fail if there is a difference
        self.assertTrue(strings > 0 < structures < more)
        every, seven, both = q.connection(1.5, seed=1)
        self.assertTrue(every > seven > both > 0)
        every, several, wrong = q.with_parts(1.5, seed=1)
        self.assertTrue(every > several > wrong > 0)
        self.assertEqual(q.lexicons(), (3246, 253))
        box = lambda t: ('[]', t)                                                               # a domain in the place of a domain, also as the goal, and two words of the same type
        nested = [((box(box('a')),), goal) for goal in ('a', box('a'), box(box('a')))] + [(words, 'a') for words in (
            ('b', ('b', box(box('a')))), (('b', box(box(('c', 'a')))), 'b', 'c'), (box(box('b')), box(box(('b', box(box('a')))))), ('b', 'b', ('b', ('b', 'a'))))]
        self.assertEqual([q.same(*x) for x in nested], [1, 1, 1, 1, 1, 1, 2])
        self.assertEqual([parts_and_time.by_the_letter(*x) for x in nested], [1, 1, 1, 1, 1, 1, 2])
        self.assertEqual([q.directions(n) for n in (3, 4, 5)], [(5, 4), (14, 8), (42, 16)])
        orders = ['OSV', 'OVS', 'SOV', 'SVO', 'VOS']
        self.assertEqual((q.two_arguments(True), q.two_arguments(False)), (orders, [*orders, 'VSO']))
        self.assertEqual(list(q.gaps().values()), [(True, True), (True, True), (True, False), (True, True), (True, False)])
        self.assertFalse(q.taken_again())

    def test_shared_parts(self):
        """Things can share complete parts, on four conditions, and each of them is needed. Without domains, this is AK where a word uses again what it has taken from the store."""
        q = shared_parts
        self.assertEqual((len(q.ROWS), sorted(source.strip('+') for *_, source in q.results())), (136, [
            'AM 103b', 'AM 42a', 'AM 52b', 'D (iia)', 'D (iib)', 'D 30, 40', 'D 34b', 'D 41', 'D 7, 28', 'H 10a', 'MSW p. 11', 'SD 25d', 'SD 7c', 'SU 9a', 'V 17a', 'V 17b', 'V 18a', 'V 25b, SD 12b', 'V 4']))
        self.assertEqual([len(q.results(tuple(c for c in q.ALL if c != off))) for off in q.ALL], [23, 21, 23, 40])
        got = Counter((name[0] == '*', by) for _, name, words, _ in q.ROWS for by, yes in (('shared', q.derives(words)), ('supposed', q.supposed(words))) if yes)
        self.assertEqual(got, {(False, 'shared'): 74, (False, 'supposed'): 14, (True, 'shared'): 15, (True, 'supposed'): 1})
        self.assertTrue(all(q.right(*row) for row in q.OWN) and all(q.derives(words) for _, words in q.OTHER_TYPES))
        first = [(kind, name, q.uncorrected(words), source) for kind, name, words, source in q.ROWS]        # before two types were corrected
        self.assertEqual([len(q.results(rows=[r for r in first if r[3].startswith(plus)])) for plus in ('', '+')], [24, 19])
        self.assertEqual([source for _, _, words, source in q.ROWS if not q.derives(words) and q.to_clauses(words)], ['AM 6', 'AM 7a', 'D 24b, 24c', 'D 24a'])
        copied = Counter(kind for kind, _, words, _ in q.ROWS if q.C in words and q.derives(words) != q.by_words(words))
        self.assertEqual(copied, {'a gap in the subject': 6, 'a gap in an object': 12, 'objects before their verbs': 1})        # none in an adjunct or across the board
        clause = {'who': ['x'], 'C': [q.C], 'see': [('x', 's')]}
        self.assertEqual(parts_and_time.orders(clause, 'r', derives=lambda words, _: q.derives(words)), {('who', 'C', 'see')})
        strings, derived, found, shared, needed, *_ = q.compare(1.5, seed=1)                    # these two fail if there is a difference
        self.assertTrue(strings > derived > needed > 0 and found > shared > 0)
        strings, once, more = q.supposing(1, seed=1)
        self.assertTrue(strings > once > more > 0)
        taken, asked = ('b', ('b', ('a', 'b')), ('b', 'a')), (('b', ('a', 'b')), 'b', ('b', 'a'))
        self.assertEqual([[bool(q.reuse(words, 'b', variant)) for variant in (None, 'never', 'asked')] for words in (taken, asked)], [[True, False, True], [False, False, True]])
        gaps = {name: all(q.nested(y, 1) for y in q.structures(tuple(words), 'r')) for _, name, words, _ in q.ROWS if words[0] == 'x' and q.C in words and q.derives(words)}
        self.assertEqual(Counter((name.count('_') == 1, together) for name, together in gaps.items()), {(True, True): 15, (False, True): 3, (False, False): 63})
        ours = parts_and_time.orders(*parts_and_time.hierarchy(4))
        self.assertEqual(ours - q.marks(), {(3, 4, 1, 2), (4, 3, 1, 2)})
        self.assertEqual((len(q.marks()), len(q.marks(True)), sorted(q.marks(True) - ours)), (12, 16, [(1, 3, 2, 4), (2, 3, 1, 4), (3, 2, 1, 4), (3, 2, 4, 1)]))
        with redirect_stdout(io.StringIO()) as table:
            q.table()
        self.assertEqual(open(os.path.join(os.path.dirname(__file__), '../paper/shared_sentences.tex')).read(), table.getvalue())

    def test_shared_last(self):
        """What is shared can also come last. The examples that come out wrong are in finding 112. If nothing is shared, nothing changes."""
        q = shared_last
        self.assertEqual((len(q.ROWS), [source for *_, source in q.results()]), (48, ['B 48', 'K 13a', 'K 19', 'M 29', 'N 163b, ON', 'ON']))
        variants = (q.ALL, ('last', 'once'), ('last', 'meanwhile'), ())
        self.assertEqual([(len(q.results(on)), len(q.results(on, shared_parts.ROWS))) for on in variants], [(6, 17), (12, 17), (7, 17), (31, 19)])
        self.assertEqual((len(q.LATER), [source for *_, source in q.results(rows=q.LATER)]), (39, ['O 75b', 'O 77, 78, 79', 'O 87b, 89a, 90a']))     # those that were added later
        self.assertEqual([len(q.results(on, q.LATER)) for on in variants], [3, 6, 6, 14])
        self.assertEqual((len(q.LATEST), [source for *_, source in q.results(rows=q.LATEST)]), (15, ['BK 2, 15, 21, 44, 71', 'BK 45a', 'BK 68']))      # Bachrach and Katzir
        self.assertEqual([len(q.results(on, q.LATEST)) for on in variants], [3, 6, 3, 6])
        anew = (*q.ALL, 'anew')                                                                 # if something is lacking anew in each conjunct
        self.assertEqual([len(q.results(anew, rows)) for rows in (q.ROWS, shared_parts.ROWS, q.LATER, q.LATEST)], [6, 17, 2, 3])
        self.assertEqual(len(q.results(rows=q.BEFORE)), 4)
        self.assertEqual(q.same_orders(), (196, True))
        kissed, inside = ['b', q.T('b'), q.V('x')], {'gap': [q.P('x')], 'no gap': [q.P('m'), 'm']}      # an adjunct with and without a gap, after the object, and before it
        found = lambda *words: [name for name, rest in inside.items() if q.derives(sum(([*rest] if w == '...' else [w] for w in words), []))]
        self.assertEqual(found(*kissed, 'x', q.W(), ('p', 'g'), '...'), ['no gap'])
        self.assertEqual(found(*kissed, q.W(), ('p', 'g'), '...', 'x'), ['gap'])                # it takes a finished verb phrase, or is like an adverb
        self.assertEqual(found('b', q.T('b'), q.SHIFT, q.UTEN, ('p', 'g'), '...', q.NO_VERB), ['no gap'])
        self.assertEqual([q.derives([q.C, *kissed, 'x'], on) for on in (q.ALL, ())], [True, False])                             # that Bob rejected papers, as a noun phrase
        self.assertEqual([q.derives([*kissed, *adverb, q.C, 'x']) for adverb in ([], [('v1', 'v1')])], [True, False])           # with C after the clause
        likes = lambda l, k: [l, q.fin('x', l, q.closed('c'))]                                  # Peter likes the, and Susan hates, book. What comes last is heard after everything that takes it, all of it
        self.assertEqual([q.derives([*likes('b', 1), *early, q.AND, *likes('m', 2), *late]) for early, late in (([], [('n', 'x'), 'n']), ([('n', 'x')], ['n']))], [True, False])
        hug = lambda *words: q.derives(['b', *words, q.V('x'), q.T('b')])                       # dass sie Hans ohne zu umarmen begrüßt hat, but not with Hans after ohne
        self.assertEqual([hug('x', q.W(), q.G('x')), hug(q.W(), 'x', q.G('x'))], [True, False])
        asked = ['b', q.TT('b'), q.V('o'), q.AND, 'm', q.TT('m', 2), ('q', 'v2')]               # Mary likes, and Bill asked who hates, pictures of Sue, but not with who after of
        who = lambda verb: ['y', ('y', (('has', None, 's'), q.closed('q'))), ('y', ('v3', 's')), q.V(verb, 3)]
        self.assertEqual([q.derives([*asked, *who('o'), (w, 'o'), *rest]) for w, rest in (('k', ['k']), ('y', []))], [True, False])
        modifier = ('v', 'v')                                                                   # V A B X, where V and B take X. If A modifies B, it does not have to take X
        self.assertEqual([len(q.structures((('x', 'v'), ('[]', a), ('x', ('[]', modifier)), 'x'), 'v')) for a in (modifier, (modifier, modifier))], [0, 1])
        strings, structures, right = q.nothing_shared(1.5, seed=1)                              # this one fails if there is a difference
        self.assertTrue(strings > 0 < right < structures)

    def test_objects_and_adverbs(self):
        """Nothing comes between a verb and an object that follows it, unless the verb lacks a phrase in which it is missing. This is the order that Universal 20 excludes."""
        q = objects_and_adverbs
        self.assertEqual(q.follows(), (153, 1505))                                              # this one fails if something can come in between
        orders = lambda text: set(map(' '.join, text.split()))
        self.assertEqual(q.table(), {('C', 'finished'): orders('AVO AOV VOA OAV OVA'), ('C', 'bare'): orders('AVO OAV'), ('C', 'either'): orders('AVO AOV VOA OAV OVA'),
                                     ('W', 'finished'): orders('AVO VOA'), ('W', 'bare'): orders('AVO'), ('W', 'either'): orders('AVO VOA'),
                                     ('R', 'finished'): orders('AOV OVA'), ('R', 'bare'): orders('OAV'), ('R', 'either'): orders('AOV OAV OVA')})
        hierarchy = parts_and_time.orders(*parts_and_time.hierarchy(3))
        self.assertEqual({' '.join('AVO'[i - 1] for i in o) for o in hierarchy}, q.table()['C', 'finished'])       # the same orders as Dem, A and N
        for arguments, adverbs, n in ((('O',), ('A',), 2), (('IO', 'DO'), ('toen', 'snel'), 6), (('S', 'IO', 'DO'), ('toen', 'snel'), 10)):
            got = q.dutch(arguments, adverbs)
            self.assertEqual((got, len(got)), ({(*s, 'V') for s in q.shuffles(arguments, adverbs)}, n))
        for arguments, adverbs, n in ((('O',), ('ikke',), 2), (('IO', 'DO'), ('ikke', 'lenger'), 6), (('S', 'IO', 'DO'), ('ikke', 'lenger'), 10)):      # the same orders after a finite verb
            got = q.norwegian(arguments, adverbs)
            self.assertEqual((got, len(got)), ({('V', *s) for s in q.shuffles(arguments, adverbs)}, n))
        self.assertEqual((q.nilsen(), len(q.NILSEN)), ([name for name, (good, _) in q.NILSEN.items() if good], 11))
        self.assertEqual(q.heavy(), {'ordinary': ['V O aldri uten', 'V aldri O uten'], 'heavy': ['V O aldri uten', 'V aldri O uten', 'V aldri uten O']})
        self.assertEqual(q.front(), {('full', 1): ['V X1 O'], ('full', 2): ['V X1 O X2', 'V X2 X1 O', 'X2 V X1 O'], ('weak', 1): [], ('weak', 2): []})
        lacks, asks = {(0, 0)}, {('finished', 1): (2, 0), ('finished', 2): (6, 0), ('either', 1): (3, 1), ('either', 2): (12, 6)}
        self.assertEqual({x for (kind, *_), x in q.holmberg().items() if kind == 'W'}, lacks)
        self.assertEqual({k: x for (kind, *k), x in ((k, x) for k, x in q.holmberg().items()) if kind == 'R' for k in [tuple(k)]}, asks)
        self.assertEqual(q.nouns(), {'lacks': ['NCA'], 'lacks one of two': ['NCAP', 'NCPA'], 'taken first': ['NAC', 'NCA'], 'taken last': ['NAC', 'NCA'], 'left out': []})
        self.assertEqual(q.two_structures(), {'V O A': 2, 'V A O': 0, 'O V A': 1, 'O A V': 2, 'A V O': 2, 'A O V': 1})

    def test_precedence(self):
        """Brody's precedence syntax: his condition on what can come in between says that phrases are not interrupted, and with movement to the left, his orders are those of the axioms."""
        q = precedence
        self.assertEqual(q.the_same(), (62652, 126))                                            # this one fails if there is a difference
        for n, still, left, both in ((3, 4, 5, 6), (4, 8, 14, 22), (5, 16, 42, 90)):
            words, ours = tuple(range(1, n + 1)), parts_and_time.orders(*parts_and_time.hierarchy(n))
            self.assertEqual((len(q.in_place(words)), len(q.moved(words)), len(q.moved(words, True))), (still, left, both))
            self.assertEqual((q.moved(words), q.in_place(words)), (ours, parts_and_time.orders(*parts_and_time.hierarchy(n), holes=False)))
        self.assertIn((2, 1, 3), q.moved((1, 2, 3), True))
        self.assertEqual([source for name, words, source in q.SIDEWARD if q.derives(words) == name.startswith('*')], ['p. 5'])
        self.assertTrue(len(q.SIDEWARD) == 10 and all(q.derives(words) for _, words in q.GOOD))

    def test_discontinuous(self):
        """A phrase can only be interrupted after something that is a finished phrase itself. There is no limit on how often."""
        q = discontinuous
        for n in range(3, 8):
            after = {o for o in permutations(range(1, n + 1)) if q.after_finished(o)}
            self.assertEqual(after, q.without_213(n))                                           # this one fails if there is a difference
            self.assertEqual(max(map(q.most, after)), (n - 1) // 2)
            if n < 6:
                self.assertEqual(after, parts_and_time.orders(*parts_and_time.hierarchy(n)))
        for name, order, good, lexicon, goal in q.CASES:
            self.assertEqual(order in q.allowed(lexicon, goal), good, name)
        self.assertEqual((len(q.splits()[0]), q.splits()[1]), (12, {'A N V Dem', 'N A V Dem', 'N V Dem A', 'N V A Dem'}))
        self.assertEqual(q.splits(True)[1], set())

    def test_scattered(self):
        """Domains whose words have a time of their own. If all domains are unbroken, nothing changes. If noun phrases are scattered, they still have the same orders."""
        q = scattered
        for kind in ('unbroken', 'none'):
            for lexicon in (q.clause(kind), {'V': ('e', ('d', 's')), 'A': ('n', q.KINDS[kind]('d')), 'N': 'n', 'B': ('m', q.KINDS[kind]('e')), 'M': 'm'}):
                self.assertEqual(q.orders(lexicon), {' '.join(o) for o in permutations(lexicon) if parts_and_time.derivable(tuple(lexicon[w] for w in o), 's')})
        self.assertEqual([len(q.orders(q.clause(kind))) for kind in q.KINDS], [25, 42, 70])
        self.assertEqual(q.last_word_counts(), q.orders(q.clause('scattered')))
        phrase = {'Dem': ('m', q.S('d')), 'Num': ('a', 'm'), 'A': ('n', 'a'), 'N': 'n'}
        alone = q.orders(phrase, 'd')
        self.assertEqual(len(alone), 14)
        self.assertEqual(q.orders({**phrase, 'V': ('d', 's')}), {' '.join((*o.split()[:i], 'V', *o.split()[i:])) for o in alone for i in range(5)})
        self.assertEqual([number for number, judgment, order, lexicon in q.SLAVIC if bool(q.readings(lexicon, order)) == (judgment == '*')], ['38', '64'])
        self.assertTrue(all(q.readings(lexicon, order) for _, order, lexicon in q.OTHERS))
        self.assertEqual([len(q.inside(kind)) for kind in q.KINDS], [8, 14, 24])
        self.assertEqual(len(q.orders({w: q.clause('scattered')[w] for w in q.PHRASE}, 'd', True)), 6)
        verbs = q.orders(q.like_verbs())
        self.assertTrue({'Dem V A N', 'A V Dem N'} <= verbs and 'A V Dem N' not in q.orders({'V': ('d', 's'), 'Dem': ('a', q.S('d')), 'A': ('n', 'a'), 'N': 'n'}))
        self.assertEqual([(q.pairs(2, kind), q.pairs(3, kind)) for kind in q.KINDS], [(0, 0), (0, 0), (2, 6)])
        self.assertEqual([tuple(map(len, q.two_phrases(kind))) for kind in q.KINDS], [(20, 0), (42, 5), (76, 20)])
        self.assertEqual(['that John thinks Mary left' in q.embedded(kind) for kind in q.KINDS], [False, False, True])
        self.assertEqual(['har A ikke sett N' in q.half_an_object(kind) for kind in ('unbroken', 'scattered')], [False, True])
        for alone, whole in q.variation().values():                                             # 27 grammars
            unbroken, none, scattered_ = (whole[kind] for kind in q.KINDS)
            self.assertTrue(unbroken <= none <= scattered_)
            self.assertEqual({q.without(o) for o in scattered_}, alone)
            self.assertNotIn('A Dem N', alone)
            self.assertFalse(any(q.split(o, q.PHRASE) for o in unbroken))
            self.assertEqual(any(q.split(o, q.PHRASE) for o in none), len(alone) > 1)
            self.assertEqual(scattered_, {' '.join((*o.split()[:i], 'V', *o.split()[i:])) for o in alone for i in range(4)})
        same = {(i, i, i) for i in range(3)}
        for kind in q.KINDS:
            self.assertEqual(q.triples(kind), [{(i,) * 4 for i in range(3 if kind == 'scattered' else 2)}, same])

    def test_shared_in_symbols(self):
        """The conditions on what is shared, as they are stated in the paper, give the same structures as the programs. All of these fail if there is a difference."""
        y, last = shared_in_symbols, shared_parts.ROWS + shared_last.ROWS + shared_last.LATER + shared_last.LATEST
        self.assertEqual((y.sentences(), y.sentences(last, True)), ((177, 104, 24), (1138, 178, 98)))
        strings, structures, shared, made, _ = y.compare(3, seed=1)
        self.assertTrue(strings > shared > 0 and structures > shared and made > 0)

    def test_no_213(self):
        for n in (3, 4):
            for kinds, w, got in no_213.waiting_word(n):
                self.assertTrue(got and got <= at_once.only_first(n, w), (kinds, w))
        for kind, waiting, adverbs in product(who_lacks.KINDS, ((), ('V',)), (1, 2, 3)):
            got = no_213.clauses(kind, adverbs, waiting)
            self.assertEqual(bool(holmberg_at_once.before_adverb(*got)), kind == 'complete')

    def test_alternations(self):
        self.assertEqual([len(alternations.smallest(p)) for p in alternations.REPORTED.values()], [2, 2, 3, 3, 4, 5, 5, 5, 9, 9, 9, 9])

    def test_cut(self):
        for kind in ('plain', 'higher', 'box'):                 # compare fails if a phrase cannot replace a word
            replaced, functors, waits = cut.compare(kind, 3, seed=1)
            self.assertTrue(replaced and waits and (functors or kind != 'higher'))

    def test_taken_only(self):
        t = taken_only
        wrong = lambda **k: [n for n, g, w in t.data() if t.judge(w, **k) != g]
        self.assertEqual((len(t.data()), wrong(), wrong(late=True), wrong(resume=True)), (37, ['2b+ikke'], ['2b+ikke'], ['132c', '154b', '2b+ikke']))
        for bag in t.BAGS:                                      # the same freedom as before, but for an adverb before an embedded subject
            here, before = t.compare(bag)
            self.assertEqual(here, {o for o in before if o[0] != 'C' or o[1] == 'S'}, bag)
        for n, count in ((3, 5), (4, 14), (5, 42)):
            for w in range(1, n):
                same = {o for o in permutations(range(1, n + 1)) if t.only_two(o, w)}
                self.assertEqual((t.chain(n, w), t.chain(n, w, ask=False, resume=True), len(t.chain(n, w, ask=False))), (same, same, count))

    def test_first_look(self):
        f = first_look
        near = lambda n, prefix, front: {o for o in f.hungarian(n, prefix, front) if o[1] == 1}
        text = lambda found: ' '.join(f.show(found))
        self.assertEqual(text(o for o in f.hungarian(5, True) if o[0] == 1), '12354 12543 15432')
        self.assertEqual(text(o for o in f.hungarian(4, False) if o[0] == 1), '1234 1243 1432')
        self.assertEqual(text(near(5, True, 'low')), '51234')
        self.assertEqual(text(near(4, False, 'low')), '4123')
        focus = [o for front in ('low', 'run', 'verb') for o in f.hungarian(5, True, front) if o[0] != 1]
        before = {o for o in focus if o in ((5, 1, 2, 3, 4), (5, 4, 3, 2, 1)) or o in f.hungarian(5, True, 'run') or o[1] == 1}
        self.assertEqual(text(before), '21354 21543 31254 51234 54123 54312 54321')
        verbs = ['A1', 'A2', 'A3', 'V1', 'V2', 'V3']
        types = one_theorem.types(f.arguments(3, False))
        for bag, number in ((True, 30), (False, 5)):               # arguments first: any order, or only that of the verbs
            found = [o for o in permutations(verbs) if all(w[0] == 'A' for w in o[:3]) and two_stacks.derives(tuple(types[w] for w in o), 'aV1', bag=bag, tidy=True)]
            self.assertEqual((len(found), {o[:3] == ('A1', 'A2', 'A3') for o in found} == {True}), (number, not bag))
        self.assertIn(('V1', 'A1', 'V2', 'A2'), f.orders(['V1', 'A1', 'V2', 'A2'], (f.arguments(2, True), ())))
        missing = [name.split(' ')[0] for name, pronouns, data, own in f.clitic_orders.DATA if not f.variety(pronouns, data)]
        self.assertEqual(missing, ['S.', 'Zonza', 'Quenza', 'Sartè', 'Murcian', 'Judeo-Spanish', 'Ebro'])

    def test_next_word(self):
        n = next_word
        wrong = lambda **k: [name for name, good, w in n.data() if n.judge(w, **k) != good]
        self.assertEqual((len(n.data()), wrong()), (37, []))
        later = [(name, bool(good) == n.judge(w)) for name, good, w in DISCUSSED if w[0] in ('x', 'C', 'S')]    # these came with a merge, after the lexicon was written
        self.assertEqual((len(later), all(right for name, right in later)), (6, True))
        self.assertEqual(wrong(reverse=False), ['2b+ikke'])
        self.assertEqual(wrong(weak_take=True), ['132c', '154b'])       # if weak pronouns take the verb as well
        for bag in n.BAGS + ('x v9 S I Ow a4',):                        # the same orders as when the verb can be taken later
            here, before = n.compare(bag)
            self.assertEqual(here, before)
        here, before = n.compare('x v9 S Iw Ow a4')
        self.assertEqual({' '.join(o) for o in here ^ before}, {'x v9 S Ow Iw a4'})

    def test_climbing(self):
        c = climbing
        for language in ('it', 'fr'):
            self.assertEqual(c.report(language), ([], []))              # all 49 and 33 strings
        more = {'it': set(), 'fr': set()}
        for language in more:
            for here, before in c.reordered(language):
                more[language] |= here - set(romance.GOOD[language])
        self.assertEqual(more, {'it': {'lo vedo più', 'vedere lo più'}, 'fr': set()})
        late = set().union(*(here for here, before in c.reordered('it', at_once=False)))
        self.assertTrue({'vedere voglio lo', 'vedo lo più'} <= late)    # if the verb can be taken later
        free = {**c.ITALIAN, 'non': c.ITALIAN['non'] + c.take(c.I, c.I, True)[1:] + c.take(c.F, c.F, True)[1:]}
        self.assertEqual(c.report('it', free)[1], ['lo non vedo', 'lo non ho visto', 'lo voglio non vedere'])
        self.assertEqual(c.report('fr', {**c.FRENCH, 'veux': c.take(c.I, c.F, True)})[1], ['je le veux voir'])

    def test_dutch(self):
        d = dutch
        for n in (2, 3):
            found, most = d.orders(n, d.strict(n))
            self.assertEqual(found, {(*(f'a{i}' for i in range(1, n + 1)), *o) for o in permutations(range(1, n + 1)) if d.no_213(o)})
            self.assertEqual(most, 1)                               # one order for each choice of types
        for n in (2, 3, 4):
            self.assertEqual(d.orders(n)[0], {o for o in permutations(range(1, n + 1)) if d.no_213(o)})
        self.assertEqual(d.show(d.orders(2, ('a1', 'a2'))[0]), ['a2 a1 1 2', 'a2 a1 2 1'])
        self.assertIn(('a1', 1, 'a2', 2), d.raised(2))
        self.assertIn((1, 'a1', 2, 'a2'), d.english(2))

    def test_one_theorem(self):
        o = one_theorem
        for kind in ('plain', 'marks', 'stuck', 'domains'):     # compare fails if the condition is wrong for an order
            trees, orders, heard = o.compare(kind, 3, seed=1)
            self.assertTrue(0 < heard < orders)
        for n in range(2, 6):                                   # every grammar of who_lacks.py
            for kinds in product(who_lacks.KINDS, repeat=n - 1):
                tree, stuck = o.grammar(kinds)
                self.assertEqual({p for p in permutations(range(1, n + 1)) if o.can_be_heard(p, tree, stuck=stuck)}, holmberg_at_once.orders(who_lacks.grammar(kinds), 'c'))
        for adverbs in (1, 2, 3):                               # Holmberg's Generalization, and no V X O with weak pronouns
            for waits in (False, True):
                h = o.holmberg(adverbs, waits)
                between = lambda p, x, y: p.index(x) < p.index(y) and any(w[0] == 'X' for w in p[p.index(x):p.index(y)])
                self.assertFalse(any(between(p, 'O', 'V') for k in ('weak', 'asks') for p in h[k]) or any(between(p, 'V', 'O') for p in h['weak']))
                self.assertEqual((any(between(p, 'O', 'V') for p in h['complete']), any(between(p, 'V', 'O') for p in h['full'])), (True, waits))
        for n in range(3, 7):
            every = list(permutations(range(1, n + 1)))
            plain = {p for p in every if o.can_be_heard(p, o.chain(n))}
            self.assertEqual(plain, {p for p in every if taken_only.only_two(p, None)})
            for w in range(1, n):
                self.assertEqual(plain | {p for p in every if o.can_be_heard(p, o.chain(n, w))}, {p for p in every if taken_only.only_two(p, w)})

    def test_fronted_verbs(self):
        """Hungarian without words that wait: the orders of hungarian.py."""
        for clause in hungarian.CLAUSES:
            for prefix in (True, False):
                for verbs in (2, 3, 4):
                    self.assertEqual(fronted_verbs.orders(verbs + prefix, prefix, clause), hungarian.chain(verbs, prefix, clause))
        self.assertEqual(fronted_verbs.orders(5, True, 'neutral', closed=(3,)), {'31254'})

    def test_gaps(self):
        """The last data for the empirical paper: clitic varieties, clusters with more arguments, Hungarian objects and subjects, focus particles in Norwegian."""
        g = gaps
        for name, clitics, data, _ in clitic_orders.DATA:
            if 'S' not in clitics:
                self.assertTrue(g.variety(name, clitics, data), name)
        self.assertEqual(g.corsican_patterns(), [])
        self.assertTrue(all(g.se_settings().values()))
        self.assertEqual(g.show(g.cluster(2, ('a2', 'b2', 'a1'))), ['a1 b2 a2 1 2', 'a1 b2 a2 2 1'])
        self.assertEqual(len(g.cluster(2, ('a2', 'a1'), adverb=True)), 6)
        self.assertEqual(g.show(g.final_over_final(3)), ['1 2 3', '1 3 2', '3 1 2', '3 2 1'])
        self.assertIn((4, 2, 3, 1), g.final_over_final(4))
        for clause in hungarian.CLAUSES:
            self.assertEqual(g.with_object(clause), {(*map(int, o), 'O') for o in fronted_verbs.orders(5, True, clause)})
        self.assertEqual(g.show(g.with_place('nonneutral')), ['1 2 3 5 4'])
        rows = g.norwegian_data()
        self.assertEqual((len(rows), [n for n, good, w in rows if g.norwegian(w) != good]), (49, []))

    def test_reciprocals(self):
        self.assertEqual(reciprocals.failures(), [])

    def test_antecedents(self):
        self.assertEqual(antecedents.failures(), [])

    def test_irreflexive(self):
        self.assertEqual(irreflexive.failures(), [])

    def test_meanings(self):
        self.assertEqual(meanings.failures(), [])
        self.assertTrue(meanings.same_strings())
        m = meanings                                                                    # if pronouns could be passed on, Per would be possible in both
        ham, hans = [(m.PASSED, m.pronoun('Per', True)[0][1])], [(m.W(m.XP, m.PASSED), m.his('Per', True)[0][1])]
        self.assertEqual([{m.people(x) for x in m.interpret(m.S[f'Jon ba Per snakke om {s}'][0], i)} for s, i in (('_', ham), ('grammatikken _s', hans))], [{'Per'}] * 2)

    def test_bound(self):
        self.assertEqual(bound.failures(), [])
        self.assertFalse(bound.bound('Every man reads his book', condition=True))
        self.assertEqual([s for s in bound.BOUND if bool(bound.bound(s, order=False)) != bound.BOUND[s]], ['His mother loves everyone'])

    def test_object_levels(self):
        self.assertEqual(object_levels.failures(), [])

    def test_verb_first(self):
        self.assertEqual(verb_first.failures(), [])

    def test_try_first(self):
        self.assertEqual(try_first.failures(), [])

    def test_ingenting(self):
        self.assertEqual(ingenting.failures(), [])

    def test_subjunctives(self):
        self.assertEqual(subjunctives.failures(), [])

    def test_own_time(self):
        self.assertEqual(own_time.failures(), [])

    def test_lacking(self):
        self.assertEqual(lacking.failures(), [])

    def test_embedding(self):
        self.assertEqual(embedding.failures(), [])

    def test_long_passives(self):
        self.assertEqual(long_passives.failures(), [])

    def test_raising(self):
        read = lambda name: [raising.show(m) for m in raising.read(raising.SCOPE[name])]
        self.assertEqual(sorted(read('Someone seems to win')), ['seem(some(one, win(x)))', 'some(one, seem(win(x)))'])
        self.assertEqual(read('Someone seems to win, without low'), ['some(one, seem(win(x)))'])
        self.assertEqual(read('Someone seems to himself to win'), ['some(one, seem(x, win(x)))'])
        self.assertEqual(len(read('Someone seems to seem to win')), 2)
        self.assertEqual(len(read('the same, with an entry for the middle scope')), 3)
        self.assertTrue(read('There seems to be-a-problem'))
        self.assertFalse(read('There seems to win'))
        for used in (False, True):
            got = [[raising.low(m) for m in raising.read(ws)] for ws, _ in raising.binding(used).values()]
            self.assertEqual(got, [[True] if used else [], [], [], []])

    def test_icelandic(self):
        self.assertEqual(icelandic.failures(), [])
        self.assertEqual([icelandic.good(s) for s in icelandic.PREDICTED[:4]], [False, False, True, False])

    def test_one_level(self):
        self.assertEqual(one_level.failures(), [])
        self.assertEqual(one_level.two_levels(3), [True] * 4)

    def test_raising_levels(self):
        top = raising_levels.TOP
        for m in (1, 2, top):
            self.assertEqual([raising_levels.raises(k, m) for k in range(top + 1)], [k <= m for k in range(top + 1)])
            self.assertTrue(raising_levels.simple(m) and raising_levels.with_that(m))
        self.assertTrue(all(raising_levels.twice(a, b, 2) == (max(a, b) <= 2) for a in range(top + 1) for b in range(top + 1)))

    def test_raising_parts(self):
        for ws in ak_raising.GOOD + ak_raising.BAD:
            self.assertEqual(raising_parts.orders(ws), ak_raising.orders(ws), ws)
        for v in ('seem', 'likely'):
            self.assertTrue(raising_parts.never_below(('someone', 'seem', 'likely', 'win'), 'someone', [v]))
        self.assertEqual(raising_parts.structures(raising_parts.LOW), [])
        self.assertGreater(raising_parts.not_low(1), 100)
        got, before = raising_parts.sizes()
        self.assertEqual(got, before)
        self.assertEqual([tuple(map(raising_parts.derived, x)) for x in raising_parts.TWICE.values()], [(True, True), (True, True), (True, False)])

    def test_raising_time(self):
        self.assertEqual(raising_time.failures(), [])
        self.assertEqual(raising_time.readings(raising_time.SENTENCES[raising_time.LAST]), {('some seem', 'here')})
        t = raising_time                                                                 # a word that uses the subject and has a complement: the function can be closed around it, and an object below it is not used by it
        self.assertEqual(t.readings([t.noun('person'), t.shout_to, t.every('y', t.EXP), t.verb('careful')]), {('some every', 'here'), ('every some', 'here')})
        self.assertEqual(names.read([names.noun('person'), names.shout_to(1), names.to_every('y', 2), names.verb('careful', 3)]), {('some every', 'here'), ('every some', 'here')})
        self.assertEqual(t.readings([t.person('David'), t.shout_to, t.every('y', t.EXP), t.verb_with('praise', t.V), t.noun('student', 'y', t='o')]), {('every some', 'here')})

    def test_ak_raising(self):
        for ws in ak_raising.GOOD:
            self.assertTrue(ak_raising.derivable(ws), ws)
        for ws in ak_raising.BAD:
            self.assertFalse(ak_raising.derivable(ws), ws)
        self.assertEqual(ak_raising.orders(('she', 'seem', 'win')), [('she', 'seem', 'win'), ('seem', 'win', 'she')])
        self.assertEqual(len(ak_raising.orders(('every coin', 'likely', 'win'))), 1)

    def test_names(self):
        a = "A student of David's seems to him to be at the party"
        self.assertEqual((names.failures(), names.failures(strict=True)), ({}, {}))
        self.assertEqual(names.read(names.NAMES[a], strict=True), {('some seem', 'here')})
        self.assertEqual(names.read(names.NAMES[a]), {('some seem', 'here'), ('seem some', 'here')})
        for s, ws in names.NAMES.items():
            self.assertEqual(bool(names.read(ws)), not s.startswith('He '), s)
        for s, ws in names.TRAPPED.items():
            high = {'some seem' if 'likely' in s else 'some every'}
            self.assertEqual({x for x, _ in names.read(ws(True))}, high)
            self.assertLess(high, {x for x, _ in names.read(ws(False))})

    def test_choice(self):
        self.assertEqual(choice.failures(), [])
        self.assertIn('some seem', choice.without_integrity()['A student of his seems to David to be at the party'])

    def test_derived_subjects(self):
        self.assertEqual(derived_subjects.failures(), [])
        her = derived_subjects.pronouns()
        self.assertEqual(her['raising'], [True, False, False])
        self.assertEqual(her['active'], [False, False, False])

    def test_voice(self):
        self.assertEqual(voice.failures(), [])

    def test_reflexives(self):
        self.assertEqual(reflexives.failures(), [])

    def test_empirical_examples(self):
        """The types printed in the empirical paper, and its tables."""
        self.assertEqual(empirical_examples.failures(), [])
        self.assertEqual(open(os.path.join(os.path.dirname(__file__), '../paper/empirical_tables.tex')).read(), empirical_examples.tables() + '\n')

    def test_strict_waiting(self):
        """A marked functor that the next word has to take, and the same without marks."""
        s = strict_waiting
        s.main_theorem(2)
        s.main_theorem(2, marked_share=0)
        self.assertEqual(s.cut(), (True, True, False))
        for n in (3, 4, 5):
            s.corollary(n)
            self.assertEqual(s.verb_corollary(n)[2][0], 0)
        self.assertEqual((s.romance('it'), s.romance('fr')), ((378, []), (678, [])))
        self.assertEqual(s.norwegian(), (37, []))

    def test_formal_checks(self):
        """The results of the formal paper, on smaller samples than when the program is run by itself."""
        f = formal_checks
        f.theorem_1(2000), f.theorem_2(400), f.corollary_7(100), f.theorem_10(300)
        for check in (f.corollaries_3_to_5, f.corollary_6, f.corollaries_8_and_9, f.keeping_functors, f.displacement):
            check()

    def test_incremental_norwegian(self):
        wrong = {name: [n for n, _ in incremental_norwegian.wrong(data)] for name, data in incremental_norwegian.SETS.items()}
        self.assertEqual(wrong, {'the 51 from 2003': [], 'the 10 from 2005': ['2b+ikke'], 'parasitic gaps': [], 'judged later': []})

    def test_theorems(self):
        """Composition is a theorem. An object cannot be lifted over its verb."""
        self.assertTrue(arrows.proves((arrows.VERB, 'o', arrows.under('l0', 'l1')), arrows.under('e', 'l1')))
        self.assertFalse(any(arrows.proves('e', arrows.under(arrows.VERB, 'l0', m)) for m in 'o*'))


class Holmberg(unittest.TestCase):
    def test_right_adjoints_only(self):
        """clauses.py: the same orders as holmberg.py, and the derivations drawn in the paper."""
        for words in ('S v9 Ow a2', 'S v9 a2 O', 'S v1 a4 v9 Ow', 'x v9 S Ow a2', 'C S a2 v9 Ow', 'x f2 v9 Sw Ow', 'S v9 I O'):
            self.assertEqual(clauses.strings(words.split()), holmberg.strings(words.split()), words)
        got = {name: clauses.picture(p)[0] for name, p in clauses.PICTURES.items()}
        self.assertEqual(list(got.values()), ['S v9 Ow a1', 'S v1 a1 v9 Ow', 'v9 v1 S Ow a1', 'S v9 a1 O', 'C S a1 v9 Ow'])
        for order in got.values():
            self.assertTrue(clauses.grammatical(order.split()), order)
        for bad in ('S v1 Ow a1 v9', 'S v9 a1 Ow', 'v9 v1 S a1 Ow', 'C S Ow a1 v9'):
            self.assertFalse(clauses.grammatical(bad.split()), bad)

    def test_cross_serial(self):
        """The inverse pattern stops at one pair more than a host has places. The straight one goes on if waiting words can host."""
        number = {w: i for i, w in enumerate(('Dem', 'Num', 'A', 'N'), 1)}
        for first in (False, True):
            self.assertEqual(crossing.orders(4, first=first), {tuple(number[w] for w in o.split()) for o in lifting.tupled(first=first, phrase_first=True)})
        for places, pairs in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4)):
            names = crossing.patterns(pairs)
            got = crossing.orders(2 * pairs, places, relay=True, timing=False, targets=list(names.values()))
            self.assertEqual({k for k, o in names.items() if o in got},
                             {'straight, A first', 'straight, V first'} | ({'inverse, V first'} if pairs <= places + 1 else set()), (places, pairs))

    def test_adjectival_participles(self):
        """Without detours, a main verb that is an adjective or noun gives 1-3-2, 3-1-2 and 3-2-1, and nothing new with four verbs."""
        self.assertEqual(participles.orders(3, True), {(1, 3, 2): True, (3, 1, 2): True, (3, 2, 1): True})
        self.assertEqual(participles.orders(3, early=False), {(1, 2, 3): True, (1, 3, 2): True, (2, 3, 1): False, (3, 2, 1): True})
        cinque = crossing.orders(4, first=True)
        self.assertLessEqual(set(participles.orders(4, True)), cinque)
        self.assertEqual(cinque - set(participles.orders(4, early='every need')), {(4, 1, 3, 2)})
        self.assertLessEqual(set(participles.orders(4, early='every need')), cinque)

    def test_one_rule(self):
        """Lifting open phrases gives exactly the 213-avoiding orders: Cinque's 14 with four words, and 42 with five."""
        for n, count in ((3, 5), (4, 14), (5, 42)):
            got = open_lifting.orders(n)
            self.assertEqual(set(got), {o for o in permutations(range(1, n + 1)) if open_lifting.avoids_213(o)})
            self.assertEqual((len(got), {len(w) for w in got.values()}), (count, {1}))
        self.assertEqual(set(open_lifting.orders(4)), crossing.orders(4, first=True))
        for o in open_lifting.orders(5):
            self.assertIn(((4, 0),), open_lifting.reductions(sum((x for _, x in open_lifting.derive(o, 5)[0]), ())))

    def test_one_rule_cross_serial(self):
        """The Dutch and German orders are derived if the verbs cluster first, but the Dutch one is not if each verb takes its argument at once."""
        for n in (2, 3, 4):
            a, v = range(1, n + 1), range(n + 1, 2 * n + 1)
            for order in ((*a, *v), (*a, *reversed(v))):
                types = sum((x for _, x in open_lifting.derive(order, 2 * n)[0]), ())
                self.assertIn(((2 * n - 1, 0),), open_lifting.reductions(types))
            self.assertFalse(open_lifting.avoids_213((*range(1, 2 * n, 2), *range(2, 2 * n + 1, 2))))

    def test_one_rule_costs(self):
        """The two costs counted on the lifts of the one rule."""
        rows = one_rule_costs.table()
        f = np.array([r[1] for r in rows])
        _, all_orders, others, _ = one_rule_costs.fit(np.array([[1, *one_rule_costs.costs(r[3])] for r in rows], float), f)
        self.assertEqual((sum(r[2] for r in rows), round(all_orders, 2), round(others, 2)), (565, .82, .68))

    def test_order_from_application(self):
        """Types without direction: No 213 if a lift takes the next modifier only, and 22 orders if it takes any function."""
        for n in range(2, 7):
            self.assertEqual(application.orders(n), {o for o in permutations(range(1, n + 1)) if open_lifting.avoids_213(o)})
        self.assertEqual(set(permutations(range(1, 5))) - application.orders(4, reach='any'), {(2, 4, 1, 3), (3, 1, 4, 2)})

    def test_direction(self):
        """Arguments first covers 565 languages; functions first gives the mirror images and covers 485."""
        orders = {o: tuple('Dem Num A N'.split().index(w) + 1 for w in o.split()) for o in frequencies()}
        count = lambda names: sum(int(frequencies()[o]['languages']) for o in names)
        first = {o for o, x in orders.items() if open_lifting.avoids_213(x)}
        last = {o for o, x in orders.items() if open_lifting.avoids_213(x[::-1])}
        self.assertEqual([(len(s), count(s)) for s in (first, last, first & last, first - last, last - first)], [(14, 565), (14, 485), (8, 480), (6, 85), (6, 5)])

    def test_two_rules(self):
        """simple.py: No 213; the straight and nested orders of verbs and arguments, but not the inverse one; and a verb fronted out of an embedded clause."""
        for n in range(2, 7):
            self.assertEqual(simple.orders(simple.noun_phrase(n), f'n{n - 1}'), {tuple(map(str, o)) for o in permutations(range(1, n + 1)) if open_lifting.avoids_213(o)})
        self.assertEqual(len(simple.orders(simple.noun_phrase(4), 'n3', free=True)), 22)
        for n, meaning in ((2, 'V1(V2(A2), A1)'), (3, 'V1(V2(V3(A3), A2), A1)')):
            got = simple.orders(simple.series(n), 'v1', meaning)
            a, v = tuple(f'A{i}' for i in range(1, n + 1)), tuple(f'V{i}' for i in range(1, n + 1))
            self.assertLessEqual({a + v, a + v[::-1]}, got)
            self.assertFalse({a[::-1] + v[::-1], v[::-1] + a[::-1]} & got)
        long = dict(kysset='v', henne=('v', 'o'), har=('o', 'f'), han=('f', 's'), at=('s', 'c'), ikke=('c', 'a'), jeg=('a', 't'), tror=('t', 'm'))
        self.assertIn('m', {t for t, _ in simple.parse('kysset tror jeg ikke at han har henne'.split(), long)})

    def test_open_needs_are_a_queue(self):
        """Without a bound on open arguments, blocks must all have the same size, for any number of blocks: not semilinear."""
        for n in range(1, 5):
            for w in product(['Va', 'V#', 'Aa', 'A#'], repeat=n):
                self.assertEqual(power.accepts([*w, 'V0']), power.queue([*w, 'V0']))
        for blocks in (2, 3, 4):
            self.assertEqual({c for c in product(range(3), repeat=blocks) if power.accepts(power.candidate(c))}, {(n,) * blocks for n in range(3)})

    def test_waiting_with_bounded_needs(self):
        want = lambda n: {o for o in permutations(range(1, n + 1)) if open_lifting.avoids_213(o)}
        for n in (3, 4):
            for wait in ('nothing', 'any-simple'):
                self.assertEqual(pairs.orders(pairs.noun_phrase(n), f'n{n - 1}', wait=wait), {tuple(map(str, o)) for o in want(n)})
        for n in range(2, 7):
            self.assertIn(pairs.dutch(n), pairs.clusters(n, 2))
        self.assertEqual(pairs.clusters(3, 3), {pairs.dutch(3)[:3] + tuple(f'V{i}' for i in o) for o in want(3)})
        self.assertTrue(all(good == got for good, got, _ in pairs.core(pairs.NORWEGIAN)))
        self.assertEqual(sum(good != got for good, got, _ in pairs.core(pairs.ARGUMENTS)), 3)

    def test_pairs(self):
        """With one waiting part, the arguments always come in the order of their verbs."""
        for n in (2, 3, 4, 5):
            got = application.series(n)
            self.assertEqual(len(got), 2 ** (n - 1))
            for o in got:
                a, v = o.split()[:n], o.split()[n:]
                self.assertEqual([x[1:] for x in a], [x[1:] for x in v])
        self.assertEqual([application.clause(c) for c in application.CLAUSES],
                         ['Ola har jeg ikke sett', 'kysset har jeg henne ikke', 'kysset tror jeg ikke at han har henne'])

    def test_a_second_place_only_changes_the_hierarchy(self):
        for silent in ({1}, {3}, {5}, {2, 4}):
            rest = [x for x in range(1, 6) if x not in silent]
            self.assertEqual(pieces.spoken(5, silent), {o for o in permutations(rest) if open_lifting.avoids_213(o)})
        self.assertEqual(set().union(*(pieces.raised({w: a}) for w in pieces.NP[1:] for a in pieces.NP[:pieces.NP.index(w)])), set(frequencies()))

    def test_web_page_rows(self):
        """The page shows Cinque's 14 orders, with the types and the costs that the paper gives them."""
        rows = {r['order']: r for r in one_rule_web.web_rows()}
        self.assertEqual({o for o, r in rows.items() if 'banned' not in r}, adjective_detours.CINQUE)
        self.assertEqual([o for o, r in rows.items() if r.get('costs') == []], ['N A Num Dem', 'Dem Num A N', 'Dem N A Num', 'Dem Num N A'])
        for r in rows.values():
            if 'banned' not in r:
                self.assertEqual(r['tree'][0], 'n₃')
                proof = one_rule_web.infer(one_rule_web.simplest([one_rule_web.WORDS.index(w) for w in r['order'].split()]))
                self.assertTrue(one_rule_web.valid(proof), r['order'])
                self.assertEqual('open' in r['form'], 'lifting past an open argument' in r['costs'])

    def test_web_page_waiting(self):
        """The clusters on the page are the ones that pairs.py derives by adding one verb at a time, and the topics are right."""
        data = one_rule_web.waiting()
        for n, examples in data['verbs'].items():
            got = {tuple(e['order'].split()) for e in examples.values()}
            self.assertEqual(got, pairs.clusters(n, 2))
            self.assertEqual(tuple(examples['1' * (n - 1)]['order'].split()), pairs.dutch(n))
        self.assertEqual([t['order'] for t in data['topics']], ['Ola har jeg ikke sett', 'jeg har ikke sett Ola', 'ikke har jeg sett Ola', 'jeg så ’n ikke'])

    def test_romance(self):
        """Clitics are never lifted, and the verb waits for them in Italian infinitives and French imperatives."""
        for language in ('it', 'fr'):
            self.assertEqual(romance.report(language), ([], []))
        self.assertTrue(all(romance.derivable(s, 'fr') for s in romance.EXTRA))
        self.assertEqual(len(romance.report('it', one_host=False, blocking=False)[1]), 6)
        self.assertEqual(romance.report('it', blocking=False), ([], ['lo voglio non vedere']))
        self.assertEqual(len(romance.report('it', one_host=False)[1]), 3)
        self.assertEqual(romance.report('fr', blocking=False), ([], ['je le veux voir']))
        lost, wrong = romance.report('it', clitics='lift')                                      # the mirror order instead of darmelo
        self.assertIn('vuole dare me lo', lost)
        self.assertIn('vuole dare lo me', wrong)

    def test_hungarian(self):
        for (clause, kind), book in hungarian.BOOK.items():
            for size in {len(o) for o in book}:
                n = size - (kind == 'prefix')
                got, listed = hungarian.chain(n, kind == 'prefix', clause), {hungarian.renumber(o) for o in book if len(o) == size}
                self.assertEqual(got, listed, (clause, kind, size))
            if kind == 'prefix':
                self.assertFalse(hungarian.chain(4, True, clause) & set(hungarian.BAD[clause]))
        for n in (2, 3, 4):                                    # the bare rules, where the finite verb is like the others
            self.assertEqual(hungarian.bare(n) - {''.join(map(str, range(n + 1, 0, -1)))}, hungarian.chain(n, True, 'nonneutral'))
        self.assertEqual(sum(o[0] == '1' for o in hungarian.bare(4, unit=False)), 9)

    def test_typed_clauses(self):
        """The 61 Norwegian judgements with full types: every derivation is a proof whose lines are all checked."""
        wrong, alone = [], []
        for name, good, w in D + NEW:
            ds = typed_clauses.derive(w)
            for d in ds.values():
                p = typed_clauses.proof(d)
                self.assertTrue(typed_clauses.check(p), name)
                self.assertEqual(typed_clauses.pair(p), ([], list(w)))
            if bool(ds) != bool(good):
                wrong.append(name)
            if not typed_clauses.derivable(w, frozenset()):
                alone.append(name)
        self.assertEqual(wrong, [])
        self.assertEqual(alone, ['129', '131c', '133a', '140d', '140e', '152', '155a', '189j', '189k', '191b'])
        for good, order in ((1, 'I v1 S v9 O'), (1, 'v9 v1 S a4 v2 Ow'), (0, 'v9 v1 S v2 Ow a4'), (0, 'v9 S v1 a4 O'), (0, 'Ow v1 S a4 v9'),
                            (1, 'S v9 Ow Iw a4'), (0, 'S v1 a4 v9 Ow Iw'), (0, 'x v9 S O Iw a4'), (0, 'v9 v1 S Ow Iw a4'),               # the four he judged afterwards
                            (1, 'v9 O v1 S a4'), (1, 'O v1 S a4 v9 G'), (0, 'S v1 a4 v9 G Ow')):
            self.assertEqual(typed_clauses.derivable(order.split()), bool(good), order)
        d = typed_clauses.proof(typed_clauses.derive('S v9 Ow a4'.split())[typed_clauses.CL])
        self.assertFalse(typed_clauses.check((d[0], d[1], (12345, *d[2][1:]))))                 # the check does reject a wrong line

    def test_directions(self):
        """Flipping principle 1 gives the mirror images; flipping it and moving the limit gives the same orders again."""
        for n in range(3, 7):
            here = directions.orders(n)
            self.assertEqual(here, {o for o in permutations(range(1, n + 1)) if open_lifting.avoids_213(o)})
            self.assertEqual(directions.orders(n, last=False), {o[::-1] for o in here})
            self.assertEqual(directions.orders(n, last=False, limit='basic'), here)
            self.assertEqual(directions.orders(n, limit='neither'), directions.orders(n, last=False, limit='neither'))
            self.assertEqual(directions.mixed(n), directions.orders(n, limit='neither'))        # each word has its own direction, and nothing is lifted
            self.assertEqual(directions.mixed(n, 'follow'), here)
        self.assertEqual([len(x) for x in (directions.orders(4, limit='neither'), directions.orders(4) | directions.orders(4, False), directions.mixed(4, 'words'))], [22, 20, 8])

    def test_razor(self):
        """Every counted assumption changes the orders if dropped, and every idle one does not. Clusters with sides need no lifting."""
        self.assertEqual([len(drops) for _, _, drops, _ in razor.ROWS], [3, 3, 3, 4, 4, 5, 3])
        for name, f, drops, idle in razor.ROWS:
            self.assertEqual(f(), razor.CINQUE, name)
            for what, g in drops:
                self.assertNotEqual(g(), razor.CINQUE, what)
            for what, g in idle:
                self.assertEqual(g(), razor.CINQUE, what)
        clusters_ = [(w, flip.sides(p)) for name, w, p in flip.everything() if name == 'Clusters']
        self.assertEqual(len(clusters_), 19)
        for w, x in clusters_:
            self.assertEqual(x[1:], ([], w))

    def test_movement(self):
        """Movement, version 1 and version 3b derive every judgement with the statement on leaning, and every rule of each does some work."""
        for f, on in ((movement.derivable, movement.ALL), (movement.lifting, movement.VERSION_1), (movement.sides, movement.VERSION_3B)):
            self.assertEqual(movement.wrong(on, f), [])
            for r in on:
                self.assertTrue(movement.wrong(on - {r}, f), r)

    def test_words(self):
        """The same data with a direction for every word instead of lifting."""
        self.assertEqual(words.wrong(), [])
        self.assertEqual({r: len(words.wrong(words.ALL - {r})) for r in words.RULES}, {'passed': 5, 'weak first': 5, 'finite': 1, 'weak topic': 1, 'waiting': 2})
        for bag in ('S v9 O a4', 'x v9 S Ow a4', 'S v1 v9 Ow a4', 'S v1 v9 O a4', 'x v9 S I O a4', 'S v1 v9 I Ow a4', 'C S v9 O a4', 'S v9 f3 O a4'):
            for p in permutations(bag.split()):
                self.assertEqual(words.derive(p), typed_clauses.derivable(p), p)
        self.assertEqual((words_romance.wrong('it'), words_romance.wrong('fr')), ([], []))

    def test_systems(self):
        """systems.py: one set of conditions covers objects, weak pronouns and clitics if functors follow, or with sides, but not if functors precede."""
        areas = list(systems.AREAS)
        self.assertEqual([systems.smallest(areas, d) for d in ('follow', 'precede', 'sides')], [[('level',)], [], [()]])
        full, weak, left, clitic = areas[1:]
        self.assertEqual({a: [k for k, _ in systems.choices(a, 'follow', ('level',))] for a in (full, weak, clitic)},
                         {full: [('lifted',), ('high',)], weak: [('marked',)], clitic: [('plain',)]})
        self.assertEqual((systems.smallest([full], 'precede'), systems.smallest([clitic], 'precede')), ([('object',)], [('level',)]))
        self.assertEqual(systems.smallest([full, weak, left], 'precede'), [('object',)])
        for d in ('follow', 'precede'):
            self.assertTrue(all('marked' in k for k, _ in systems.choices(left, d, ())))
        self.assertEqual([systems.place(d, k) for d in ('follow', 'precede') for k in ('plain', 'lifted')], [{'O V'}, {'V O'}, {'V O'}, {'O V'}])

    def test_flip(self):
        """Every derivation has a counterpart with functors first, where Romance clitics and the arguments in clusters are always lifted."""
        rows = list(flip.everything())
        self.assertEqual(len(rows), 99)
        for name, words, p in rows:
            self.assertTrue(flip.counterpart(p, words), words)
            weak = {w for w in words if name == 'Clusters' and w[0] == 'A' or name in ('Italian', 'French') and w in ('lo', 'mi', 'me', 'le')}
            self.assertFalse(weak & flip.lifted(p))
            self.assertLessEqual(weak, flip.lifted(flip.flip(p)))

    def test_appendix(self):
        """The tables of the paper: the scores follow from them, every derivation is checked, and the clusters are those of pairs.py."""
        rows = appendix.data()
        self.assertEqual({k: (len(v), sum(r['right'] for r in v)) for k, v in rows.items()},
                         {'Norwegian': (61, 61), 'Parasitic gaps': (5, 5), 'Italian': (49, 49), 'French': (33, 32), 'Three verbs': (6, 6), 'Four verbs': (24, 24)})
        for n, key in ((3, 'Three verbs'), (4, 'Four verbs')):
            for bound in range(1, n + 1):
                self.assertEqual({tuple(r['text'].split()) for r in rows[key] if r['tree'] and r['open'] <= bound}, pairs.clusters(n, bound))
            self.assertEqual({r['label'] for r in rows[key] if not r['tree']}, {'-'.join(map(str, o)) for o in permutations(range(1, n + 1)) if not open_lifting.avoids_213(o)})

    def test_objects(self):
        """objects.py: an object that is lifted obeys Holmberg's Generalization. One that is not precedes the verb, and such objects keep their order."""
        for n, k in objects.SIZES[:5]:
            o, x = [f'O{i}' for i in range(n, 0, -1)], [f'X{i}' for i in range(1, k + 1)]
            for waits in (False, True):
                lifted = objects.orders(('lexicon',) * n, k, waits)
                self.assertEqual(lifted, {p for p in objects.no_213(n, k) if objects.before(p, 'V', *reversed(o))})            # after the verb, in order
                self.assertTrue(all(objects.holmberg(p, n, k) for p in objects.no_213(n, k)))
                self.assertTrue(all(objects.holmberg(p, n, k) for p in objects.orders(('lexicon',) * n, k, waits, any_result=True)))
                never = objects.orders(('never',) * n, k, waits)
                self.assertTrue(all(objects.before(p, *o) for p in never))
                self.assertEqual(all(objects.before(p, 'O1', 'V') for p in never), not waits)
                self.assertIn((*o, *reversed(x), 'V'), never)

    def test_deficiency(self):
        """deficiency.py: the three kinds of nominals as strong, weak and clitic pronouns, and Universal 25."""
        frames = {0: ('V N', 'N V'), 1: ('V N X', 'V X N', 'N V X', 'N X V', 'X N V', 'X V N')}
        for kind in deficiency.SCALE:                                                           # the parser finds the orders of objects.py
            for k, strings in frames.items():
                want = {' '.join({'V': 'V', 'O1': 'N', 'X1': 'X'}[w] for w in o) for o in objects.orders(('never' if kind == 'clitic' else 'lexicon',), k)}
                self.assertEqual({s for s in strings if deficiency.derivable(s, kind, applied=False)}, want)
        coordination = {k for k in product(deficiency.SCALE, repeat=2) if deficiency.derivable('V N and N', k)}
        self.assertEqual(coordination, {('strong', 'strong')})
        self.assertEqual([deficiency.derivable('V only N', k) for k in deficiency.SCALE], [False, False, True])
        self.assertTrue(deficiency.derivable('V N and N', 'weak', applied=False))
        for sentence, good, string, kinds in deficiency.JUDGED:
            self.assertEqual(deficiency.derivable(string, kinds), bool(good), sentence)
        fails = lambda waits: {(p, n) for p, n, _, holds in deficiency.universal_25(waits) if not holds}
        self.assertEqual([fails(w) for w in (None, 'every object')], [{('strong', 'clitic')}, set()])
        self.assertEqual(fails('pronouns'), {('clitic', 'clitic'), ('strong', 'clitic')})           # only if noun phrases are plain
        self.assertEqual([n for n, good, w in D + NEW + GAPS if typed_clauses.derivable(w, typed_clauses.APPLIED) != bool(good)], [])

    def test_coding(self):
        """CODING.md has an example for every coded order, and is up to date."""
        self.assertEqual({(v, o) for v, _, orders, _ in clitic_orders.DATA for o in orders}, set(coding.EXAMPLES))
        self.assertEqual({r[:1] + r[2:5] for r in corsican.DATA}, set(coding.CORSICAN))
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'CODING.md'), encoding='utf-8') as f:
            self.assertEqual(f.read(), coding.markdown())

    def test_loro(self):
        """deficiency.py, a counterexample: Non dirò mai loro tutto needs a pronoun lifted in the lexicon, which can then be coordinated."""
        self.assertEqual([k for k in deficiency.SCALE if deficiency.derivable('V X N', k)], ['strong'])
        self.assertTrue(deficiency.derivable('V X N and N', 'strong'))

    def test_clitic_orders(self):
        """clitic_orders.py: deficient pronouns have one order before the verb and two after it. Seven varieties have two before it."""
        self.assertEqual({o for o in clitic_orders.derived('D', 'A', 0, False) if o.endswith('V')}, {'A D V'})
        self.assertEqual({o for o in clitic_orders.derived('D', 'A', 0, True) if o[0] == 'V'}, {'V A D'})
        self.assertEqual({o for o in clitic_orders.derived('D', 'A', 0, False) if o[0] == 'V'}, {'V A D', 'V D A'})
        self.assertTrue(all(o.index('A') < o.index('D') for o in clitic_orders.derived('D', 'A', 1, True)))      # split or not
        done = clitic_orders.results()
        failed = {name for name, r in done.items() if isinstance(r, list)}
        before = {name for name, _, orders, _ in clitic_orders.DATA if sum(o.endswith('V') for o in orders) > 1}
        self.assertEqual(failed, before)
        self.assertEqual((len(done), len(failed), sum(r == 'weak' for r in done.values())), (27, 7, 8))
        self.assertEqual([clitic_orders.single(o) for o in clitic_orders.BORGOMANERO[0]], [{True}] * 3)

    def test_corsican(self):
        """corsican.py: lu can take the dative, and u cannot. Only lu can be second, and only where the accusative is wanted last."""
        self.assertEqual([corsican.orders('A', lifted, waits) for lifted in (False, True) for waits in (False, True)],
                         [{'A D V'}, {'V A D'}, {'A D V', 'D A V'}, {'V A D', 'V D A'}])
        self.assertEqual([corsican.orders('D', lifted, waits) for lifted in (False, True) for waits in (False, True)], [{'D A V'}, {'V D A'}] * 2)
        self.assertEqual([len(corsican.failures(a)) for a in ('pair', 'weak', 'mood')], [0, 11, 10])
        self.assertFalse(any(r[3] == 'u' and r[4] in ('D A V', 'V D A') for r in corsican.DATA if r[1] == 'A'))

    def test_me_se(self):
        """me_se.py: inherent se is a modifier. It can precede or follow the dative before the verb, and only precede it after the verb."""
        self.assertEqual([me_se.modifier(p) for p in ('never', 'may', 'must')], [{'S D V', 'V S D'}, {'S D V', 'D S V', 'V S D'}, {'D S V'}])
        self.assertEqual({a: sum(bool(me_se.settings(a, k)) for k in me_se.DATA) for a in me_se.ACCOUNTS}, dict(argument=6, lifter=2, modifier=9))
        self.assertIn('V D S', me_se.modifier('may', landing=False))
        self.assertIn('D V S', me_se.modifier('may', host=False))
        self.assertEqual((sum(me_se.HEAP.values()), me_se.HEAP['me se', 'se te']), (234, 0))
        self.assertTrue(all(a / b < c / d for a, b, c, d in me_se.COSER))                       # te se is always more common than me se

    def test_predicted(self):
        """Five judgements made after the predictions. The fifth condition does the work in two of them. The grammar with sides agrees."""
        for sentence, good, w in PREDICTED:
            self.assertEqual((typed_clauses.derivable(w), words.derive(w)), (bool(good), bool(good)), sentence)
        self.assertEqual([typed_clauses.excluded_by(w) for _, good, w in PREDICTED if not good], [[()], [('stranded',)], [('stranded',)], [('steps', 'in order'), ('one lift', 'in order')]])

    def test_weak_pronouns(self):
        """Unlifted pronouns, lifted noun phrases and a low subject after a fronted verb replace the condition on weak pronouns."""
        wrong = lambda **k: [n for n, good, w in D + NEW if weak_pronouns.gram(w, **k) != bool(good)]
        self.assertEqual(wrong(), ['2b+ikke', 'fn7'])
        self.assertEqual(wrong(low=False, wait=True), ['157b', '2b+ikke', 'fn7'])
        for good, order in ((1, "v9 v1 a4 S Ow"), (0, "v9 v1 S v2 Ow a4"), (1, "v9 v1 S a4 v2 Ow"), (0, "C S v9 O a4")):   # kysset har ikke Marit 'a; *kysset vil jeg ha 'a ikke; kysset vil jeg ikke ha 'a
            self.assertEqual(weak_pronouns.gram(order.split()), bool(good), order)
        self.assertTrue(weak_pronouns.embedded('C S h Ow'))                                    # kysset tror jeg ikke at han har 'a
        self.assertFalse(weak_pronouns.embedded('C S h a4 Ow'))

    def test_without_tuples(self):
        """one_rule_clauses.py: the judgements, and the core cases that need no condition specific to Norwegian."""
        old, new = one_rule_clauses.report()
        self.assertEqual((old, [n for n, _, _ in new]), ([], ['2b+ikke', 'fn7']))
        for bad in ('S v1 Ow a4 v9', 'S v1 O a4 v9', 'C S Ow a4 v9', 'S v9 O a4 I'):
            self.assertFalse(one_rule_clauses.grammatical(bad.split(), frozenset()), bad)
        self.assertEqual(sum(not one_rule_clauses.grammatical(w, frozenset()) for _, good, w in D if not good), 12)
        for name in one_rule_clauses.CONDITIONS:                      # each condition is needed
            self.assertTrue(one_rule_clauses.report(frozenset(one_rule_clauses.CONDITIONS) - {name})[0], name)
        for bad in ('C v9 S O a2', 'v9 v1 O S a4', 'x v1 a4 Sw v9 Ow', 'v9 O v1 S v2 a4'):
            self.assertFalse(one_rule_clauses.grammatical(bad.split()), bad)

    def test_plain_lifting(self):
        """ASSUMPTIONS.md: what follows from plain lifting, and which half of the limit does what."""
        got = {x: ''.join('y' if ok else '-' for ok, _ in plain.facts(on).values()) for x, on in plain.LIMITS.items()}
        self.assertEqual(got, {'plain': '-----yy---', 'word': 'yyy--yyy--', 'level': '--yyyyyy--', 'both': 'yyyyyyyy--', 'comp': 'yyyyyyyyyy'})

    def test_waiting(self):
        """ASSUMPTIONS.md: one statement about waiting, and what follows if arguments do not wait."""
        self.assertEqual((len(waiting.noun_phrase()), len(waiting.noun_phrase(('complete',)))), (14, 24))
        self.assertEqual((waiting.clitics(), len(waiting.clitics(('steps',)))), ({('dare', 'me', 'lo')}, 3))
        self.assertEqual(waiting.norwegian({'f': 'c'}), [])
        self.assertEqual(waiting.norwegian({'f': 'c', 'a': 'a'}), ["jeg har 'n ikke sett", "at jeg 'n ikke så"])
        self.assertEqual(waiting.cluster(2, False, True), {('A2', 'V2', 'V1'), ('A2', 'V1', 'V2'), ('V1', 'A2', 'V2')})        # Swiss German, all three
        self.assertEqual(len(waiting.cluster(3, False, True)), 9)
        for order in waiting.cluster(3, False):
            place = {w: i for i, w in enumerate(order)}
            self.assertTrue(place['A1'] < place['A2'] < place['A3'] and all(place[f'A{i}'] < place[f'V{i}'] for i in (1, 2, 3)))
            self.assertTrue(avoids_213(tuple(int(w[1]) for w in order if w[0] == 'V')))

    def test_waiting_hungarian(self):
        """By a different route than hungarian.py. The finite verb cannot wait, and a unit has to be complete."""
        fit = lambda **k: sum(r == ([], []) for r in waiting_tests.compare(**k).values())
        self.assertEqual((fit(), fit(whole=False), fit(finite='waits'), fit(places='all')), (7, 4, 4, 6))
        for n, prefix, clause in product((2, 3, 4, 5), (True, False), hungarian.CLAUSES):
            self.assertEqual(waiting_tests.cluster(n, prefix, clause), hungarian.chain(n, prefix, clause), (n, prefix, clause))

    def test_waiting_norwegian(self):
        """A phrase in which the verb waits is not lifted: *fortalte ikke du det meg, *fortalte ikke Jens det meg. Both were judged after typed_clauses.py excluded them."""
        told, bad = waiting_tests.told, 'fortalte ikke {} det meg'
        for subject in ('du', 'Jens'):
            full, short = f'fortalte {subject} det meg ikke', f'fortalte {subject} det meg'
            self.assertEqual(told(full, ('a',)), {full})
            self.assertEqual(told(short, ('a',)), set())
            self.assertIn(short, told(short, waiting_tests.CHAIN))
            self.assertIn(bad.format(subject), told(full, ('a',), lift=True))
            self.assertIn(f'{subject} fortalte det meg ikke', told(full, ('a',), complete=False))
        self.assertIn(bad.format('Jens'), told(full, ('a',), lift=True, leaning=True))              # leaning is not enough
        self.assertTrue(typed_clauses.derivable('x v9 a4 S Iw Ow'.split()))                       # fortalte ikke Jens meg det

    def test_which_and_how(self):
        """What is complete can be shared, and what is not has to be passed on."""
        q = which_and_how
        self.assertEqual([s for s, want, _ in q.DATA + q.TWO + [(*x, '') for x in q.MORE] if q.derives(s) != want], [])
        self.assertEqual([bool(shared_parts.structures(ws, 'q')) for _, ws in q.AN_ADVERB], [False, False, True])
        self.assertEqual([bool(shared_last.structures(*x[1:])) for x in q.AS_IT_IS], [False, True])
        self.assertEqual(len(q.closed_questions()), 1)

    def test_ledger(self):
        """Every Norwegian condition is needed, two of them for one sentence only."""
        wrong, types, by = ledger.ledger()
        self.assertEqual((wrong, len(types)), ([], 15))
        self.assertEqual({c: len(n) for c, n in by.items()}, {'steps': 1, 'modifiers': 2, 'second': 2, 'one lift': 4, 'in order': 9, 'particle': 1, 'stranded': 3, 'landing': 1})

    def judgements(self, rule):
        with Pool() as pool:
            done = pool.map(rule, [(*d, False) for d in D] + [(*d, True) for d in NEW], 1)
        old, new = done[:len(D)], done[len(D):]
        self.assertEqual([n for n, g, r, _ in old if g != r], [])
        # Two known failures, described in the README.
        self.assertEqual([n for n, g, r, _ in new if g != r], ['2b+ikke', 'fn7'])

    def test_judgements(self):
        self.judgements(holmberg.check)

    def test_judgements_right_adjoints_only(self):
        self.judgements(clauses.check)


if __name__ == '__main__':
    unittest.main()
