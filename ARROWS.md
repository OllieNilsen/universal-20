# Two arrows: research notes

Notes for the second paper. The research comes first; `paper/arrows.tex` is an early draft and is not updated until the picture is stable.

**Aim.** Find every assumption in the first paper that is not a matter of the lexicon, and look for a formalism in which it does not have to be stipulated. The starting point is multimodal type-logical grammar (Moortgat, Morrill), with one arrow for steps of the hierarchy and one for selection.

**The system so far** (`python/arrows.py`). Functors follow. Phrases combine loosely (o) or tightly (\*). Projecting words have a key, embedding ones do not. *Regroup:* (A o B) o C becomes A o (B o C). *Swap:* A o m becomes m \* A, if m is a word with a key.

A summary of findings 17–23, on the noun phrase, is in `NOUN_PHRASE.md`.

## The stipulations

Lexical, and expected to stay: which words are lifted, which verbs wait, which pronouns are weak, the types of French *me le* and *le lui*. The hierarchy itself is taken as given.

| | Structural stipulation | Where | Status with two arrows |
|---|---|---|---|
| 1 | Functors follow | 2 | **Still assumed** |
| 2 | Only LIFT and COMP | 2.4 | **Replaced** by Regroup and Swap |
| 3 | One step: a single word | 2.4 | **Follows:** only words have keys |
| 4 | One step: that wants a level | 2.4 | **Reduced** to: projecting arrows have keys |
| 5 | One lift | 4.2 | **Reduced** to: weak pronouns combine tightly |
| 6 | Arguments in clusters wait, and land before the cluster | 3.3 | **Follows** (below) |
| 7 | A limit on open arguments | 3.3 | **Open.** Not needed for the orders, but perhaps for generative power |
| 8 | Units, in Hungarian | 3.4 | **Replaced** by a licence that comes from above (below) |
| 9 | What may front in Hungarian | 3.4 | **Mostly follows** from the same licence (below) |
| 10 | Norwegian 1: a phrase with a verb is lifted to take an adverb or auxiliary | 4.6 | **Reduced** to: nonfinite verb phrases are only predicted (finding 13) |
| 11 | Norwegian 2, and the verb-second frame | 4.2, 4.6 | **Reduced** to two demands on the clause and the types of adverbs (finding 13) |
| 12 | Topics wait, and land at the clause edge | 6 | **Follows** from the type of topics, with two assumptions about silent phrases (finding 12) |
| 13 | Norwegian 3, 4 and 5 | 4.6 | **Open.** 4 and 5 depend on 12 |
| 14 | One host, and blocking, in Romance | 5.3 | **Open.** Try: a clitic combines tightly with its host |
| 15 | No lifted pronouns with simple noun phrases (Universal 25) | 5.5 | **Open.** Perhaps a matter of the lexicon |

The last column is about the system with two arrows. Finding 7 describes a second system, which does without 1, 2, 3 and 6 as well as without the second arrow, but has assumptions of its own. Finding 25 lists what is left.

## Findings

**1. The two rules are not arbitrary** (`python/arrows_rules.py`). I took all rules that regroup two phrases or swap a word or a phrase, with every choice of loose and tight: 40 rules, and all sets of at most three. They give 217 different sets of orders for four words. No single rule gives No 213, and only one pair does: Regroup and Swap as above. This does not explain the rules, but it shows that there is no equally simple alternative of this kind.

**2. If phrases can swap, the result is the separable orders** (22 of 24 for four words), as in Steedman (2020). The step from 22 to 14 is that only words have keys.

**3. Verb clusters need no waiting** (`python/arrows_clusters.py`). A verb wants the verb phrase below it, with a key, and then its argument, without one. For two verbs, three orders are derived:

- A1 A2 V2 V1, as in German
- A1 A2 V1 V2, as in Dutch
- A1 V1 A2 V2, as in varieties with verb projection raising

The arguments always come in the order of their verbs, because an argument has no key. If they all precede the verbs, the orders of the verbs are exactly those without 2-1-3 (checked for up to four verbs). The first paper showed that the Dutch order can be derived without waiting there too, but then with no limit on open arguments, and the grammar is too strong. Whether that holds here has to be found out.

**4. Units in Hungarian are a licence** (same script). Suppose that Swap needs a licence, which comes from the top of the clause and is passed down only through swapped steps: [A o m] becomes m \* [A]. Then swapping starts at the top and stops somewhere, which is what Units says in other words. There is no Regroup. A prefix has no level, so its verb has no key for it. In focused clauses, one immediate part of a licensed phrase goes in front. This gives the same orders as the grammar of the first paper for two to five verbs, with and without a prefix, in all three types of clause. For four verbs, these are the orders in Koopman and Szabolcsi (2000). The licence was designed with the data known. Objects, and verbs like *utálni*, are not covered.

This is the idea in Moortgat (1999), where the key comes from the clause and is passed down to the verbs.

**5. Simple extraction is too free for fronted verbs.** *Jeg har ikke kysset 'a* is fine. If any word could be moved to the front from there, \**Kysset har jeg ikke 'a* would be derived. So number 12 cannot be solved with Moortgat's rules for extraction alone. What moves probably has to be at the edge of its phrase first, as in Fox and Pesetsky.

**6. One arrow with keys only: no success so far** (`python/arrows_keys.py`). The idea was to derive the two arrows from one arrow and one pair of residuated operators. All words are locked, the clause supplies one key, and a projecting word shares its key with its argument, while an embedding word asks for a phrase with a key of its own. I tried every triple of rules (keep the order, swap, regroup) with every choice of keys before and after, adding at most one key per rule, in three versions: with one key from the goal, and with keys left behind, with and without a lock on the noun. None gives No 213. In none of these rules does it matter whether something is a word or a phrase, so this does not show that unary operators cannot do it. It shows that sharing keys is not enough by itself.

**7. A proof built one word at a time needs neither structural rules nor two arrows** (`python/incremental.py`). Take linear logic, where the order of the hypotheses plays no role, and build the proof from left to right. A word x -o y that comes after its x takes it. A word that comes before its x can predict it: x becomes a goal, and a goal is met by the next thing that is complete. Goals are met last in, first out.

- For two to six words, this gives exactly the orders without 2-1-3. If 2 comes first, it predicts its argument. Then 1 comes, and it has to predict 2, since 2 is not complete. When 3 comes, only the last goal can be met, and that is the wrong one: 3 is the argument of 2, and not of 1.
- With one more assumption, *only levels of the hierarchy can be goals*, it gives the same orders as the first paper for a verb, one object of each kind and one or two adverbs. If every functor can predict, a plain object can follow its verb, and a lifted one can precede it.
- If what has been found is also used last in, first out, verb clusters come out as in finding 3 (up to four verbs), again without waiting. If it can be used in any order, there are 9 orders for two verbs instead of 3.
- A weak pronoun has to come directly after the verb phrase it takes, with no goal in between. This is One lift.
- If a word can only predict when nothing has been found, and has to give exactly what is wanted, the result is Hungarian after negation or focus, for two to five verbs, with and without a prefix. This was designed with the data known. Neutral clauses are not covered.

What this does to the table: 1 (functors follow) is no longer about order. A functor that follows finds its argument, and one that precedes has to predict it. 2, 3 and 6 are not needed. Two arrows are not needed either, for these data: what matters is whether the argument is a level. A verb like *think*, which wants a whole clause, will be a test, since its argument is a level too, but a new hierarchy starts there.

What is assumed instead: goals and found things are each used last in, first out; only levels can be goals; and a functor can reach what was found last past a goal. The first of these is a claim about memory, and it is not new to build proofs of this kind from left to right: Johnson (1998) and Morrill (2000) do it with proof nets, to explain what is hard to understand. So far I have read only their opening sections. Both use the count of unmet dependencies to explain difficulty, and leave word order to the directions in the types; here there are no directions, and the order in which goals are met does that work. A question this raises is why a limit on memory should show up as a limit on grammars.

**8. Norwegian one word at a time: described, but not derived** (`python/incremental_norwegian.py`). The program agrees with all of the 51 judgements from 2003, 9 of the 10 from 2005 (it wrongly rejects *x v9 S Ow Iw a4*), and the nine others. But this says little:

- I revised it several times with the judgements in view.
- It has six conditions, and verb second is assumed on top of them. The first paper has five and verb second. Two of the six are switched off without any effect on the judgements (*topic*) or with an effect on a single one (*strict*). With no conditions at all, 51 of the 61 are right.
- On twelve sets of words that I had not looked at while building it (4,944 orders), it derives all 64 orders that the grammar of the first paper derives, and 14 more. All 14 have a fronted phrase and an auxiliary, as in *v9 v1 Ow S a4*, or a particle.

So 10, 11 and 13 stay open. The one encouraging thing is that a single condition, *strict*, does the work of Norwegian 1 and resembles the Hungarian one. It is not the same condition: in Norwegian, one more step can follow a verb in front.

**9. Which types can be goals** (`python/polarity.py`). In focused proof search (Andreoli 1992), atomic types are positive or negative. If the argument of a functor is positive, it must be there already. If it is negative, it becomes a goal, and it does not matter whether it is there already or comes later. So "can be found or predicted" is one rule, and the assumption in finding 7 becomes: *levels are negative, and entities are positive*. This restates the assumption in terms that logic has for other reasons. It does not explain why levels are the negative ones.

| Levels | A functor can reach past a goal | Orders of 2, 3, 4, 5 words |
|---|---|---|
| negative | yes | 2, 5, 14, 42: No 213 |
| negative | no | 2, 4, 8, 16: each word goes at one edge of what it takes |
| positive | either | 1, 1, 1, 1: every functor follows |

So reaching past a goal is what composition was in the first paper. It is needed for 3-1-2, as in N Dem A, and it remains an assumption.

*No 213 for any number of words.* The words are 1 to n, and each takes the phrase that the next one heads. (a) Suppose that b comes before a, and a before c, with a < b < c. When a comes, b is not complete, since c is inside its argument. So a has to predict, and its goal lies above that of b. The goal of a needs a phrase that contains b, and b needs one that contains c. When c has come, the goal of b cannot be met, because the goal of a is in the way. (b) Suppose that there is no 2-1-3, and that the order is u 1 v. Every word in u is then lower in the hierarchy than every word in v. By induction u is complete when 1 comes. If v is empty, 1 takes u. If not, 1 predicts its argument, the lowest word of v takes u past that goal, and by induction v meets the goal. If u is empty, v contains the noun.

*Holmberg's Generalization without a mark.* Suppose that the verb can predict its object, that is, that this entity is negative. The object can then follow the verb, but only if nothing comes between them: V O X and X V O, but not V X O. These are the same orders as those of a weak pronoun after the verb, with one, two and three adverbs. So One lift may be the difference between an object that the verb predicts (weak) and an object that takes the verb (full). The catch is that such an object can also precede the verb, which is wrong for Norwegian. It might be right for clitics in Romance. This is the most promising result of this round.

*Topics.* Let a functor that wants a functor predict by supposing: an object of type (e -o clause) -o clause supposes an e, and predicts a clause. It then comes before the clause, and the supposed e waits for its verb. A marked object has to take the last thing that came, so it cannot do this, and a weak pronoun is no topic. This would settle 12 without a rule for waiting. The catch is that an object lifted over the verb could do the same, and it would then precede the verb in the middle of a clause. So something must allow this for clauses and not for verb phrases.

*Clauses under a verb.* In *X think that V*, one arrow lets the words of the two clauses mix: 4 of the 14 orders split the lower clause. If *think* wants a boxed clause, and nothing before a goal for one can be used until it is met, 1 of 11 is still split (V X that think). This is the usual work of the residuated operators, but it is not enough here.

*The Galois connected operators.* They have done no work yet. A -> 0(A0) is lifting, so they may be a way to write "lifted", but what was needed here was polarity. That may be the better tool.

**10. Pronouns: prediction works in simple clauses, and fails elsewhere** (for Norwegian, finding 12 solves this) (`python/pronouns.py`).

*Norwegian.* Suppose that a weak pronoun is an entity that the verb predicts. The mark can then be dropped, and in clauses where the verb is not fronted, all judgements come out as before. But five good sentences are lost, all with a verb in front, as in *Kysset har jeg 'a ikke*. The verb has looked for its object, but other words come in between. The mark on the pronoun, by contrast, only cares about what is just before the pronoun. So prediction gives adjacency to the verb, and what the data show is that no adverb may come in between. (The program checks the word before the pronoun. It does not derive the sentences from the types.) That a predicted pronoun must not precede its verb is a further assumption.

*Romance.* Suppose that each verb form can predict its accusative, its dative, both or neither. The order after the verb is then always the mirror image of the one before it. Of the 23 varieties with more than one order in `clitic_orders.py`, this derives 3, and the first paper derives 16, including these 3. Italian *me lo dà, dare me lo* is the simplest counterexample. So verbs that wait are still needed, and polarity cannot replace them.

*Universal 25.* If the polarity of entities is set once for a whole language, a simple pronoun can only follow the verb if a simple noun phrase can. But this is the same assumption as in the version of the first paper where words choose their sides. Lifted pronouns with simple noun phrases still have to be excluded.

So the hope in finding 9 did not hold up: One lift, the waiting of verbs in Romance and Universal 25 do not have one source in polarity. For the levels, polarity still does its work. For pronouns, the mark is better, as long as fronted verbs are treated as verbs that have been found. Finding 12 changes that.

**11. What is new here?** As far as I can tell after a few searches, which cannot settle it:

- Not new: focusing and polarity in type-logical grammar. Bastenhof (2011), and Greco, Richard, Moortgat and Tzimoulis (2020), use them for the Lambek-Grishin calculus. In Bastenhof, atoms are given a positive or negative bias, and the purpose is the semantics. Morrill has used focusing to avoid having several derivations with the same meaning.
- Not new: that the bias of atoms decides between working forwards and backwards (Chaudhuri, Pfenning and Price 2006, known only from the abstract).
- Not new: a stack for Universal 20 (Medeiros 2018), and proofs built from left to right (Johnson 1998, Morrill 2000). Finding 7 has a stack too, for goals. How it differs from Medeiros has to be worked out with care, since the orders are the same.
- Not found: the polarity of atoms used to derive which word orders are possible, or Universal 20 derived in this way. This has to be checked with someone who knows the field before it is claimed.

**12. Topics by hypothetical reasoning** (`python/topics.py`).

*A first try that was wrong.* In *Kysset har jeg 'a ikke*, the auxiliary comes after its argument, so it could simply take it, and *kysset har* would be one finite verb. This gets the judgements right. But a finite verb in second position has a topic before it, so \**Derfor kysset har jeg 'a ikke* should then be good. *Kysset* is the topic, and *har* is the finite verb.

*The analysis.* A topic of type A supposes a silent A, and wants a clause that is made with it: (A -o clause) -o topic clause. This is the usual treatment of extraction in type-logical grammar. A can be an entity, or a verb phrase that lacks something: *kysset* is e -o l0. A main clause has one topic, and there is no special rule for verbs. Two things are assumed about the silent A:

- It is used as soon as a word looks for it.
- It is never found on its own. Only what looks for it can use it, and nothing can take it.

In *Kysset har jeg 'a ikke*, *har* gets its subject and looks for a verb phrase. The silent one is there, and it looks for an object. The pronoun comes at once, and *ikke* follows. In \**Kysset har jeg ikke 'a*, *ikke* has come in between.

*What follows from it.* Of the six conditions in finding 8, three are not needed any more:

- *weak:* a weak pronoun is an entity that is only ever predicted (finding 9). The five sentences lost in finding 10 are derived. So One lift is not needed for Norwegian.
- *stranded:* a full object is lifted, and takes a verb that has been found. A silent verb is never found, so \**Kysset har jeg Marit ikke* is out.
- *topic:* a weak pronoun is only predicted, so it cannot be a topic.

*Particle* is reduced to its other half: a full object does not come after a particle phrase. The exceptions for fronted verbs are gone from *strict* and *particle*. Number 12 in the table (topics wait) follows from the type of topics. The catch in finding 9, that an object lifted over the verb could also predict, is still there: the program only lets topics suppose something.

*The data.* It agrees with 64 of the 65 judgements. The one that is wrong, *x v9 S Ow Iw a4*, was wrong before. For 26 of 30 sets of words, in all orders, it derives exactly what the first paper derives. In the other four it derives less, and nothing that the first paper does not. The first paper does derive *x v9 P a4 S Ow*, with a particle phrase before the subject and *ikke* in between, which is probably a fault there (not judged). One order was a fault: \**Derfor kysset på kinnet jeg 'a ikke*, which Øystein Nilsen judges ungrammatical. It is excluded if a particle phrase belongs to the verb phrase, and so cannot take a verb that still wants its subject. This too was changed after the judgement. But I knew the judgements and the first paper's orders, and corrected the program several times to match them. The types are written into its steps, so it is not a general prover.

*Long distance* comes without anything added, since the silent phrase can be used in a lower clause: *Kysset tror jeg ikke at Per har 'a*, *Marit tror jeg at Per ikke kysset*. It excludes \**Kysset tror jeg 'a at Per ikke har*. No judgements were available for these. The first paper does not cover them.

| Still assumed | What needs it |
|---|---|
| The finite verb comes second, after one topic | not tested by switching it off |
| *second* (replaced in finding 13) | 128b, 130b |
| *strict* (restated in finding 13) | none of the 65, but without it \**at jeg så Ola ikke* is derived |
| *particle*, for full objects | none of the 65 |
| The two assumptions about silent phrases | weak pronouns and full objects after a fronted verb |

*Open.* Islands: nothing stops the silent phrase from being used too deep. This is where Moortgat's structural modalities, or the boxes of finding 9, should come in. That a silent phrase is used at once resembles what is said about how listeners fill gaps, which I have not looked into. Romance is not helped: verbs that wait are still needed there.

*A judgement that went against it.* The first version excluded *Kysset har jeg 'a ikke på kinnet*, which the first paper allows. Øystein Nilsen judges it good, but in a particular context: kissing is contrasted with other things one can do to a cheek. I had assumed that a particle phrase belongs to the bare verb phrase, and a silent verb cannot be taken by anything. Now it takes whatever is complete and directly before it, here the whole clause (x -o x), or else a bare verb. The same assumption had also wrongly excluded *Derfor kysset jeg 'a ikke på kinnet*, where nothing is fronted. The context fits: *på kinnet* is outside the topic, and it is given, while *kysset* is contrasted. But this was changed after the judgement, so it is no confirmation. *Kysset Marit har jeg ikke på kinnet* is now derived as well, as in the first paper, but Øystein Nilsen finds that it "feels funny". Neither grammar separates it from the version with *'a* outside the topic. I have not added a condition for it. There are two possibilities, not yet told apart. It may be a matter of contrast: with *Marit* in the topic, what is contrasted is kissing Marit, and not just kissing. Or it may be a matter of structure: a topic that contains the object may have to contain the particle phrase too. A test is *Kysset henne har jeg ikke på kinnet*, where the object is in the topic, but is given.

*Not judged yet:* *Kysset vil jeg ikke ha 'a* (good, also in the first paper), \**Kysset vil jeg 'a ikke ha* (bad, also there), *Kysset tror jeg ikke at Per har 'a* (good) and \**Kysset tror jeg at Per ikke har Marit* (bad).

**13. Verb second is verb first, with a position to fill** (`python/topics.py`). This is Øystein Nilsen's idea, from his thesis: the whole verbal projection demands that its finite verb comes first, and the clause has a further position that has to be filled, by a topic or a wh-phrase. A verb-second language is like a VSO language in which a topic position must be filled, usually by the subject. Order of the Universal 20 kind should then hold up to that position, but not of it.

*Two demands.* I had first let the topic look for the finite verb. That cannot be right, since the two demands come apart:

| | Finite verb first | Position filled |
|---|---|---|
| Main clause | yes | yes |
| Yes/no question | yes | no |
| Wh-clause under a verb | no | yes |
| Clause with *at* | no | no |

With the two demands kept apart, the program covers all four types.

*Verb first.* The goal of the projection is a finite verb (fin). A focus particle is fin -o fin, and so can come before the verb. An adverb gives a level, or modifies a focus particle, but never gives a finite verb. This gives *Jens vanligvis bare svarer ikke* and excludes \**Jens vanligvis svarer ikke*, which was the condition *second*. It has become a matter of the types of adverbs and focus particles.

*Main clauses are questions with one phrase in front.* For nine combinations of words and topic, I compared the main clauses with the yes/no questions from which the topic has been removed. In eight, the orders are exactly the same. The ninth is a weak object with the subject as topic. From *Så ikke jeg 'a* one would expect \**Jeg så ikke 'a*. It is excluded because the silent subject is used at once, right after the verb, and so the verb looks for its object before *ikke*. So this case tests the assumption that silent phrases are used at once, and the judgement (154b) supports it.

*Universal 20 below the topic.* In six sets of words, the verbs and adverbs of the verbal projection never have the order 2-1-3. This holds by the way goals are met, so it is a check and not a discovery. But it means that the finite main verb needs no movement: in *kysset jeg vanligvis ikke*, the lowest word comes first and the others follow in the order of the hierarchy, 3-1-2, as in N Dem A. The topic position is another matter. *Vanligvis har jeg ikke kysset 'a* is 2-1-3-4, if the finite auxiliary is above the adverbs. It is a normal sentence, and only the topic makes it possible.

*Strict.* It can be stated in the same terms as weak pronouns and silent phrases: *a phrase of the hierarchy is only predicted, unless it is the finite verb with its arguments*. Once a nonfinite verb has come, only its own arguments can follow until it has met its goal. So three kinds of things are only predicted. That is one notion, but what falls under it still has to be listed.

*What is still assumed for Norwegian:* the two demands on the clause; what is only predicted; that silent phrases are used at once; and that a full object does not follow a particle phrase. Also, a weak subject can fill the position although a weak object cannot. If the subject fills it by default, and not as a topic, this is expected, but the program simply allows it.

Islands are left for work on A-bar movement.

**14. Not "only predicted", but "can be kept"** (`python/keeping.py`). Weak pronouns, silent phrases and nonfinite verb phrases have little in common, so a property that they share looks suspicious. Turned around, it is simpler. *Whatever has been put together is used at once. To be kept for later, it needs a licence.* In Norwegian, only one thing has it: the phrase of the finite verb, as long as no adverb and no spoken nonfinite verb is in it. What has no licence can still wait for the next word, if it wants something. So:

- A nonfinite verb gets its arguments directly after it, or else it meets its goal.
- A weak pronoun wants nothing, so it cannot wait. It has to meet a goal that is there when it comes.
- A full object is a functor. It takes the finite verb, which has been kept, across adverbs.

This is what the unary operators do in Moortgat's work: a structural rule applies only to what is marked for it. Here the rule is to keep something. I have not worked out the logic of this.

*A general prover.* The earlier programs for Norwegian had the types written into their steps. This one has a lexicon of types and a few general steps (meet a goal, take, predict, put down). It agrees with the same 64 of the 65 judgements. In 30 of 32 sets of words, it derives exactly what `topics.py` derives, in all orders. The differences are three orders with a focus particle before a finite auxiliary, such as *S f3 v1 a4 v9*, which have not been judged. Some of the types were chosen with the results of `topics.py` in view.

*What the licence does.* None of the 65 judgements needs it. If everything can be kept, *S v1 v9 O a4*, *C S v9 O a4* and *S v9 Ow a4 a2* are derived, among others. The first two are the well-known fact that nonfinite and embedded verbs do not precede the adverbs.

*The noun phrase.* Here, the licence says which phrases a language can keep:

| Can be kept | Orders |
|---|---|
| nothing | Dem Num A N |
| the bare noun | that one, and Dem Num N A, Dem N Num A, N Dem Num A |
| the noun with its adjective | Dem Num A N, Dem A N Num, A N Dem Num |
| everything | the 14 |

The second row has the orders in which only the noun moves, in Cinque's terms. In general, what can be kept corresponds to what can move in his account. So the difference between languages would lie in what they can keep. That is a lexical matter of the kind we are looking for. Main clauses in Norwegian are like the second row: only the lowest word can be kept, and the rest are in the order of the hierarchy. This has not been compared with the frequencies.

*Still assumed:* the licence itself, and that it belongs to the finite verb in Norwegian; that a silent phrase cannot wait at all, not even if it wants something; that a particle phrase put together with a verb that wants an object takes no more arguments; and the demands in finding 13.

**15. Can a word that lowers be made contradictory?** (`python/levels.py`). This is Øystein Nilsen's question. Nothing in linear logic excludes a numeral of type n2 -o n1, which takes a phrase that already has a numeral and gives one of the level below. The levels are just atoms, and the logic does not know that they are ordered. With such a word, modifiers can be stacked without end: there are 47 stacks of at most four words on a noun, instead of 8. Can the logic itself rule this out, as Russell's types rule out his set?

*Extended projections as one atom.* Let there be one atom for each extended projection, n for nouns and v for verbs. The levels are made from it with an operator ▷, "one step later": n1 is ▷n, and n2 is ▷▷n. This is close to Grimshaw's idea that a functional head has the same category as its lexical head, and differs only in its functional value. The numeral above is then ▷▷n -o ▷n.

*Löb's rule.* In the logics where ▷ is used (provability logic, guarded recursion), this rule holds: if ▷A implies A, then A holds. It is a tamed version of Curry's paradox, which is a relative of Russell's. For us, it says that a language with a word that lowers has noun phrases without a noun. The word would apply to itself for ever. So:

> If every projection needs its lexical head, no word lowers within a projection.

This is not a contradiction in the logic, but a contradiction with headedness. In the simplest model, each atom has a height, and ▷ adds one. Raising and staying are always possible. Lowering forces the height to be infinite, which means that the atom holds with no word for it. In general, a lexicon collapses in this way if and only if there is a circle of words that lowers in total.

*Where a new projection begins*, lowering is needed. A verb takes n3 and gives v0. This is fine, since the atoms are different. But it is not enough. A noun such as *claim* takes a clause, and the clause can contain a noun phrase. This makes a circle, and the lexicon collapses, although languages embed in just this way. The remedy is that a finished projection is closed: what is outside can only use it if it holds at every stage. Then embedding is fine, and lowering within a projection still collapses. In guarded type theory, quantifying over clocks does this work (Atkey and McBride 2013, known only through later papers). So an extended projection would be what runs on one clock, and its boundary the place where the clock is closed off.

*Where it breaks.* In these logics, whatever holds now holds later too. So a word that can apply at one stage can also apply at any later one. An adjective could then be put on top of a numeral, and the hierarchy is gone: all orders of A, Num and Dem on a noun are possible. So ▷ cannot simply be added to the logic of derivations. For now, there are two parts: derivations in linear logic, where a word applies only up to its own level, and a condition on lexicons, that they do not collapse. This is better than a list of forbidden types, since it follows from headedness, but it is still a condition on the lexicon. It amounts to saying that the levels can be numbered consistently, much as formulas are stratified in Quine's set theory.

*Is it new?* After one search, I have found nothing that uses Löb's rule for extended projections. Svenonius describes the hierarchy as a finite automaton with a monotonicity property. This is related, and has to be read.

*Not done.* The original idea was a limit on lifting: nothing is lifted over a functor that gives something lower than what it takes. If there are no such functors within a projection, there is nothing to lift over. What this does for the limit on lifting in the first paper has not been checked.

**16. A word that lowers has no usable meaning, if levels are stages** (`python/levels.py`). *The assumption about stages did not survive finding 17.* Øystein Nilsen asks why every projection should need its head, and suggests that nothing is wrong with such words in the syntax: they would always lead to something that cannot be interpreted, or in the terms of the Minimalist Program, to a crash at LF. This turns out to be a better way to put finding 15, and headedness is then not needed as an assumption.

*Circularity is not enough.* With no noun, the lowering word can only apply to itself, and the meaning is circular. But if there is a noun, as in *N A Num* with a second, lowering numeral, the derivation is finite, and nothing is circular. So this only excludes noun phrases without a noun.

*What such a word can mean.* Suppose that a phrase of level i is known only from stage i on, and that what is known at one stage is not changed later. A numeral that lowers takes something of level 2, and has to give something of level 1. At stage 1, it has to say what the result is, but it knows nothing yet about what it takes. Later it cannot change its mind. So:

> A word that lowers within a projection gives the same result, whatever it takes.

It would mean the same with *book* as with *cat*. It throws the noun away. If a word has to make use of what it takes, there is no meaning for it to have, and every derivation with it goes wrong, with or without a noun. A word that raises, or stays at the same level, has no such problem. The program confirms this for all pairs of levels up to 3, by listing all possible meanings for two and for three different nouns.

*The boundary of a projection.* A verb takes level 3 of the noun and gives level 0 of the verb. By the same reasoning, it could not make use of its object. If the noun phrase is closed, that is, finished and known from the start, it can. So a noun phrase has to be complete before anything outside the projection can use it. In finding 15, this was needed to allow embedding. Here it follows from the verb having to mean something.

*What is assumed:* that levels are stages in this sense; that what is known does not change; and that a word has to use what it takes. The last one fits linear logic, where nothing is thrown away, but linear logic itself says it about derivations, and not about the meanings of words. The first is the real assumption. It can be read as: a phrase of a higher level needs more to have been settled before it can be interpreted. Whether this is right for adjectives, numerals and demonstratives has not been looked at.

*A division of labour.* The trouble in finding 15 was that words could apply at later stages, and the hierarchy was lost. This concerns derivations. If the derivations are in linear logic, and the stages belong only to the interpretation, the two do not interfere. The hierarchy itself is still stated in the types.

*Empty nouns*, as in *I'll take the red one* without *one*, are not a problem in themselves: there, the context supplies a noun meaning.

**17. Real meanings: not stages, but narrowing** (`python/narrowing.py`). *Finding 18 replaces narrowing with something more general.* Finding 16 assumed that levels are stages of interpretation. I tested this with textbook meanings. A noun describes the groups made of cats, and is number-neutral. An adjective keeps the small ones (each member is small) or the heavy ones (the group is heavy). A numeral keeps the groups of two. A demonstrative keeps the one that is pointed at. The program goes through 7,920 small models.

*The stages fail.* A numeral that lowers does have a meaning, and one that uses what it takes: *put together anything you like from the members of these groups*. This turns *two cats* back into *cats*, and gives something else for *dogs*. So it is not true that such a word can only ignore its noun. Finding 16 holds in the models with stages, but noun phrases do not seem to be like that. Hence, that a word has to use what it takes is not enough.

*What does work.* All the words above do the same kind of thing: they give a part of the set that they take. They narrow it down. The lowering numeral does the opposite. The levels can also be told apart by their meaning:

| | Kind of set |
|---|---|
| N, A N | cumulative: two groups of cats together are a group of cats |
| Num N | quantized: no member is a proper part of another (Krifka's notion) |
| Dem N | a single member |

A part of a quantized set is always quantized, and a part of a single one is at most single. So:

> If words within a projection only narrow, and the levels are these kinds of sets, then nothing can lower.

There is no need for stages, for Löb's rule or for a condition on types. The ban on lowering follows from what modifiers do. And it does not mention numbers for levels.

*Some of the hierarchy follows as well.* After a demonstrative, neither a numeral nor an adjective can add anything: the result is the same or empty. If every word has to add something, a demonstrative has to come last, and so it is the highest. (This holds for adjectives that restrict. Those that only comment are another matter.)

*What does not follow:* that numerals are above adjectives. In these models, the order of the two makes no difference to the meaning, and either can add something after the other. So this part of the hierarchy still has to be assumed, or has another source.

*Boundaries.* Widening is possible, but only where a new projection starts. In *two of those three cats*, *of* takes a single group and gives its parts, and a second numeral is then possible. This is a lowering meaning, and it does need a word of its own and a new noun phrase around it. A verb does not narrow a set of groups at all.

*Problems.* (1) *Fake* and *alleged* do not narrow: a fake gun is not a gun, on the usual view. They do not lower either, since fake guns are still cumulative. So narrowing is too strong, and what is needed may only be that the kind of set is not undone. But then the ban is assumed again. (2) If singular nouns describe single cats, they are quantized from the start. (3) Nothing has been said about verbs, tense and aspect, where the hierarchy is longer. (4) The meanings were simplified, and chosen by me.

*Is it new?* Quantized and cumulative are Krifka's notions. Zamparelli's *Layers in the Determiner Phrase* maps layers of the noun phrase to kinds of meaning, and must be read before anything is claimed.

**18. Nouns individuate, and what is lost does not come back** (`python/individuation.py`). This is Øystein Nilsen's idea, from work that he never wrote up. Baker (2003) argues that only nouns have a criterion of identity: only they fit in *this is the same ... as that*. Gupta (1980) gives this a logic, after Geach: a common noun says what it applies to, and also what counts as the same one. National Airlines can serve more passengers than persons, although every passenger is a person. Nilsen's suggestion for finding 15 is that lowering is not banned as such. There are semantic conditions on when it can happen.

*The model.* The domain consists of stages, bits of the lives of things. An adjective is a set of stages. A noun is a set of stages with a criterion, which divides the stages into things. A numeral counts things. It gives a set of groups, and a group is just the stages in it. A demonstrative gives one group.

*A numeral needs a noun below it.* The same five stages can be counted as anything from one to five things. So a set alone has no number, and *two red* is not false but incoherent. This puts the noun before the numeral, with nothing stipulated about levels.

*No criterion from nowhere.* Let a word that is not lexical be one that brings no information about particular stages. In the usual way (Tarski), what it gives has to be invariant: it cannot tell apart what its argument does not tell apart. Then there are only two criteria that it can give for a set: everything is one thing, or every stage is a thing of its own. So nothing but a lexical word can turn an adjective into a noun.

*Lowering.* The same reasoning shows when a word that lowers can have a meaning:

| After | Can the things of the noun be recovered? |
|---|---|
| an adjective | yes, the criterion is still there |
| the numeral *n*, if there are more than *n* things | yes, by comparing the groups |
| the numeral *n*, if there are exactly *n* things | no |
| a demonstrative | no: only the trivial criteria are left |

A numeral that lowers would therefore fail whenever the numeral below it is exactly right. Instead of the ban, we have:

> What a word has lost can only be replaced by a word that brings its own.

Such words exist, and they are nouns: *pair*, *kind*, *piece*, *group*. They lower, and they start a new projection. In *two of those three cats*, there is a second noun phrase, whose noun is silent.

*Extended projections.* This suggests what an extended projection is: the stretch in which everything is about the individuation that the lexical head brought. That is close to Grimshaw's idea, but with content. It also takes care of *fake* (finding 17). A fake gun need not be a gun, but we count fake guns as we count guns. *Fake* changes what the noun applies to, and leaves the criterion alone.

*Verbs, aspect and tense.* Narrowing is wrong here. Aspect does not narrow a set of events. It gives something else, a set of times: for the progressive, times during the event, for the perfect, times after it. In doing so it loses the events. If singing and dancing take place at the same time, *is singing* and *is dancing* are true at the same times, and no word that is not lexical can get the singing back. So the same principle covers both noun phrases and clauses. Verbs that take a clause, such as *see* and *claim*, lower from the clause to events, and they do so by bringing events of their own. As for the order, aspect needs events and tense needs times, so the verb comes before aspect, and aspect before tense.

*Counting events* needs a noun as well: Norwegian *tre ganger*, English *three times*. This is what we expect if verbs have no criterion. English *twice* would have to contain one.

*The categories*, on this view:

| | A set | A criterion of identity |
|---|---|---|
| Adjective | of stages | no |
| Noun | of stages | yes |
| Verb | of events | no (but see below) |

For Baker, what sets verbs apart is that they have a subject. This has not been worked into the model.

*What does not follow.* (1) That numerals are above adjectives. An adjective does not need a criterion, so nothing stops it from applying to groups. (2) The order within one kind of meaning, such as perfect, modals and negation, which all concern times or worlds here. (3) What a group is had to be decided. If groups remember their members, a numeral loses nothing, and it could be undone. *The same two cats* suggests that something is remembered. (4) If a verb brings events, something must say which events are the same one, so the *no* in the table may be too simple. (5) Classifiers seem to bring a criterion, but are usually put inside the projection of the noun. (6) Mass nouns.

*Is it new?* The parts are not. Besides Geach, Gupta and Baker: Krifka (1990) and Barker (1999) on counting ships and passengers, where the counting may be of events and not of things; Chatzikyriakidis and Luo (2018), who treat a common noun as a type with an equivalence relation, in type theory. Ramchand and Svenonius (2014) derive C > T > V from kinds of meaning (events, situations, propositions), and leave the finer order as a residue. This is the same division as here, so it is not our discovery. What I have not seen is that the ban on lowering follows from what is lost. Most of these are known to me only through abstracts and descriptions, and have to be read.

*After reading.* Two papers change some of this:

- Acquaviva separates identity from counting. *Mud*, *fun* and *thing* are nouns, and *the same mud* is fine, but they cannot simply be counted. He follows Baker on identity but not on counting, and so does Pelletier (1979), whom he cites. So a noun would bring a criterion of identity, and counting needs units as well. This leaves a place for classifiers and for *piece*, between the noun and the numeral, and takes care of problems (5) and (6) at least in outline. The model above does not have it yet, since its criterion does both.
- Acquaviva also notes that *destruction* adds no concept of its own, and takes everything from its verb. This is what invariance says about an affix that is not lexical. But since destructions can be counted, events must have a criterion after all, as in problem (4). The table of categories then has to be changed: perhaps verbs have a criterion for events but do not make it available for counting.
- Chatzikyriakidis and Luo discuss nouns with two criteria. *Book* has a physical and an informational one, and in *John mastered three heavy books* the adjective and the verb both have a say in which one is used. So an adjective does not always leave the criterion alone. It can choose from what the noun brings. It still cannot bring one, which is what matters here.

**19. Kayne's silent nouns as criteria** (`python/individuation.py`). Øystein Nilsen points out a connection to Kayne (2005), where adjectives go with silent abstract nouns: *a red COLOR car*, *few NUMBER books*, and SIZE and others. Kayne's reasons are syntactic, and the list of nouns is stipulated.

*What such a noun would mean.* An abstract noun like *colour* divides things into classes: two things are in the same class if they have the same colour. This is a partition, so it is the same kind of object as a criterion of identity, only coarser. *Red* picks one of the classes. So:

> An adjective gives a value. The noun that it goes with says what it is a value of.

This fits Baker's test. *Red* does occur in his frame, as in *this is the same red as that*, but it is colours that are the same, and not red things. *This is the same tall as that* is out, and one says *the same height*. So where an adjective seems to have a criterion, it is that of COLOR.

*What is special about NUMBER.* It divides groups, not single things, so it needs the criterion of a noun first (finding 18). There is also a difference between NUMBER and the others that does not have to be stipulated. Take a word that is not lexical, in the sense of finding 18: it brings no information about particular things. What can it say about groups of things? The program lists all possibilities for up to five things. The only properties are those that depend on how many things there are in the group. About single things, it can say nothing at all. So numerals, *few*, *several* and plural can be functional words, while words for colour and size cannot. This is close to what is known about quantifiers that are logical, and the mathematics is not new.

*The numeral and the adjective.* This gives a difference between them that was missing in finding 18: adjectives say something about things, and numerals about groups. A phrase of things becomes one of groups when it is counted. It does not yet follow that the adjective comes first, because an adjective could also apply to each thing in a group. It would follow if there is no such distribution without a word for it. *Those beautiful two weeks*, with an adjective above the numeral, should then be about the two weeks as a whole. That is a prediction, and is best checked in the literature before asking anyone.

*A danger.* According to finding 18, a noun can replace what has been lost. If silent nouns are free, everything can be lowered, and nothing is excluded. The same holds for reasons why something is incoherent, if they are looked for afterwards. So the rule for our work should be: a silent noun or a criterion is only assumed where a test that has nothing to do with word order shows it, such as *the same ...* or counting. What that excludes is then a prediction.

*Objections.* Her and Tsai argue against silent COLOR. I have only seen a summary of that paper.

**20. Dem > Num > A > N from meaning** (`python/nominal_order.py`). Here the numbered levels are replaced by kinds of meaning. A noun gives a set of things, since it individuates. An adjective says something about things. A numeral takes things and gives groups. A demonstrative picks one. An adjective can also apply to groups, but then it takes an extra step, *each*: every member of the group is small.

Two conditions on words:

- (a) A word adds something: it is not the case that what it gives is always the same as what it takes, or empty.
- (b) An extra step is only taken if it makes a difference.

The second is modelled on Fox's Scope Economy, where a quantifier is only moved across another if this changes the meaning. The program tries all orders in which the three words can apply to the noun, in 4,864 small models:

| From the noun outwards | |
|---|---|
| N A Num Dem | fine |
| N Num A Dem | the adjective needs an extra step, and the meaning is the same as in the first |
| N A Dem Num, N Dem Num A | the numeral adds nothing |
| N Num Dem A, N Dem A Num | the adjective adds nothing |

*Groups of two small cats* are the same as *groups of two cats, each of them small*. This holds for every adjective that says something about single things, and so the adjective is always below the numeral.

*A prediction.* An adjective can be above a numeral if it is about the group as a whole, since the meaning is then a different one. This is what has been found for English. Keenan (2013), as reported by Keizer, says that *a pleasant three days* tends to be collective: a pleasant period of three days. *The tallest two mountains* also differs from *the two tallest mountains* in a model where there is only one tallest. An overview by Eva Dékány says that only some adjectives can precede numerals, that this ought to follow from semantics, and that it is an open question. So this may be a contribution. Adjectives like *large*, which are always about single things ("stubbornly distributive", Schwarzschild), should be bad before a numeral, unless there is something else about them, such as contrast.

*The 14 orders.* The grammar from finding 7 can now be used without levels. The noun gives things, an adjective takes things and gives things, a numeral takes things and gives groups, a demonstrative takes groups and gives one. Word by word, this gives exactly the 14 orders. The numbers for the levels are not needed.

*With two adjectives*, both take things and give things, so nothing orders them with respect to each other. There are 56 orders instead of 42: the 42, and the same with the adjectives exchanged. So the order of size and colour, as in *big red*, is not derived. It is known to be weaker than the order of the other words, but it exists. If adjectives of size and colour are to be ordered, it has to come from something else.

*What is assumed.* The kinds of meaning, of which the first two follow from what nouns and numerals do; conditions (a) and (b), which are about language in general and not about the noun phrase; and that things and groups are different kinds, so that applying an adjective to a group is an extra step. This last one is the weakest point. In clauses, *the two men are tall* is about each of them, and this seems to cost nothing.

*Problems.* (1) Adjectives that only comment, as in *those lovely cats*, add nothing in the sense of (a), and yet they are fine, below the demonstrative. (2) *Two of those cats* has a numeral outside a demonstrative, but also a second noun phrase. (3) Plural marking makes groups, too, and may come below the adjective. (4) (b) compares derivations, and it is not clear that this belongs in a grammar of this kind. An alternative is that *each* is simply not available inside a noun phrase without a word for it. (5) The conditions were found after the result was known.

**21. A numeral cannot lower: a proof** (`python/no_lowering.py`). Nothing in the logic excludes a numeral of type n3 -o n1. This shows that it could have no meaning as a numeral.

*Setting.* P is what the noun is true of, with its adjectives: a set of things. *n cats* means the set of all groups with n members from P. *Those n cats* means one such group. A word that lowers takes one of these, and gives a set of things. There are two conditions:

1. *The same things.* What it gives are things that are in the groups that it took. This is what it is to stay within the projection (finding 18).
2. *It is functional.* It brings no information about particular things. If the things are permuted in a way that does not change what it takes, then what it gives does not change either. Numerals meet this condition: *two* does not say anything about which things there are (finding 19).

> **Theorem.** A word that meets 1 and 2, and takes *P*, *n P* or *those n P*, gives all the things in what it took, or nothing.

*Proof.* Let M be the set of things in what the word takes. For *P* and *n P*, M is P. For *those n P*, it is the members of that one group. Take any two things a and b in M, and exchange them, leaving everything else as it is. P does not change. The set of all groups with n members from P does not change. Nor does a group that contains both a and b. So by 2, what the word gives does not change either: if it contains a, it contains b. It therefore contains all of M or nothing of M, and by 1, it contains nothing else. ∎

*What this means.* The most that a lowering numeral can do is to take off what was put on.

- On *three cats*, it gives *cats*, or nothing at all. The first numeral is undone, and the second has said nothing about how many.
- On *cats*, it gives *cats* or nothing.
- So *two* and *three*, as words that lower, can only differ in when they give nothing. Neither can give *two of them*, because it would have to choose which two. It is not that the result is contradictory. It is that no number can ever be in it.

A numeral that lowers therefore breaks condition (a) in finding 20, that a word adds something, in every case, and not only in some. There is no need for a ban on the type, and nothing has to be said about levels.

*Where lowering is possible.* The proof shows which condition has to be given up:

- After a demonstrative, a functional word can give the members of the group, which are fewer than the cats we started with. This is a useful meaning, and it is that of the partitive: *of those cats*. It is a word with no number in it, just as the theorem says. A new numeral can then count again: *two of those cats*.
- A word that gives new things does not meet 1. *Pair* turns groups of two into things that can be counted, as in *three pairs*. In *three hundred cats*, *hundred* may do the same, if this is three groups of a hundred. Ionin and Matushansky build complex numerals by applying one numeral to the result of another. Such words often look like nouns: *hundreds of cats*.
- A word that brings information does not meet 2, and is lexical.

*Limits.* (1) After an adjective that is about groups, the members can differ, since one may be in more heavy pairs than another. There, the theorem does not hold as it stands. (2) Condition 2 is an assumption about numerals, and it is a usual one for logical words. (3) If a numeral can also turn groups into things, like *hundred*, something must say why *three two cats* is not three pairs of cats. (See finding 22, where *hundred* gets another analysis.) (4) For aspect, the same reasoning gives less: a functional word could only give back everything that happens at the times in question (finding 18).

The program confirms the theorem for all sets of up to five things: 291 phrases with a numeral, or a numeral and a demonstrative.

**22. Why *three two cats* is not three pairs of cats** (`python/counting_groups.py`). This closes problem (3) of finding 21.

*Groups of two overlap.* Counting needs things that do not overlap. In finding 18, this is what a criterion is: a division of what there is into separate things. *Two cats* is true of all groups of two cats, and these overlap. If they could be counted as they are, three cats would be enough for *three two cats*, since three cats make three groups of two: ab, ac and bc. So groups have to be made separate before they can be counted: somebody has to say which cats go together.

> **Theorem.** A functional word cannot divide a set of k things into groups of n, unless n is 1 or k.

*Proof.* Suppose that it does. Since n is more than 1, there are two things a and b in the same group, and since n is less than k, there is a thing c in another. Exchange b and c. The set of things is the same as before, so the division must be the same as well. But now a is together with c, and not with b. ∎

So the second numeral has nothing to count, and a functional word cannot help. The word that is needed must say which things belong together, and this is what *pair*, *team* and *litter* do. They bring a criterion for groups. This is the same result as for the noun itself in finding 18: a criterion cannot come from nowhere. The two theorems also have the same proof, which is to exchange two things.

*Three hundred.* There is one meaning that does not depend on which things go together: *groups that can be divided, in some way or other, into three groups of a hundred*. These are just the groups of three hundred. So numerals can be multiplied, and this meaning is functional. In finding 21, I suggested that *hundred* turns groups into new things, like *pair*. That is not needed for *three hundred cats*, though it may be right for *hundreds of cats*.

*Why not* three two cats *for six cats, then?* As far as meaning goes, this is possible, and it would mean exactly the same as *six cats*. English has a word for this, and none for three hundred. Condition (b) of finding 20 excludes an extra step that makes no difference. So we expect multiplication only where there is no simpler word. This is close to what is known. Hurford's Packing Strategy says which numerals are multiplied, and has few exceptions. From memory, Welsh *deunaw* 'two nines' and Breton *triwec'h* 'three sixes' are both 18, so the multiplied numeral does not have to be a round number. This has not been looked up. (b) says less than Hurford's principle: it does not say why it is three hundreds, and not thirty tens.

*Not new:* that counting needs things that do not overlap is the leading idea in work by Rothstein and Landman on mass and count nouns. Landman's Iceberg semantics is built on it. What I have not seen is the use of it for the order of words in the noun phrase.

*The picture so far* for noun phrases:

| Fact | Reason |
|---|---|
| The noun is lowest | only it brings a criterion, and counting needs one |
| Numerals above adjectives | the other way takes an extra step for the same meaning |
| Demonstratives highest | nothing can be added to one |
| A numeral cannot lower | it would give everything back, or nothing |
| No second numeral | groups overlap, and no functional word can separate them |

The assumptions are that numerals are functional, that a word adds something, and that extra steps have to make a difference.

**23. Nothing applies after a demonstrative: two proofs** (`python/demonstratives.py`). So far, the reason was that nothing can be added to one thing. Øystein Nilsen asks for a proof that it is incoherent.

*Setting.* A demonstrative gives the thing or group that is pointed at, and only that. This is Kaplan's view: it refers directly, and the noun helps to find the thing but is not part of what is said about it. So if I point at something that is both an elephant and an animal, *that elephant* and *that animal* give the same thing. Similarly, *that deck* and *those cards* give the same thing, if the deck is just the cards.

> **Theorem 1.** No word can apply to what a demonstrative gives, if what it says depends on the noun.

*Proof.* The word gets the same thing in both cases, so it has to give the same result in both.

- *Numerals.* What I point at is one deck and 52 cards. After the demonstrative, the numeral would have to say both one and 52 of the same thing. That is a contradiction. Before the demonstrative there is no problem, since there it is decks or cards that are counted.
- *Adjectives like* small. It may be a small elephant, but not a small animal. After the demonstrative, it would have to be both small and not small.
- *Fake, former.* A fake gun may be a real toy. After the demonstrative, the same thing would be both fake and real. ∎

For numerals this is Frege's argument, with the same example: a number is not said of a thing, but of a concept. What a demonstrative does is to turn a concept into a thing. So numerals have to come first.

> **Theorem 2.** A word that narrows can only give back what a demonstrative gave, or nothing.

*Proof.* One thing has no other parts than itself and nothing, if it is taken as a set with one member. ∎

This covers the adjectives that do not depend on the noun, such as *red* and *dead*. For these, there is no contradiction. But whenever the adjective makes a difference, there is nothing left to refer to. It cannot help to say which thing is meant. All that it can do is to say something about it, and this is what a predicate or a comment does: *that car is red*, *that car, red as it is*. Unlike in finding 21, the word does not have to be functional.

*What this improves.* In finding 20, demonstratives were highest because of the assumption that a word adds something. For numerals, and for adjectives that depend on the noun, that is no longer needed. For the others, it is.

*What it rests on.* (1) A demonstrative gives only the thing. King and others take demonstratives to be quantifiers, and on such a view the noun may still be there, and theorem 1 does not follow. (2) The deck is the same thing as the cards. In our model this is so, since a group is just the stages in it. Link and others would say that the deck is made up of the cards but is not the same thing. In that case, the first point only holds for things that are the same on any view. (3) It is about restrictive words inside the noun phrase, and not about comments.

*Lost and not regained.* This is another case of finding 18. The demonstrative loses the noun, and with it what counts as one. *Of* brings the members back, and with a noun, silent or not, they can be counted again: *two of those cards*.

**24. Arguments, and where a projection ends** (`python/complete.py`). *Finding 26 tried to derive the list that is stipulated here, and failed.* Finding 18 said that a projection ends where a word brings things of its own. This cannot be all, as Øystein Nilsen points out: a verb with an infinitive under it brings events of its own, and the two form a cluster. With a finite clause under it, they do not. So there has to be a notion of a complete projection.

*It is stipulated.* My first answer was a definition from meaning: a projection is complete when it refers to a thing or makes a claim (Frege's saturated expressions). But nothing in this says why it should matter for clusters, and it is easy to find a semantic notion that fits when the facts are known. *Two cats* does not refer, and is an argument all the same. So it was another name for the facts, and not a derivation. Nilsen's proposal is to stipulate it instead:

> There is a list of types that count as **arguments**. An extended projection ends where one of them is reached.

The list has names, noun phrases with a determiner, and finite clauses. It may differ between languages, and so may the types of single verbs, which would leave room for infinitives that do not form clusters.

*What the grammar does with the list.* The other statements refer to it:

1. A word that wants an argument cannot predict it. A word that wants anything else can. This was the polarity of finding 9: arguments are positive.
2. An argument can be lifted, and then takes the word that wants it.
3. An argument is closed. What was taken across a goal cannot be part of it, unless that goal has been met.

*Result.* The words and the types are the same in each row, except that arguments can be lifted. The table gives the number of orders, and how many of them have words from outside in the lower clause or in the object.

| | Not on the list | On the list, 1 and 2 | On the list, 1, 2 and 3 |
|---|---|---|---|
| 2 verbs with a name each, the lower clause | 3, 1 split | 2, 0 split | 2, 0 split |
| 3 verbs | 12, 8 split | 4, 0 split | 4, 0 split |
| 2 verbs, and an adverb with the highest | 12, 5 split | 5, 1 split | 4, 0 split |
| *X think that V* | 14, 4 split | 14, 2 split | 12, 0 split |
| An adverb, a verb, and Dem N | 14, 4 split | 14, 2 split | 12, 0 split |
| An adverb, a verb, and Dem A N | 42, 17 split | 38, 8 split | 30, 0 split |

The first column is what we find with infinitives. A1 A2 V1 V2 is the Dutch order. In the last column, noun phrases and finite clauses are always in one piece. Statement 3 changes nothing for what is not on the list: the clusters are the same, and so are the 14 orders of the noun phrase. It also solves the split order that was left in finding 9.

*Not explained:* why just these are arguments. This is the stipulation. What we get for it is that three things go together: clusters stop there, words from outside cannot enter, and the phrase behaves like an object. Whether binding has the same boundary has not been looked at. It would be the first real test, since the list was not made for it.

**25. Back to the start: what does the formalism need?** We began with two arrows, Moortgat's operators, and later Löb's rule. This is where they stand.

| | Needed? | Why |
|---|---|---|
| A second arrow | **No** | It separated steps of the hierarchy from selection. That is now the difference between wanting something that is not on the list and wanting something that is. One arrow, and the list of arguments |
| Rules that regroup or swap | **No** | The proof is built one word at a time (finding 7) |
| Residuated operators (the diamond and the box) | **Not so far** (but **yes** for domains: finding 28) | Keys on one arrow did not give No 213 (6). A box for clauses did less than the list (9). They could be used to *write* that something is an argument, or that it can be kept (14), but this would be notation. They would only earn their place if their logic gave statements 1 to 3 for free |
| Galois connected operators | **Not so far** | They can express lifting, but nothing has needed that. Not tried: whether being an argument and being lifted are related through them. This is the one place where I would still look |
| Polarity (focusing) | **Yes** | It decides what can be predicted (9) |
| Löb's rule | **No** | It was to exclude words that lower. In full, it destroys the hierarchy (15), and for numerals there is now a proof from meaning (21) |

*What is left as structural assumptions:*

- (a) Goals are met last in, first out, and what was found last is taken first.
- (b) A word can reach past a goal.
- (c) The list of arguments, with statements 1 to 3. (An attempt to derive the list from lowering failed: finding 26.)
- (d) What can be kept for later (14), which is the finite verb in Norwegian.
- (e) The two demands of a main clause (13), and two assumptions about silent phrases (12).

(d) and (e) differ between languages. (a) to (c) are meant to hold for all. So far these have been tested in separate programs, and not as one grammar. Until that has been done, I cannot say that they fit together.

**26. No verb clusters across a finite clause: from the hierarchy?** (`python/finite.py`). ***Refuted.** The reasons are at the end. The account that is kept is the one in finding 24, where it is stipulated which phrases are closed.* In finding 24, this followed from a list which said that finite clauses are arguments. The list is not needed. It is enough to go back to an idea of Øystein Nilsen's from the beginning of this round: a projection ends where something is lowered.

*Climbing and lowering.* A word climbs if it gives something at least as high as what it takes, in the same hierarchy. Otherwise it lowers. An adverb, an auxiliary and a numeral climb. A verb that takes a noun phrase lowers, since it goes from the top of one hierarchy to the bottom of another.

> **Theorem.** A verb that takes a finite clause lowers.

*Proof.* Finite tense is higher than all verbs, and it takes something below itself. Let the verb be *think*. Its clause has a tense of its own, and that tense takes the phrase of *think*. So what *think* gives is below tense. What it takes is a clause with tense, and so not below tense. Therefore it gives something lower than what it takes. ∎

The same can be seen from adverbs and negation. In *Jeg har ikke tenkt at Per kom*, *ikke* belongs to *tenkt*, and it is below tense. So the phrase of *tenkt* must be below tense as well, although there is a tense inside it.

A verb that takes an infinitive does not have to lower. The infinitive has no finite tense, so it can be a phrase from the bottom of the hierarchy, and *see* can take a verb phrase and give a verb phrase. Then the two verbs are in one hierarchy, as an auxiliary and its verb are.

*In the grammar*, there are two conditions, and they mention only lowering:

1. Only words that climb can predict.
2. What a word that lowers takes is closed: nothing in it can have been taken across a goal that is still open.

*Result.* Two verbs, each with a name. The two clauses have the same levels, and nothing marks one of them as an argument.

| | Any word can predict | With 1 | With 1 and 2 |
|---|---|---|---|
| Over an infinitive | 3 orders, 1 split | 3, 1 split | 3, 1 split |
| Over a finite clause | 9, 3 split | 6, 0 split | 6, 0 split |
| Over an infinitive, with a higher adverb | 12, 5 split | 12, 5 split | 12, 5 split |
| Over a finite clause, with a higher adverb | 43, 19 split | 30, 6 split | 24, 0 split |

So clusters form over infinitives and never over finite clauses. The 14 orders of the noun phrase are unchanged. An object with a demonstrative is always in one piece, in exactly the same orders as with the list. (For this, a lifted phrase has to count as the phrase that it is: a lifted determiner builds a noun phrase, and so it climbs, although it goes on to take the verb.)

*What I thought was derived.* That finite clauses are a boundary is derived. The assumptions are that there is one hierarchy with finite tense above the verbs, that a verb has the same type in all its forms (inflection is added on top), and conditions 1 and 2. The conditions are still stipulated, but they are not about clauses or noun phrases, and were not made to fit this case alone: they cover both. "Argument" can now be defined: it is what a word that lowers takes. No meaning is involved, and so this does not depend on a choice of semantic theory.

*What it led us to expect.*

- Infinitives do not all have the same size. If a verb takes an infinitive with something high in it, such as an adverb or a negation from above what the verb gives, it lowers, and there is no cluster. So a verb should not form a cluster with an infinitive that has its own high adverbs or negation. As far as I remember, this is what Wurmbrand and others have found for restructuring, but it has to be looked up.
- Any clause with finite tense is a boundary, whatever the verb above it.
- Binding is said to have similar domains. This is not tested.

*Limits.* The verb after which this is called a cluster must be able to give a verb phrase of the same height as it takes. If the hierarchy did not allow *stay at the same level*, verbs over verbs could not be repeated. Topics that leave a finite clause use silent phrases (finding 12), and have not been combined with this yet.

*Why it is wrong.* The objections are Øystein Nilsen's.

1. **Participles over infinitives.** There is independent evidence that infinitives are bigger than participial verb phrases. So a participle that takes an infinitive takes something bigger than what it gives, and lowers. But the two do form clusters, in Dutch and German for example. In the program, with an infinitive one level above the participle, the Dutch order A1 A2 V1 V2 is lost, and so is A1 V1 A2 V2. Of the three orders, only A1 A2 V2 V1 is left. In Dutch and German, the participle is often replaced by an infinitive in such clusters, and one might think that this repairs the lowering. But this does not happen with all verbs, nor in all languages with clusters. As far as I remember, Frisian does without it.
2. **Binding** goes across these boundaries as well. So lowering gives the wrong domains for binding too.
3. **It is a new name.** One can always choose the levels so that there is lowering where a boundary is wanted, and none where it is not. This is no better than a stipulation, and worse in that it does not look like one.

*What is left.* The theorem itself is right: a verb over a finite clause lowers. But lowering is not what makes a boundary, since it is also found where there is none. What makes one is that the phrase is of a certain kind, such as a finite clause or a noun phrase with a determiner. This is what the notions of CP and DP as domains contain, and here it is stipulated, as in finding 24. What can be derived is the order of words within such a domain.

**27. Universal 20 orders within domains, and never across them** (`python/domains.py`). This is the system that finding 24 leads to, stated as a whole.

*Stipulated:* which types are domains. Here they are noun phrases with a determiner, finite clauses and names.

*The grammar.* The proof is built one word at a time. There is a list of phrases that have been found and of goals, the last one at the end.

1. A word takes what it wants if it is the phrase that was found last. It can reach it past goals.
2. If a word wants something that is not a domain, it can also predict it. This makes a goal, which is met when it is the last thing in the list.
3. A domain can be lifted, and takes the word that wants it.
4. A domain can only be finished if there are no open goals after the place where its first word came in.

There is one arrow, and there are no structural rules and no unary operators.

> **Claim.** A domain is always in one piece. Its own words come in the No 213 orders, where each domain inside it counts as one word.

*Proof.* (a) *One piece.* Suppose that a word w stands between two words of a domain D, and is not part of D when D is finished. Then w is in the list after the place where D's first word came in, either as a goal or in a phrase that has been found. It cannot be a goal, or have left one, by 4. If it is in a phrase that has been found, that phrase was found later than the first part of D. A word can only take what was found last, and a goal can only be met if it is the last thing in the list. So what comes after w can only be put together with the first part of D if w's phrase has been used first, and then w is part of D. (b) *No 213.* Since D is in one piece, its proof does not use anything that was in the list before it. So it is as if D had been derived alone. Then the proof in finding 9 applies, with the domains inside D as words. ∎

*Checked.* The orders were counted for all words together, and compared with what we get if each domain is ordered by itself and then put in as one word. They are not only equally many, but the same orders.

| | Orders | |
|---|---|---|
| adverb, verb, [Dem Num A N] | 84 | 6 × 14 |
| adverb, verb, [Dem Num A A N] | 252 | 6 × 42 |
| auxiliary, adverb, verb, [Dem A N] | 90 | 18 × 5 |
| adverb, *think*, [tense, auxiliary, adverb, verb] | 84 | 6 × 14 |
| adverb, *think*, [tense, verb, [Dem Num N]] | 180 | 6 × 6 × 5 |

If noun phrases are not domains, the first line has 132 orders, and the words mix.

*Infinitives* are not domains, and so clusters are formed over them. The Dutch order A1 A2 V1 V2 is derived, also if the infinitive is bigger than the phrase that the verb above it gives. So the objection to finding 26 does not apply here. Over a finite clause, that order is not derived.

*An error on the way.* Statement 4 was first implemented by counting the goals that had been crossed (finding 24). This went wrong when a phrase crossed two goals in two steps, and gave two orders too many with four words in the noun phrase. It only showed in this larger test. The numbers in finding 24 are the same with the corrected version.

*What this does not say.*

- Why these phrases are domains. That there is something more to be understood about when a projection is complete is clear from findings 24 and 26.
- Why a language uses only some of these orders. The table has everything that the types allow, as Cinque's 14 do for the noun phrase. The objects here are free to stand before or after the verb. Norwegian needs the restrictions from findings 12 to 14 as well.
- How topics leave a domain. They have to, and in finding 12 they do it with a silent phrase, without crossing. This has to be added to the system next, and it is the most serious test, since 4 must not get in the way.

**28. Domains in the logic: a diamond** (`python/brackets.py`). In finding 27, domains were a list outside the grammar, and rules 2, 3 and 4 referred to it. For a syntactic proof, they have to be part of the types and the rules. Moortgat's diamond does this. Morrill's brackets are the same thing.

*Where the stipulation goes.* A phrase that must be a domain has the type ◇A. We say it in the types of the words that take one:

| | |
|---|---|
| *kiss* | ◇d ⊸ l0: wants a noun phrase that is a domain |
| *think* | ◇k ⊸ l0: wants a finite clause that is a domain |
| *see*, *have* | l0 ⊸ l0, l0 ⊸ l1: want a verb phrase, and no domain |

So the stipulation is one symbol, and it has a place where languages and words can differ. If *decide* does not form clusters, it wants ◇ of an infinitive. What must be the same everywhere, as far as we know, is that nothing takes a finite clause without a diamond.

*The rules.* A sequent has the words on the left, and on the right a list of phrases, goals and opening brackets. B ⇒ A is a goal: when B comes, it gives A. Δ is any list, and Γ has only goals.

| Rule | From | To |
|---|---|---|
| Word | Δ | Δ, A, if the next word is an A |
| Open | Δ | Δ, [ |
| Close | Δ, [, A | Δ, ◇A |
| Take | Δ, B, Γ, B ⊸ A | Δ, Γ, A |
| Lift | Δ, B ⊸ A, Γ, B | Δ, Γ, A |
| Predict | Δ, B ⊸ A | Δ, B ⇒ A, if B is negative |
| Meet | Δ, B ⇒ A, B | Δ, A |

*An example.* *X V N Dem A*, with the object [N Dem A] in one bracket:

| | List | Rules |
|---|---|---|
| X | l0 ⇒ l1 | Word, Predict |
| V | l0 ⇒ l1, ◇d ⊸ l0 | Word |
| N | l0 ⇒ l1, ◇d ⊸ l0, [, n0 | Open, Word |
| Dem | l0 ⇒ l1, ◇d ⊸ l0, [, n0, n1 ⇒ d | Word, Predict |
| A | l1 | Word, Take, Meet, Close, Lift, Meet |

*What now follows.* The four statements about domains are no longer needed.

- *A domain cannot be predicted.* In focused proofs, ◇ is positive, like the product. (Morrill and Valentín 2026 classify their bracket operator in this way.) Levels are atoms that are negative, and only what is negative can be predicted.
- *A domain is closed.* No rule reaches across a bracket, and Close needs the bracket and one phrase, with nothing in between. This is why Moortgat and Morrill introduced such operators.
- *A domain can be lifted.* Lift is the same as Take, with the functor first. It is what one gets by raising B to (B ⊸ A) ⊸ A, which is a theorem for every B. It has no restriction to domains.
- *Levels are not lifted in effect.* If they were, we would get 2-1-3. This is excluded because a word that wants a level never waits: it takes or predicts. There is then no functor for a level to be lifted over. If such words can wait, 2-1-3 comes back, already with three words. This was the ban on "lifting to lower" in the first paper. Now it is a condition on when a word waits: only for something that is positive.

> **Theorem.** The words of a phrase of type ◇A are always next to each other.

*Proof.* Everything between Open and Close is put in the list after the bracket. No rule combines something before a bracket with something after it, as long as the bracket is open. So when Close applies, the A is made of all the words that came after the bracket, and only those. ∎

This proof is shorter than that in finding 27, and needs no bookkeeping. No 213 within a bracket is proved as in finding 9.

*Checked.* The system gives exactly the same orders as that of finding 27 for the adverb, the verb and [Dem Num A N] (84), for [Dem A N] with an auxiliary (90), for the finite clause (84), and for a noun phrase in a finite clause in a clause (180). Noun phrases alone have 2, 5, 14 and 42 orders. Over an infinitive, clusters are formed, the Dutch order among them. Over a finite clause, no order splits the lower clause. Names can be lifted here, so there are more orders for two verbs than before: 12 and 8, instead of 3 and 2.

*Relation to finding 25.* There, I said that the residuated operators had not been needed. For domains, they are the right tool. The box in finding 9 did not work because it only closed the goal on one side, and was not a bracket around the phrase.

*What remains outside the logic.* (1) The orders come from the way that proofs are built, from left to right, and from the list being used from the end. This is a system for proofs with words in a sequence, and I have not shown that there is a logic of the usual kind, with cut and a model, that gives the same orders. (2) Reaching past goals, in Take and Lift, is assumed. (3) That levels are negative.

*Is it new?* Brackets for domains are not. Morrill and Valentín use them for islands and subjects, and treat Dutch clusters in another way, with discontinuity. The combination with prediction and Universal 20 may be.

**29. Williams (2003): CAT, and embedding as timing** (`python/williams_cat.py`). I have now read chapters 3, 7 and 8 of *Representation Theory*, and passages of 4 and 5. Two things in it matter here.

*CAT gives the 22 orders.* In chapter 8, X that wants Y, and Y that wants Z, combine to X that wants Z, on either side. This is composition with free order. Williams shows that all these orders come from the basic one by Flip and Reassociate. The orders are the separable ones, that is, those of Steedman (2020) and of finding 2.

- For four elements, the excluded orders are 2413 and 3142, as he says himself (p. 209).
- He counted the excluded orders by hand, and says that he had not found a formula (p. 210). There is one: the number of orders in CAT is a Schröder number (1, 2, 6, 22, 90, 394, 1806, 8558, 41586). His figures are right for three to eight elements. For nine, he has 321,244, and it should be 321,294.
- He applies CAT to inflection, to verb clusters in Germanic and to Hungarian. Universal 20 and Greenberg are not mentioned in the book.
- The orders without 213 are a proper part of CAT: 14 of the 22. CAT has no lifting, and he sees this as an advantage, since it excludes *wh*-movement (p. 209).

*His Hungarian.* The auxiliaries take a phrase to the right or a root to the left. The verbal modifier cannot be added without losing the predictions, and he concludes that it is moved by something else. To be compared with our Hungarian.

*The Level Embedding Conjecture.* A clause is built up in levels, and "an item can be embedded exactly at the level at which it is defined, and no other" (p. 64). Small clauses are embedded early, *that*-clauses late, and the main clause must by then have been built up to the same level. So what is done early cannot reach into a finite clause: it is not there yet.

*Can this replace ◇?*

| | ◇ (finding 28) | Levels |
|---|---|---|
| Where is it stated? | In the type of the word that takes the phrase | In the same place: a verb is subcategorized for a complement of a level (pp. 64, 70) |
| Why no clusters over a finite clause? | No rule reaches across a bracket | My inference, not his claim: the cluster is finished before the finite clause comes in |
| Why does no verb take a finite clause without ◇? | Stipulated | Follows: a finite clause exists only at a late level |
| Topics out of a finite clause | Excluded, wrongly | Allowed. They move at the late level, and never to a position lower than the one that they come from (p. 72) |
| Noun phrases as domains | ◇d | **Do not follow.** Noun phrases are embedded at the first level, and at all later ones (p. 184) |
| Universal 20 within the domain | 14 orders | Not discussed. With CAT, 22 |

So the choice of what is a domain is still lexical, and in the same place. This is not a way of doing without the stipulation. What the levels add is that being closed comes in degrees, and that the degree is connected to size. That would give two things which we lack: finite clauses are always closed to clusters, and topics can still leave them. For noun phrases we need ◇ in any case, or another reason.

His X⁰ and XP do some of the same work inside CAT. A verb that takes a phrase does not inherit what is open in it, and a verb that takes a word does. Dutch, West Flemish and Swiss German differ in this. It is close to a verb with or without ◇.

*He has the same open question.* "I suppose the biggest mystery about language that these proposals turn on is where the functional hierarchy comes from in the first place" (p. 174). He takes it as an axiom. Findings 17 to 23 are a beginning of an answer for the noun phrase.

*A proposal, not tested.* Give the diamond a height: ◇ᵢA. A bracket of height i is closed to everything that belongs below i, and open to what belongs at i or above. A finite clause has the height of the topic position. Then a topic can leave it, but only for another topic position, while adverbs and clusters cannot reach in. This has to be written as rules and run before anything is claimed. (Done in finding 31, in a simpler form.)

*Costs in his system.* French *tous* can leave a *que*-clause for a position below the subject, which he acknowledges as a counterexample to the strictest version (p. 80).

**30. Nanosyntax: how large a word is** (`python/nanosyntax.py`). De Clercq, Caha, Starke and Vanden Wyngaerd's *Nanosyntax* is a survey of six pages, and I have read all of it. In nanosyntax, every feature is a step in the hierarchy, and a morpheme is stored with a tree, that is, with a stretch of the hierarchy. This is close to what a type is here.

| Nanosyntax | Types |
|---|---|
| A root has a tree from the bottom up to k | n_k |
| A suffix has a tree from above i up to k | n_i ⊸ n_k |
| Matching: an entry can be used for any constituent in its tree (their (4)) | A choice of results: n_0 & … & n_k for a root, n_i ⊸ (n_{i+1} & … & n_k) for a suffix |
| Selection follows from size | The same: the types fit, or they do not |
| Elsewhere: the entry with the fewest unused features wins (their (7)) | Not in the types. It is economy between proofs, like the conditions in finding 20 |
| Evacuation: the part so far moves to the left of a suffix | No movement: the functor follows its argument |

& is the "with" of linear logic: one chooses, and gets one of them. We have not used it before. This translation is mine, not theirs.

*No ABA.* In a paradigm where each cell contains the one before, the first and the third cell cannot share a root if the second has another one. *Proof.* If root A is found in cells 1 and 3, it reaches at least to 3, and it is the smallest root that reaches to 1. A root that reaches to 2 also reaches to 1. So A is also the smallest that reaches to 2. ∎ This is the usual reasoning in the framework. I have also checked it for all 2541 lexicons with at most five roots and five cells.

*The French example.* The program divides the forms of *savoir* and *fonder* into pieces with entries, and takes the fewest pieces. This is a simplification of their algorithm, which goes feature by feature. With their entries in (24)–(29), five of the six forms are right, but the past of *fonder* is *fõd-ə-ɛ*. The reason is that the root *fõd* stops at IND, and the ending *ɛ* starts at PST, so that nothing covers T but *ə*. Their Table 1 has other entries: there, *sav* stops at IND, and *ɛ* covers T as well. With these, all six forms are right. So (27) and the table do not agree in the paper, and the table must be what they need. (Alternatively, *ə* could be lost before a vowel in the phonology. Their note that the derivation is the same "modulo the different lexicalisation of TP" may mean this.)

*What it is useful for here.*

1. *Languages differ only in the lexicon.* This is what we want too. In addition, it is clear what can differ: how large a stretch a word covers.
2. *Functors follow, within words.* Whatever is not pronounced together with its complement comes after it. So the direction follows from evacuation, but evacuation to the left is itself assumed. It is the same assumption in another form.
3. *It is CAT again.* Morphemes that cover adjacent stretches combine. Williams (finding 29) has the same with "spanning vocabulary". What nanosyntax adds is matching and Elsewhere, and what it lacks is free order.

*What it does not give.* The paper does not discuss Universal 20, clusters, or domains. The hierarchy (FSEQ) is assumed to be universal, and is not derived. So it does not help with ◇ directly. Starke (2018), on complex left branches, is cited but not described: a phrase that is built separately and then inserted could be the counterpart of a bracket. That was a guess, and mostly wrong: see finding 32.

*A difficulty for the translation.* Features can be left out. The French subjunctive has T directly above MOOD, without IND. So the ending *ə* does not want one particular level, but whatever is below T. In our types, a word wants one level.

**31. Topics leave a finite clause, clusters do not: a diamond with a height** (`python/heights.py`). The two were in conflict in finding 28, since nothing could go across a bracket.

*Two new rules.* All the rules of finding 28 stay as they are. A diamond and its bracket now have a height: ◇ₕA and [ₕ.

| Rule | From | To | When |
|---|---|---|---|
| Front | Δ, ◇A | Δ, ~◇Aʰ, B ⇒ C | Δ is empty or ends in a bracket, and there is a position of height h that makes a C from a B |
| Silent | Δ, ~◇Aʰ, Θ, ◇A ⊸ B | Δ, Θ, B | no bracket in Θ is higher than h |

~◇A is a silent phrase, and it has to be used exactly once. So this is finding 12 as rules: a topic of type A supposes a silent A, and wants a clause that is made with it. A topic does not cross anything. It is in front from the beginning, and only the silent phrase goes into the lower clause.

*What does the work.*

- *Clusters against topics* follow without heights. Take, Lift, Predict and Meet stop at a bracket, and Silent does not. An adverb or a verb is never silent, because Front only applies to a domain. So nothing of a level can get in or out.
- *Heights* say which positions a phrase can be fronted to. Without them, every domain would be open to every silent phrase.

*Topics, all orders.* For a higher clause with an adverb and a verb, and a lower clause with a verb, a subject, an object and *that*, all the words were ordered freely. The orders found are exactly those where the topic comes first, in one of its own orders, and the rest is an order of a clause that lacks it. (My first list of expected orders was too short: I had forgotten that the subject and the lower clause itself can be topics.)

| Lower clause | Object | Orders with a topic |
|---|---|---|
| finite, as high as the topic position | *N Dem* | 40 |
| finite, as high as the topic position | a name (with a subject) | 86 |
| infinitive | *N Dem* | 10 |
| infinitive | a name (with a subject) | 36 |
| finite, higher than the topic position | a name (with a subject) | 32. Only the whole clause can be the topic |

Without the topic, the lower finite clause is always in one piece. A lower infinitive is not (8 of 18 orders), since clusters are formed with it. So the topic goes across a finite clause, and nothing else does.

*Improper movement.* This is Williams's (2003, ch. 3) idea: what leaves a clause can only go to a position that is at least as high as that clause. For him it follows from the time when clauses are embedded. Here it is the condition on Silent. The judgements in the table are from his book, with some of the sentences shortened, and the first four are his data from Hans-Martin Gärtner. Three heights are used: 1 for the subject of *seem*, 2 for ordinary finite clauses and for *wh* in a lower clause, and 3 for German verb-second clauses and for the complement of *exclaim*.

| | Position | Clause | Derived |
|---|---|---|---|
| Wen glaubst du [dass Maria sieht] | 3 | 2 | yes |
| Wen glaubst du [sieht Maria] | 3 | 3 | yes |
| Ich frage mich [wen du glaubst [dass Maria sieht]] | 2 | 2 | yes |
| \*Ich frage mich [wen du glaubst [sieht Maria]] | 2 | 3 | no |
| Who does John think [he saw] | 2 | 2 | yes |
| \*Who did John exclaim [he saw] | 2 | 3 | no |
| John seems [to have seen Bill] | 1 | none | yes |
| \*John seems [that saw Bill] | 1 | 2 | no |

This is no test of the idea, since the heights were chosen as he chooses them. It shows that the logic expresses it. What is gained is that one number for each kind of clause gives all eight.

*What is stipulated now:* where ◇ₕ is in the types of words, with its height; and the positions, each with a height. English *wh* has height 2 and German main clause *wh* height 3, which is a difference between the languages. Noun phrases have the greatest height, so that nothing leaves them. That is a placeholder, since *who did you see a picture of* is good.

*Compared with finding 29.* One thing that I hoped for does not follow. A verb that wants a finite clause without ◇ is still possible in this system. With Williams's levels, it is not.

*What remains.*

1. Fronted verbs. *Kysset har jeg 'a ikke* fronts something that is not a domain, and that lacks an object (finding 12). Front only applies to ◇A here. If it applied to levels, 2-1-3 would come back in front of the clause, which is right for topics (finding 13), but it has to be kept apart from the rest. (Done in finding 33.)
2. In finding 12, a silent phrase in Norwegian is used at once. Here it can be used at any time. That only matters for weak pronouns and adverbs.
3. Islands other than those by height. Deferred.
4. Binding: does it have the same domains?

**32. Starke (2018): prefixes and suffixes without a side in the lexicon.** I have read pages 239, 240, 242 and 246 to 248 of *Complex left branches, spellout, and prefixes*. The other five pages (241, 243–245, 249) are not in the preview.

*The proposal.* There are two ways of putting structure together: add one feature to what has been built (merge-f), or add a phrase that has been built separately (merge-XP).

- A *suffix* covers features that were added one by one. To become a constituent, they have to lose their complement, which moves to the left. The stored tree has a lowest part with only one member.
- A *prefix*, or a function word like *of*, is built in a workspace of its own, and is put to the left as a whole. The stored tree has a lowest part with two members. So the entry for *of* also contains Z, the top feature of the noun: [K3 [K2 [K1 Z]]].
- The second way is only tried when the first has failed.

*Is this the counterpart of a bracket?* That was my guess in finding 30. Mostly not.

| | Bracket | Complex left branch |
|---|---|---|
| Built separately, in one piece | yes | yes |
| What it is | an argument, wanted by a word | a functor: it gives its feature to the whole |
| When it is closed | when it is finished | it is kept open as long as possible, and grows together with the main derivation (p. 248, a tentative suggestion) |
| Where it is stated | in the type of the word that wants it | it is a last resort, and depends on which entries the language has |

So it does not say what a domain is, and ◇ remains stipulated.

*What it does bear on: the arrows.* The original question was whether several arrows can be derived from one. Starke has a similar problem, and does not want to write "prefix" or "suffix" in the lexicon. His answer is that a word that precedes and a word that follows have stored trees with different shapes. In terms of types, both would be n_i ⊸ n_k, with one arrow. The side would follow from whether the word's own tree includes the level that it is added to (*of* includes Z) or not.

- That is still one lexical choice between two for each word, as with / and \\. But it is not a choice of side. It is a choice of what the word covers, and it can be tested independently, for example with syncretism.
- That the complement moves to the left, and that the separate phrase is merged on the left, is assumed. If both were mirrored, we would get the opposite. So the asymmetry between left and right remains, as in the first paper.

*A difference to be tested.* For him, the side depends on the word. In our system, the same word can stand on either side, with predicting and taking. For a language with a fixed order, his way may be the better one. For free order, it needs two entries for each word.

*Not done:* a program that derives orders with his algorithm. The steps in his (1) are on the pages that are missing, and I do not want to guess them. Then one could ask which of the 14 orders it gives.

**33. Fronted verbs: supposing an argument** (`python/fronted.py`). In finding 31, only domains can be topics, so *Kysset har jeg 'a ikke* was left out. The verb there is not a domain, and it lacks its object.

*Front, restated.* What can be fronted is whatever makes a phrase once some arguments have been supposed:

| Rule | From | To | When |
|---|---|---|---|
| Front | Δ, Γ | Δ, ~(X ⊸ A)ʰ, B ⇒ C | Γ, X becomes A. A is a domain or a nonfinite level. X is some arguments, or nothing. Δ and the position are as in finding 31 |
| Silent | Δ, ~Aʰ, Θ | Δ, Θ, A | no bracket in Θ is higher than h |

The first is ordinary hypothetical reasoning, as with topics in general. *Kysset* is e ⊸ p, because it gives a p if an e is supposed. The second is simpler than before: a silent phrase is put down, and then the usual rules apply to it. For topics that are domains, nothing changes.

*All orders, if silent phrases can wait like spoken ones.* The orders are exactly these: first the topic, in one of its own orders, and then an order of a clause with one word of that type in it, without that word. This was checked in four sets of words, with 20, 12, 50 and 36 orders. (The expected orders come from the same prover, without Front, so this is a check on the two rules and not on the rest.) 2-1-3 does come in front of the clause, but nowhere else. A verb phrase leaves a finite clause just as an object does, and not if the clause is too high. A noun cannot leave its determiner, since the noun phrase is a domain.

*Norwegian: silent phrases are used at once.* As in findings 12 and 14, a silent phrase is put down as soon as something asks for it, and it cannot wait. The verb can want a full noun phrase, ◇e, or a weak pronoun, e, which is no domain. ◇e is positive, and e is negative, so the verb can only predict the pronoun. A silent verb cannot wait, so it has to predict. Therefore:

- *Kysset har jeg 'a ikke* is good, and \**Kysset har jeg ikke 'a* is not: *ikke* would come between the goal and the pronoun.
- \**Kysset har jeg Marit ikke* and \**Kysset vil jeg ikke ha Marit* are out, since a full noun phrase needs a verb that waits.
- \**'n har jeg ikke kysset* is out, since a weak pronoun is not a domain. The same property does both.

All eleven judged sentences with a fronted verb or a pronoun as topic come out right (two without their particle phrase, and in three the particle phrase is treated as part of the verb). So do twelve others that have not been judged, where I have put down what I expect. If silent phrases can wait, four of the judged ones go wrong. I knew the judgements, and this is finding 12 stated as rules, so it is no new evidence. What is new is that it is now in the same system as the domains.

*A verb phrase can lack an argument, but not a verb phrase.* If levels can be supposed too, \**Ha vil jeg ikke kysset 'a* is derived. So "only arguments can be supposed" is an assumption. It is the same line that the hierarchy has everywhere else, between levels and arguments, so nothing new is distinguished. But it has a price: adverbs, as functors on levels, cannot be topics. *Vanligvis har jeg ikke kysset 'a* is good, so an adverb in front must come about in another way. It could fill the position itself, like a subject.

*What it derives and may not be right.* *Ha kysset vil jeg 'a ikke*, where the topic has two verbs and lacks the object, is derived. The first paper does not say anything about this, since it derives no topic with two verbs. It is one of the sentences to be judged some time.

*Stipulated now:* the three things in finding 31; that only arguments are supposed; that only a nonfinite verb phrase is fronted (otherwise a finite clause could leave *that* behind); and whether silent phrases can wait. The last is a difference between languages. It might be tested on German, where I would expect full objects to be left behind by a fronted verb. But in German an object can precede a nonfinite verb anyway, so that alone would not show it.

*What remains for Norwegian.* Here, the program derives everything that `keeping.py` does in four sets of words with a fronted verb, and much more, as nothing yet requires the finite verb to come first (13), or prevents a nonfinite verb from being kept (14), or an object from preceding it. These three are next.

**34. The domain is stated on the word that completes it: a box** (`python/boxes.py`). In finding 28, the diamond is in the type of the verb: *think* wants ◇k. So every verb that takes a finite clause has to say again that it is a domain, and a verb that does not say it would split the clause. The box, the partner of the diamond in Moortgat's logic, lets us say it once:

| | Finding 28 | Now |
|---|---|---|
| *that* | m ⊸ k | m ⊸ □k |
| *think* | ◇k ⊸ l | k ⊸ l |
| Dem (or whatever completes a noun phrase) | n ⊸ d | n ⊸ □d |
| *kiss* | ◇d ⊸ l | d ⊸ l |
| a name | d, in a bracket of its own | d |

Close is replaced by one rule, which is Moortgat's ◇□A ⊢ A:

| Rule | From | To |
|---|---|---|
| Unlock | Δ, [, □A | Δ, A |

*The laws.* The two operators are defined by one equivalence: ◇A ⊢ B exactly when A ⊢ □B. From this it follows that both are monotone (if A ⊢ B, then ◇A ⊢ ◇B and □A ⊢ □B), and that ◇□A ⊢ A and A ⊢ □◇A. The other two directions, A ⊢ ◇□A and □◇A ⊢ A, do not follow. Unlock is ◇□A ⊢ A, where the bracket is the ◇. The program has only this law, since the words here need no other.

A verb that wants a k can do nothing with a □k. The only way to get the k is to have put a bracket around everything that it is made of.

> **Theorem.** If no word wants a □A, the words of an argument that is made with a box are always next to each other.

*Proof.* The □A can only be used by Unlock, which needs a bracket directly before it. No rule combines something before a bracket with something after it. So the A is made of all the words that came after the bracket, and only those. ∎

*Checked.* All six cases of finding 28 have exactly the same orders as before. With two domains in one clause, the orders are those of the clause with each domain as a single word, times the orders of each domain.

*Two things keep the clauses apart, and they do different work.* Two verbs with a name each, the lower clause finite, and then with an adverb of the higher clause added. How many orders split the lower clause:

| | Without adverb | With adverb |
|---|---|---|
| k is an argument, and there is no box | 0 of 8 | 8 of 40 |
| k is an argument, with a box | 0 of 8 | 0 of 32 |
| the higher verb wants a level (an infinitive) | 4 of 12 | 20 of 48 |
| the higher verb wants □k | 4 of 12 | 20 of 48 |

- *No verb clusters* over a finite clause, such as the Dutch order A1 A2 V1 V2, already follows if the clause is an argument, and so positive. A verb clusters with what it predicts, and it can only predict a level. In these examples, the box is not needed for this.
- *No adverbs of the higher clause* in the lower one is what the box adds, as in \*V1 A2 X V2.

So whether two verbs form a cluster depends on whether the higher one wants a level or an argument. This is the difference between an infinitive that clusters and a finite clause. It is stated in the types.

*What is stipulated about domains now:*

1. Which words complete a projection, and give a □. This is one symbol on *that*, or on the finite verb where there is no *that*, and on Dem. So it is a mechanism for saying what counts as an argument, and where the extended projection ends.
2. No word wants a □. The last row of the table shows why: a boxed clause that can be wanted behaves just like a level. In the same way, nothing in finding 28 kept a verb from wanting k without a diamond. So the problem is not gone, but it is now one ban on types, instead of a condition on each verb. Why there should be such a ban is open. I would not call this a derivation.

*What was lost.* In finding 28, a domain was positive because ◇ is. Now d and k are atoms, and that they are positive has to be assumed (as in finding 9). If they were negative, V X D would be lost, with an adverb between the verb and its object. But the levels already had to be negative, so it is one distinction, levels against arguments, that does both.

**The assumptions behind the base orders** (`python/base_orders.py`). This is what the system needs for the orders of Universal 20, and for verbs with their arguments, within one domain. Topics, verb second and weak pronouns are left out. Each assumption was switched off on its own. The columns are a projection of three, four and five words, an adverb with a verb and its object, and two verbs that form a cluster, with a name each.

| | Assumption | 3 | 4 | 5 | X V D | Cluster | What goes wrong without it |
|---|---|---|---|---|---|---|---|
| | all of them | 5 | 14 | 42 | 6 | 12 | |
| 1 | Only the last goal can be met | 6 | 24 | 120 | 6 | 12 | 2-1-3, and then everything |
| 2 | A word that wants something that can be predicted does not wait: it takes it or predicts it | 6 | 22 | 90 | 6 | 12 | 2-1-3 |
| 3 | A found phrase can be taken past goals | 4 | 8 | 16 | 4 | 8 | no 3-1-2, no V X D, no Dutch cluster |
| 4 | Levels can be predicted | 4 | 8 | 16 | 4 | 8 | the same |
| 5 | Arguments cannot be predicted | 5 | 14 | 42 | 5 | 10 | no V X D, and two of the clusters |
| 6 | Only the phrase that was found last can be taken | 5 | 14 | 42 | 6 | 18 | more clusters, such as A2 A1 V1 V2 |
| 7 | A goal is met only if nothing found after it is unused | 5 | 14 | 42 | 6 | 14 | V1 A1 A2 V2, V1 A1 V2 A2 |

To these come the hierarchy itself, which is in the types of the words, and for the domains the two stipulations above. There is one arrow, and no word says whether it precedes or follows.

- 1, 6 and 7 are one thing: the list is a stack. For a single projection, only the order of the goals matters. The rest decides which verb gets which argument.
- 4 and 5 are one thing: levels are negative, and arguments are positive.
- 2 belongs to focused proofs, where it would follow if what is negative is always dealt with at once. I have not shown that it does here.
- 3 is composition.

The numbers in the second row, 6, 22 and 90, are those of Williams's rule (finding 29), but the orders are not the same. His rule excludes 2-4-1-3 and 3-1-4-2. Without assumption 2, those two are derived, and 4-2-1-3 and 3-2-1-4 are excluded instead (checked for four and five words).

(Finding 9 says that if levels are positive, every functor follows, which is one order. There, a functor could not wait for something that comes later. Here it can, as V does for D, so there are 4, 8 and 16.)

So four things are assumed: a stack, two polarities, composition, and that words do not wait for what they can predict. The question for the formalism is whether there is a known logic where these hold, or whether they only hold for this way of building proofs.

**35. A known logic for the base orders: Lambek with Moortgat's displacement** (`python/displacement.py`). The question from finding 34 was whether the four assumptions hold in a known logic, or only in a way of building proofs. There is one that gives the same orders.

*Composition cannot simply be added.* The composition that gives 3-1-2 is the crossed kind. The Lambek calculus with crossed (disharmonic) composition is the Lambek calculus with permutation, so all orders are allowed (Cremers 1999, who refers to Moortgat 1988 and van Benthem 1991, which I have not read). The reason is that everything can be lifted. So the reordering needs a licence.

*The logic.* The associative Lambek calculus, with ◇ and □ (◇A ⊢ B exactly when A ⊢ □B), and one structural rule:

| | |
|---|---|
| Displacement | ◇A ⊗ (B ⊗ C) ⊢ B ⊗ (◇A ⊗ C) |

Something with a ◇ can stand to the left of where it belongs. This is the mirror image of a rule that Moortgat uses for *what Mary put there* (from his article on typelogical grammar in the Stanford Encyclopedia). A phrase of type ◇□A can be displaced, and is then used as an A, since ◇□A ⊢ A. A word that takes a B and gives an A can have it on either side: A ⊸ B is short for (A/B) & (B\\A). There are no goals, no stack, no polarity, and nothing about time.

*What can be displaced:* whatever does not lack a level. So a complete phrase is ◇□, and a verb that only lacks arguments is too, but a numeral without its noun is not.

> **Theorem.** For a projection of n words, in which every complete phrase is ◇□ and nothing else is, the derivable orders are exactly those without 2-1-3.

*Proof.* Write the words as 1 to n, 1 the highest. A complete phrase that is headed by d has all the words from d to n in it.

(a) *No 2-1-3.* Suppose that b comes before a, and a before c, with a < b < c. The phrase that a takes has b and c in it, and it is on one side of a, before anything is displaced out of it. Things are only displaced to the left. If the phrase is to the left of a, then c is too, and stays there. If it is to the right, b must have come to the left of a inside a complete phrase that is headed by some d ≤ b. This phrase also has c in it, unless c has already been displaced out of it, to the left. Either way c is to the left of a. ∎

(b) *All the others.* Let the order be u 1 v. Without 2-1-3, every word in u is lower than every word in v (finding 9). If u or v is empty, 1 takes the other, which is derivable by induction. Otherwise u has the words from some k to n, so by induction it is a complete phrase, and ◇□. It is displaced from the place just before v. The order k v has no 2-1-3 either, as k is the lowest there and comes first. So by induction 1 can take it. ∎

*Checked* for three to six words. With domains, as in finding 34, the four test cases have exactly the orders that they had there (84, 90, 84 and 180). The domain's □ needs a ◇ of its own kind, since displacement does not go through its bracket.

*What has become of the four assumptions:*

| In the word-by-word system | In the logic |
|---|---|
| Levels can be predicted, and words can be taken | a functor can have its argument on either side |
| A stack of goals | no permutation |
| Composition past goals | displacement |
| No waiting for a level | what lacks a level is not ◇□ |

If everything is ◇□, all orders come out. If nothing is, there are 4, 8 and 16. If displacement also goes to the right, all orders come out again.

*Where the two differ.* The logic lets arguments be taken in any order. For two verbs with a name each, it has 18 orders where the other system has 12. The six extra ones are exactly those that come out there if the phrase found last does not have to be taken first (row 6 in finding 34), such as A2 A1 V1 V2. For adjacent arguments this looks like scrambling, so it may be right for some languages and not for others. In the logic, the box on a finite clause also has more to do: without it, 12 of 24 orders split the clause, and with it, none.

*What is gained.* The question had a definite answer: the orders do not depend on processing. The word-by-word system can be seen as a way of finding proofs in this logic, one that is stricter about arguments. It also shows what is close to Cinque's account: what moves is a phrase that contains the noun, and it moves to the left. Here this is one structural rule and a condition on types.

*What is still stipulated.*

1. Displacement goes to the left only. In the word-by-word system, this came from the direction of time. Here it is part of the rule.
2. What lacks a level is not ◇□. If the marks are in the types of words, this is a condition on the lexicon, like the ban on wanting a □.
3. There are two slashes again, with & to join them. So the single arrow is defined, and is not basic.
4. Which words complete a domain (34).

*What I have not shown.* The program searches for proofs without cut, in the fragment where words want atoms. That cut can be eliminated, and that there are models, is known for systems with structural rules of this kind, as far as I understand the literature (Kurtonina and Moortgat 1997), but I have not checked it for this combination.

*Is it new?* The logic is not. In that article, islands are also made as domains are in finding 34: *during* gives a □, and the whole phrase then needs a ◇ around it (Morrill 1994). I have found no use of it for Universal 20 in a short search. Steedman derives such orders in CCG, with 22 and not 14 (finding 29 has the comparison with Williams, who gets the same 22).

**36. Only the noun and the verb are marked** (`python/heads.py`). (Finding 37 does without these marks.) In finding 35, whatever does not lack a level is ◇□, and this was a condition on the whole lexicon. It can be replaced by something smaller.

*The observation.* A phrase that lacks a level is one that does not have the lowest word of its projection in it. *Num* without its noun lacks a level. *Kissed* without its object does not, since it has the verb in it. So the condition is really: *what can be displaced has the noun or the verb of its projection in it*. For noun phrases, this is what Cinque (2005) says about movement.

*The logic.* N and V have a ◇ in the lexicon, and no other word does, except that an argument has one of its own kind. The structural rules are now:

| | |
|---|---|
| Displace | ◇A ⊗ (B ⊗ C) ⊢ B ⊗ (◇A ⊗ C) |
| Rebracket | ◇A ⊗ (B ⊗ C) ⊢ (◇A ⊗ B) ⊗ C |
| Inherit | ◇A ⊗ B ⊢ ◇(A ⊗ B), and B ⊗ ◇A ⊢ ◇(B ⊗ A) |
| Drop, Double | ◇A ⊢ A, and ◇A ⊢ ◇◇A |

The first two are the mirror image of the pair that Moortgat uses for extraction. Rebracketing is no longer free, only what is marked can do it. This has to be so. If it were free, words that do not form a phrase could inherit a mark. Drop and Double are the laws of the exponential ! of linear logic, without its copying and deleting. They take the place of the □ here. Inherit is what linguists call projection: a phrase has the mark of its head.

*What follows.* Nobody has to say that *Num* or an auxiliary cannot be displaced alone. It has no mark, and there is no marked head in it to inherit one from.

> **Theorem.** For a projection of n words, of which only the lowest is marked, the derivable orders are exactly those without 2-1-3.

*Proof.* (a) At first, every part of the structure that has the word n in it consists of the words from some k to n. The two rules only displace such a part, and only to the left. They take away one part with n in it, and what they put together instead (B ⊗ C) does not have n in it. So this stays true. Then, if a phrase with b in it goes to the left of a, and b < c, it has c in it too, unless c is already further to the left. The rest is as in finding 35. (b) Also as in finding 35. The phrase that is displaced has n in it, so it is marked, and Rebracket puts it at the left edge of what 1 takes. ∎

*Checked.* The same orders as in finding 35 in all seven cases: three, four and five words (5, 14, 42), an adverb with a verb and its object (6), two verbs with a name each (18), and two with domains (84 and 180). The program treats a part of the structure as marked if it has a marked head in it, which is what the last rules amount to.

*Which word is marked matters.* With four words:

| Marked | Orders | |
|---|---|---|
| nothing | 8 | |
| the highest word | 8 | the same number |
| the noun | 14 | without 2-1-3 |
| the word above the noun, instead | 14 | others: some have 2-1-3 |
| the noun and the word above it | 18 | some have 2-1-3 |
| everything | 24 | |

So the orders of Universal 20 come from the mark being on the lowest word, and on no other.

*Arguments.* The mark of an argument must not be inherited by the phrase that it is in. If it were, a verb like *let* could be displaced together with its object, although its lower verb is missing. This is the distinction between projecting and being embedded again. It is the only place where it is needed here.

*A gain for topics.* In finding 33, it had to be assumed that a fronted phrase can lack arguments, and no level, to exclude \**Ha vil jeg ikke kysset 'a*. This is the same condition: *ha* has no verb phrase in it, and so no mark. It still excludes adverbs as topics.

*What is still stipulated:*

1. N and V are marked. This is one mark for each kind of projection, on the word that it is built on, which is the word that wants no level.
2. A phrase inherits the mark of its head, but not of its arguments.
3. Displacement goes to the left.
4. Which words complete a domain (34).

So a condition on all types has become a mark on two kinds of words. It is a restatement in terms that are needed anyway (heads, projection), more than an explanation, since one can still ask why N and V have the mark. The third is now the strangest. In the word-by-word system it follows from the direction of time.

*Not shown:* cut elimination for this combination. Inherit is a rule that I have added. Rules like it are discussed for ◇ in type-logical grammar, but I have not looked up what is known about it together with Displace.

**37. No word is marked: what is taken can be displaced** (`python/taken.py`). In finding 36, N and V have a ◇. Øystein Nilsen's objection is that it is odd to limit ◇ to lexical categories. It is, and it is not needed.

*The idea.* Being displaceable is no property of a kind of word. It comes from being taken by something. Every word that takes a phrase wants a ◇:

| | |
|---|---|
| Num | ◇n₀ ⊸ n₁ |
| an auxiliary | ◇l₀ ⊸ l₁ |
| *think* | ◇k ⊸ l₀ |

◇A is what a phrase of type A is when there is a bracket around it. So there is a bracket if and only if something takes the phrase. Displacement applies to brackets, and *Num* without its noun is not in one, since nothing takes it. Nothing has to be said about N and V.

| Rule | |
|---|---|
| Displace | ◇A ⊗ (B ⊗ C) ⊢ B ⊗ (◇A ⊗ C) |
| Rebracket | ◇A ⊗ (B ⊗ C) ⊢ (◇A ⊗ B) ⊗ C |
| Dissolve | ◇A ⊗ B ⊢ ◇(◇A ⊗ B) |

Dissolve is what is left of Inherit, and Drop and Double are gone. It says that a bracket can go if there is another one at its left edge. So when something leaves a phrase, the rest has no bracket any more, and stays where it is. The bracket of a domain does not dissolve.

> **Theorem.** For a projection of n words, the derivable orders are exactly those without 2-1-3.

*Proof.* (a) Everything that is in a bracket is a complete phrase, with all the words from some k to n: it is so at first, and nothing leaves a bracket without dissolving it. Suppose that a < b < c, and that the order is b a c. What a takes has b and c in it, and is on one side of a at first. If b crosses a to the left, it does so inside a bracket, and c is in it too, since c > b. If b does not cross a, both were on the left. In both cases c has been to the left of a, and since a itself can only cross things together with all that is lower, it cannot come to the left of c again. (b) As in finding 35. If the order is u 1 v, then u is a phrase in a bracket. In what 1 takes, it can be put at the left edge, so that the bracket around both dissolves, and u is displaced over 1. ∎

*Checked* for three to six words (5, 14, 42, 132). The seven cases of finding 36 have the same orders as there. A verb like *let*, which wants a noun phrase and then a level, has one order less (16 and not 17: *let V D X* is lost), and I do not know which is right.

*The remnant matters.* If the rest keeps its bracket, it can be displaced on its own, past what has left it. Then there are 16 orders of four words, and 3-1-4-2 and 3-2-4-1 are among them. So Dissolve amounts to a ban on remnant movement within a projection. For noun phrases, this is part of what Cinque's condition says (what moves has the noun in it).

*Objects.* A verb with its object still to come is not taken by anything, so V X D is lost, with an adverb between the verb and the object. It comes back if a full noun phrase can be lifted, ◇(d ⊸ l) ⊸ l. The noun phrase then takes the verb, and the verb can be displaced. This was in the first paper already, and in finding 12, where a full object is a functor on the verb and a weak pronoun is not. So the difference that Holmberg's Generalization needs comes from the same place as displacement. What a noun phrase takes must not lack a level. That is now said only in the type of lifted noun phrases.

*What is stipulated now:*

1. Words want ◇A, and never just A. This is one statement about functors, and not about categories. (Linear logic has the same shape in Girard's translation of ordinary implication, !A ⊸ B.)
2. The three rules, all of them to the left.
3. Full noun phrases can be lifted over a verb.
4. Which words complete a domain (34).

**38. Displacement without a displacement rule: what has been heard, and what is to come** (`python/zones.py`). Moortgat's rule is a structural rule, and so a stipulation, and there were three of them in finding 37. Øystein Nilsen's view is that structural rules should not be allowed at all. Here there are none.

*The system.* A sequent has two zones. Δ is what has been heard and is kept. Ω is the words to come, in their order.

> Δ ; Ω ⊢ B: what is kept, together with the words to come, makes a B.

| Rule | To prove | prove |
|---|---|---|
| End | A ; · ⊢ A | |
| Hear | Δ ; w, Ω ⊢ B | Δ, w ; Ω ⊢ B |
| Use | Δ, Δ′, A ⊸ C ; Ω, Ω′ ⊢ B | Δ ; Ω ⊢ A and Δ′, C ; Ω′ ⊢ B |
| Domain | Δ ; Ω, Ω′ ⊢ B | · ; Ω ⊢ □A and Δ, A ; Ω′ ⊢ B |

Use is the ordinary rule for ⊸ on the left, with both zones divided between the premises. One condition is added: *what still lacks a level is not kept. It is used at once.*

There is one arrow, with no side. The orders are the same as before in every case: 5, 14, 42 and 132 for a projection, 6 for an adverb with a verb and its object, 18 for two verbs with names, 84 and 180 with domains, and 16 with *let*.

*N Dem A* as an example, where A gives a level and Dem takes it:

| Heard | Kept | To come | Goal |
|---|---|---|---|
| | · | N, Dem, A | d |
| N | n₀ | Dem, A | d |
| Dem, used at once: it needs an n₁ | n₀ | A | n₁ |
| A, used at once: it needs an n₀ | n₀ | · | n₀ |

N is kept, and is still there when A wants it. This is all that displacement is. In the terms of finding 35, what is passed on to the proof of what Dem wants is what has been displaced over Dem.

*Why to the left.* What has been heard can be kept and used later. What has not been heard cannot be used yet. So something can come before the place where it belongs, and not after it. This is the direction of time, and nothing else has to be said.

> **Theorem.** For a projection of n words, the derivable orders are exactly those without 2-1-3.

*Proof.* (a) Suppose that b comes before a, and a before c, with a < b < c. When a is heard, b still lacks a level, since c is part of what it wants. So b has not been kept, but used, and what is being proved is what it wants, a phrase of lower words. The word a is heard within that proof, and has to be used there. But then what is proved has the level of a or a higher one, which is more than b wants. (b) Let the order be u 1 v. Without 2-1-3, every word in u is lower than every word in v. By induction, u is a complete phrase k, and is kept. Then 1 is used at once, and k ; v ⊢ must give what it wants. This is the same as proving · ; k, v ⊢, which is possible by induction, as the order k v has no 2-1-3 either. ∎

*What has become of the assumptions in finding 34:*

| | Now |
|---|---|
| Only the last goal can be met; a goal is met only if nothing found after it is unused | follows: a proof within a proof has to be finished first |
| Found phrases can be taken past goals (composition) | follows: what is kept is there for the proof of an argument |
| Levels can be predicted, arguments cannot | not needed. Anything can be predicted |
| Only what was found last can be taken | optional, see below |
| What wants a level does not wait | still assumed |

*Is there permutation in disguise?* Nearly. If what is kept has no order, that is the exchange of ordinary linear logic, within that zone. But it is not needed. If what is kept is a stack, so that what was kept last is used first, all the orders of a projection and of domains stay the same. Only the two verbs with names go from 18 orders to 12, as in finding 34. So whether arguments can be scrambled depends on this.

*Domains.* A domain is what is proved with nothing kept. This is a clearer form of the bracket: nothing that was heard before can be used in it. If a domain could use what has been kept, there would be 180 orders for an adverb, a verb and [Dem Num A N], instead of 84. It also suggests how topics leave a domain: a silent phrase is something that is kept and may be passed on (31).

*What is stipulated now:*

1. The form of the sequents: what is heard can be kept, and what is to come has an order.
2. What lacks a level is not kept. If everything can be kept, all orders are derived (6, 24, 120).
3. Which words complete a domain (34).

So 2 is what is left of "no lifting to lower". Verbs that lack an object can be kept, and that is what gives V X D. Finding 14 came to the same question from Norwegian: what can be kept?

*Is it new?* Sequents with an ordered zone and a linear one are those of ordered linear logic (Polakow and Pfenning 1999), which has been used for parsing. Linear logic has been used for fillers that wait for their gaps (Hodas 1992). I know both only from abstracts. The condition in 2 is not from there, and I have not found an application to Universal 20.

**39. Nothing waits that can act** (`python/at_once.py`). In finding 38, one condition was left: what lacks a level is not kept. There are two odd things about it. It mentions levels, and it makes an exception for verbs that lack an object. Both go away.

*The principle.* Every word is used when it is heard.

- A functor can always act: it asks for what it wants, and what comes next, with what is kept, has to answer.
- A complete phrase has nothing to ask for. All it can do is wait until something asks for it.

So only complete phrases are ever kept. *Num* without its noun is not kept because it could have asked for its noun, and the same holds for a verb without its object. In the rules, what has been heard is in use until it is complete:

| Rule | To prove | prove |
|---|---|---|
| Hear | Δ ; w, Ω ⊢ B | Δ ; [w] Ω ⊢ B |
| Ask | Δ, Δ′ ; [A ⊸ C] Ω, Ω′ ⊢ B | Δ ; Ω ⊢ A and Δ′ ; [C] Ω′ ⊢ B |
| Keep | Δ ; [A] Ω ⊢ B | Δ, A ; Ω ⊢ B, if A is not a functor |

This is one half of focusing (Andreoli 1992): when a formula is in focus, one goes on with it as long as there is something to do. In linear logic without order, it costs nothing, because it makes no difference when a functor is used. It only makes a difference here because words come one after the other.

> **Theorem.** For a projection of n words, the derivable orders are exactly those without 2-1-3.

The proof is that of finding 38, and (a) needs no condition any more: b has been used, since everything is.

*Does the principle follow from anything?* Not from the logic. If functors can wait as well, the system is still consistent, and it derives all orders (38). Focusing does not give it either: it says that one goes on with a formula once one has started, but one may choose when to start. Here one starts at once. What can be said is this:

- It need not be stated as a condition. What is kept consists of complete phrases, and there is no rule for keeping anything else. So it is a rule that is missing, and not one that is added. But that it is missing is still a choice.
- It fits the reading of proofs as programs, where a functor is an instruction, and a complete phrase is a piece of data. A machine carries out an instruction when it reads it, and stores data. This is a picture and not a proof.

*The price: V X D.* An adverb can no longer come between a verb and a following object. The other orders of these three words are derived. In the other cases, exactly the orders of this kind are lost too (70 instead of 84 with [Dem Num A N], 125 instead of 180 with two domains).

*Verb movement.* This may be right. V X D is not a base order. English does not have it (\**John kisses often Mary*), and French has it with finite verbs (*Jean embrasse souvent Marie*). This is what Pollock (1989) and others call movement of the verb. So suppose that a word can be marked, (A ⊸ C)♠, as one that can wait although it could ask. If the verbs are marked, all the orders of finding 38 come back (84, 180).

What if a word that wants a level is marked?

> **Checked** for three, four and five words, and each word in them. If one word w can wait, the derivable orders are exactly those in which every 2-1-3 has w as its 2.

That is, the word can go to the left alone, without what it takes, and nothing else can. This is head movement. With *ikke* above *har* above *kysset*, and *har* marked, *har ikke kysset Marit* is derived, which is 2-1-3. So head movement is the one thing that violates Universal 20, and here it has one source: a word that waits.

*Finding 14 again.* There, the phrase of the finite verb was the only thing in Norwegian that could be kept, and this was a licence that had to be assumed. Here it is the same licence, for main verbs and auxiliaries alike. It has the right place: it is a property of finite verbs in some languages, and not of a grammar. Complete phrases need none.

*Where the assumptions are now:*

1. What is heard can be kept. What is to come has an order (38).
2. Nothing waits that can act. (This replaces the condition on levels.)
3. Which words complete a domain (34).
4. In some languages, finite verbs can wait. This is lexical.

*What is not explained.* Why only finite verbs are marked, and never, say, a numeral. If a numeral were, *Num Dem N* would be derived. As far as this system goes, that is a fact about lexicons. And 2 is a principle about how words are used, and no theorem: I have given a reason for the difference between functors and complete phrases, but one could have a listener who lets functors wait.

*A correction to finding 38.* That two verbs with names have 18 orders there depended on verbs that can wait. Now there are 14 if they cannot, and 24 if both can.

**40. Holmberg's Generalization when nothing waits that can act** (`python/holmberg_at_once.py`). An object can precede an adverb only if the verb does so too: \**Jeg har 'n ikke sett*. Does this still follow, with the principle in finding 39? It does, on the assumption that the first paper needs as well, that objects are functors. It does not follow from the principle alone.

With a verb V, its object O and an adverb X, there are six orders. The order that the generalization excludes is O X V.

| Object | Verb | Neither can wait | V can wait | O can wait |
|---|---|---|---|---|
| d | d ⊸ l | all but V X O | all six | all but V X O |
| (d ⊸ l) ⊸ l | d ⊸ l | O V X, X O V | all but O X V | O V X, X O V, O X V |

> **Proposition.** If an object is a functor on the verb, and cannot wait, there is no order with the object, an adverb and the verb, in that sequence. It makes no difference whether the verb can wait.

*Proof.* The object is used when it is heard. It asks for a verb that lacks an object, and gives l₀ with it. The adverb is the next word, or comes later but before the verb, so it is heard within the proof of what the object asks for, and has to be used there. But an adverb gives a level above l₀, and nothing in that proof can bring it down again. ∎

This is part (a) of the theorem in finding 39 again: an object that wants the verb has the verb below it and the adverb above it, and O X V is 2-1-3. *Checked* also for two and three adverbs, and for two objects with two adverbs.

*What is new.* A plain d is complete, so it waits, and precedes the adverb without the verb. A functor cannot. So whether an object obeys the generalization depends on whether it can act, which is what the principle is about. The first paper has the same two cases (its proposition on objects and verbs), and uses the plain one for French clitics. If a functor can wait, the generalization fails, as the last column shows. The first paper suggests that Dutch scrambling is of this kind.

*What does not carry over.* The first paper has it that a lifted object follows the verb, by *Functors follow*. There is nothing like that here. So:

1. With a lifted object and a verb that cannot wait, only O V is derived. To get *ikke sett 'n*, the participle has to be able to wait. But in finding 39, I said that this is a property of finite verbs.
2. O V is always derived, also if the verb can wait.

*A type that does better.* Let the verb want the lifted object, ((d ⊸ l) ⊸ l) ⊸ l. The verb then asks, and the object answers.

| Verb | Orders |
|---|---|
| cannot wait | V O X, X V O |
| can wait | V O X, X V O, V X O |

These are the orders with the verb before its object, and the generalization still holds. Nonfinite verbs need not wait. The first row has the two orders that weak pronouns have in Norwegian, and the second those of full objects. But the order of V and O has now been put into the types, and it depends on one more assumption: that nothing can be supposed in a proof (the rule for ⊸ on the right). With that rule, a verb of this type can also be what a lifted object asks for, and O V X and X O V come back. O X V does not.

*Open.*

- Weak pronouns do not have V X O after a finite verb (\**Jeg så ikke 'n*), and full objects do. If the verb can wait for one, it can wait for the other. The first paper has a mark for this, and something is still needed. (Solved in finding 49.)
- Whether the logic should have the rule for ⊸ on the right. Without it, ⊸ is only half of an implication. Finding 12 needs it for topics. (See finding 109.)

**41. A numeral is a domain of its own** (`python/own_domain.py`). Finding 39 left open why a finite verb can wait and a numeral cannot. If it could, *three Dem N* would be derived. Øystein Nilsen is content to leave this open, but suggests that *twenty-three* may be a complete domain of its own. This narrows the question.

*The types.* So far, a domain gave an argument. Nothing in the rules requires this. A domain can also give a functor:

| | |
|---|---|
| *twenty* | u ⊸ □(n₀ ⊸ n₁) |
| *three* | u |
| *three* as a numeral of its own | □(n₀ ⊸ n₁) |

What the domain gives is a numeral, and is used as soon as it is there, like any other functor.

| | Orders | *three Dem N* |
|---|---|---|
| *three* is a word in the noun phrase | 5 | no |
| the same, and it can wait | 6 | yes |
| *three* is a domain | 5 | no |
| *twenty three* | 10 (5, with two orders inside) | no |
| *twenty three*, and *twenty* can wait | 10 | no |

1. *Twenty three* is never split.
2. If numerals and adjectives are domains, the 14 orders with Dem, Num, A and N remain the same.
3. A mark on *twenty* has no effect outside, since a domain is proved with nothing kept and leaves nothing behind.

*Numerals that wait.* Suppose now that *only words can be marked as able to wait, and not what a domain gives.* Then a numeral cannot wait, if it is a domain. Auxiliaries can, since they are words in the projection of the verb. The same holds for adjectives and adverbs, which can be phrases too (*very big*, *almost never*). This is close to the distinction between heads and phrases, but stated with domains, which are needed anyway (34).

It is not derived. The type □(n₀ ⊸ n₁)♠ can be written, and it gives *three Dem N* again. The stipulation has moved from a list of categories to a condition on marks. And *three* has to be a domain also when it is a single word.

*What speaks against it.*

- In the traditional numerals of Welsh, the noun follows the first part (see below).
- Ionin and Matushansky (2006, 2018) argue that complex numerals do not form a constituent without the noun, and that *twenty-two people* comes from a coordination of two noun phrases. A paper from 2022 in *English Language and Linguistics* argues that in English they are constituents. The analysis here needs the second view. I have only seen the abstracts.

*A prediction about split numerals.* Finite clauses are domains and infinitives are not, and words only mix with those of an infinitive (34). Øystein Nilsen suggests that split numerals may be the counterpart of infinitives and participles. In the types, the box is then missing: *twenty* is u ⊸ (n₀ ⊸ n₁). With *three*, *twenty* and N, this adds exactly one order to the four that there are with the box: *three N twenty*. So languages can differ in whether the word that completes a numeral has a box, and this is lexical.

The system thus predicts that numerals can be split if, and only if, they are not domains, and that other words can then come in between as well. With a demonstrative, *three Dem N twenty* is derived, among others.

Welsh has an order of this kind, *tri afal ar ddeg* 'three apple on ten', 13 apples (Universal Dependencies for Welsh; also WALS, chapter 89). This is not meant as an analysis of Welsh. *Ar ddeg* could also be a modifier of its own, above the numeral, and this gives the same order. The two differ in *three Dem N twenty*, which is not derived with a modifier. I have no data on such orders, in Welsh or elsewhere. If they are never found, that speaks against a numeral without a box.

*Compared with finding 32.* There, Starke's complex left branches were functors, and I said that this made them different from our domains. If a domain can give a functor, they can be both.

**42. Order comes from who lacks what** (`python/who_lacks.py`). Finding 40 left open where the order of a verb and its object comes from, since functors need not precede or follow anything. With *nothing waits that can act* (39), it follows from the types. There are three possibilities for a functor F and the phrase that goes with it:

| The phrase | Type of the phrase | Type of F | Order |
|---|---|---|---|
| is complete | A | A ⊸ B | either |
| lacks something, and F takes it like that | x ⊸ A | (x ⊸ A) ⊸ B | after F |
| asks for F | (A ⊸ B) ⊸ B | A ⊸ B | before F |

*Why.* What is complete can wait, so it may come before F, or else after it, when F asks for it. What lacks something cannot wait. If it came first, it would ask for its x, which F does not give. So F has to be there already. What asks for F has to come first, since F cannot wait either. Nothing in the types or the rules mentions a side.

*Verb and object,* with an adverb X:

| Object | Verb cannot wait | Verb can wait |
|---|---|---|
| complete | O V X, O X V, V O X, X O V, X V O | all six |
| lacks something | V O X, X V O | these, and V X O |
| asks for the verb | O V X, X O V | all but O X V |

- An object that lacks something gives the order V O. In finding 40, this was only possible without the rule for ⊸ on the right. Now it makes no difference whether there is such a rule, so topics (12) are no problem.
- Holmberg's Generalization holds in the last two rows. O X V is derived only if the object is complete. So objects need not be lifted, as I said in finding 40. It is enough that they are not complete.
- Nonfinite verbs need not wait. Only finite ones do, for V X O.

*The noun phrase.* The same three possibilities hold for each modifier and the phrase that it goes with. For n words, there are 3ⁿ⁻¹ grammars.

> **Checked** for three, four and five words. No grammar derives a 2-1-3 order, and all other orders are derived by some grammar.

> **Checked** for up to six words. If no phrase is complete, a grammar has exactly one order. These orders are the ones where each modifier is next to the phrase that it goes with, on either side: 2ⁿ⁻¹, and so eight for Dem, Num, A and N. If some phrase is complete, there is always more than one order.

*Why there is no 2-1-3* (sketch; proved in finding 46). Let b come before a, and a before c, with a < b < c. Since b cannot wait, it asks for its phrase, or, if that phrase asks for b, for something that only this phrase brings along. In both cases, a is heard before this has been found, and has to be used in finding it. But a gives a level that is not part of what b wants.

So the eight orders that everyone derives without movement are those of grammars where nothing waits. The other six need a complete phrase:

| Order | The least number of orders in a grammar that has it |
|---|---|
| Dem N Num A (1423), N Dem Num A (4123) | 4 |
| A N Dem Num (3412), N Dem A Num (4132), N Num A Dem (4231), N A Dem Num (4312) | 3 |

*Finding 14 again.* It had a licence that says which phrases a language can keep. The licence is not needed: a phrase can be kept if it is complete. If only the bare noun is complete and everything else lacks something, the orders are Dem Num A N, Dem Num N A, Dem N Num A and N Dem Num A, which is the second row of the table there.

*A prediction* (not settled, see finding 47). The six orders should never be the only order of a language. In Dryer (2018), 480 languages have one of the eight, and 85 have one of the six. Each of these 85 should allow at least one other neutral order, if nothing else restricts the order. I have not checked this, and Dryer's list has one order for each language, so it does not say. It is easy to imagine that some of the 85 are rigid. If so, something else is needed, such as a word that can wait only until a certain other word has come.

*What is stipulated.*

1. Which of the three possibilities holds. This is lexical, and differs between languages. It takes over the work of the two slashes, so there are no fewer choices than with sides. What it adds is the third possibility, with free order, and the explanation of what can be displaced: only what can stand on either side.
2. What the x is. The types only say that something is lacking. For objects, one might think of case: an object without case of its own needs a verb before it, and one that has case can wait. Languages with rich case do tend to have freer orders. But this is an interpretation and not a result, and I have nothing to say about what a noun phrase with a numeral would lack.
3. *Nothing waits that can act* (39).

*Still open:* weak pronouns do not have V X O when the finite verb waits (40).

**43. What a listener has to remember** (`python/memory.py`). Does *nothing waits that can act* (39) follow from memory load? Not from the amount. But something equivalent follows from how memory is organized.

*The amount does not matter.* A ⊸ B needs an A and has a B. Count the needs and haves that have not been linked yet, after each word:

| Order | Open ends | |
|---|---|---|
| 2 1 3 | 3, 1, 0 | excluded |
| 2 3 1 | 3, 2, 0 | derived |
| 3 1 2 | 2, 2, 0 | derived |

What is open after some words depends on the words alone, and not on whether a functor has been used or waits. And 2 1 3 is easier than 2 3 1. So no limit on the amount can exclude it.

*The organization does.* Let a word A ⊸ B open a need for A when it is heard. There is a B once this need has been met. Nothing is said about when a functor is used. Three listeners:

| Memory | Orders of 3, 4, 5, 6 words | Which |
|---|---|---|
| One stack for needs and haves | 4, 8, 16, 32 | every word next to its phrase (42) |
| Two stacks, one for needs and one for haves | 5, 14, 42, 132 | all without 2-1-3 |
| Needs can be met in any order | 6, 24, 120, 720 | all |

The first row has the orders that are derived without movement in other accounts, and the second has Cinque's. So the six orders that need movement there need a second stack here.

*Why 2-1-3 is out.* 2 opens a need for 3. Then 1 opens a need for what 2 gives, on top of it. But 2 gives nothing until its own need has been met, and that need is now below the one that waits for it. So neither can be met. In general, if b comes before a, and a before c, the need that b has for its phrase lies below the need that a has, and what a needs contains b.

*What this says about the principle.* It had two parts, which can now be separated:

1. A need is there when the word that has it is heard.
2. What was needed last is met first.

The first alone does nothing: the third listener has it too. The two together do the work of the principle. A functor that waits, with its need met later than those of words heard after it, is one whose need has been moved in the stack. A finite verb that can wait (39) is thus a word whose need is not put down when it is heard.

*Is it a derivation?* It replaces a principle about how words are used by one about memory. Both stores work in the same way, last in, first out, and that they are two and not one is what allows displacement. This is simpler, and it is the kind of thing that can be true of listeners. But that memory is organized in this way is assumed. It is not shown to follow from anything, and I have not compared it with what is known about how people process sentences.

*Stacks elsewhere.* The orders without 2-1-3 are known to be those that one stack can sort (Knuth), and Medeiros derives Cinque's orders in this way. There, the words themselves go on the stack. For how the two are related, see finding 50.

*Several arguments.* With two verbs and a name for each, two stacks give 14 orders, and so do the rules of finding 39, but not the same 14. With two stacks, *A1 A2 V1 V2* (as in Dutch) and *A1 A2 V2 V1* (as in German) are derived, and the same orders with the names reversed are not. If haves are in no order, the reversed ones are derived as well (20 orders). So whether arguments can be scrambled depends on the second store, as in 38. But *V1 A1 A2 V2* is also derived, which 39 excludes. Here, one need can be met with something that was heard for another, which a sequent does not allow.

*Only simple types.* The program covers words that want complete phrases. I have not worked out what the stores look like for phrases that lack something or ask for their functor (42), nor for domains.

**44. Two stacks for everything so far** (`python/two_stacks.py`). The two stacks of finding 43 only covered words that want complete phrases. Here they are extended to the types of finding 42 and to domains.

*What is heard* does one of these things:

| | |
|---|---|
| Fit | it meets the last need, if it is just what is wanted |
| Open | A ⊸ B opens a need for A, and gives B when this is met |
| Keep | a complete phrase goes on the stack of haves |

And the last have can meet the last need. What a need gives when it is met is treated in the same way as a word.

*Verb and object.* The order comes from Fit. An object that lacks something is no complete phrase, so it cannot be kept, and can only fit a need that is there already: V O. An object that asks for the verb has a need itself, and the verb fits that: O V. A complete object can be kept, or meet a need after the verb: both orders.

*Domains.* A domain is a listener who starts afresh. When one begins, the haves from before are out of reach, and so are the needs, until the domain is finished. When it is finished, nothing else is left from it. Nothing new is needed for this: it is what the two stacks are like at the beginning and at the end of a sentence. A sentence is a domain.

*A finite verb that can wait* is kept among the haves, and opens its need later.

> **Checked.** The orders are exactly the same as with the rules in findings 39 and 42 for all 117 grammars of three, four and five words that differ in who lacks what; for an adverb, a verb and its object, whether the verb can wait or not, and with each of the three kinds of object (so Holmberg's Generalization is as before); for [Dem Num A N] with a verb and an adverb (70, and 84 if the verb can wait); for two domains, one in the other (125); and for *twenty three* as a domain (10).

*Words with more than one need* are the only cases that differ:

| | Findings 39 and 42 | Two stacks |
|---|---|---|
| two verbs with a name each | 14 | 14, four of them different |
| *twenty three* without a box, Dem, N | 16 | 14, two of them different |

There are two reasons.

1. With the stacks, something that was heard for one need could be left over and used for another (*V1 A1 A2 V2*). This never happens if, when a need is met, nothing is left that was kept after it was opened. In a sequent, this holds since each argument has a proof of its own. With this condition, the orders are 10 and 12, all of them among those of finding 39.
2. The orders that are then missing are the ones where what was kept first is used first. They are derived if the haves are in no order. For the names, they are those where the arguments come in the reverse order, such as *A2 A1 V1 V2*. For the numeral, one of them is *three N twenty*, the order in Welsh (41). It would have to come from another type for *twenty*, which wants the noun first, n₀ ⊸ (u ⊸ n₁).

So the condition in 1 should be added. If the haves are in no order, it gives exactly the orders of finding 39. Whether the haves are a stack is a question about scrambling, and nothing else in the base orders depends on it.

*What is assumed now:*

1. Haves and needs are kept apart, and what was needed last is met first.
2. A need is there when its word is heard. Some finite verbs are exceptions, and this is lexical.
3. Which words complete a domain. This is lexical.
4. Which phrases are complete, lack something or ask for their functor. This is lexical.

The first two are about memory, and there are no structural rules, sides, modalities for displacement or conditions on levels.

Finding 45 has a proof that the stacks and the rules in 39 and 42 derive the same.

**45. The two stores and the sequents are the same system** (`python/equivalence.py`). In finding 44, this was checked for our own grammars. Here is the proof.

*The sequents* are those of finding 39 (Hear, Ask, Keep, End, Resume, Domain) with Fit from finding 40, and without Suppose. *The stores* are those of finding 44: the needs are a stack, and when a need is met, nothing that was kept after it was opened is left. The haves are in no order.

> **Theorem 1.** For all types, a string of words is derived with the sequents if and only if it is derived with the two stores.

*Proof.* I show that Δ ; Ω ⊢ A has a proof if and only if a listener who has at least the haves Δ, and has just opened a need for A, can meet it by hearing exactly Ω and using exactly Δ of the older haves.

From sequents to stores, by induction on the proof. *End:* the only have in Δ meets the need. *Fit:* what is in use meets it. *Hear* and *Keep* are steps of the listener. *Resume:* a kept functor opens its need. *Ask,* with Δ, Δ′ ; [A′ ⊸ C] Ω, Ω′: the listener opens a need for A′ on top. By induction, it is met by hearing Ω and using Δ. Then there is a C, and the need for A is the last one again. By induction, hearing Ω′ and using Δ′ meets that. *Domain* is the same, with a need for □A′ that is opened when no older haves can be used, and Δ is empty.

From stores to sequents, by induction on the number of steps between opening the need and meeting it. The needs are a stack, so every need that is opened in between is also met in between. The words that are heard from the opening to the meeting of such a need are an uninterrupted part of Ω. It uses some of the haves that are older than it, and leaves nothing newer. By induction there is a proof of it, from just these haves and these words. What it gives is in use after that, which is what Ask and Domain require. The remaining steps correspond to Hear, Keep, Resume, End and Fit. A whole sentence is the case where A is the goal and Δ is empty. ∎

So the stack of needs is the nesting of proofs within proofs, and *nothing newer is left* is the requirement that a proof uses everything it has. Both come with the sequents. The two views have the same content, and neither explains the other.

*When can the haves be a stack too?* If there is never more than one that can be used, their order makes no difference. Let a complete phrase have the weight 1, and A ⊸ B the weight of B less that of A. A word with one need has 0. A verb with two arguments has −1.

> **Theorem 2.** If no functor in the types has a negative weight, no word can wait, and the goal is a complete phrase, there is never more than one have. So two stacks derive the same as the sequents.

*Proof.* The weight of the words heard so far is that of the haves, together with that of B less that of A for each open need for A that gives B. Opening a need, keeping, meeting and fitting do not change this. All these weights are at least 0, and each have has 1. All the words together have the weight of the goal, 1. So those heard so far have at most 1. ∎

This covers projections where every phrase is complete, and so Universal 20. In the other grammars of finding 42, a word that gives a phrase that lacks something has the weight −1. Two stacks are enough there too, for another reason:

> **Theorem 3.** In the grammars of finding 42, there is never more than one have.

*Proof.* Every have contains the lowest word, and a word is only used once. To see the first, note that the other words are functors, so they are never kept themselves. Such a word fits a need, or opens one for the phrase below it. Only that phrase has the type that is needed, and it contains the lowest word. So what the need gives contains it as well. If a phrase asks for its functor, it is the phrase that opens the need, and it contains the lowest word already. ∎

For domains, theorem 2 holds within each of them, since the haves outside cannot be used. So it is with words that have more than one argument that the order of the haves matters. There, two stacks derive a part of what the sequents derive.

*Tested* with random types, in strings of three to six words, some with functors that want functors, some with words that can wait, and some with up to two domains. More than 200,000 strings gave the same result with both programs, and none a different one. At least a quarter of the strings of each kind are derived. Trying to prove it and testing it brought out two faults in the program for finding 44, which have been corrected.

*Not covered:* Suppose (40), which topics need (12). For cut, see finding 48.

**46. No 2-1-3, with all kinds of phrases** (`python/no_213.py`). In finding 42, it was only checked that no grammar has 2-1-3, for up to five words. Here is a proof for any number of words, together with proofs of three other things that had only been checked. It uses the stores of finding 45, where needs are met last in, first out.

*Setting.* The words 1 ... n are given from the highest to the lowest, and phrase i is what word i makes with phrase i + 1. Phrase n is word n. The two of them go together in one of three ways: phrase i + 1 is complete, lacks something (x), or asks for word i. Nothing in the grammar gives an x.

> **Lemma.** Phrase i is there only when all the words i ... n have been heard. If phrase i + 1 is complete or lacks something, word i opens a need when it is heard, and only phrase i + 1 can meet it. If phrase i + 1 asks for word i, then phrase i + 1 opens the need, and word i is heard after that.

*Proof.* Each type is wanted in one place only, so it is enough to look at what can meet each need. A phrase that lacks x cannot open a need for x with any success, so it has to fit the need of word i. If phrase i + 1 asks for word i, nothing gives what word i itself wants, so word i has to fit the need of that phrase. The first statement follows by induction, from n upwards. ∎

> **Theorem 1.** No grammar derives an order with b before a and a before c, where a < b < c.

*Proof.* Phrase b is there only when c has been heard, and so is phrase b + 1. Both a and b are heard before that. So by the lemma, neither of them is asked for by its phrase, and both open a need when they are heard. The need of b is still open when a is heard, since phrase b + 1 is not there yet. So the need of a lies on top of it, and has to be met first. But it can only be met by phrase a + 1, which contains phrase b, and phrase b is only there when the need of b has been met. ∎

The proof does not mention what kinds of phrases there are, except to show that the two words open their needs at once. With finding 38, the orders that some grammar has are exactly those without 2-1-3.

> **Theorem 2.** If one word w can wait, it is the 2 of every 2-1-3.

*Proof.* Let b a c be as above, and b not w. Then b opens its need when it is heard. If a is w and is kept, it has been kept after that need was opened. So it cannot be left when the need is met, and has to open its own need before that. The need of a then lies on top again. ∎

That all orders of this kind are derived, if every phrase is complete, is still only checked (39).

> **Theorem 3.** If no phrase is complete, a grammar has exactly one order, in which each word is next to the phrase that it goes with. The 2ⁿ⁻¹ grammars have different orders. If some phrase is complete, there are at least two orders.

*Proof.* Nothing can be kept, except the whole at the end. So from when the first word of a phrase has been heard until the phrase is there, one of its needs is open. No higher word can come in between: its need would lie on top, and could only be met by a phrase that contains this one. For the same reason, if phrase i + 1 lacks something, none of it can be heard before word i, and it follows directly. If it asks for word i, it is there first, and word i follows directly. So the order is fixed, from n upwards. It is derived, since each need is met as soon as it can be. Phrase i + 1 follows word i in one case and precedes it in the other, so different grammars have different orders. If phrase i + 1 is complete, it can come directly after word i and meet its need, or directly before it and be kept. ∎

> **Theorem 4** (Holmberg's Generalization). If the object is not complete, it does not precede an adverb that the verb follows. It makes no difference how many adverbs there are, or whether the verb can wait.

*Proof.* If the object lacks something, it has to fit the need of the verb, so it follows the verb. If it asks for the verb, its need is open until the verb comes. An adverb in between would put a need on top, which can only be met by a phrase that contains the verb and the object. ∎

*What this shows.* All four theorems have the same reason: a need cannot be met by something that contains the need below it. Universal 20 and Holmberg's Generalization are two cases of it.

*What it rests on:* that needs are met last in, first out, which is what the sequents say (45); that each word is there once, and each type is wanted in one place; and the hierarchy.

**47. The prediction about the six orders, and some of the literature** (`python/alternations.py`). In finding 42, I predicted that six orders are never the only order of a language: Dem N Num A, N Dem Num A, A N Dem Num, N Dem A Num, N Num A Dem and N A Dem Num. I have compared this with some of the literature.

*How many languages.* Dryer (2018) has 85 of 576. His sample only has languages where one order is dominant (his note 1). Cinque (2025) has 374 of 2,281, given as canonical orders. Neither says whether other orders are possible, so the numbers do not decide the matter.

*A possible counterexample.* LaPolla (2003: 575) gives one template for the noun phrase in Qiang: the noun, a simple adjective, the demonstrative or a definite marker, and then the numeral with its classifier. This is N A Dem Num, and no other order is mentioned. More complex adjectives come before the noun, as relative clauses. It is a short description, and it does not say that other orders are impossible. But according to finding 42, at least two more should be possible (Dem N A Num and Dem Num N A). I have no evidence that they are.

*Languages that do alternate.* Cinque (2005) mentions several, from other sources. All the pairs can be derived, since the grammar where everything is complete has all 14 orders. The question is how much else comes along:

| Language | Orders reported | Orders in the smallest grammar |
|---|---|---|
| Kunama | Dem N A Num, N A Num Dem | 2 |
| Polish, Russian | Dem Num A N, Num A N Dem | 2 |
| Bangla, Syrian Arabic | Dem Num A N, Dem A N Num | 3 |
| Icelandic | Dem Num A N, A N Dem Num | 3 |
| Romanian | Dem Num N A, N Dem Num A | 4 |
| West Greenlandic | N A Num Dem, N A Dem Num | 5 |
| Manam | N A Num Dem, N Num A Dem | 5 |
| Gude | A N Num Dem, A N Dem Num | 5 |
| Hualapai, Lahu | Dem N Num A, Dem N A Num | 9 |
| Bai | N Dem Num A, A N Dem Num | 9 |
| Koiari | N A Dem Num, A N Dem Num | 9 |
| Noni, Nkore-Kiga | N Dem Num A, N Dem A Num | 9 |

The first two fit exactly. The last four rows do not fit well, unless these languages are much freer than reported. Of course, two orders can also come from two kinds of words. In Koiari, the order depends on the adjective, and in Mehri on the numeral (Cinque 2025, after Shlonsky 2020). Then each kind has its own type, and a language is not one grammar in the sense of finding 42.

*What this means.* Claims of this kind are often contested, and what I have seen is one short description and a number of notes that report the work of others. This is too little to decide the matter, and the system should not be changed to fit it. The theorems are not affected in any case: the 14 orders, the exclusion of 2-1-3 and Holmberg's Generalization do not depend on the prediction.

If there are languages where one of the six orders is the only one, the three ways in finding 42 are too few. If a complete phrase can wait, it can also be found late, and there is no way of saying that it has to wait.

*A way out that should not be used lightly.* A domain can give a functor (41). If the demonstrative and the numeral with its classifier were a domain, which goes with [N A], there could be one fixed order. But without independent evidence for such a domain, this could save any order.

*What I have not seen.* Dryer's list of languages, and Cinque's appendix with sources for each language, could not be opened. Grammars of other languages with these orders, such as Lisu, Akha, Lalo, Aghem, Luo and Lango, have not been read.

**48. Cut** (`python/cut.py`). A string of words that makes an A should be able to stand wherever a word of type A can. If *big house* has the same type as *house*, it can take its place. In a sequent system, this is cut:

> **Theorem.** If · ; Ω ⊢ A and · ; Γ, A, Γ′ ⊢ B, then · ; Γ, Ω, Γ′ ⊢ B.

The rule is not part of the system. The theorem says that adding it would not derive anything new.

*Proof.* I use the two stores, which derive the same (45). Call whatever a word or a met need puts in the hands of the listener an *item*.

*Step 1.* Take a listener who hears Ω with A as the goal, and look at the last item. An item that opens a need gives rise to a later one when this need is met, and so does an item that meets any need but the goal. So the last item meets the goal, and is of type A. When it arises, every other need has been met, and no other have is left.

*Step 2.* Now take the listener who hears Γ, A, Γ′, just before A. They have some haves H and some needs S. Let them hear Ω instead, and do what the first listener did, until the last item arises. All of this can still be done. The needs that are met are ones that were opened after S, and lie on top of it. The haves that are used are newer than H. And the conditions on what is left when a need is met, or when a domain ends, only concern haves that are newer than that need.

*Step 3.* When the last item arises, the haves are H, the needs are S, and there is an A in hand. This is exactly the state in which the word A has just been heard. So the rest can go on as before. ∎

*Remarks.*

- If a level can be used where a lower or higher one is wanted, the last item may have another level than A. It then fits wherever A does, since this relation is transitive.
- The same proof works if the haves are a stack, since those that are used are always on top of H.
- It also holds for words that can wait. The mark is part of the type. A string that makes A ⊸ B can replace a word of that type, but not a verb of type (A ⊸ B)♠, unless the string makes that type.
- If A is complete, it can also be cut in among what has been kept: from Δ ; Ω ⊢ A and Δ′, A ; Γ ⊢ B follows Δ, Δ′ ; Ω, Γ ⊢ B. The listener does the steps for Ω first, and keeps the A.

*Tested* with random types: about 70,000 times, a word in a string was replaced by a string that makes its type. The result was always derived, by both programs.

*What it means.* The type of a phrase says all that matters about it from outside. How it was put together makes no difference. This does not change any orders, but if it had failed, the types would not have been a good description of phrases.

It does not hold the other way around. The words of a phrase can be mixed with others, as in N Dem A, where a single word in the place of N and A cannot be split. So the order of a sentence is not always the result of putting phrases in the place of words. This is where displacement comes in.

**49. A word that waits cannot act, it can only be taken** (`python/taken_only.py`). In finding 40, \**Jeg så ikke 'n* was derived, since a verb that can wait for *Ola* can also wait for *'n*. This was the one wrong prediction about weak pronouns. The cause is an exception. A kept word with a mark, (A ⊸ B)♠, could go back to being a functor, and ask for its A later. So something that waited could act after all.

*The change.* This possibility is dropped. What has been kept is only used when something asks for it. This makes the system smaller, and now *nothing waits that can act* holds for words with a mark as well.

*What it means for objects.* If the verb has been kept, the object has to ask for it.

| | Types |
|---|---|
| finite verb *så* | (o ⊸ l)♠ |
| weak pronoun *'n* | o (one that lacks something, see finding 52) |
| full object *Ola* | the same, or (o ⊸ l)♠ ⊸ l |

In *så Ola ikke* and *så 'n ikke*, the verb asks for its object at once, and what comes out of this waits for *ikke*. In *så ikke Ola*, the verb is kept, and *Ola* asks for it. *'n* cannot do this.

> **Proposition.** Let V be (o ⊸ l₀)♠ and O be o, with any number of adverbs. If no word asks for V, there is no order V … X … O, where X is an adverb.

*Proof.* If V is kept, or meets a need when it is heard, some word has asked for it. So V asks for its o when it is heard. Only O gives an o, so this need is still there when X is heard. X, or an adverb below it, needs an l₀, and this need lies on top of the one for o, so it has to be met first. But l₀ only comes from V, after the need for o has been met. ∎

*This is deficiency.* The difference between strong and weak pronouns is that the weak ones have fewer types: they can be asked for, but cannot ask. If weak pronouns are given both types, \**Jeg så ikke 'n* comes back. The first paper has a related idea, that weak pronouns are not lifted in some languages, and a mark on the argument of the verb for Norwegian. The mark is not needed here.

*Tested* on the judgements about clauses without focus particles, particle phrases, or fronted verbs and objects, 36 in all. 35 come out right. The one that does not, with *Ow Iw* and *ikke* (2b), was wrong in `keeping.py` as well. For 17 sets of words, all orders were compared with those of `keeping.py`. They are the same, except that an adverb before an embedded subject is not derived here, since I have given that subject a fixed place.

*What each assumption does.*

| Without it | |
|---|---|
| A kept word cannot go back to asking | \**Jeg så ikke 'n* and 132c are derived |
| Weak pronouns do not ask for the verb | the same two |
| Full objects and subjects can | full objects after an adverb are lost |
| The participle, or the phrase it begins, can ask for the auxiliary | *Jeg har ikke sett 'n* is lost |
| A phrase with a nonfinite verb in it cannot wait | the judgements are the same, but \**Jeg har sett Ola ikke* is derived |
| What asks for a waiting word finds it there already | the judgements are the same, but objects can precede the subject |

The last two are stipulated. The first of them is a matter of which types the finite verb has. The other is a condition on the rule Ask, for functors of the type F♠ ⊸ B. It fits the idea that such a functor takes something that has waited, but I have not derived it.

*Verbs that wait, once more.* Finding 39 has that one waiting word is the 2 of every 2-1-3. With the new rule, this is only so if the word after it in the hierarchy can ask for it. Without such a word, waiting makes no difference: there are 5, 14 and 42 orders, as when nothing can wait. With it, the orders are the same as before. *Checked* for each place in the hierarchy, with three to five words. The proof in finding 46 is about the old rule. For the new one, see finding 50. So head movement now has two sides: a word that can wait, and one that can ask for it.

*The price* is that full noun phrases and participles have two types. This is in the lexicon, and it is the usual type lifting, but I list each case, and do not have a general statement of which words can ask for a waiting verb.

**50. One theorem behind the others** (`python/one_theorem.py`). Three things were left to prove: that words do not mix across domains, that a waiting word is the 2 of every 2-1-3 with the rule in finding 49, and that the results hold when levels are skipped. They follow from one theorem, which also covers words with several arguments.

*Trees.* A derivation says for each argument of a word where it comes from. So it gives a tree, where the daughters of a word are the words that its arguments are built around, from the first to the last. T_j(w) is the j-th argument of w with all that is in it. A waiting word that is taken by another is a daughter without daughters. I assume that everything that a word takes or gives is complete, or is a word with a mark. This leaves out the phrases that lack something or ask for their functor, which are in finding 46.

> **Theorem.** An order can be heard with a given tree if and only if, for every word w and every j, all words between w and the last word of T_j(w) belong to T₁(w), …, T_j(w).

Nothing is said about arguments that come before w. For those that come after it, the condition says that nothing foreign comes in between.

*Proof, only if.* Suppose the last word of T_j(w) comes after w. The needs of w are opened one by one, and the j-th is met when T_j(w) is finished. A word x that is heard in the meantime lies above w in the stores: it is kept, or it opens needs on top of those of w, or it is part of something that does. When a need of w is met, nothing above it is left. So x has been used in what has met the needs of w so far, that is, in T₁(w), …, T_j(w).

*Proof, if.* Let the listener meet a need whenever this is possible, and keep what cannot be used yet. Call a word finished when it and everything below it in the tree has been heard. I show that this goes well.

1. *Unfinished words that have been heard are nested.* Let w be heard before v, both unfinished, and let T_j(w) be the first argument of w that is not finished. Its last word is still to come, so by the condition v is in T₁(w), …, T_j(w). It is not in one that is finished, so it is in T_j(w). So the needs lie on each other in the right order, and the last one belongs to the lowest unfinished word.
2. *What has just been finished is wanted, if its mother has been heard.* Let S be finished now, as an argument of w, which has been heard before. If an earlier argument of w were unfinished, its last word would come later than that of S, and S would lie between it and w. This is against the condition. So S is what w wants now. Unfinished words above w in the stores would be in S, by 1, so there are none.
3. *Nothing is left above the need when it is met.* Something kept that is newer than w has a last word between w and the last word of S. By the condition, this word is in S or an earlier argument of w. What was kept does not contain w, since w is unfinished, so it is part of one of these arguments, and has been used.
4. *If the mother has not been heard,* S is kept, which it can be, since it is complete. When w is heard, or comes to this argument, S is taken. ∎

**Corollary 1 (Universal 20, also with missing levels).** If each word takes one argument, and the lowest takes none, the tree is a chain. The condition then says that no higher word comes between w and a lower one, which is that there is no 2-1-3. It makes no difference which words of the hierarchy are there, as long as each can take what the next one gives. This holds for finding 46 too: its proofs are about the words that are there.

**Corollary 2 (waiting words).** Let every phrase be complete, let k be able to wait, and let k + 1 be able to ask for it. The orders are exactly those where k is the 2 of every 2-1-3.

*Proof.* There are two trees. If k asks for its own argument, the tree is the chain, and the orders are those without 2-1-3. If k + 1 takes k, then k has no daughters, and k + 1 has two: the chain of the words below it, and k. For every other word than k, the condition says that no higher word comes between it and a lower one, with one thing to add: if k comes after k + 1, no higher word comes between these two either. So no word but k is the 2 of a 2-1-3. Conversely, take an order where only k is, and where it is in one, k a c. If k + 1 came before k, then k + 1, a, c would be a 2-1-3 too, or c would be k + 1 itself. Both are excluded. So k comes before k + 1, there is nothing to add, and the order can be heard. ∎

The condition that what asks for a waiting word finds it there already (49) makes no difference here.

**Corollary 3 (domains).** Let the word at the top of a phrase give □A, and let no word ask for □A. Then the words of the phrase form an unbroken string, and no other word is among them.

*Proof.* No word asks for □A, so it can only be used by the rule Domain. This rule proves it from a string of words without anything that has been kept before it, and all of these words are used in it. ∎

So one needs a word that completes the domain, and nothing else. Within the domain, and around it, the theorem holds as before: a finished domain counts as one word.

*Tested* with random trees, also with several arguments, waiting words and nested domains: 440,000 orders. The condition was right each time.

*Medeiros's stack.* As the first paper describes it, words are put on a stack as they are heard, and leave it from the innermost to the outermost. In a chain, the needs do the same. A word opens a need when it is heard, and is finished when everything below it is. So the stack of needs is that stack, and the one have (45) is what has just left it. The two only differ outside chains, where a word has several arguments, or where there are domains.

*Scrambling.* The theorem lets a word with two arguments take them from what has been kept in any order. If the haves were a stack, there would be one condition more.

**51. What is new, compared with ordered linear logic and with Medeiros.** I have now read the relevant parts of Polakow's thesis (2001: chapters 2 and 4, section 10.8), and of Medeiros (2018).

*Ordered linear logic.* Leaving out the zone for hypotheses that can be used any number of times, its sequents are Δ ; Ω ⟹ C, as here: Δ has no order, and Ω does. Two of its rules are close to ours.

| Here | Polakow |
|---|---|
| Ask: A ⊸ C takes an A from what has been kept and the words that come next | the left rule for ordered implication to the right: A is proved from a part of Δ and the hypotheses right after the functor |
| Keep: what is complete goes from Ω to Δ | the left rule for ¡: ¡A goes from Ω to Δ |

So our arrow is his ordered implication, and *complete* is his ¡. Our types can be translated: a word that takes an A and gives a B wants A, and gives ¡B. But the translation derives too much.

> **Proposition.** With this translation, ordered linear logic derives all orders of Dem, Num, A and N.

*Proof.* The type of N is ¡N, so N goes to Δ, wherever it stands. The adjective wants an N, and takes it from Δ. It gives a ¡A, which goes to Δ as well, and so on. No order plays a role. ∎

The reason is that his left rules can be used anywhere in Ω. A phrase that is ¡ can be used on either side of where it stood. Here, the rules are only used on the first word of Ω. So what is kept can only be used by words that come later, and this is what excludes 2-1-3.

**What this system adds is time**: the words are used in the order in which they are heard. This is a condition on proofs, and it does not come from ordered linear logic. It is the only place where left and right differ.

It also shows in cut. In ordered linear logic, a phrase can only be cut in for something in Δ if it depends on nothing in Ω, since there would be no place to put it (section 2.7). Here, it can depend on words, as long as they are heard first (finding 48).

*Language in Polakow.* He has a small parser. The zone without order is used for the missing noun phrase in a relative clause. This is the use for A-bar movement that is left out here. He does not discuss base word orders in the parts that I have read.

*Medeiros.* His algorithm puts a word on the stack when it is heard, and takes the top one off when the next word is higher in the hierarchy, or when there are no more words. As in finding 50, this is our stack of needs, and the words leave it in the same order. There are three differences:

1. He compares the ranks of words. Here, a word leaves the stack when its need has been met, so the types do the work.
2. With 2-1-3, his algorithm comes to an end, but with the wrong order of interpretation. Here, there is no derivation.
3. His algorithm works within one extended projection. He says that "further mechanisms are required to embed one domain in another". The theorem in finding 50 covers words with several arguments, and domains inside domains.

He gets the 14 orders with less, and he was first. What is added here is the third point, waiting words, the phrases that are not complete, and Holmberg's Generalization. In the text, I have found nothing on head movement or verb second. He suggests that A-bar movement uses another kind of memory, so his division is the same as ours.

**52. The theorem with phrases that are not complete** (`python/one_theorem.py`). Finding 50 left out the phrases that lack something or ask for their functor. One more condition includes them:

> **Theorem.** An order can be derived with a given tree if and only if, for every word w and every j, (i) all words between w and the last word of T_j(w) belong to T₁(w), …, T_j(w), and (ii) if the j-th argument cannot wait, its last word comes after w.

What cannot wait is a functor without a mark. If a phrase asks for word i, word i is a daughter of that phrase, and cannot wait. The proof is that of finding 50. (ii) is necessary since such an argument cannot be kept, and it is used in the last step, where what has just been finished is kept if its mother has not been heard.

With this, the theorems of finding 46 follow from the same source: no grammar has 2-1-3; without complete phrases there is exactly one order; and Holmberg's Generalization. So does the proposition about weak pronouns in finding 49: an adverb between a verb and its object is foreign. The proofs are in the draft of the formal paper, `paper/formal.tex`.

*Tested* with random trees as before, now also with arguments that cannot wait, and for all grammars of finding 42 with up to five words.

*A correction to finding 49.* The type of weak pronouns was given as o there. It has to be one that lacks something, x ⊸ o, as it is in the program. If it were complete, \**Jeg har 'n ikke sett* would be derived.

**53. A first look at the first paper's data** (`python/first_look.py`). Clusters, Hungarian and clitics, tested with the condition of finding 52. The outline of the revised paper is in `paper/empirical_outline.md`.

- *Hungarian without units.* The lowest word asks for the verbs above it, one by one, as many as it likes. Every other verb asks for what is below it, and no phrase can wait. For four verbs with a prefix, and for four verbs without one, this gives exactly the three orders after negation or focus. If one thing can wait, and comes directly before the finite verb, we get exactly the neutral order and the seven orders with focus. The types were chosen with the data known. That what waits comes directly before the finite verb is stipulated.
- *Verbs with arguments.* The Dutch and German orders are derived, and V1 A1 V2 A2 too, if a verb asks for its own argument first. But A2 A1 V1 V2 is derived as well, because what is kept has no order. If it is a stack, and the verb asks for its own argument last, arguments that all precede the verbs are in the order of their verbs (two and three verbs), and the noun phrase orders are the same (up to five words). The main theorem does not cover that version.
- *Clitics.* A clitic asks for its verb, a weak pronoun is asked for by it, and the verb may wait. This derives 20 of the 27 varieties in `clitic_orders.py`, the same ones as in the first paper.
- *Universal 25* is still not derived. Nothing says that a language cannot have weak pronouns and noun phrases that ask for the verb.

*Not tested:* the Italian and French strings, Corsican *lu*, *me se*, Hungarian noun phrases and *utálni*, and the Norwegian conditions.

**54. Dutch and German clusters, with arguments that ask for the verb** (`python/dutch.py`). In finding 53, the arguments of verbs were complete. This cannot be right for Dutch and German, because a complete argument can also follow its verb. So suppose that they are of the kind that asks for the verb, as clitics are.

*One assumption is added,* and it is about words: a verb that takes a verb phrase can also take one that lacks something, and then lacks this itself. I call it *passing on*. It is a second type for the verb, V(L) ⊸ V(L + own argument), and not a rule. In HPSG, this is known as argument composition (Hinrichs and Nakazawa 1994, known through summaries). Clitics that climb need the same thing. Words that do not have it block climbing, such as *non* and *vouloir* in the first paper.

*Result.* For two and three verbs, each with an argument, the arguments come first and in the order of their verbs, and the verbs come in every order without 2-1-3. Each choice of types gives a single order:

| Verbs | Orders |
|---|---|
| Two | A1 A2 V1 V2, A1 A2 V2 V1 |
| Three | A1 A2 A3, and then 1-2-3, 1-3-2, 2-3-1, 3-1-2 or 3-2-1 |

*Why.* A phrase with the argument Ai asks for something that lacks Ai, and this is only finished with the last of the verbs. Nothing that is heard here can be kept, since no phrase is complete. So everything that is heard after Ai and before the last verb belongs to it, and what comes before Ai asks for more. It follows that A1 is first, then A2, and so on.

*3-1-2* does not need a complete phrase either. The verbs 1 and 2 go together, by passing on, and lack verb phrase 3, which asks for them. So verb 3 behaves as an argument here. This is close to the suggestion that verb 3 is an adjective or a noun in this order.

*The store.* There is no need to decide whether what is kept is a stack. Nothing is kept in these clusters, and the main theorem applies as it is.

*Languages differ in their words:*

- *Scrambling* in German: the cluster lacks its arguments in any order. Then A2 A1 is derived as well, and the arguments still precede the verbs. In Dutch, the order of arguments is reported to be fixed (Haider, through a search summary).
- *Verb projection raising* in West Flemish and Swiss German (Haegeman and van Riemsdijk 1986, known through its summary): a verb can also take a phrase that has some of its arguments. This gives A1 V1 A2 V2.
- *English:* the verb asks for its own argument first, and for the verb phrase after it. The arguments lack something. This gives V1 A1 V2 A2 (*saw John help Mary*). The other order that is derived for two verbs, V2 A2 V1 A1, needs a verb phrase that is complete.

*What it costs.* Without a limit on what a verb can pass on, there are infinitely many types. The first version had a similar problem with open arguments. And passing on must not be free: if *ikke* had it in Norwegian, and weak pronouns asked for what lacks them, \**Jeg har 'n ikke sett* would be derived. (Finding 75: it can be free, if pronouns ask for a phrase of level 0.)

*Not tested:* arguments of different kinds in one clause, verbs with two arguments, adverbs between the arguments, more than three verbs with arguments. The orders of verbs alone were tested for up to five verbs.

**55. Clitics climb by passing on** (`python/climbing.py`). The Italian and French strings of the first paper, with full types and the listener of finding 49.

*The types.* A clitic asks for a phrase that lacks it, (e ⊸ f) ⊸ f. Noun phrases lack something, and follow what asks for them. Auxiliaries, *voglio* and *vuole* have passing on (finding 54): beside i ⊸ f, they are (e ⊸ i) ⊸ (e ⊸ f), and so on. So *voglio vedere* lacks *lo*, and *lo* asks for it.

| In the first paper | Here |
|---|---|
| Blocking: *non* and *vouloir* do not pass on the argument of a clitic | They have one type less. With passing on, *non* gives \**lo voglio non vedere*, \**lo non vedo* and \**lo non ho visto*, and *veux* gives \**je le veux voir* |
| One host: the clitics of a verb are supplied together, by a finite verb or an infinitive that waits | In the types of the clitics: *me* asks for *lo* first, and the two ask for one phrase that lacks both. A clitic asks for a finite phrase, or in French an infinitive as well |
| *Je pas le vois* was derived | Not derived. *Pas* takes a finite verb only if it waits, so it follows |

*Result.* All 49 Italian and 33 French strings are right. The types were written with the strings known, so this is a fit. A stricter check is to look at every order of the words of each string. Only two orders are derived that are not on the list, *lo vedo più* and *vedere lo più*, and as far as I know both are good. The first paper derived many bad ones, such as \**je ai vu pas Marie*.

*One more restriction is needed for this.* A verb that waits (Italian infinitives, French imperatives, finite verbs before *più* and *pas*) must be taken **by the next word**. If it can be taken later, as in finding 49, we also get \**vedere voglio lo*, \**vedo lo più* and \**je vois le pas*. In the system, this means that nothing can be asked for while a word with a mark waits. The mark would then be less of a store than it was: a verb is only held until the next word.

*It does not fit finding 49 as it stands.* In the Norwegian lexicon there, the verb is taken after other things have been asked for, and with the restriction 19 of the 36 judgements are wrong instead of one. If adverbs, subjects and pronouns take the verb one by one, as *più* and *pas* do here, this may work out. *It does, see finding 56.* The same goes for *embrasse souvent Marie* in the formal paper, where the object takes the verb. Here, the adverb does.

*Not tested:* Corsican *lu*, *me se*, and noun phrases as datives.

**56. Norwegian, when the next word takes the verb** (`python/next_word.py`). Finding 55 needs a verb that waits to be taken by the next word. The Norwegian lexicon of finding 49 did not allow this. Here is one that does, for the same clauses: main clauses without fronted verbs or objects, and embedded clauses.

*The types.* After the finite verb, each word takes what is there, and gives it back with one thing less to be done:

| | Takes | Gives |
|---|---|---|
| Finite verb | | what lacks its subject and its objects, and has room for adverbs. It can ask or wait |
| Adverb of level 4 | something with room for level 4 | the same with room for what is below 4. It can only be taken (*held*) |
| Full noun phrase | a held verb that lacks it, or it is asked for | the rest, which can ask again |
| Weak pronoun | nothing. It is only asked for | |
| First nonfinite verb | the auxiliary, held or not | something that nothing can take |

The type of the noun phrase is the usual lifted type. That of the adverb is its ordinary type, l₅ ⊸ l₄, composed with what lacks an l₄. This is *passing on* again (finding 54), so the order of the adverbs comes from the same hierarchy in main and embedded clauses.

*Result.* All 36 judgements are right, compared to 35 before. The new one is *Hvorfor fortalte du det meg ikke?* (2b), with the two weak pronouns in the reverse order. For this, a finite verb can also want its weak objects in that order, and what it then gives is held until an adverb takes it. This is condition five of the first paper, now in the type of the verb, and it is still stipulated. For 18 sets of words, all orders were compared with those of finding 49. They are the same, except for this one order.

*Full objects before* ikke. *Jeg så Ola ikke* is fine as long as *ikke* is contrasted (Øystein Nilsen, 27 December 2026). The types derive it, as they should, and say nothing about the contrast.

*Judgements that came later.* After this was written, seven more judged clauses of this kind came in from the first paper, where they had been collected in the meantime: \**Hvorfor fortalte ikke du det meg*, *Jeg ga den henne ikke*, \**at jeg så Ola ikke*, \**at 'n jeg så*, \**Jeg har ikke gitt den henne*, \**Hvorfor fortalte du historien meg ikke* and \**Jeg ga boka ikke Ola*. All seven come out right without a change. The lexicon of finding 49 gets six.

*Why the core cases come out:*

- \**Jeg har 'n ikke sett*: the auxiliary does not lack an object, so there is nothing for *'n* to do. This is Holmberg's Generalization. It holds for full objects as well.
- \**Jeg så ikke 'n*: what *ikke* gives can only be taken, and *'n* does not take anything. *Så ikke Marit 'n* is fine, since *Marit* takes it and gives something that can ask again.
- *Jeg så ikke Ola*: *Ola* takes it.

*What is gained.* The two stipulations of finding 49 that were about the finite verb and about the rule Ask are gone. Clitics in Romance and object shift in Norwegian now work with the same rule: a verb that waits is taken by the next word. So waiting words do not need a store. What is kept for longer is always a complete phrase.

*What is stipulated instead.* What an adverb gives can only be taken, and what a nonfinite verb gives cannot be taken at all. In finding 49, the first of these followed, since a kept word cannot act. Here, the adverb has just been used, so what it gives could act if nothing were said.

*Not tested:* focus particles, particle phrases and fronted verbs. In Hungarian (finding 53), a verb in front was taken later. Whether that can be stated in this way is open.

**57. What the stricter rule does to the results** (`python/strict_waiting.py`). In findings 55 and 56, a word with a mark is taken by the next word. This checks theorem 1, the main theorem, the corollary on waiting words, and cut with this rule. The main theorem needs a new condition, and the other two do not survive as they stand. But there is a way out, which is to do without the mark.

*The rule.* F♠ is not kept. Act is as before. Instead of Keep for marked words, there is

> Take: Δ ; [F♠] F♠ ⊸ C, Ω ⊢ B from Δ ; [C] Ω ⊢ B

and what wants an F♠ cannot ask for it.

*Theorem 1* is not affected. Take is one step in a sequent and the same step for the listener, and the store only has complete phrases.

*The main theorem* gets a third condition:

> (iii) If A_j is marked, then j = 1, and the last word of T₁(w) comes directly before w.

*Proof.* Necessary: F♠ is in use when the last word of T_j(w) has been heard, and only Take can use it as an F♠. Then w is the next word, and F♠ is its first argument. Sufficient: in the proof of finding 50, a marked phrase whose mother has not been heard was kept. By (iii), the mother is the next word, so Take applies, and w goes on with its second argument. The other steps are about what is asked for or kept, and are the same. ∎ *Tested* on random trees, also with marked phrases of several words: about 700,000 orders with one seed and 1,600,000 with another, right each time.

*The corollary on waiting words fails.* There, word k is taken by phrase k + 1. If k has to come directly before k + 1, nothing is gained: the orders are just those without 2-1-3 (counted for up to five words). V X O, with the object taking the verb, is lost.

*Cut fails,* but only in one place. Let w = F♠ ⊸ C, and take the string x ⊸ w, x. It has the type of w, but it cannot stand after F♠, since its first word does not take F♠. In a test with random types, a word was replaced by such a string. If the word takes a marked functor, the result was never derived (8,766 cases). If not, it always was (81,402 cases).

*Without the mark.* Under the stricter rule, F♠ does one of two things: it acts as F, or the next word takes it and gives C. The second can be said with a type. Let v be an atom that no word gives, let the verb be (v ⊸ C) ⊸ C beside F, and let what takes it be v ⊸ C. So the verb does not wait at all. It asks for the word that takes it, which is a phrase that lacks a verb. This is the usual lifted type, and clitics already have it (55).

> **Proposition.** Everything that is derived with Take is derived with the lifted types. The reverse holds if v ⊸ C is only the type of single words.

*Proof.* v ⊸ C cannot ask, since nothing gives v, and it cannot be kept, since it is a functor. So it has to be given when it is wanted. If the next word is v ⊸ C, it fits at once and gives C, as with Take. If no word gives v ⊸ C after it has asked for something, there is no other way. ∎

The mark, Act, Take and the exception in Keep can then all go. The rules are those for complete phrases and functors, and domains. Hence theorem 1, the main theorem with (i) and (ii), and cut hold with the proofs that we have, and without a case for waiting words. The string that was a problem for cut is now fine.

*Tested on the lexicons.* Replacing every mark in this way:

| | Compared with the marks |
|---|---|
| Italian (55) | the same for every order of the words of every string (378 orders) |
| French (55) | the same (678 orders) |
| Norwegian (56) | all 37 judgements are right |

*The corollary comes back, but not quite.* Let k ask for a phrase i that lacks it, for any i < k. Then all orders where k is the 2 of every 2-1-3 are derived (checked up to seven words). From five words on there can be a few more, such as 3 5 1 4 2 with k = 4. In these, k is the 2 or the 3 of every 2-1-3. The reason is that the parts of the phrase that lacks k are complete, and can come before k. There are 4 such orders for five words (k = 4, 60 instead of 56), and 10 and 35 for six (k = 4 and 5). I have no proof of the general statement.

*What this would cost.* (1) The section on words that can wait has to be rewritten, and the statement of the corollary changes. (2) The verb needs a type for each phrase that can take it. This looks less like head movement, and more like a verb that wants its adverb. (3) Hungarian verbs in front, which are taken later (53), have not been tried.

**58. Verbs that ask for a phrase that lacks them** (`python/strict_waiting.py`). This is the version without the spade in the formal paper. In finding 57, the parts of the phrase that lacks the verb were complete. This has a consequence that I had missed: *O X1 V X2* is derived, since O can be kept until X2 asks for it. That is against Holmberg's Generalization. It is avoided if what lacks a verb is always a functor, which it is if its type says so.

*The types.* l_j is the type of phrase j, and v is an atom that no word gives. Beside their usual types, the words have these:

| Word | Type |
|---|---|
| k, the verb | (v ⊸ l_i) ⊸ l_i, for each i < k |
| i < k | (v ⊸ l_(i+1)) ⊸ (v ⊸ l_i). This is l_(i+1) ⊸ l_i with passing on (54) |
| k + 1 | gives v ⊸ l_k |

> **Corollary.** Let every phrase be complete otherwise. The orders are those without 2-1-3, and those where (a) k is the 2 of every 2-1-3, and (b) if i is the highest 1 of one, then i, …, k − 1 and k + 1 come in this order.

The proof is in `paper/formal.tex`. It uses the main theorem with (i) and (ii). *Checked* for up to seven words with the condition, and up to five with a search for derivations. So the longer orders in finding 57, where k is the 3 of a 2-1-3, are gone.

*Compared to the spade.* The orders are a part of those of finding 50. What is missing is where the words between k and its complement are not in the order of the hierarchy, or come after the complement, such as 3 1 4 2 with k = 3. With four words, there are 18 orders for k = 2, as before, and 17 for k = 3, compared to 18. The lexicons of 55 and 56 have more types than this, and are not affected.

*Holmberg's Generalization.* With the verb and the object at the bottom, no order of up to seven words has the object before an adverb and the adverb before the verb. If the phrase without the verb is complete, there are 2 such orders with four words. Weak pronouns do not have the type v ⊸ l_k, so \**Jeg så ikke 'n* is out as before.

*What is gained.* Nothing waits that can act, without exceptions. There is one rule and one kind of type less. The equivalence, the main theorem and cut hold without a case for waiting words.

**59. Hungarian without words that wait** (`python/fronted_verbs.py`). Finding 53 let one thing wait in front of the finite verb. Here, nothing waits. What is in front asks for a finite phrase that lacks it, (v ⊸ l₁) ⊸ l₁, as in finding 58, and v can also stand for a missing phrase. The words in between pass on what is missing.

*What can be in front:* the lowest word (a prefix or a verb), what it has made with the verbs above it, or, in a focused clause, one other verb.

*Result.* The orders are exactly those of the first paper: after negation or focus, neutral, and with focus in front, for two to four verbs, with and without a prefix (18 sets of words). For four verbs and a prefix, these are the orders of Koopman and Szabolcsi (2000). Clauses with a verb like *utálni* 'hate' come out as in the first paper as well, if such a verb does not pass on and is not taken by the lowest word. Finding 53 had not tested those.

*What is gained.* In finding 53, it was stipulated that what waits comes directly before the finite verb. Now it follows. What is in front asks for a phrase that begins with the finite verb, since no phrase can wait.

*What is still stipulated.* Something has to be in front in neutral clauses and in clauses with focus in front. In a neutral clause, it is the lowest word. The lowest word does not take the finite verb. A prefix cannot make up a phrase without its verb, which excludes \*41235. The types were written with the data known.

*Not tested:* noun phrases.

**60. The gaps in the empirical paper** (`python/gaps.py`). What had not been tested without words that wait. All types were written with the data known, so these are fits and not tests.

*Other clitic varieties.* All 27 are derived. The types are those of findings 55 and 58: a clitic asks for a phrase that lacks it, a verb in front asks for a phrase that lacks the verb, and a weak pronoun is asked for. A verb wants its two pronouns in one order in every context.

- *20 varieties,* the same as before. The verb is first or last, and clitics keep their order. The reversed order after the verb needs weak pronouns in French, Greek, Occitan and the Auvergne.
- *Corsican* lu *(four varieties, 39 patterns):* the dative can ask for *lu*, and the two then ask for one phrase that lacks both. The first paper needed a pair for this, and an inference that nothing else used. Now it is one more type for the dative. It is the dative that has it, so what *l-* does is to be a kind of argument that the dative wants. In Sartè, *nn u* is counted as a form of *lu*, following Savoia and Manzini.
- Me se *(nine patterns, five languages):* *se* takes a phrase and gives one. Before the verb it may, must or cannot pass on the dative. After the verb it does not, and this is now stipulated. In the first paper it followed from two other conditions.
- *An order that is always possible* is one clitic before the verb and the other after it. It is reported for Franco-Provençal. Elsewhere, the words must lack a type.

*Clusters.* A verb with two arguments gives A1 B2 A2, and then the verbs in every order without 2-1-3 (two and three verbs). An adverb above the cluster can be anywhere among the arguments, but not between the verbs, if it passes on what the phrase lacks. It cannot be last, provided that the clause lacks something too. If a clause could be kept, the adverb could also follow the verbs. An adverb that belongs to verb 2 comes after A1.

*Hungarian.* An object that lacks something is passed on, and follows the whole cluster, in all three clause types. It is not derived inside the cluster (\**szét szedni a rádiót akarni*). *A szobában* asks for its own verb, but not for the verbs above it, so \**a szobában maradni akarni* is out after negation. The first paper did not derive this, but it is stated in the type. A subject can stand between the infinitives in 1-2-3-5-4, and not inside 5-4-3. The first paper had only the second half.

*Norwegian.* All 49 judgements without fronted objects, fronted verbs or gaps are right, 12 of them with a focus particle or a particle phrase. A focus particle can take the clause that begins with the finite verb. The five conditions of the first paper:

| Condition | Now |
|---|---|
| 1. A verb phrase is lifted to take adverbs | Not needed. No phrase can wait, since each lacks something |
| 2. A finite main verb does not follow an adverb, unless that is a focus particle | In the types: only a focus particle takes the clause that begins with the finite verb |
| 3. No object after a verb with its particle phrase | In the type of the verb, which wants the object first |
| 4. A fronted verb leaves no full object behind | Not covered. It goes with topics |
| 5. Two weak pronouns in the reverse order need an adverb after them | Still in the type of the verb |

*Not derived:* Universal 25. *Not tested:* Hungarian infinitives with their own focus or negation, and clusters of more than three verbs with arguments.

**61. The Final-over-Final Condition** (`final_over_final` in `python/gaps.py`). It says that a head-final phrase does not contain a head-initial one, as in \*V O Aux (Holmberg 2000; Biberauer, Holmberg and Roberts).

*It does not follow from the ban on 2-1-3.* With Aux above V, V O Aux ends in a word that is higher than V. So it cannot be a 2-1-3, whether the object is below the verb (2-3-1), between the two (3-2-1), or above the auxiliary (3-1-2).

*What gives it,* for three words, are two assumptions about types: no phrase is complete, and a verb that asks for what is below it cannot then ask for what is above it. This leaves 1-2-3, 1-3-2, 3-1-2 and 3-2-1. It is not general. With four words, 4-2-3-1 is still derived.

*For it:* all the Hungarian orders of finding 59 obey it. Only the lowest word asks for the verbs above it there, and this is the same restriction.

*Against it:* *is go swim* is 2-3-1 in about 128 Dutch dialects (SAND). Final particles, as in Mandarin, can follow V O. In noun phrases, 2-3-1 is common (A N Num), and there phrases are complete.

*V Aux O* is a 2-1-3 if the object is below the verb. In the literature on the condition it is listed as possible. It can be derived if the object is above the verb.

So this is a tendency in the types of verbs, and not a theorem.

*What the literature says.* Read: the relevant parts of Biberauer (2018) and of Etxepare and Haddican (2017), both in Bailey and Sheehan's *Order and structure in syntax I*, and an abstract by Biberauer (Göttingen, 2018). Known through them: Holmberg (2000), Biberauer, Holmberg and Roberts (2014), Sheehan et al. (2017), Biberauer (2013, 2017).

- *The condition* holds within one extended projection. Head-initial noun phrases and prepositional phrases before a final verb are fine, and so are fronted verb phrases, as in Sardinian. With our types, this is also where the restriction has to stop: a determiner takes its noun and can then ask for the verb.
- *The data:* Finnish and Basque have Aux V O, Aux O V and O V Aux, but not V O Aux. In German, \*gesprochen mit ihr hat* is bad and *gesprochen hat mit ihr* is good. The second is a 2-1-3 if *mit ihr* is below the verb. The same goes for Old English V Aux O.
- *2-3-1 clusters* are counted as potential counterexamples by Biberauer as well, from Swiss German, West Flemish and Afrikaans, together with final particles and circumpositions. She argues that the final element is not in the same projection, or that the structure is another one. For the clusters, this is in Biberauer (2013), which has not been read.
- *Cecchetto (2013),* as reported there: a selecting head that follows, and is not adjacent to the head it selects, is hard to parse. This is close to our listener, where a V O that comes before Aux has to be kept, or has to ask for it.
- *The Dutch cluster:* the atlas example is *dat iedereen gaan zwemmen is* 'that everybody has gone swimming' (2-3-1), found in Belgium. This and the location are from search summaries. The atlas pages could not be opened.
- *2-1-3 clusters* are rare but attested, according to Zwart (2018, in the same volume), who gives Luxemburgish *geleiert hues schwätzen* (learned have speak) from Bruch (1973). So Salzmann's Swiss German is not the only problem for the ban on 2-1-3. In all of Zwart's cases, verb 1 is a temporal auxiliary, and verb 2 is a participle.

*Ways out for the exceptions.* These languages would have to be looked at one by one, so the paper only mentions this in footnotes.

- *2-3-1.* Verb 3 may cliticize to verb 2, so that the cluster has two parts (mentioned by Salzmann 2012). Or *gaan zwemmen* is a complex adjectival participle, and *is* is a copula (Barbiers, Bennis and Dros-Hendriks 2018, see finding 89). It could then be complete and stand on either side of *is*. Biberauer's own analysis is in a talk from 2013 that was not found.
- *2-1-3.* The participle may ask for a phrase that lacks it, like a finite verb. Corollary 6 already allows this for word 2, and the object still comes first, as in *hollänesch geleiert hues schwätzen*. Or the participle and the auxiliary are a domain, and count as one word that takes verb 3. This is close to Zwart, for whom the periphrastic past is one unit in syntax. It does not help to make verb 3 a domain, since it is still below verb 2. Why verb 2 is a participle is not explained. Extraposition of verb 3 is what Salzmann (2019) argues against (abstract only).

**62. Each other** (`python/reciprocals.py`). A first test of whether binding has the same domains as word order (left open in findings 24 and 25). It builds on Dotlačil and Nilsen (2008, 2009) and Dotlačil (2010, ch. 4).

*What they argue.* *Each other* is a quantifier that takes a relation and gives a property. It has no free variable, so its antecedent has to be an argument of that relation. *The others* has free variables, and can have its antecedent anywhere. When *each other* seems to have a distant antecedent, as in *Burt and Clara think they are taller than each other*, it is still local, and the reading comes from cumulation with the attitude verb.

*The type.* A quantifier over relations is (o ⊸ (s ⊸ t)) ⊸ (s ⊸ t). This is what we already have for Dutch arguments and Romance clitics, (o ⊸ X) ⊸ X, a word that asks for a phrase that lacks it. All that is special about *each other* is that X must itself lack an argument, which is the antecedent, and that this one is plural.

*It can follow the verb.* The verb then asks for what would ask for it, ((o ⊸ X) ⊸ X) ⊸ X. So *each other* has the same type in English and Dutch, and the verb makes the difference. The object in *så ikke Ola* works in the same way.

*What follows from the type.* The antecedent is lacking when *each other* is used, so it is higher. This excludes \*He likes each other* and \*Each other like them*. In *They promised me to help each other* and *I recommended them to ignore each other*, the antecedent is the lacking subject of the infinitive, and in \*I threatened them to kiss each other*, this is singular.

*Infinitives.* Dotlačil (2010, p. 204f.) needs a non-local antecedent for *Morris and Hilary wanted to kiss each other*, on the reading where each wanted to kiss the other, and finds it unsatisfying to have one account for finite clauses and another for infinitives. Here, *want* can pass on that the object is lacking, as *voglio* does in *lo voglio vedere*. The relation is then *want to kiss*. If it does not pass this on, we get the other reading, where each wants them to kiss each other. So the ambiguity is the one between climbing and not climbing.

*Finite clauses.* Nothing is passed out of them if a finished domain has to be complete, so that □ is only put on atoms. This would be a small addition to the calculus. Without it, a □(o ⊸ c) could be passed on. It is a stipulation, but one that would cover clusters, clitics and reciprocals at once. The cumulative reading of *think* is not affected, since it does not involve the type of *each other*. *The others* has a variable, which types do not see, so it is not restricted either.

*Stipulated:* that *recommend* does not pass on, which excludes \*Morris and Hilary recommended me to ignore each other*. Dotlačil appeals to intervention by the object here.

*A problem: reciprocals as subjects.* We said that German verbs can lack their arguments in different orders, in order to get scrambling. If a verb can lack its subject first, then *them each other like* is derived, with *each other* as the subject and the object as its antecedent. Either *each other* cannot be nominative, or scrambling needs another description.

*Norwegian: across an object.* In Hellan's *Jon ba meg snakke om seg* (Jon asked me to talk about himself), *seg* has its antecedent across an object, and Øystein Nilsen agrees with this judgement. If *seg* is like *each other*, *ba* passes on, and *hverandre* should be possible in the same place. The type is the one that *want* has, with an object added. But the judgements on *hverandre* are not clear. Øystein thinks that it can refer to *de* in *De ba meg snakke om hverandre* (they asked me to talk about each other), but is not certain, and finds *De anbefalte meg å snakke om hverandre* (with *recommended*) weird. This goes in the same direction as the English example with *recommend*, but the judgements are too uncertain to build on. If *hverandre* is possible, an object in between does not block it as such, and what matters is whether the verb passes on. If it is not, *seg* and *hverandre* are of different kinds, or passing on depends on what is passed on, as with *me se*.

*The next cases: noun phrases.* In *They saw pictures of each other*, the antecedent is outside the noun phrase. If every noun phrase is a finished domain, and nothing is passed out of a finished domain, this is excluded, which is wrong. With a possessor, as in *They saw John's pictures of each other*, it is usually taken to be bad. So it may be the possessor, or the determiner, that finishes the domain, and not the noun phrase as such. *They read each other's books* is of the same kind. See finding 63.

*Predictions, not checked:*

1. In Dutch, *omdat ze elkaar willen kussen* should only have the reading where each wants to kiss the other, since *elkaar* comes before *willen*. With *elkaar* after *willen*, as in the varieties that allow this in embedded clauses, the other reading should be the one we get.
2. French *vouloir* does not let clitics climb. If this is because it does not pass on at all, *l'un l'autre* below it should lack the reading where each wants to kiss the other.

*Read:* both papers (the first of them not in full), and sections 4.6 and 4.7 of the dissertation. Hellan's example is from a search extract of his HPSG paper on Norwegian reflexives. The sentences with *think*, *want* (each wants to kiss the other), *recommend me* and *threaten* are judged in these works. The rest are ordinary English judgements that have not been taken from a source, and so is the second reading of *want*.

**63. Each other in noun phrases** (`python/reciprocals.py`). The same test for noun phrases, with these sentences:

| | Antecedent | Source |
|---|---|---|
| *They saw (the) pictures of each other* | *they* | Chomsky (1973), without *the* |
| \*They saw John's pictures of each other* | none | Chomsky (1973) |
| *I saw their pictures of each other* | *their* | ordinary judgement |
| *They read each other's books* | *they* | Chomsky (1981) |

*The types.* A relational noun such as *picture* first lacks its object, and then its possessor, o ⊸ (p ⊸ d). *Of* adds nothing, as in Barker (2008). A possessor asks for a phrase that lacks it, (p ⊸ d) ⊸ d. This is the type that subjects have, so a possessor is the subject of its noun phrase in a literal sense.

*With a possessor.* *Each other* then finds a phrase that lacks a possessor, and this is its antecedent. It works as in *they like each other*, and John is excluded because he is singular.

*Without a possessor.* There is no antecedent in the noun phrase. The noun passes on that the object is lacking, from (o ⊸ Z) ⊸ Z to (d ⊸ Z) ⊸ Z, and so does *the*. The relation is *see (the) pictures of*. This is what *want* does in finding 62. The same type would give *every city* scope out of *one person from every city*, so it is not there for the sake of *each other* only.

*What the possessor does.* \*They saw John's pictures of each other* is excluded if possessors do not pass on. Nothing has to be said in order to get this. Since there is no hypothetical reasoning, a word passes something on only if it has a type for it, and it is *want*, *the* and *picture* that need an extra type. But it is not derived either, since a possessor could be given such a type, and the sentence would then be fine. So what has to be stated is this:

> A word that asks for a phrase that lacks it does not pass on what else that phrase lacks.

*Correction:* as a general statement, this is too strong. In Norwegian, *seg selv* and *seg* can have their antecedent across a possessor or a subject in some cases (finding 64). At most, it is what happens by default.

This is close to Chomsky's Specified Subject Condition, and to his complete functional complex: once the possessor is there, everything that the noun can lack has been found. The gain is that the domain does not have to be defined. It ends where the subject is.

*Finite clauses again.* If the statement holds of subjects as well, it excludes \*They think that I like each other* even when *that* passes on. So for this sentence, we do not need the stipulation in finding 62 that □ is only put on atoms. The two stipulations differ when *each other* is inside the subject, since nothing then comes between:

- *They expected that pictures of each other would be on sale* was taken to be good by Chomsky (1980). It is derived if *that* passes on, and not if finite clauses are closed.
- \*They think that each other are clever* would have to be excluded in another way, since the possessive *each other's* has a type of the same form. English has a genitive of *each other*, but no nominative. This is where Chomsky (1980) had his Nominative Island Condition.

For word order, the first stipulation may still be needed. A clitic that climbs out of a finite clause without an overt subject would not cross anything that asks for a phrase that lacks it.

*Two kinds of word?* The statement concerns subjects and possessors. The object in *recommend me to* is an ordinary atom that the verb asks for, and is not covered. This fits with the fact that *seg* can cross it in *Jon ba meg snakke om seg*, but it means that *recommend* is still stipulated. Dutch arguments and Romance clitics have the same form of type as subjects. Whether they pass on when there are several of them has not been checked.

*Definiteness.* An alternative is that definite noun phrases are closed. According to Barker (2008), a possessed noun phrase is definite if its possessor is. The two accounts come apart in *They saw a photographer's pictures of each other*, which is bad if it is the possessor that matters, and in *They saw the pictures of each other*, which is good. The first has not been judged by anyone here.

*A possessor that is not expressed.* A relational noun can also have an argument that is understood, and this can be bound, as in *Every soldier faced an enemy* (Partee, cited by Barker). If *pictures* in *pictures of each other* had such a possessor, that would be the antecedent, and *They saw pictures of each other* would be local, in the way that Dotlačil and Nilsen treat *think*. But *I saw pictures of each other* is then derived as well, with the pictures made or owned by some group. If this is as bad as \*Pictures of each other are on sale* is on Chomsky's account, an understood possessor cannot be used so freely. The two analyses could be combined, with the understood possessor for the cases inside a finite clause.

*Not settled.* Experiments by Runner and others found that reflexives in noun phrases with a possessor can have an antecedent outside of it. This is about *himself* and not *each other*, but the judgement behind the statement above may be less clear than it has been taken to be.

*Read:* Barker (2008), a draft of *Possessives and relational nouns*, most of it. Chomsky's examples and conditions, slightly adapted here, are from Lasnik's course handout on binding theory 1973–1986 (2020). The experiments are only known from search extracts.

**64. Seg and seg selv** (`python/reflexives.py`). Whether the type of *each other* also does for Norwegian reflexives, which come in one word for local and one for more distant antecedents.

*What is reported.*

| | *seg selv* | *seg* | Source |
|---|---|---|---|
| *Jon omtaler* _ | yes | no | Hellan (2005) |
| *Jon vasker* _ | not discussed here | yes | Hellan (2005) |
| *Jon ba meg snakke om* _ | no | *Jon* | Hellan (2005) |
| *Per hørte at noen snakka om* _ | *noen* | *Per*, somewhat degraded | Stausland Johnsen (2008), for Askim |
| *Per sa at noen snakka om* _ | not given | not *Per* | the same |
| *Jon leste noen omtaler av* _ | *Jon* | *Jon* | Lødrup (2008), against Hellan (1988) for *seg selv* |
| *NN svarte på MMs beskyldninger mot* _ | *NN* | not given | Lødrup (2008), from a text |

*The type.* Both words can have the type (x ⊸ (s ⊸ t)) ⊸ (s ⊸ t), where s has to be third person. The antecedent is then always a subject or a possessor. But if x is the same for both, *Jon omtaler seg* and *Jon ba meg snakke om seg selv* are derived. A type does not show whether what is lacking has been passed on, so *seg selv* cannot tell its own clause from a higher one.

*Two things to lack.* All of the cases come out right if *seg selv* asks for a phrase that lacks o, and *seg* for one that lacks w, and if what is passed on to a higher clause is a w. Verbs such as *vaske* and prepositions such as *rundt* lack a w to begin with. For *seg*, it is then the lexicon that says where a w comes from, and passing on is one source of it. This describes the difference and does not explain it. A noun can pass on an o as it is, or as a w, which gives both words in *omtaler av*. Lødrup finds no systematic difference between them there.

*Restructuring.* The most interesting result here is not ours. Stausland Johnsen argues that *seg* gets out of the clauses that allow restructuring, those that have no tense of their own. In Askim, they are under *se*, *høre* and *kjenne*, and more marginally *la*, *få*, *lære* and *tvinge*, but not under *be*, *beordre*, *anbefale* and *oppfordre*. He compares this to clitic climbing. That is the correlation that we expect if it is the same words that pass on in clusters, clitic climbing and binding (findings 55 and 62). It also gives a possible reason why *recommend* does not pass on, which was stipulated in finding 62: its infinitive has a tense of its own.

*Variation.* The judgements differ on *be*: Hellan's *Jon ba meg snakke om seg* is good, and Øystein Nilsen agrees, while similar sentences with *be* are bad in Askim. Here, this has to be a difference in what *be* can pass on, and not in *seg*.

*Finding 63 has to be weakened.* It said that a word that asks for a phrase that lacks it does not pass on what else that phrase lacks. There are two kinds of counterexample:

- *NN svarte på MMs beskyldninger mot seg selv*, where the antecedent is outside the possessor. Lødrup says that a noun phrase with a possessor need not be a domain, and one without a possessor can be one.
- *Per hørte at noen snakka om seg*, across a subject. This is easier with *noen*, *ingen* and *andre* than with other subjects.

So this is again a matter of which words have a type for passing on. The first possibility left open in finding 63, that a possessor could have such a type, is realized in Norwegian, at least for some nouns. If *noen* has it and definite subjects do not, there is something in common with the question about *a photographer's pictures of each other*.

*Not covered:*

- *Vi fortalte Jon om ham selv*, with an object as the antecedent. *Ham selv* would need a type where the lacking argument is an object, and the word order is then a problem, since *Jon* comes first.
- Pronouns. That *\*Jon omtaler ham* is bad does not follow, since a pronoun has a variable that types do not see. Hellan describes this as an effect of competition with the reflexive, which is outside the grammar here.
- In Askim, *seg* has to be in a prepositional phrase in order to be bound from outside a finite clause (\**Per hørte at noen erta seg*). This would follow if only prepositions could pass on, but it is not in the program.
- *Sin*, which is often taken to pattern with *seg*, but not always (Strahan 2003, cited by Stausland Johnsen).

*Predictions, not checked:*

1. In *Jon ba ham snakke om seg*, the antecedent is *Jon*, and with *seg selv*, it is *ham*.
2. Whoever accepts *Jon ba meg snakke om seg* should accept other effects of passing on with *be*, if there are any in Norwegian.

*Read:* Hellan (2005), *Implementing Norwegian reflexives in an HPSG grammar*, section 2 and the start of 3; Lødrup (2008), *Local binding without coargumenthood*; Stausland Johnsen (2008), *Tense and binding in perception verb complements*, sections 1–3, 5.2.4–5.2.5, 7 and 8. Hellan (1988) only through these. The Askim judgements are those of the author and his family.

**65. Reflexivity and restructuring** (`python/reflexives.py`). Two questions after finding 64: how this compares to Reinhart and Reuland (1993), and whether the words that let *seg* out are the ones with other restructuring effects.

*Reinhart and Reuland.* For them, binding theory is about predicates and not about anaphors. *Self* makes a predicate reflexive, and *zich* or *seg* does not. A predicate with two coindexed arguments has to be marked as reflexive (Condition B), either by *self* or in the lexicon, as with *wash*, and a predicate that is marked as reflexive has to be reflexive (Condition A).

*What is the same.* Our type for *seg selv*, (o ⊸ (s ⊸ t)) ⊸ (s ⊸ t), takes a relation and gives a property. They mention this alternative in a footnote, with reference to Keenan (1987), and set it aside, since arguments that only get case also count for Condition A. Reuland (2018) describes *self* as an operator on predicates.

*What they add.* Finding 64 stipulated that there are two things to lack, o and w. Their distinction says what these are:

- o is what a verb lacks as an argument of its own. This is where *seg selv* belongs.
- w is what is lacking in any other way: when it has been passed on, or when a preposition such as *rundt* or *bak* has a relation of its own. Then no verb has the same argument twice, and Condition B has nothing to say.
- Verbs such as *vaske* are marked in the lexicon. This remains a list, for them as well as for us.

This makes the two sorts less arbitrary. They are still stipulated in the types, and we do not derive Condition B.

*Complex predicates.* For *Max heard himself criticize Lucie*, they let the lower verb raise to the higher one, overtly in Dutch and covertly in English, and this makes a complex predicate that counts for binding. That is what passing on does here, without movement. *\*Jon hørte seg*, but *Jon hørte seg bli omtalt*, with *seg selv* possible in both, is derived if the object of *høre* with a clause can be an o, since it gets its case there, or a w, since it is not an argument in the meaning.

*Where we differ.*

- A noun phrase with a possessor is a syntactic predicate for them, which excludes *your picture of herself*. But they doubt the judgement themselves, and report that speakers do not agree on it. If noun phrases never have subjects, as in Williams (1985), there is no contrast to explain. This fits Lødrup's example with *MMs beskyldninger*, and it is one more reason not to build on finding 63.
- *Seg* has to move to tense for them, so tense closes the domain. For us, it is a matter of which words pass on. Askim, where *seg* gets out of a finite clause under *høre*, favours the second, unless such clauses have no tense, which is what Stausland Johnsen argues.
- \**Jon omtaler ham* violates Condition B and their Chain Condition. We have nothing on this.
- They leave reciprocals open. In a footnote, they give *John and Mary's houses appealed to each other's taste*, where the antecedent is inside the subject. The type of *each other* in finding 62 does not allow that. So either there is another use of *each other*, or it is wrong that it has no variable.

*A chain of verbs.* In Hellan's (1988) *Jon bad oss forsøke å få deg til å snakke pent om seg*, there are three verbs above *snakke*. It is derived only if *bad*, *forsøke* and *få* all pass on. If one of them does not, there is no antecedent at all. This is what we expect from clitic climbing as well, and it gives a way to test verbs with subject control, where *seg* is otherwise uninformative.

*Do the verbs match?* What the sources say:

| | *seg* gets out (Askim) | Other effects |
|---|---|---|
| *se*, *høre* | yes | participle copied in Askim: *Jeg har hørt deg syngi før*. Not in Jämtland |
| *la*, *få*, *lære*, *tvinge* | marginal | none found in what was read |
| *forsøke* | only inside the chain above | copying, long passive (Lødrup) |
| *gidde* | not given | copying in Askim |
| *forvente* | not given | no copying in Askim |
| *anbefale*, *be* | no | passive with participle: *Boken ble anbefalt oversatt*, *Bilen bes flyttet* |
| *beordre*, *oppfordre* | no | none found |

*What this shows.* Perception verbs match in Askim, and *beordre* and *oppfordre* do not contradict it. *Anbefale* and *be* look like counterexamples, but Engdahl (2022) keeps this passive apart from the long passive, and gives reasons not to see it as a complex predicate, following Ørsnes (2006). For most verbs, only one of the two columns has been filled in, so the correlation is not established. Lødrup's verbs mostly have subject control, and Stausland Johnsen's do not, which is why the two lists hardly meet. Note also that the judgements in the first column are from one family.

*A test that would decide.* Put the verbs with subject control under one that lets *seg* out for the speaker, as in *Jon ba oss forsøke å snakke om seg*, and compare *forsøke*, *unngå* and *slutte*, which have long passives or copying, to *forvente* and others that have neither. If it is the same words that pass on, *seg* should be worse with the second group. (Finding 72 makes this test weaker: across languages, long passives and clitic climbing do not go together.)

*Read:* Reinhart and Reuland (1993), sections 1, 2.2, 4, 5.4, 7.1 and parts of 3, 5 and 6; Reuland (2018), *Reflexives and reflexivity*, in part; Lødrup (2022), *The grammatical realization of the long passive in Norwegian*, sections 1 and 2; Engdahl (2022), sections 1 and 2 in part; the second appendix in Stausland Johnsen (2008). Hellan's long example is from Reuland (2018).

**66. Pronouns** (`python/antecedents.py`). Why \**Jon omtaler ham* is bad when *ham* is Jon, and why *Jon ba meg snakke om ham* is fine.

*Correction:* The statement below makes a wrong prediction for Dutch, and finding 67 replaces it with something local.

*A pronoun is not something that is lacking.* It can have its antecedent across anything, as in *Jon sa at jeg omtalte ham*, and it need not have one in the sentence. If the link to the antecedent were passed on by words, it would be restricted in the way that *seg* is. So what a pronoun refers to is a variable, which types do not see. The difference between *seg* and *ham* is then the one that Dotlačil and Nilsen have between *each other* and *the others* (finding 62).

*It follows that types do not exclude* \**Jon omtaler ham*. Something has to be added. The usual idea is competition: a pronoun is not used where a reflexive could have been. But simple competition is wrong for Norwegian, since Hellan (2005) has both *seg* and *ham* in *Jon ba meg snakke om* _, with Jon as the antecedent.

*What works:*

> A pronoun cannot have an antecedent that a reflexive in its place would have without anything being passed on.

| | *seg selv* | *seg* | Pronoun, derived | Reported |
|---|---|---|---|---|
| *Jon omtaler* _ | Jon | – | – | – |
| *Jon vasker* _ | Jon | Jon | – | – |
| *Per så en slange bak* _ | – | Per | – | – |
| *Jon ba Per snakke om* _ | Per | Jon | Jon | Jon |
| *Jon sa at Per snakket om* _ | Per | – | Jon | Jon |
| *Jon leste noen omtaler av* _ | Jon | Jon | Jon | Jon, to some extent |
| *Jon leser boken* _ | | *sin* | not *hans* | not *hans* |

So pronouns and reflexives overlap exactly where something is passed on. *Sin* is of interest here. In finding 63, *each other's* does itself what a noun does when it passes on, and *sin* is of the same kind. No other word passes anything on, and so *hans* is bad.

*Languages without a word like* seg. If there is no word that asks for a w, there is nothing to compete with. A pronoun should then be possible where Norwegian has *seg* without passing on. This is right for English *Max saw a gun near him*. Reuland (2018) says that Frisian allows a pronoun wherever Dutch has *zich*, also with *wash*, and a complex form is needed with *admire*. That is also as expected. English \**Max heard him sing* and *Max washed him* are not: English must then lack the types with w for verbs, and have them for prepositions only. Reinhart and Reuland have their Chain Condition for this.

*An objection.* Jacobson (2007) argues against all accounts of this kind. The grammar cannot know what a free pronoun refers to, and a sentence should not be judged by a comparison with another derivation. In her account, a verb needs a shifted meaning in order to take a pronoun as its object, and this meaning leaves out the cases where the two arguments are the same. This is local, and it could be stated here as well, as part of the meaning of the word that asks for the pronoun. It would give the same result for *omtale*, and for *be* and *snakke om*. But it does not say why *bak ham* is bad in Norwegian and good in English, since it makes no reference to whether there is a word like *seg*. This would have to be stated for each preposition.

*What we could give back.* Jacobson leaves reflexives open. Her problem with the idea that they reduce the number of arguments, which is our type, is that it does not extend to cases at a distance, such as reflexives inside picture nouns. Passing on is an answer to this: the noun passes on that its object is lacking, and the reflexive still takes a relation (finding 63).

*What is stipulated:* the statement above, and that a pronoun is not itself passed on. The second is natural, since it has nothing to look for, but without it, *ham* could be Per in *Jon ba Per snakke om ham*.

*Not covered:* *Vi sparket Jon ut av haven sin/hans* and other cases with an object as the antecedent; accidental coreference (*everyone hates Jon. Even Jon hates him*); *ham selv*. The marginal pronouns in peripheral adjuncts (*ifølge ham selv*) have not been looked at.

*Prediction, not checked:* a speaker who does not get *seg* out of a clause under a given verb should have only the pronoun there, and nobody should find both bad.

*Read:* Hellan (2005) and Lødrup (2008), as in finding 64; Reuland (2018) in part; Jacobson's own summary of the 2007 paper, in her annotated bibliography, and not the paper itself. Hestvik (1992), on why Norwegian pronouns avoid subjects, and Safir (2004), on competition, are only known through others.

**67. Pronouns without competition** (`python/irreflexive.py`). Finding 66 excludes \**Jon omtaler ham* by comparing it to the sentence with a reflexive. Jacobson (2007) argues against such comparisons, and does it with the meaning of the verb. This finding tries her way.

*Her proposal.* A verb cannot take a pronoun as it is. It first has to be shifted, and the shifted meaning is not defined when the two arguments are the same. So *praise him* means "praise z", for those who are not z. Nothing is compared, the condition is part of one word, and it is the same whether the pronoun is bound or just happens to refer to Bush. She calls the proposal tentative herself: verbs with three arguments are not covered, and *Even Bush himself didn't praise him* should be worse than it is.

*Two places for the condition.* In our terms, it could be in the word that asks for the pronoun, as she has it, or in the pronoun. The second is of interest because of what the reflexive does. Both have the type (x ⊸ (s ⊸ t)) ⊸ (s ⊸ t):

> *seg*, *seg selv*: takes R, and gives the property of y that R(y)(y)
>
> *ham*, for z: takes R, and gives the property of y that R(z)(y), where y is not z

So the pronoun would be the reflexive's opposite, with the same type.

| | In the word | In the pronoun | Both | Norwegian | English |
|---|---|---|---|---|---|
| *Jon omtaler ham* | – | – | – | – | – |
| *Per så en slange bak ham* | Per | – | – | – | Per |
| *Jon ba Per snakke om ham* | Jon | Jon | Jon | Jon | Jon |
| *Jon leste noen omtaler av ham* | Jon | Jon | Jon | Jon | Jon |
| *Jon leser boken hans* | Jon | – | – | – | Jon |
| *Vi fortalte Jon om ham* | – | Jon | – | – | – |
| *Vi sparket Jon inne i haven hans* | Jon | Jon | Jon | Jon | Jon |
| *Vi hørte Jon snakke om pengene hans* | Jon | – | – | – | Jon |

English has the condition in the word only. Norwegian has it in the pronoun as well. The condition in the word has been extended to all the word's own arguments here, for *fortelle*. *Jon ba Per snakke om ham* needs no special statement: *ham* takes what *snakke om* gives, whose subject is Per, so it is only Per who is excluded.

*Dutch decides against competition.* It has *zich*, so finding 66 predicts that a pronoun is out wherever *zich* is possible in the same clause. But Barbiers (2000) has *Jan zette de baby naast zich/'m*, and Broekhuis (2021) has *De hond legde het bot naast zich/'m*, with the subject as the antecedent in both. This is as in English, and as Jacobson expects. Whether a language has a word like *seg* does not tell what its pronouns do.

*What the difference between Norwegian and Dutch is.* A property of the pronoun, which has to be learned: *ham* and *hans* cannot be the subject of what they take. This is what Hestvik (1992) calls antisubject orientation. It is also close to Hellan (2005), who has *seg* and *sin* where there is a predicate with a subject, and no *ham* or *hans* there.

*What we lose.* Frisian *Ringo waske him* followed from the absence of a word like *zich* (finding 66). Now *waskje* must be able to take a pronoun without the condition, where *bewûnderje* cannot. This is again the list of verbs like *vaske*. Reuland (2018) relates it to case.

*What is still stipulated.* That a pronoun is not passed on: if it were, *ham* could be Per in *Jon ba Per snakke om ham*. And the two conditions in Norwegian overlap for *omtale*.

*A disagreement in the source.* For *Vi sparket Jon ut av haven sin/hans*, Hellan has both in (6) and (9), but stars *hans* in (19). It is left out of the table. If *ut av haven* has Jon as its subject, only *sin* is expected, and if it can also be a mere place, both are.

*Conclusion:* Jacobson's way is better. It is local, it gets Dutch right, and it needs no comparison. The statement in finding 66 describes Norwegian correctly, but as a consequence of what *ham* means.

*Limits.* The meanings are put together by hand in the program, along the lines of the types in findings 64 and 66. Finding 68 computes them from derivations. The English column has the usual judgements for the translations, and only the first ones are from Reinhart and Reuland (1993).

*Read:* Jacobson's handout for the workshop that the paper comes from, not the published paper; Barbiers (2000), *On the interpretation of movement and agreement: PPs and binding*, and Broekhuis (2021), *Simplex reflexives in Dutch*, for the examples. Hestvik (1992) is known only through others.

**68. Meanings from the types** (`python/meanings.py`). In finding 67, the meanings were put together by hand. Here each word has a type and a meaning, and the derivation gives the meaning of the sentence.

*It takes one rule.* When a word gets what it asks for, its meaning is applied to it. That is all, because the system has no hypothetical reasoning: no step makes a new function, so there is no rule for meanings beyond application. What would be abstraction elsewhere is in the lexicon.

*Passing on has a meaning too.* The verb with its own argument, and the verb that passes it on:

> *ba*, asks for a phrase P: "y asks d to P"
>
> *ba*, passing on, asks for a G that wants such a phrase: G(P ↦ "y asks d to P")

The second only composes the first with what comes later. So passing on adds nothing to what the word means, and this is a check on the entries that were given for form alone.

*Result.* Twelve sentences with *seg selv*, *seg* or *sin*, and *ham* or *hans*. All of them get the antecedents that are reported, and the pronouns also get those of the English translations. For example:

| | Reading | Meaning |
|---|---|---|
| *Jon ba Per snakke om seg selv* | Per | ask(Jon, Per, talk about(Per, Per)) |
| *Jon ba Per snakke om seg* | Jon | ask(Jon, Per, talk about(Per, Jon)) |
| *Jon ba Per snakke om ham* | Jon | the same |
| *Jon ba Per snakke om grammatikken sin* | Jon or Per | ask(Jon, Per, talk about(Per, grammar of(Jon))), or with Per |
| *Jon ba Per snakke om grammatikken hans* | Jon | the first of these |

*What had to be stated, and was hidden before:*

- *Sin* makes an ordinary object with its noun, and this can be passed on as a w. If the noun phrase is a w from the start, *seg* gets into places where only *boken sin* belongs, such as \**Jon ba Per snakke om seg* for Per.
- *Ham* and *hans* never are a w. If they could be, both could be Per in the sentences above: they would only have to differ from Jon, who is the subject of what they take. So w is what is passed on, and *seg* and *sin* are the words that ask for it. The test for the program checks this for both.
- Jacobson's shift gives a word a second entry, for a pronoun. The entries for passing on do not get one. This is the same statement as the previous one, seen from the verb.
- *Bak* hands its argument to the verb's phrase, which has a subject, and *omtaler av* to the noun phrase, which does not. This is why *bak ham* is out with Per, and *omtaler av ham* is not out with Jon. It is in the types for these words, and not explained.

*What this does not do.* The pronoun refers to a given person, z. A pronoun that is bound by *ingen* or *alle* needs either variables, as in finding 66, or that words also pass on that a pronoun is lacking, which is what Jacobson does. That would be passing on without limits, unlike that for *seg*. Finding 69 takes the first way. *Vi fortalte Jon om seg selv*, with Jon, is not covered either: it needs a reading where the antecedent is an object.

**69. Bound pronouns** (`python/bound.py`). In finding 68, a pronoun refers to a given person. This finding is about *Every man thinks that Mary praised him*, where *him* varies with *every man*.

*Two ways.* In Jacobson's variable-free semantics, each word on the way passes on that a pronoun is lacking. In our terms, that is what words do for *seg*, but then every word has to do it, across finite clauses too, and once more for each further pronoun. The other way has variables: the meaning of a pronoun depends on an assignment, and types do not see this. The second is taken here. Barker (2002) shows that the first needs two more operations for *Everyone's mother loves him*, and that these let \**His mother loves everyone* in again.

*How it works.* All meanings depend on an assignment. A quantifier with variable i takes a phrase P, and says that for every a, P(a) holds when i is a. Derivations are as in finding 68, and nothing is added to the types for pronouns.

| | Bound, derived | Reported |
|---|---|---|
| *Every candidate praises him* | no | no |
| *Every man thinks that Mary praised him* | yes | yes |
| *Every man asked Mary to talk about him* | yes | yes |
| *Every man reads his book* | yes, but no for Norwegian *hans* | the same |
| *Every candidate thinks that he praised him*, both bound | no | no |
| *Every man believes that no man praised him* | yes | yes |
| *We told every man that Mary praised him* | yes | yes |
| *Everyone's mother loves him* | yes | yes |
| *Everyone's mother's dog loves him* | yes | yes |
| *A man from every city loves it* | yes | yes |
| *His mother loves everyone* | no, with the condition below | no |
| *No man won, and he cried* | no | no |

*What comes for free.*

- *Principle B*: Jacobson's condition compares people and not variables. So it excludes the first sentence, where the pronoun is bound, and also the fifth, where the two pronouns are bound by the same quantifier at a distance. This is her argument against accounts with coindexation, which need something extra for the fifth.
- *Binding out of noun phrases*: *everyone's* takes the noun and then the verb phrase, as *sin* does, and *a man from* passes on that its object is lacking, as nouns do in finding 63. So both quantifiers have the verb phrase in what they take. There is no need for c-command, which Barker (2012) argues against on other grounds. *Everyone's mother's dog* needs no more than *everyone's mother*.
- *No man won, and he cried*: *no man* only takes *won*.

*What does not: crossover.* I expected that *everyone* could not bind *his* in *His mother loves everyone*, since it only asks for the verb. This was wrong. *Loves everyone* then takes its subject, and the subject has a pronoun in it that also depends on the assignment, so it gets caught. It cannot simply be excluded that a quantifier binds into what its phrase takes later, since *every man* does so in *We told every man that Mary praised him*. What separates the two is order:

> A quantifier only binds pronouns that come after it.

This is also enough if objects can have scope over the subject. Shan and Barker (2006) derive crossover from evaluation from left to right, and this is the same idea. It fits our system, where the listener hears one word at a time: when a pronoun is heard, there has to be something for it to refer to. But it is a condition on meanings here, and it is not derived from the rules.

*The condition is corrected in finding 90.* *A known problem for order.* In *His mother, every man loves*, the pronoun comes first and can still be bound. With the condition as it is, this is excluded. It has not been tried. The same question arises for fronted phrases with *sin*.

*Exceptions.* For *Every man believes that no man praised him*, the program leaves each man out of *no man* when it is about him. Jacobson notes this for her own account, and does not know if it is right. It follows from leaving out people for whom the meaning is not defined.

*Read:* Barker (2002), *Remark on Jacobson 1999*, the first sections. Barker (2012), *Quantificational binding does not require c-command*, and Shan and Barker (2006), *Explaining crossover and superiority as left-to-right evaluation*, only in summaries. The first, fifth and sixth sentences are adapted from Jacobson's handout, and *everyone's mother*, *his mother* and *every city* from Barker. The judgements for the rest are the usual ones, and have no source here.

**70. Passives, causatives and the Mirror Principle** (`python/voice.py`). A reflexive changes how many arguments a verb has, and so do the passive and the causative. This finding asks what types they have, and what follows for the order of morphemes.

*One type for three things.* Write P for s ⊸ t, a verb phrase, and R for o ⊸ P, a transitive verb. Then:

| | Type | Meaning |
|---|---|---|
| *seg selv*, *each other*, a reflexive affix | R ⊸ P | y does R to y |
| *ham* (finding 67) | R ⊸ P | y does R to z |
| passive | R ⊸ P | someone does R to x |
| causative of an intransitive | P ⊸ R | c makes o P |
| causative without a causee | R ⊸ R | c has o R-ed |

This is of interest since many languages use the same form for reflexives and passives or middles, such as Romance *se*. The types say that these can replace each other everywhere, with a difference in meaning only. That is a condition for such a change, and not an explanation of it. Reinhart and Siloni (2005) treat them as operations of one kind.

*The Mirror Principle.* Baker (1985) says that the order of affixes shows the order in which they apply: what applies first is closer to the verb. Take 1 to be what applies last, and 3 the verb. Then 1-2-3, 1-3-2, 2-3-1 and 3-2-1 respect the principle, and 2-1-3 and 3-1-2 do not. This is what the system gives:

| Entries | Orders |
|---|---|
| plain | 1-2-3, 1-3-2, 2-3-1, 3-2-1 |
| 2 also asks for 1 before it asks for 3 | also 2-1-3 |
| 1 passes on that 3 is lacking | also 3-1-2 |

*Why it follows.* The listener can only keep atoms. Dem, Num and A can wait for each other, and so 3-1-2 is fine in noun phrases. But what passives and causatives apply to is a verb that still lacks arguments. This is a functor, and it cannot be kept. So 2 has to be next to 3, or some word has a special entry. In this sense, the Mirror Principle is not a separate principle, but what is left of the word orders when nothing can wait.

*Plain entries give Baker's examples, with their meanings:*

| | Derived meaning |
|---|---|
| Quechua *maqa-naku-chi*, beat-RECIP-CAUS | cause(x, beat(y, y)) |
| Quechua *maqa-chi-ku*, beat-CAUS-REFL | cause(x, beat(someone, x)) |
| Bemba *mon-an-ya*, see-RECIP-CAUS | cause(x, see(y, y)) |
| Bemba *mon-eshy-ana*, see-CAUS-RECIP | cause(x, see(x, y)) |
| Chamorro *na'-in-saolak*, CAUS-PASS-spank | cause(x, spank(someone, y)) |

As in Baker's account, Quechua and Bemba differ in the causative: whether the causee is left out or is an object. For Bemba, the reciprocal also has to pass on that the second object is lacking.

*The exceptions need the entries that we already had:*

- **3-1-2, Chichewa.** Hyman (2003) reports that *mang-its-an*, tie-CAUS-RECIP, means "cause each other to tie", but also "cause to tie each other". *Mang-an-its* only has the second. The odd reading is derived if the causative passes on that the verb is lacking. The other order has no odd reading if the reciprocal does not pass on. So it is the causative that passes on, and causatives are among the restructuring verbs in many languages. Hyman has a template instead (causative, applicative, reciprocal, passive). His fixed order of causative and applicative would need the same entry for the causative, but the reciprocal and applicative have not been looked at here.
- **2-1-3, the long passive.** In *Dette unngås å gjøre* (Lødrup 2022), *-s* is on *unngå*, and what it applies to, "avoid doing", has *gjøre* after it. So *unngå* has to ask for the passive before it asks for the infinitive.
- **2-1-3, *la seg*.** *Ola lot seg behandle* is the same: *la* asks for *seg* and then for the verb. This is just what a verb does that takes an object before its infinitive.

*La seg.* With the causative without a causee, *la seg behandle* means that x has someone treat x, as in Quechua *maqa-chi-ku*. But Lødrup (2017) shows that it is no longer causative. The subject need not have a role with *la* at all, as in *At jorden er flat lar seg neppe hevde*, and he argues that it is a passive. In our terms, *la seg* went from "x has someone R x" to "someone does R to x". Both are R ⊸ P, so only the meaning has changed.

*Predictions* (finding 71 looks at the first): reciprocals and passives should not have the odd readings that causatives have, unless they pass on elsewhere too. And an exception of the form 2-1-3 should be found with 2s that can take something before their complement.

*What this does not do.* Affixes and words are treated alike, and nothing says which morphemes are prefixes. *By*-phrases, case and the dative causee in Romance are left out. There is no account of verbs that do not passivize.

*Read:* Baker (1985), the parts on Chamorro, Quechua and Bemba; Hyman (2003), *Suffix ordering in Bantu*, section 2 in part, in a prepublication version; Lødrup (2017), *Reflexive sentences with* la *'let' in Norwegian*, sections 1 to 3; Lødrup (2022). Reinhart and Siloni (2005) only through Reuland (2018). A paper on Huave, *A note on Huave morpheme ordering: local dislocation or generalized U20?*, argues that affix orders there follow the patterns of Universal 20. This is close to what is done here, but I have only seen a summary.

**71. North Sámi, and more suffixes in Chichewa** (`python/voice.py`). Two tests of finding 70 on suffixes that change the arguments of a verb.

*North Sámi.* Julien's book on this is *Syntactic Word Formation in Northern Sámi* (1996). I have not been able to get it, nor the dissertation, *Syntactic Heads and Word Formation* (2000, published in 2002). According to a review, that one is about the order of verbal markers in 530 languages, and claims that words are formed in the syntax only. The data here are from Julien (2013), *Beginnings in North Sámi*, where the causative and the passive are suffixes that represent syntactic heads, with the passive above the causative.

| | Derived meaning |
|---|---|
| *heive-h-uvvo-*, suit-CAUS-PASS | cause(someone, suit(x)) |
| *bora-h-uvvo-*, eat-CAUS-PASS | cause(someone, eat(y, x)) |
| *gull-o-goahti-*, hear-PASS-begin | begin(hear(someone, x)) |
| *duoldda-hiš-goahti-*, boil-CAUS-begin | begin(cause(x, boil(y))) |
| \**gulla-gohtto-juvvu-*, hear-begin-PASS | none |
| \**duolda-goađi-h-*, boil-begin-CAUS | none |

1. *The good ones follow from plain entries,* and all have the order that the Mirror Principle expects.
2. *The bad ones do not follow from finding 70.* They respect the Mirror Principle too, and with the types used there, they are derived. What is wrong with them is their scope: nothing that changes arguments applies to "begin". To exclude them, the suffix *-goahtit* has to give another kind of clause than the one that passives and causatives ask for: s ⊸ t becomes s ⊸ t′. This is stipulated. It is what a hierarchy of heads says, put into the types.
3. *Is there a reason for it?* For the passive, Julien has one: "begin" has no external argument that can be demoted. This does not help with the causative, which applies to verbs without an external argument, such as *heivet*. With a nominal, *álgit* 'begin' does have a causative, *álggahit*, and this can be passivized. Julien takes *álgit* to be lower there. In our terms, it is then an ordinary verb of type s ⊸ t.
4. *In "be fed to",* the causee stays in the illative, and the other object becomes the subject. The passive has to pass on that the causee is lacking. Nothing here says why it is not the causee that becomes the subject.

*Chichewa.* Hyman (2003) gives the scopes that pairs of suffixes can have. C is the causative, A the applicative and R the reciprocal. [C [R tie]] is "cause to tie each other".

| Order | Reported scopes | Plain entries | The causative passes on |
|---|---|---|---|
| *-its-an-*, C-R | [R [C …]], [C [R …]] | [R [C …]] | both |
| *-an-its-*, R-C | [C [R …]] | [C [R …]] | [C [R …]] |
| *-its-il-*, C-A | [A [C …]], [C [A …]] | [A [C …]] | both |
| \**-il-its-*, A-C | none | [C [A …]] | [C [A …]] |
| *-il-an-*, A-R | [R [A …]], [A [R …]] | both | both |
| \**-an-il-*, R-A | none | [A [R …]] | [A [R …]] |

1. *One special entry is enough.* If the causative can pass on that the verb is lacking, all four orders that are found have just the scopes that Hyman reports. In finding 70, this entry was needed for *-its-an-*. It now gives *-its-il-* too.
2. *The two scopes of* -il-an- *need nothing.* A verb with an applicative lacks two objects, and the reciprocal can apply to either. If it applies to the beneficiary, we get "tie for each other". If it applies to the object of the verb, we get "tie each other for y". This is the scope that Hyman takes to violate the Mirror Principle.
3. *The prediction about reciprocals holds here.* If the reciprocal passed on as the causative does, *-an-its-* would also mean "cause each other to tie", and it does not. Hyman says that the results for Chichewa are "quite typical within Bantu in general", but only the Chichewa data have been tested.
4. *The two missing orders are not explained.* The types give *-il-its-* and *-an-il-* with the scope that the Mirror Principle expects. So we get what an order can mean, but not that these orders are missing. Hyman has a template for this, and argues against the Mirror Principle as the source of the order. He does mention two languages, Emakhua and Ciyao, that allow the applicative before the causative, "with expected asymmetric compositionality". If this means that the order only has the scope [C [A …]], it is what the types give. *-an-il-* is found if *-an-* is repeated, as in *mang-an-il-an-*.
5. *Nyamwezi* has the applicative before the causative *-i-*, also in applicativized causatives. Then it has to be the applicative that passes on. So which morpheme has the special entry differs between languages. Hyman's point is that the order depends on which old suffix the causative comes from, and the types do not add anything to that.
6. *Applicative and passive.* Both orders exist (*-il-idw-*, *-idw-il-*), depending on what the applicative adds. This has not been tested.

Point 2 on North Sámi and point 4 on Chichewa show the same kind of gap: a morpheme can be impossible in a place where its type fits.

*Read:* Julien (2013), the parts on causatives, passives and *-goahtit*; Hyman (2003), sections 2 and 3 in part; a review of Julien (2002) by Galani on the LINGUIST List. Vinka (2002), *Causativization in North Sámi*, and Julien (2016), *Transitivity Alternations in North Sámi*, have not been read.

**72. Long passives and other restructuring effects** (`python/long_passives.py`). In finding 70, *try* passes on that its infinitive lacks an object, and this gives the long passive. In finding 55, clitics climb since verbs pass on that a clitic is lacking. If this is one property, languages with long passives should have clitic climbing or scrambling out of infinitives, and the other way around.

*It is not one property.* Wurmbrand (2015) compares 24 languages. This counts the languages in the first table there:

| | Climbing or scrambling | None |
|---|---|---|
| Long passive | 11, such as Italian, Spanish, German, Japanese | 1, Norwegian |
| No long passive | 9, such as Dutch, Polish, Czech, Mandarin | 3: English, French, Brazilian Portuguese |

So there is no connection to speak of. Wurmbrand concludes that there are two kinds of restructuring: one has to do with voice, and is found with certain verbs in certain languages, and the other with the size of the infinitive. (Four of the nine have a long reflexive passive, and it is left open whether they have the long passive too. Acehnese has a question mark.)

*What this means for passing on.* A verb does not pass on in general, but passes on that something of a certain kind is lacking. We already have three kinds, for other reasons:

| What is passed on | Effect |
|---|---|
| o, an argument of the verb's own (finding 65) | long passive, since the passive asks for o |
| w, a phrase that is lacking in another way (findings 64 to 68) | scrambling, long-distance *seg* |
| e, a clitic (finding 55) | clitic climbing |

A language can then have any combination, and this is what the program finds. It fits the table, but it is not a prediction: nothing is excluded. (Finding 73 has a better account, where what differs is the level of the position.) What is of interest is that the passive belongs with *seg selv* and not with *seg*, on the grounds of finding 65. A verb that passes on o has the object of the infinitive as an argument of its own.

*A problem with English.* It has no long passive in the table, so *want* should not pass on o. But in finding 62, *They wanted to kiss each other*, where each wants to kiss the other, is derived by passing on o. Either *each other* can also take w, as *seg* does, or passing on o is not enough for a long passive.

*Crossed control.* Bryant, Kovač and Wurmbrand (2023) discuss sentences where the passive is on the lower verb, but someone else does the trying. Engdahl (2022) has them from Swedish:

| | Someone tries | The subject tries |
|---|---|---|
| *Nu ska lasten försöka bärgas*, cargo try salvage-PASS | yes | usually not (*??Representanten försökte väljas om*) |
| \**Lasten ska försöka bli bärgad*, with *bli* | no | yes (*Representanten försökte bli omvald*) |

1. *With* -s, *the first reading follows from plain entries.* The passive applies to [*try salvage*], and the order is 2-3-1. The passive just happens to be pronounced on the verb next to it. So we get try(someone, salvage(someone, x)) without anything new, where Bryant et al. have an agreement relation between two voice heads. This fits Julien's view that affixes are syntactic heads, and that a word is what we perceive when they are next to each other.
2. *With* bli, *it does not follow, which is right.* The passive is then before the lower verb, and the order would be 2-1-3, which is not derived with plain entries. What remains is the reading where the subject tries.
3. *Not derived:* why the second reading is bad with *-s*. Engdahl relates it to the control that a subject of *try* has to have.
4. *Not explained:* why it is only found with *försöka*, *söka* and *våga*, is rare, and is mostly rejected in Norwegian and Danish, which have *-s* too. The Norwegian and Danish examples have *å* or *at* before the infinitive (\**Slike ting forsøker ofte å gjøres*, Lødrup 2014), and the Swedish ones do not, so this may be what makes the difference. We have to say that Swedish *orka* does not pass on o. Swedish does not have \**Bilen försöktes reparerad* either, but that is with a participle.

*Passives on both verbs.* Chamorro and Indonesian have PASS-*try* PASS-*kill*, and Japanese *eat*-PASS-*begin*-PASS, with one passive in the meaning. This is not derived, since both passives would count. One of them would have to be without meaning, as agreement. Engdahl, following Julien and Lødrup (2013), says this about double passives in Scandinavian, such as *Håret trengs ikke å vaskes*: only the main verb is passive.

*Prediction, not checked:* where the passive is a prefix or a word before the verb, the reading where someone else tries should need a special entry (2-1-3) or agreement. With a passive suffix and *try* before the verb, it should come free if the verb passes on o. Indonesian and Chamorro, with prefixes, have agreement, but Indonesian also has verbs without any marking.

*Read:* Wurmbrand (2015), *Restructuring cross-linguistically*, sections 1 to 6.1; Bryant, Kovač and Wurmbrand (2023), *Forward, backward, crossed: Voice restructuring and its semantics*; Engdahl (2022), sections 4 and 5 in part. Julien and Lødrup (2013) only through Engdahl. The data file behind Wurmbrand's table has not been seen.

**73. The Level Embedding Conjecture** (`python/embedding.py`). For Williams (2003), a clause is embedded when the clause above it has been built up to the same level (finding 29). So what leaves a clause can only go to a position that is at least as high as that clause is big. Finding 31 stipulated this with heights on diamonds. Øystein Nilsen asks whether it can be derived here.

*The idea.* Something that a lower clause lacks can be let out in two ways:

1. *The verb passes it on:* (c ⊸ aₖ) ⊸ (c ⊸ a₀). Here aₖ is the lower clause, k is its level, and a₀ is the lowest level of the clause above.
2. *The clause does it.* All our arguments can ask for a phrase that lacks them, (a ⊸ X) ⊸ X. A clause can do this as well. The assumption is that X is then the level of the clause itself: (aₖ ⊸ aₖ) ⊸ aₖ. If the clause lacks c, it gives something that lacks c: (aₖ ⊸ aₖ) ⊸ (c ⊸ aₖ).

In the second case, the clause above has to be built up to level k while it lacks the lower clause. Then the clause comes in. This is the conjecture, as a type and not as a time.

*Result.* c leaves a clause of level k for a position of level m:

| k | m = 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | yes | yes | yes | yes | yes |
| 1 | no | yes | yes | yes | yes |
| 2 | no | no | yes | yes | yes |
| 3 | no | no | no | yes | yes |

This is Williams's ban on improper movement: m has to be at least k. If the verb passes it on, all of them are possible.

*Why.* A phrase that lacks c and has level j can only come from the clause, with j = k, or from a word of the upper clause that takes level j − 1 to level j. No word goes down. The filler asks for a phrase of level m that lacks c, so m ≥ k. This does not depend on the order of words. That everything with m ≥ k is possible has only been checked in the order of English.

*So is it derived?* Not from the rules of the calculus. It follows from two assumptions about words:

- (a) A clause asks for a phrase of its own level. If it can ask for one of level 0 instead, the effect is gone (checked with all entries for the words of the upper clause). In other words, the word that completes a clause of level k only ever gives phrases of level k, whatever it takes.
- (b) A verb that takes a clause does not pass anything on.

Neither mentions time, positions or diamonds. But Williams has a similar difference to stipulate: noun phrases are embedded at every level, and here they ask for a phrase of any level.

*Two things that differ from the conjecture.*

1. *A complete clause can be taken at any time,* by a verb that asks for it, since nothing can be seen to leave it. So it is no problem that an infinitive has a *that*-clause in it, as in *try to say that he left*. I have not checked how Williams treats these.
2. *With a filler from the* that*-clause in the infinitive,* the infinitive lacks a clause, and hands this on in the same way. The filler then has to go to the level of the biggest clause that it leaves. This follows without anything new.

*Restructuring.* Take an infinitive without tense to have level 1, one with a future level 2, and a clause with *that* level 3, as in the three domains of Wurmbrand (2015). Let the position of clitics and scrambled phrases be of level 0, 1 or 2. This gives the three types in Wurmbrand's table: out of nothing, out of infinitives without tense, and out of futures as well. There, the types also come from where this position is, though the reason is another one (freezing). The numbers were chosen to fit, but they exclude something: no language should have clitics that climb out of futures and not out of infinitives without tense.

*This is better than finding 72.* The passive has a position too. If it can be of level 0 or 1, and that is independent of where clitics go, we get the four cells of the table without three kinds of lacking. In Norwegian, the passive is of level 1 and scrambling of level 0. In Polish, scrambling is of level 2 and the passive of level 0. What is excluded is a passive that reaches into an infinitive that is bigger than what the passive applies to. So long passives should only be found with small infinitives. (Finding 74 looks at this. As a claim about verbs, it is wrong.)

*Binding.* The reflexive applies to a verb with its subject lacking, which is low. So it should not reach into a finite clause, and only into small infinitives. This fits *seg* in most varieties. In Askim, *seg* gets out of a finite clause under *høre* (finding 65), and then *høre* has to pass on, against (b). Williams has French *tous* as a counterexample. So (b) has exceptions, and they should be lexical.

*Not done:* clusters and long-distance agreement; head-final orders; the examples of finding 31 with real words; whether (a) can be reduced to something that holds of all words that complete a phrase.

*Read:* Williams (2003), chapter 3, for finding 29, and not again. Wurmbrand (2015), as for finding 72.

**74. Are long passives only found with small infinitives?** This is the prediction from finding 73. It has to be split in two.

*As a claim about verbs, it is wrong.* The infinitive under *decide* or *promise* can have a time of its own, and that under *try* or *dare* cannot. If the first kind is always bigger, long passives should be found under *try* only.

- **German.** According to Wöllstein-Leisten (2001), as cited by Keine and Bhatt (2016), the verbs with long passives include *beschließen* 'decide', *beabsichtigen* 'intend', *anbieten* 'offer' and *vorschlagen* 'suggest', next to *versuchen* 'try' and *vergessen* 'forget'. I only have this from a search result, and have not been able to open the paper. Speakers are said to differ.
- **Dutch.** Kovač and Schoenmakers (2025) asked speakers for judgements on a scale from 0 to 100%. This is their table for long passives, with means:

| | Mean | Highest and lowest verbs that they mention |
|---|---|---|
| *try, dare, forget, avoid* | 42.0 | the first three together 45.7, *avoid* 33.3 |
| *decide, promise, advise, refuse* and others | 35.6 | *advise against* 47.9, *refuse* 40.0, *decide* 25.8, *promise* 23.8 |
| *begin, cease* and others | 16.9 | the last ones 19.4, *begin* 12.4 |

The difference between the first two rows goes in the direction that we expect, but is not significant. *Decide* and *promise* are near the bottom, and *advise against* is above *try*. The verbs in the last row have small infinitives, and are the worst. The authors have a separate reason for that: these verbs are bad already with an implicit subject that controls (43.4 against 64.7).

*What the types say.* Finding 73 only says that the position of the passive has to be at least as high as the infinitive is big. There are two ways to have a long passive with *decide*:

1. *The passive has a higher position.* This is close to what Kovač and Schoenmakers say: languages differ in how much can be between the two voices. Then a speaker who accepts long passives with *decide* should accept them with *try* too, other things being equal. But a passive above the level of tense does not fit with morphology, where the passive is closer to the verb than tense (finding 71).
2. *The infinitive is small also under* decide, *in these sentences.* The future is then part of the meaning of *decide*, and not of the infinitive. This is the better option for us, since it keeps the passive low.

*A test that would decide.* With the second option, a long passive under *decide* should not allow a time adverb or a negation that belongs to the infinitive only. There is some support for this. According to a search result, Keine and Bhatt say that an adverb in a long passive in German cannot modify the lower verb only. If this holds for time adverbs under *beschließen*, the prediction is right about sentences, although it is wrong about verbs.

*Where this leaves finding 73.* The table for what can leave a clause is not affected. But the levels cannot be read off the verbs. They have to be found for each sentence, by adverbs and negation, or the account can be made to fit anything. The numbers for Wurmbrand's types in finding 73 have the same weakness.

*Read:* Kovač and Schoenmakers (2025), *An experimental-syntactic take on long passive in Dutch*, sections 2, 3, 4 and 6.3 in part. Not read: Keine and Bhatt (2016), *Interpreting verb clusters*; Müller, *Long-distance passives by structure removal*; Wöllstein-Leisten (2001).

**75. The level of an object** (`python/object_levels.py`). Øystein Nilsen asks whether the types of objects can be tied to Williams's levels, so that finding 73 is linked to clusters and word order.

*The idea.* In findings 54 and 55, arguments and clitics ask for a phrase that lacks them, (o ⊸ X) ⊸ X, and X was left open. Let X have a level: (o ⊸ aₘ) ⊸ aₘ. This is the type that the filler has in finding 73. So m now does two things at once:

1. *In its own clause,* it says how much of the clause the object has to be at the edge of.
2. *Out of an infinitive,* it says how big the infinitive can be: at most m.

*Word order.* V gives level 0, X1 is a word above it that gives level 1, such as an adverb or an auxiliary, and X2 gives level 2. All of them can pass on that the object is lacking, and no phrase can be kept. For one word above the verb:

| | Object before | Object after, if the phrase can ask for it |
|---|---|---|
| Level 0 | O V X, X O V | V O X, X V O |
| Level 1 | O V X, O X V | V X O, X V O |

> **Checked** for one and two words above the verb. An object of level m is at the edge of a string with V and the words up to Xm, and with no other words in it. The words above that come outside.

*Holmberg's Generalization* says that O X V is out. Here, it holds just for objects of level 0. In finding 54, it needed a stipulation that *ikke* does not pass on. This can be dropped: everything can pass on, and what matters is the level that the object asks for. Dutch and German objects can have a higher level, and there O X V is good.

*The connection.* Only an object of level 1 or more can leave an infinitive of level 1 or more. So:

> **Prediction.** If objects can leave infinitives without tense, they can be separated from the verb by a low adverb or auxiliary in a simple clause: O X V, or V X O with nothing else to explain it. If a language obeys Holmberg's Generalization, objects do not leave these infinitives.

So a fact about adverbs in simple clauses is linked to restructuring. In Wurmbrand's (2015) table, Norwegian, and with a question mark the rest of Mainland Scandinavian, has no scrambling out of infinitives. German and Dutch have it, and have O X V. This is what we expect, but three languages prove little, and I knew these facts when I wrote the types. Icelandic is not in the table, and neither is Yiddish (see finding 76).

*It only goes one way.* French clitics are high in their own clause, but do not leave infinitives in Wurmbrand's table. They could, for all that the level says. The infinitives must then be too big, and this needs evidence of its own (finding 74).

*Clusters.* In finding 73, verbs that take a clause pass nothing on. In finding 54, verbs in clusters do. These fit together if the condition is about levels:

> A word can pass on what is lacking, unless it gives a lower level than it takes.

An auxiliary goes up. A verb that takes an infinitive of level 0 stays at level 0, and this is what gives a cluster. A verb that takes something bigger goes down, and passes nothing on. This also brings back what finding 26 was after, that a boundary is where something goes down, but only for what is lacking. That finding was refuted as an account of finite clauses in general, and this is not a new argument for it.

So the options in a language are: the level of its objects, whether they come before or after, and the size of its infinitives. The order of the verbs is a further choice, since each X can come before or after what it takes, and no 2-1-3 is derived.

*What is not covered.*

- Norwegian *Jeg så ikke Ola*, with the finite verb before the adverb. The finite verb asks for a phrase that lacks it, as in finding 58. The two are put together in finding 77.
- The 3-1-2 order, where two verbs go together first.
- Several objects, with a level for each. If the levels differ, the higher one should come first.
- A cluster and an object from a bigger infinitive in one program.
- French and Italian clitics after the verb.

*Read:* nothing new. The table is from Wurmbrand (2015), as in finding 72.

**76. Icelandic and Yiddish.** Finding 75 predicts that objects do not leave infinitives without tense in a language that obeys Holmberg's Generalization. Neither language was used in making the types. The result is that nothing speaks against the prediction, but the decisive sentences were not found.

| | Simple clause | Level of the object | Out of infinitives |
|---|---|---|---|
| Icelandic | obeys the generalization | 0 | should be impossible. Not found |
| Yiddish | O X V is good | 1 or more | may be possible. Not found |

*Icelandic.* Objects shift only if the main verb moves (Vikner 2005, 2017). This also goes for full noun phrases, and for control infinitives, where the infinitive itself precedes the negation:

- *María lofaði að lesa bókina ekki* 'Maria promised not to read the book' (Jónsson 1996, cited by Vikner)

Here the object shifts inside the infinitive. Vikner says that object shift is clause-bound, but the example is an object that leaves a finite question. German and Dutch objects cannot do that either, as he notes, and they do leave infinitives. So this is not the test.

*What the test would be.* An object of the infinitive before a negation or an adverb that belongs to the verb above, as in 'Maria tried it not to read', with *not* on *try*. The best verb would be *reyna* 'try' without *að*. According to Ingason and Wood (2017), cited in an article on French, it can have an infinitive in front of it by Stylistic Fronting, with some variation in judgements, and they take this to show that there is one clause. In our terms, that infinitive may be of level 0. An object of level 0 can leave it, but it still cannot be separated from the verbs by an adverb.

*Yiddish.* The object can precede the negation when the main verb is a participle:

- *Far vos hot Moyshe dos dozike bukh nit geleyent?* 'Why has Moses not read this book?' (Vikner)

This is O X V. So Yiddish is like German and Dutch here. It also has the object after the participle (*nit geleyent dos dozike bukh*), which is X V O, and this is derived if the phrase can ask for the object. It is disputed whether Yiddish is an OV or a VO language. For us, this is not a question about the language, but about which types the verbs have. What the example shows is that O X V does not depend on having the object before the verb only.

For infinitives, finding 75 does not predict anything definite: the level of the object allows it to leave, but the infinitives may be too big.

*A related fact.* In Swedish *Jag såg henne inte arbeta* 'I didn't see her work' (Holmberg 1997, cited by Vikner), the pronoun belongs to the infinitive and precedes the negation of *see*. It is good only if *see* has moved, as with objects. This is as expected if the infinitive is of level 0. But one could also say that *henne* is an object of *see*, and then it shows nothing.

*Read:* Vikner, *Object shift*, in the versions of 2005 and 2017, sections 2.1, 2.4.1 and 5.3. A paper on Icelandic from Lund with the same facts about infinitives (section on object shift). Bobaljik (2002) in part. Not read: Thráinsson (2001), Ingason and Wood (2017), Diesing (1997), Wallenberg (2009, 2013).

**77. *Jeg så ikke Ola*, with levels** (`python/verb_first.py`). Finding 75 left out clauses where a finite main verb precedes the adverbs. Here, its levels are put together with the types for finite verbs in finding 58 and in the empirical paper.

*The types.* The finite verb asks for a phrase that lacks it. It either finds its object first, or it does not. Let w stand for a missing verb that has found its object, and u for one that has not.

| Word | Type |
|---|---|
| *så* | o ⊸ ((w ⊸ aₙ) ⊸ f), or (u ⊸ aₙ) ⊸ f |
| adverbs | aⱼ₋₁ ⊸ aⱼ. They pass on o, u and w. The lowest one can be w ⊸ a₁ |
| *'n* | o |
| *Ola* | o, or u ⊸ a₀, or (w ⊸ aⱼ) ⊸ (u ⊸ aⱼ), for any level j |
| an object that scrambles to level m | also (o ⊸ aₘ) ⊸ aₘ |

*Result,* with two adverbs, X2 above X1:

| Object | Finite verb first | With a participle |
|---|---|---|
| weak pronoun | V O X2 X1 | X2 X1 V O |
| full noun phrase | V O X2 X1, V X2 O X1, V X2 X1 O | X2 X1 V O |
| level 0 | the same three | also X2 X1 O V |
| level 1 | the same three | also X2 O X1 V |

> **Checked** for one, two and three adverbs, and for levels 0, 1 and 2.

So *Jeg så ikke Ola* and *Jeg så 'n ikke* are derived, and \**Jeg så ikke 'n* and \**Jeg har 'n ikke sett* are not. All words can pass on what is lacking, so *ikke* needs no special property.

*What this says about Holmberg's Generalization.* A full object can be in more places when the verb has left. Why should this be? In the clause with a participle, an object that is not next to its verb has to ask for a phrase that lacks the object, and then its level matters. When the verb is in front, what the phrase lacks is the verb. The object then changes one kind of missing verb to another, w to u. It asks for nothing that lacks an object, so its level says nothing about this. The two kinds of object movement come from two kinds of lack:

- *object shift* goes with a missing verb, and depends on the verb,
- *scrambling* goes with a missing object, and depends on the level.

This is the division that Vikner makes, and it is why scrambling and not object shift tells us about infinitives. Finding 75 is about the second kind only.

*What is stipulated.* That full objects can take a phrase that lacks the verb at any level. If they could only do it at level 0, X2 O X1 would be out in the first column. Norwegian has this order: *Derfor ga Jens tydeligvis Kari ikke lenger kyllingen kald* (Nilsen 2003). That weak pronouns cannot is also in the lexicon, as in finding 49. So the types give a division of the facts, and the generalization for participles, but not the difference between *'n* and *Ola*. The judgements were known when the types were written.

*Not covered.* The adverbs come in one order, and always before what they take. There is one object, no subject, and no infinitive. That an object of an infinitive cannot use the types with u and w of the verb above should follow, since those stand for a verb with an object of its own. This is confirmed in finding 78. The full Norwegian lexicon in `next_word.py` has not been changed.

**78. Infinitives below a finite verb in front** (`python/try_first.py`). Finding 73 has levels for infinitives, and finding 77 has a finite verb in front. Here they are put together, for clauses like *Jeg prøvde ikke å lese den* 'I didn't try to read it'.

*The idea.* An infinitive is to *prøvde* what *Ola* is to *så*. Let r stand for a missing verb that has found its infinitive, and s for one that has not. A complete infinitive is s ⊸ a₀, as *Ola* is u ⊸ a₀. An infinitive of size k that lacks its object takes a phrase of level k that lacks r, and gives one of level k that lacks s and the object:

(r ⊸ aₖ) ⊸ (o ⊸ (s ⊸ aₖ))

This is assumption (a) of finding 73. A full object has the type (w ⊸ aⱼ) ⊸ (u ⊸ aⱼ), so it is almost the same thing. The difference is that the object goes with any level, and the infinitive with its own. This is also Williams's difference between noun phrases and clauses.

*Result,* with two adverbs of the upper clause, X2 above X1:

| Object | Infinitive | Orders |
|---|---|---|
| weak or full, as in Norwegian | any size | V X2 X1 to V2 O |
| level 1 | size 0 or 1 | also V X2 O X1 to V2 |
| level 1 | size 2 | V X2 X1 to V2 O |
| level 2 | any size up to 2 | also V O X2 X1 to V2 |

> **Checked** for one and two adverbs, sizes and levels up to 2. An object of level m leaves an infinitive of size k if and only if m ≥ k.

- *Jeg prøvde ikke å lese den* is derived, and \**Jeg prøvde den ikke å lese* is not. That *prøvde* is in front does not help the object, although *så* in front does: what is missing is *prøvde* with its infinitive, and not *lese* with its object. So Holmberg's Generalization is about the object's own verb.
- An object that scrambles leaves infinitives also when the finite verb is in front, as it should in German.
- The Icelandic sentence that finding 76 asks for comes out as bad, if Icelandic objects are like Norwegian ones here.

*A wrong order, and what it takes to exclude it.* With the type above, \**Jeg prøvde å lese ikke den* is derived for k ≥ 1. The infinitive asks for the adverb after it, and the object comes last. It is avoided if the infinitive can be taken, but cannot ask. The adverb that completes level k then takes it. This is the difference between *'n* and *Ola* in finding 49 again. But the condition that the infinitive goes with level k is now in the type of the adverb, and not of the infinitive. So it is stated in another place than in finding 73, and I do not have a reason for it. (Finding 80 has one.) Both versions give the same condition on what leaves.

*Not covered.* Adverbs inside the infinitive, objects of the upper verb, long passives, final verbs, infinitives that precede an adverb (*Jeg prøvde å lese den i går*), and more than one infinitive. The orders all begin with the finite verb, since nothing else can complete the clause.

*Data.* Øystein Nilsen confirms that \**Jeg prøvde den ikke å lese* is bad. That \**Jeg prøvde å lese ikke den* is bad is my own assumption, and has not been checked with a source or a speaker.

**79. *Ingenting*** (`python/ingenting.py`). Øystein Nilsen points out this pattern in Norwegian:

| | Most speakers | Some speakers |
|---|---|---|
| *Jeg har lest ingenting* | * | * |
| *Jeg har ingenting lest* | * | good |
| *Jeg har ikke lest noenting* | good | good |

*Jeg leste ingenting* is good for all. In the literature this is called negative shift. The same pattern is reported by K. R. Christensen (2005), after K. K. Christensen (1986) and Svenonius (2002): \**lest ingen romaner* is out, and *ingen romaner lest* is literary or formal.

*The idea.* *Ingenting* is *ikke* and an object in one word. So it takes what *ikke* takes, but lacking an object, and gives what *ikke* gives. Let negation give level 2:

| Type of *ingenting* | When | Speakers |
|---|---|---|
| (w ⊸ a₁) ⊸ (u ⊸ a₂) | the finite verb is in front | all |
| (o ⊸ a₁) ⊸ a₂ | the verb follows | some |

The types are given for every level below negation, for clauses without other adverbs. *Noenting* is an ordinary full object.

*Result.* The table above is derived, and *leste ingenting* for all.

- *\*Lest ingenting* is out since *ingenting* is not of type o. No verb can ask for it. This is the reverse of *'n*, which is only o.
- *The two groups differ in one type,* and it is the difference in finding 77. The first type is that of object shift, where a verb is missing. The second is that of scrambling, where an object is missing. Most Norwegians only have the first kind for all objects.
- *Splitting it up* needs nothing. *Ikke* and *noenting* are two words with the types that they have anyway.
- *Its place among adverbs* is that of negation: *leste tydeligvis ingenting lenger* is the only order of these words, with *tydeligvis* above negation and *lenger* below it.

*Infinitives.* The second type is that of something that scrambles, with the level of negation. So finding 75 predicts that speakers with *har ingenting lest* can also have it leave infinitives, if these are small enough, and that it does not leave finite clauses (but see finding 83 on subjunctives). With the words of finding 73, *ingenting* can leave clauses of size 0 and 1, and not of size 2 and 3. I did not know the facts when I wrote the types. In K. R. Christensen (2005):

- Icelandic *Jón hefur ekkert reynt að gera*, literally 'Jon has nothing tried to do', and Danish *De har intet forsøgt at gøre* are good.
- Icelandic \**Hún hefur enga peninga sagt að hún hafi fengið*, literally 'She has no money said that she has received', is out, and so is the same in Danish.

Christensen compares this to scrambling out of infinitives in German, and has no answer to why control infinitives are open.

*This also bears on finding 76.* Icelandic was predicted not to let objects out of infinitives, since it obeys Holmberg's Generalization. Negative objects do not obey it (*Jón hefur engar bækur lesið*, literally 'Jon has no books read'), and they do leave infinitives. So the connection holds within one language, object by object: O X V and leaving infinitives go together. For other objects in Icelandic, the test is still missing.

*Predictions* (checked in finding 81: the first holds, and the second does not seem to):

1. Speakers who reject *har ingenting lest* should also reject *har ingenting prøvd å lese*.
2. With a verb like *decide*, whose infinitive has a future (size 2), it should be worse than with *try*. This depends on the number that negation is given, and on the size of the infinitive in the sentence (finding 74).

*What is stipulated.* That *ingenting* does not have the type o. English *I've read nothing* is good, and Finland Swedish had *Jag har haft ingenting* …, so this differs between languages (finding 81). Also, speakers can lack the second type, and nothing says why.

*A detail.* In Icelandic the example with *reynt* is reported to be ambiguous. It can also mean 'tried to do nothing', where the negation belongs to the infinitive. This is not covered.

*Read:* K. R. Christensen (2005), *Interfaces: Negation – Syntax – Brain*, sections 2.3.13.3 and 2.4 in part. Not read: K. K. Christensen (1986), Svenonius (2002), Engels (2011, 2012), who describes much more variation, also with prepositions and indirect objects.

**80. Why some phrases cannot ask** (`python/lacking.py`). *Ola* can be asked for by a verb, and can also fill the place of a missing verb. *'n* can only be asked for (49, 77). The same goes for an infinitive that lacks its object (78). Is there a common reason?

*The proposal.* Both lack something. For the infinitive, it is an object. For *'n*, it is what makes a pronoun strong, in the sense of Cardinaletti and Starke. Call it e, so *'n* is e ⊸ o. Our words have two devices that involve what is lacking:

1. asking for a phrase that lacks it, (o ⊸ X) ⊸ X,
2. passing on, (c ⊸ A) ⊸ (c ⊸ B), where a word hands on what *its argument* lacks.

The type that would let these phrases ask is (r ⊸ aₖ) ⊸ (o ⊸ (s ⊸ aₖ)). Here the word hands on what *it itself* lacks. This is neither of the two. So the bad order \**prøvde å lese ikke den* came from a type that I should not have used, and nothing has to be said to exclude it. What is complete has nothing to hand on, so *Ola* and complete infinitives are free to ask.

*Then why is* så ikke 'n *out?* An infinitive that lacks something can be taken by an adverb, which passes on the lack. If adverbs treat *'n* in the same way, they pass on e. An o that is passed on can be found later, by a topic or a scrambled object. But nothing asks for a clause that lacks e. Only a verb that is there can take care of it. So the adverbs need no exception for *'n*.

> **Checked** with one and two adverbs. All adverbs take both kinds of phrases and pass on what they lack.

| | |
|---|---|
| *så 'n ikke*, *har ikke sett 'n* | derived |
| \**så ikke 'n* | not derived |
| *så ikke Ola* | derived |
| *Hvem snakket du ikke med?* 'Who did you not talk to?' | derived, with *med* lacking its object |

The last one is why the simplest version does not work, where nothing that lacks something can follow a missing verb.

*Finding 73 again.* There, a clause that lacks c asks for a phrase of its own level, which is the type that has now been given up. I have tested the other version, where the clause cannot ask, and the word that completes level k takes a clause of size k. The table is the same: c can leave for level m if and only if m ≥ k. This is closer to what Williams says, that a clause of size k is embedded when the clause above reaches level k. Assumption (a) is now about the word that completes a level.

*What is left to explain.* Why only a verb that is there can supply e. And *Ola*'s own type, (w ⊸ a) ⊸ (u ⊸ a), is a third device: with u as o ⊸ w, it is type lifting over the missing verb.

**81. Engels on negative shift, and English.** Engels (2009, the working paper version of Engels 2011) compares seven varieties of Scandinavian. This tests the two predictions of finding 79.

| | Crosses a verb | Leaves an infinitive, participle above | Leaves an infinitive, finite verb above in front |
|---|---|---|---|
| Western Jutlandic, some; Faroese | yes | yes | yes |
| Western Jutlandic, others; Icelandic; some Danish | yes | yes | no |
| other Danish; literary style | yes | no | no |
| colloquial style; Norwegian | no | no | no |

1. *Those who reject* har ingenting lest *should reject* har ingenting prøvd å lese*.* This holds. No variety has the second and not the first. The other way round, there are varieties that only have the first. We allow that, since the infinitive can be too big.
2. *It should be worse with future infinitives.* This does not seem right. *Promise* and *plan* are good in Danish and Icelandic: *Hún hefur engan lofað að kyssa*, literally 'She has nobody promised to kiss'. Either negation is higher than the level that I gave it, or these infinitives are small. The number was arbitrary, so this is not a problem for the types, but it takes away the prediction.

*The third column* has a type of its own in our terms, since the verb and the object are then both missing: (o ⊸ (s ⊸ a₁)) ⊸ (s ⊸ a₂), as in finding 78. So it is expected that it can be lacking. That it implies the second column is not explained.

*Most Norwegians.* Engels's Norwegian informants did not accept *har ingenting sagt* at all, not even in a formal style. Garbacz (2014) reports that it is rejected at almost all places in Norway, with one exception in Lofoten, although it is attested in the dialect corpus. So the speakers who accept it are few.

*Not covered:* a negative object that crosses an indirect object (possible only if the verb has not moved) or a preposition. The first may follow from the order in which a verb wants its objects.

*English.* Øystein Nilsen points out that *I've read nothing* is good. So *nothing* is an ordinary object in English, of type o, and has neither of the types of *ingenting*:

| | *nothing* | *ingenting* |
|---|---|---|
| type | o | negation with an object lacking |
| after a participle | good | * |
| before a participle | * | good for some |

This is one choice in the lexicon, and *any* and *noenting* are the same in the two languages. Finland Swedish was like English in 1917 (Bergroth, cited by Engels), but does not seem to be so today.

*Is there a reason for the choice?* English verbs do not move over adverbs, and there is no object shift. So the first type of *ingenting* would be of no use. The Finland Swedish of Bergroth did not have object shift of pronouns either (cited by Vikner). So it may be that negative objects can only be fused with negation in languages where objects otherwise take the place of a missing verb. But French has *Je n'en ai trouvé aucun*, with the verb moving, and the evidence is two varieties. I would not build on this.

*What this costs.* If *nothing* is o, the types do not say how it can negate the clause, as in *She's read nothing, and neither have I*. This has to come from its meaning. Finding 79 has the negation in the type, so the two languages now get it in different ways.

*Read:* Engels (2009), all but the end; Garbacz (2014), *Quantifier movement*. K. R. Christensen (2005) as before. Not read: Engels (2011, 2012).

**82. Is the link between word order and infinitives new?** Findings 75, 79 and 81 say that an object can leave an infinitive only if it is of a kind that can precede a participle in a simple clause. This is a search for earlier versions. At first I did not find it stated. *This was wrong: Engels (2011) states it for negative objects* (finding 83). The rest of this finding is from before I had read that article and Svenonius (2000).

- *Wurmbrand (2015)* comes closest. In her account, clitics and scrambled phrases go to a position that belongs to the lowest, the middle or the highest domain of the clause. If it is the lowest, nothing gets out of infinitives. So a low position and no climbing go together for her as well. The reasons differ. For her, something that has reached its position in the infinitive is frozen there. For us, the position has to be as high as the infinitive is big. She does not connect this to Holmberg's Generalization or participles in the parts that I have read, and she speaks of languages, not of kinds of objects. In a footnote, she asks whether a higher position implies that the lower ones are possible too, in one language.
- *Svenonius (2000), as cited by Fox and Pesetsky (2005).* Icelandic quantifiers cross a participle, and leave control infinitives. Both facts are there, but not the link, in what I have read.
- *Fox and Pesetsky (2005), and Engels after them.* Something that crosses a verb has to stop at the left edge of the verb phrase. To leave an infinitive, it has to do that too. So the implication should follow in their system as well. This is my inference. Engels (2009) has it in her table without a comment.
- *K. R. Christensen (2005)* compares negative objects that leave infinitives to scrambling in German, and has no explanation.

*What can be claimed.* Not the facts, and not that low positions go with no climbing. What may be new is to state it for each kind of object, so that one language can have both kinds, and to connect it to Holmberg's Generalization. Icelandic shows this best: definite objects need the verb to move, and negative ones do not, and it is the negative ones that are known to leave infinitives. Whether definite ones can is still not known (finding 76).

*An asymmetry with Fox and Pesetsky.* In Icelandic, \**Ég setti mörg glös eitur í* 'I put many glasses poison in' is out, and good with a participle. When the verb moves, what it was next to cannot be passed. They derive this, and we do not (finding 81).

*Read:* Wurmbrand (2015), section 5; Fox and Pesetsky (2005), section 5 in part; Engels (2009). Svenonius (2000) and one of the articles by Engels (2011) have been read since (finding 83). Not read: Kayne (1998); Engels's article in *Syntax* (2011).

**83. Engels (2011) and Svenonius (2000).** Both have now been read. They settle the question in finding 82, and they contain a problem for finding 73.

*The link is known.* Engels (2011), in the *Nordic Journal of Linguistics*, says that negative shift across a preposition or out of an infinitive is only possible in varieties that also allow it across a verb that has not moved. This is the first prediction of finding 79. She also has the other implication in finding 81: if the object can leave an infinitive when the verb above has moved, it can when it has not. Both are built into her account: negation can only reach the infinitive or the preposition through the verb. She has two more varieties than in 2009, both Swedish, and both cross a verb and leave infinitives below a participle.

*That it goes by object is half known.* Svenonius shows that in Icelandic, definite objects and bare plurals cannot precede a participle, and that quantified ones can: negative ones have to, and others may. So Holmberg's Generalization is about kinds of movement, and not about languages. The quantified ones also leave infinitives: *Hann hefur margar bækur lofað að lesa*, literally 'He has many books promised to read'. He does not say whether definite objects can. What is left for us is the claim that they cannot, and the reason for the link. This is a prediction that has not been tested.

*The problem: how high, and how far.* For us, an object that leaves a clause of level k goes to a position of level k or higher (finding 73). Svenonius has two facts that do not go well with this:

1. *The position is low.* Quantified objects cannot precede any adverb of the clause: *Hann getur ennþá fáar bækur lesið*, literally 'He can still few books read', but not with *fáar bækur* before *ennþá*. Shifted definite objects do precede adverbs.
2. *They still get out of big clauses.* They leave infinitives under *promise*. For some speakers, they also leave subjunctive clauses, with a complementizer, a subject and a finite verb: *Hún hafði margt viljað að hann gæti keypt*, literally 'She had many wanted that he could buy'. Engels has the same with *ekkert* 'nothing'. Indicative clauses are out for everybody.

A subjunctive clause should be bigger than what is below the lowest adverbs. So finding 73 excludes this, and so does the program for finding 79, where only clauses of size 0 and 1 can be left. In finding 79, I cited that finite clauses are out. That is too strong, but the example there, with *say*, is itself a subjunctive (finding 84).

*Ways out,* none of them tested:

- *Want* passes on what its clause lacks, against assumption (b) in finding 73. We already need this for *høre* in Askim (finding 65). Then it should depend on the verb above, and not only on the mood. All the examples of the two authors have *vilja* 'want'.
- The height of a position among adverbs, and how big a clause something can leave, are two different things. Then finding 73 loses much of its content.
- It is about scope. For Svenonius, this is quantifier raising that can be heard, and what matters is mood. This would explain why indicatives are out. It does not by itself give the link to participles.

I prefer the first, since it makes a prediction: other verbs with subjunctive clauses should differ. (They do, see finding 84, which also shows that the first has to be changed.)

*Another thing that we do not derive.* With a simple verb, the object can only move if nothing is crossed: \**Jón sagði ekkert Sveini* 'Jon said nothing Svein' is out, and *Jón hefur ekkert sagt Sveini* is good. The same goes for infinitives in Icelandic: \**Hann skipaði henni engum að giftast*, literally 'He ordered her nobody to marry'. Our types have two entries here, and either can be lacking (finding 81). That says what is possible, and not why.

*Norwegian.* Svenonius has *Kyssa har jeg ingen av dem* 'Kissed have I none of them', which is good, as with pronouns. The first type of *ingenting* takes a phrase that lacks a verb, so this should be possible. It has not been run.

*Three other papers.*

- *Brody (2018), 'Movement', precedence, c-command.* A manuscript of a few pages. Syntax only builds strings, which are the paths from the top of the tree to each word. A moved phrase can only be added to an earlier part of the same string, so it lands higher. That it is also pronounced earlier needs one more assumption, about when two things have to be next to each other. As here, the lexicon does not fix the order of sisters, and it is not assumed that specifiers come first. Unlike here, there is a structure that is spelled out afterwards. Universal 20 is not discussed.
- *Caha, De Clercq, Starke and Vanden Wyngaerd (2026), The Nanosyntax of the Adjective.* Only parts of 1.2 and 4.1 read. They note that roots in Czech differ in two ways, and that Cinque (2005) has the same two for noun phrases: how high something moves, and how big it is.
- *De Clercq et al., Nanosyntax.* As in finding 30.

*Read:* Svenonius (2000), all but parts of 1.2; Engels (2011), sections 2.4 to 4 and the notes.

**84. Quantifiers out of subjunctives** (`python/subjunctives.py`). This is the problem from finding 83.

*It depends on the verb, or on what the clause means, and not on the form.* The bad example in K. R. Christensen (2005), with 'say', has the verb *hafi*, which is a subjunctive form, though he only calls the clause finite:

| | Verb above | Embedded verb | |
|---|---|---|---|
| *Hún hafði ekkert viljað að hann gæti keypt* | want | subjunctive | good (Engels), for some speakers (Svenonius, with 'many') |
| \**Hún hefur enga peninga sagt að hún hafi fengið* | say | subjunctive | out |
| \**Hún hefur ekkert vitað að hann getur keypt* | know | indicative | out |

So the prediction in finding 83 holds, for one verb. That *hafi* is a subjunctive is my own observation.

*French has the same, and more.* Cinque (2006, chapter 3), after Kayne and Pollock, compares *tous*, *tout* and *rien* with the clitics *en* and *y*:

| Out of | *en*, *y* | *tous*, *tout*, *rien* |
|---|---|---|
| restructuring infinitives (*vouloir*) | good | good |
| other infinitives (*promettre*) | * | good |
| subjunctives (*vouloir*, *falloir*, *exiger*) | * | good for some speakers |
| indicatives (*dire*) | * | * |

His examples are *Il n'a rien exigé que tu fasses* 'He has demanded that you do nothing' and \**J'y veux que tu ailles* 'I want you to go there'. With *dire*, a subjunctive, which then is an order, is marginal, and an indicative is out. He concludes that what matters for the quantifiers is an irrealis context, and notes the parallel with Icelandic. None of De Cat's eleven informants accepted the subjunctives, so this is a matter of some speakers. Adverbs like *mieux* behave as the quantifiers do.

*So height does not decide how far something goes.* (Finding 85 takes this back: French clitics are only high because the finite verb is.) Clitics are higher than these quantifiers, since they precede the finite verb. But the quantifiers go further. Three accounts were tried:

| | Can it give the French table? |
|---|---|
| Position and size decide (finding 73) | no, with any sizes and positions, as long as the clitic is higher |
| Some verbs also pass on a missing object (finding 72) | no, since the clitic then gets out as well |
| Some verbs pass on what quantifiers leave behind, and not what clitics do | yes |

> **Checked** with the words of finding 73, five levels, all sizes for the four kinds of clauses, and all choices of which verbs pass on.

*The third account.* Clitics ask for a phrase that lacks o, and quantifiers for one that lacks q. A verb can want either. Verbs with an irrealis clause or infinitive pass on q. This is possible with the position of the quantifiers as low as it is, since something that is passed on by the verb can go to any level. Topics leave all of the clauses, by finding 73, whatever the verb passes on: they are high. Svenonius's Icelandic facts can be had in the same way: *want*, *promise* and *order* pass on q, and *say* and *know* do not.

*What this costs.*

- It is a description. That there are two kinds of lacking is not new (*'n* lacks e, finding 80), but nothing says why irrealis should go with q. Cinque leaves this open as well. If quantifiers move to where they take scope, as for Svenonius and Sportiche, the reason may be in the meaning, which we do not have here.
- Finding 73 still holds for what verbs do not pass on, such as topics. But assumption (b) now has exceptions in a whole class of verbs. So the ban on improper movement comes from the lexicon to a greater extent than I said.

*The link between participles and infinitives* (finding 82) has to be stated in another way. In finding 75, it came from the level of the object. For these quantifiers, the level is low, and says nothing. The link is now that something can only leave an infinitive if it has a type that asks for a phrase lacking an object. That type also lets it precede a participle. Objects that only shift with the verb do not have it: they fill the place of a missing verb (finding 77). So Icelandic definite objects should still not leave infinitives. For scrambling in German and Dutch, finding 75 can stay as it is.

But a phrase can have the type and come last, and then it leaves without preceding anything. French *personne* may be like this: *Je n'exige qu'elle voie personne* 'I demand that she see nobody' has the same limits as *rien*, for the same speakers, and *personne* follows the verb.

*Not covered.* Subjects cannot leave subjunctives in either language, and objects can. In Icelandic, the quantifier has to be above all the verbs that are not finite. The dative with *sembler* blocks *tous*. Why *promettre* is different for clitics and quantifiers follows here from the infinitive being a full clause, which is assumed.

*Read:* Cinque (2006), *Restructuring and Functional Heads*, chapter 3. Kayne (1975), Pollock (1978) and De Cat (2000) are known through it. *Tous* and *tout* in infinitives and in subjunctives should be checked in Kayne before any of this is used in a paper.

**85. Why quantifiers get out of irrealis clauses** (`python/own_time.py`). Finding 84 let some verbs pass on what quantifiers leave behind. That was a description. Here is an account with levels only, where no verb is special. It replaces the third account in finding 84.

*The mistake in finding 84.* It said that clitics are higher than quantifiers in French. But clitics go with the finite verb, and the finite verb is in front. In infinitives, where the verb stays lower, they are below negation and next to the verb: *ne pas le faire*. So the place of the clitic itself is low, and the finite verb takes it along.

*The levels,* by what the clause still lacks:

| Level | | Size of | Place of |
|---|---|---|---|
| 0 | no subject yet | restructuring infinitives | clitics |
| 1 | a subject, but the event is not placed in time | infinitives under *promettre*, irrealis clauses | quantifiers |
| 2 | the event is placed in time | indicative clauses | higher adverbs |

Something leaves a clause only for a place that is at least as high as the clause is big (finding 73). This gives the table in finding 84. The same numbers give the word order: a higher adverb, the quantifier, the clitic and the verb, in this order, in infinitives, and with the clitic and the finite verb in front in finite clauses. With a clitic of level 2, both come out wrong.

> **Checked** for one clitic, one quantifier and one adverb, all orders of the words. For the finite clause, the clitic and the verb are one word.

*What this gets back.* Assumption (b) in finding 73 needs no new exceptions. Position and reach go together again, as in finding 75. It also fits Svenonius: quantifiers in Icelandic are above the verbs that are not finite and below all adverbs, and they leave infinitives and irrealis clauses.

*Why should quantifiers be at level 1?* This has to come from their meaning. A quantifier needs a predicate of events to work on. Once the event has been placed in time, or the clause has become something that one can believe or say, there is none. Svenonius has a similar idea. Wang (2024) proposes this for scope in English and Greek: *every* combines with predicates of events, clauses under *make sure* are such predicates, and clauses under *believe* have propositional content and are not. So *every* gets out of the first and not the second. In our terms, a quantifier asks for a phrase that lacks an object *and* a time. This is one requirement, and it gives both how high it can be and how far it can go. The types in the program have levels, and do not have this in them yet.

*Why should clitics be at level 0?* They would need a phrase that lacks its subject. This is the old division between the Specified Subject Condition and the Tensed S Condition (Chomsky 1973, from memory): some things stop at a subject, and others at tense.

*Problems.*

1. *Greek.* Farkas and Giannakidou (1996), now read, say that an account with time will not do for the scope of *every*. 'Suggest' and 'make sure' both have complements about the future, and only the second lets *every* out. For them, it depends on whether the subject brings the event about. Moreover, only subjects get out in Greek, and in French and Icelandic only objects. So scope that is not heard seems to be something else than quantifiers that move. But then Wang's account supports ours less than it seems to.
2. *Icelandic 'say' with a subjunctive* has to be of level 2. That fits the meaning, since what is said can be true or false. Whether its time is independent, I do not know: its tense is said to agree with the verb above.
3. *French* en. Kayne has *N'en presque rien dire* 'to say almost nothing about it' (cited by Cinque), where *en* is above *rien*. Then *en* should be able to leave infinitives under *promettre*, and it does not. The pattern is literary. *Le* cannot be separated from the verb like this, but the table in finding 84 is about *en* and *y*.
4. *The sizes were chosen* to fit the table. What is not chosen is that the order and the reach have to agree. An independent test would be time adverbs: a clause that quantifiers leave should not take one that conflicts with the verb above. (Finding 86 does this, and the test has to be put differently.)

*Read:* Farkas and Giannakidou (1996), *How clause-bounded is the scope of universals?*, sections 2 to 6 in part; Wang (2024), *Semantics of finite complement clauses and scope islandhood*, sections 1, 2.1 in part, 4 and 5.

**86. Time adverbs.** Finding 85 says that quantifiers leave clauses whose event is not placed in time, and that these should not take a time adverb of their own that conflicts with the verb above. All data here are from the literature, and no source has a quantifier and a time adverb in the same sentence. So this tests the sizes, and not the sentences themselves.

*As it was put, the test fails.* In infinitives about the future, a second adverb is fine: *Leo decided yesterday to tame an elephant tomorrow* (Wurmbrand 2015), and Icelandic *Í gærdag vonaðist hún til að lesa bókina á morgun* 'Yesterday she hoped to read the book tomorrow' (Sigurðsson, *Mood in Icelandic*). Negative objects leave infinitives under *promise* and *plan*, which are of this kind.

*Put in a better way,* the question is whether the clause can choose its time. Infinitives and subjunctives cannot be in the past of the verb above, unless they have a perfect:

| Clause (Icelandic, Sigurðsson) | *tomorrow*, *tonight* | *yesterday* | Quantifiers get out |
|---|---|---|---|
| infinitive under 'hope' or 'regret' | good | * | yes, under 'promise', 'order', 'try' |
| subjunctive under 'think' | good | * | not known |
| subjunctive under 'say' | should be good | only with a perfect | no, in the one example, which has a perfect |
| subjunctive under 'want' | not given | not given | yes, for some |
| indicative under 'discover' | not given | good | no, under 'know' |

*What holds up.* The indicative is different from the rest: it can be placed in time freely, and nothing gets out. Infinitives cannot, and quantifiers get out. So the line between levels 1 and 2 has support that does not come from quantifiers. The smallest infinitives do not even take *tomorrow*: *Leo tried to tame an elephant (\*tomorrow)*. This fits the line between 0 and 1.

*What does not.* For Sigurðsson, all subjunctives in argument clauses depend on the verb above for their time, also under 'say' and 'think'. So time does not separate 'say' from 'want', and finding 85 needs that. Two ways out:

1. *The perfect.* The bad example has *hafi fengið* 'has received', and the perfect places the event in the past of 'say'. The good ones have no perfect. But French has a perfect in *Il aurait tous fallu que tu ne les aies pas vus* (Sportiche, cited by Cinque), and *tous* gets out.
2. *Content.* It is not about time, but about whether the clause is something that can be true or false, as for Wang. Then 'say' is out also without a perfect. But for some speakers of French, *tout* gets out under *croire* 'believe' with a conditional (*Ils auraient tout cru que je mangerais*, from Pica, cited by Cinque). That is content, with a time that depends on the verb above.

So neither covers both languages. Speakers may differ in where the line is.

*The sentence that decides for Icelandic* is one under 'say' without a perfect, with the negative object in the clause above: *Hún hefur ekkert sagt að hann gæti keypt*, meant as 'She has not said that he could buy anything'. I made it up from the two examples in finding 84, so it has to be checked by a speaker. If it is good, it is about time. If it is bad, it is about content.

*For finding 85,* the levels and the program are as before. What is less certain is what level 2 is.

*Read:* Sigurðsson, *Mood in Icelandic* (lingbuzz 000579), sections 2.5 in part, 3.3 in part, 3.4 and 4; Wurmbrand (2015), as before.

**87. Has the link between Universal 20 and Holmberg's Generalization been made before?** I have looked for it with a number of searches and in the texts that I have. I have not found anyone who states it, but half of it was there in 2003.

| Source | Universal 20 | Holmberg's Generalization | Link |
|---|---|---|---|
| Nilsen (2003), chapter 3 | not in this chapter | An object cannot cross the verb "because it is the VP itself, or rather an XP containing it, that moves" | no, but see below |
| Cinque (2005) | What moves contains the noun, and moves to the left | not found in what I have seen of it | no |
| Cinque (2009), *The fundamental left-right asymmetry of natural languages* | The same, and the same for the verb with mood, tense and aspect | not mentioned | no, but it is one step away |
| Fox and Pesetsky (2005) | not mentioned | The order in one domain is kept in the next | no |
| Williams (2003) | not mentioned (finding 29) | From shape conservation, according to a review | no |
| Medeiros (2018) | The orders that a stack can sort | not mentioned | no |
| Abels and Neeleman (*Linear asymmetries and incremental parsing*) | From parsing | not mentioned | no |

For the last three, "not mentioned" rests on searching the text for the terms, and for Williams on finding 29 and the review.

*The closest.* Cinque (2009) takes Universal 20 to the clause. The same 14 orders are found for mood, tense, aspect and the verb, and "the same parameters (with VP in place of NP)" account for them. One of these parameters is that no phrase moves that does not contain the noun. With VP in its place, no phrase moves that does not contain the verb, except perhaps one for focus. He also has the pattern for adverbs, circumstantial phrases, auxiliaries, and the clitics of Greek, which come in one order before the verb and in two after it.

If this held for objects as well, an object could not cross an adverb without the verb. This is Holmberg's Generalization, and it is what Nilsen (2003) says about weak pronouns: what seems to be a moved pronoun is a moved phrase that contains the verb. Cinque does not take this step. He says nothing about objects that shift, nor why Dutch and German objects can cross adverbs without the verb. Still, a reader who knows both could make the link without our system, and it is likely that somebody has thought of it. It should be presented as a step from these two, and not as something out of nowhere.

*What is ours, as far as I can see:*

1. In those accounts, the condition on what moves is stated. Here it follows from words being used as they are heard, with nothing waiting that can act.
2. There is one theorem for both (finding 52). They do not use the same half of it, though. 2-1-3 is out because nothing foreign comes in between. Objects before adverbs are out because an object that is not complete cannot wait.
3. The difference to scrambling comes from the object being complete or not.

So "one source" is right for the theorem, but not for a single condition. Finding 46 is a bit too short on this. And that weak pronouns are not complete is an assumption about words, as is the claim that phrases in the noun phrase can be complete.

*Not seen:* Müller's and the other comments on Fox and Pesetsky. Nilsen (2005) has been read since, and does not mention Universal 20 (finding 88). Works that cite both Cinque (2009) and Holmberg (1999) have not been searched for one by one.

*For the papers:* Cinque (2009) should be cited where the noun phrase and the clause are said to be alike. That the 14 orders are found outside the noun phrase is his observation. The step to objects can be claimed as "to my knowledge", with Nilsen (2003) as the source of one half.

**88. Nilsen (2005) on Fox and Pesetsky, and whether the criticism applies to us.** Read in the draft of August 2004 (lingbuzz 000022), which is all of the text but not the printed version.

*The criticism.* Phases keep an order that has been fixed. But what the order is when it is fixed depends on movement within the phase, and this has to be allowed in some cases and excluded in others. An account of when it is allowed would itself be an account of Holmberg's Generalization. So phases are consistent with it, but do not derive it.

*Does the same hold here?* In part. Theorem 4 says that an object that is not complete obeys the generalization. That Norwegian objects are not complete is an assumption, and it does most of the work, as the empirical paper says. If one asks why Norwegian and not Dutch, we have nothing to offer either. There are two differences:

1. We assume one thing about a kind of phrase, and it holds wherever the phrase is used. Fox and Pesetsky need the same object to stop at the edge in one construction (topics) and not in another (object shift). But we have left topics out, so this comparison has not really been made.
2. The assumption has an effect elsewhere. If no phrase with a verb in it is complete, an adverb cannot follow a phrase with a nonfinite verb either.

*His problems, one by one:*

| Problem for phases | Here |
|---|---|
| The subject blocks the object, as the verb does, but the verb can precede the subject | Follows, if the verb wants its arguments in a fixed order. No domain is needed |
| *Meg vanligvis bare svarte ikke Jens*: verb and subject invert below adverbs | Needs a stipulation about focus particles. The topic is an object, so the sentences are not among the 49 judgements |
| *det meg* only with an adverb after it | Stipulated. No better than phases |
| *Lagt på bordet har jeg dem aldri*, and other fronted verb phrases | Left out |
| Quantifiers obey the generalization in Norwegian, and the reverse in Icelandic | Described, with different types (findings 79 and 81) |

So the first is a point for us, and the third is not. The fourth is where a theory of topics would be tested.

**89. The Dutch clusters again: *gaan zwemmen is*, and 2-1-3 in Dutch.** Two gaps in the empirical paper.

*Gaan zwemmen is.* That *gaan zwemmen* as a whole works as a participle used as an adjective is the proposal of Barbiers, Bennis and Dros-Hendriks (2018), as reported by Van Craenenbroeck, van Koppen and van den Bosch (2019, p. 356, n. 26), who follow them, and who also mention Zwart (2015). The first of these has not been read itself.

*2-1-3 was not tested in the atlas.* Van Craenenbroeck et al. say that the two reports of 2-1-3 were errors (p. 341), but also that the order was left out of the interviews, since it had not been found before (p. 342, n. 6). Our first paper said this, but the empirical paper did not. So the atlas is weak evidence against 2-1-3.

*And it exists.* Ackema and Neeleman (2025), *2-1-3 orders in Dutch verb clusters*: *Mooi om dit te kunnen hebben meemaken* 'Great to have been able to experience this', besides *te hebben kunnen meemaken*. That *kunnen* is verb 2 is shown by its form and by the interpretation. About a third of 500 speakers accepted such orders in a study by Cavirani-Pots (2020), which they cite. For them, verb 1 has to be *hebben*, both verbs have to look like infinitives, and neither can be focused. They derive it by inversion after syntax.

*Here:* *kunnen* has the type of a verb that asks for a phrase that lacks it, as in *embrasse souvent Marie*, and *hebben* passes on what is lacking.

- That this depends on verb 1 is as expected, since passing on is a property of single words.
- That *hebben* must look like an infinitive, and that neither verb can be focused, does not follow.
- Verb 2 is not a participle here, so finding 61 was wrong to connect 2-1-3 with participles only.

So the ban on 2-1-3 is not a fact about what we find. It is about what we find as long as no word asks for a phrase that lacks it. If this type is available to any verb, the ban says little about clusters, and the interesting question is why it is so rare there.

*Read:* Ackema and Neeleman, sections 1, 2 in part and 6; Van Craenenbroeck et al., sections 2 to 4 in part and the notes cited.

**90. Raising without movement, and the arguments that it is movement** (`python/raising.py`). Findings 70 and 72 have the passive and control without movement. Can raising be done in the same way, and what about reconstruction?

*The types.* *Seem* takes a phrase that lacks a subject, and gives one that lacks a subject. In other words, it passes on. What is passed on can be a person (s), or a quantifier, (s ⊸ t) ⊸ t. A subject can ask for a phrase that lacks a person, and an indefinite can also ask for one that lacks a quantifier.

| Lacking | *Someone seems to win* |
|---|---|
| a person | some(x, seem(win(x))) |
| a quantifier | seem(some(x, win(x))) |

This is what is called semantic reconstruction (Cresti 1995, Rullmann 1995), with passing on in place of a trace of a higher type. With two raising verbs, the scope between them needs one more entry, (s ⊸ t) ⊸ (((s ⊸ t) ⊸ t) ⊸ t).

*Binding and scope go together.* In *At least one soldier seems to himself to be likely to die in every battle* (Fox 1999), the subject only has high scope. This follows, as *himself* asks for a phrase that lacks a person.

*Finding 69 has to be corrected.* It says that a quantifier only binds pronouns that come after it. But Fox gives *Someone from his class seems to every professor to be a genius* as good with *his* bound, and ??*Someone from his class shouted to every professor to be careful* as marginal. The new condition is:

> A quantifier only binds a pronoun if it is heard before the phrase with the pronoun is used.

A quantifier that is lacking is used by the lower verb, and this comes after *every professor*. *Shout* uses its subject itself, and it comes before. So the contrast is derived, and the bound reading only has low scope. The program also has *Someone from his class praised everyone* and *Someone from his class seems to have praised everyone*, both without the bound reading. The second is a prediction, and I have no report of it. The condition should also help with *His mother, every man loves* (69), but this has not been tried.

*Condition C.* Fox's argument against semantic reconstruction is that *A student of David's seems to him to be at the party* only has high scope. Our types derive low scope too, and there is no Condition C here. One possible way out is Reinhart's Rule I: a name is out where a bound pronoun would mean the same. With the new condition, *A student of his seems to David …* has *his* bound by *David* with low scope only. So the name would be excluded with low scope only, which is the correlation. Fox (n. 13) mentions this idea, from Chierchia and Sharvit, and doubts that it extends to plain low scope. Here the two are the same mechanism. But Rule I is assumed and not derived, and nothing in the program implements it. The judgement is not solid either: 8 of 12 speakers had the contrast (Fox, n. 36).

*Older claims about reconstruction.*

- May (1977): *Some politician is likely to address John's constituency* is ambiguous, from lowering. Later, this became the choice of a lower copy.
- But low scope is much less general than this predicts. Partee (1971) notes that *Nobody is certain to pass the test* does not mean that it is certain that nobody will. Lasnik (1998, 2019) adds *every* and *no* with several predicates, and says that lowering is blocked with basically everything but indefinites. Chomsky (1995) notes that *everyone seems not to be there yet* lacks the reading with negation above *everyone*, and concludes that A-chains do not reconstruct.
- For us, this is good news. If only indefinites have the second type, it is a property of words. If raising is movement that leaves a copy, the restriction is unexpected. But it is stated here, and not derived.

*Other arguments that raising is movement:*

| Argument | Here |
|---|---|
| *There* and idioms: *There is certain to be an argument over that* (Partee 1971), *The cat is quite likely to be out of the bag* (Lasnik) | Passing on. *Seem* asks nothing of what is lacking. *There* is in the program, idioms are not |
| Floated quantifiers: *The girls seem all to like chocolate* (Sportiche 1988, example from Johnson) | *All* can be an adverb that takes a phrase that lacks a subject, a known alternative. Sportiche's account has a problem with \**The kids were praised all*. Not tried |
| A subject that binds into the matrix clause, such as *seems to himself* | Derived, see above |
| Case and the subject position: *she* gets nominative from *seems* and its role from the lower predicate | Nothing to explain, if the lower predicate only says that a subject is lacking. Case is not covered |
| Dative *si*: \**Gianni si è stato affidato*, \**Gianni si sembra non fare il suo dovere*, but *Gianni è stato affidato a se stesso* (Kayne 1975, Burzio 1986, Rizzi 1986) | **Not derived.** See below |

*Dative* si *is the real problem.* It cannot be bound by the subject of a passive or a raising verb. For Rizzi, this is since *si* comes between the subject and its trace. Here, a passive that lacks a dative and a subject has the same type as an active verb that does, so *si* can apply to it. The types do not say where a subject comes from, and *si* seems to care. But Rizzi's account has problems too: Romanian *îsi* is good with passives, though not with raising verbs. Dobrovie-Sorin (2006) proposes that *si* applies in the lexicon, before the passive. This is close to what we want: an operation on verbs that has to come before other operations. With *seem*, the distinction in finding 65, between an argument of the verb's own and something that is passed on, may be enough. None of this has been worked out.

*Not covered:* sentences where the subject comes last. *Seems to win someone* is derived with these types, as nothing says that the subject has to ask.

*Read:* Fox (1999), sections 1, 3, 4 and 7; Lasnik (2019), a handout, from which May, Partee, Chomsky and Lasnik (1998) are cited; Dobrovie-Sorin (2006), *The SE-anaphor and its role in argument realization*, section 2.2, from which Kayne, Burzio and Rizzi are cited; Johnson, *Transformational Grammar*, on quantifier float, from which Sportiche is cited; Ruys (2011), *Semantic reconstruction and the interpretation of chains*, sections 1 to 3 in part. *Not read:* Sauerland and Elbourne (2002), *Total reconstruction, PF movement, and derivational order*; Boeckx (2001), *Scope reconstruction and A-movement*; Jacobson (1990), *Raising as function composition*; Barss (1986); Belletti and Rizzi (1988).

**91. The arguments from derived subjects** (`python/derived_subjects.py`). Finding 90 left idioms, floated quantifiers and dative *si* open.

*Idioms.* If *the cat* as a part of an idiom has a type of its own, *likely* passes it on, and *try* does not, as it needs its subject.

*Floated* all. With the type of an adverb, (s ⊸ t) ⊸ (s ⊸ t), *The girls seem all to like chocolate* is derived. \**The kids were praised all* is not, since *praised* is a functor and cannot be kept until *all* comes. It has to be stated that the verb phrase does not ask for *all*, as it does for some adverbs.

*Dative* si. Let e be the external argument of a verb, and s a subject, wherever it comes from. Passives, raising verbs and adjectives only lack an s.

| | Asks for | Active | Passive | Adjective | Raising |
|---|---|---|---|---|---|
| *si* | d ⊸ (e ⊸ t) | yes | no | no | no |
| Romanian *îşi* | d ⊸ (s ⊸ t) | yes | yes | yes | no |
| *herself* | the same, and with a complement lacking too | yes | yes | yes | yes |

This agrees with the facts in Dobrovie-Sorin (2006), but the types were written with these known. *Si* is then a voice, like the passive (70). Finding 70 had one type for reflexives and passives with s only, and that is too simple for *si*.

**92. Raising and Reinhart and Reuland (1993)** (`python/derived_subjects.py`). Øystein Nilsen asks for a connection to a proper theory of binding, and prefers this one. It was compared to our types in finding 65, but not for raising.

- *Two kinds of predicates.* For them, the subject of *seem* belongs to the syntactic predicate of *seem* and not to the semantic one. Condition A is about the first, and Condition B about the second. For us, the first is what the type says is lacking, and the second is what the meaning applies to. They differ whenever something is passed on.
- *Si.* In note 43, they say that \**Gianni si sembra …* is not about chains. *Si* affects the argument structure of the verb, and *sembrare* has no external argument. This is finding 91, so that is not new.
- *Condition B* is a condition on the meaning of the verb (Jacobson, 67). It allows \**Lucie seems to her to be beyond suspicion* with *her* as Lucie, since Lucie is not an argument of *seem* in the meaning. They have the Chain Condition for such cases (this application of it is my inference). For us, it is the condition in the pronoun from finding 67: it is not the subject of what it takes. This excludes the sentence, as it is about the type. So the two places for the condition in finding 67 match their two conditions. English must then have the second one too, for verbs, where finding 67 only had it in the word.
- *Condition C* does not exist for them. They refer to Reinhart (1983) and Grodzinsky and Reinhart (1993), which is the way out in finding 90. But it compares derivations, and finding 67 follows Jacobson in avoiding this.

*A problem for finding 90.* Fox also has *His father seems to every boy to be a genius* with *his* bound. The subject is not an indefinite, so it should not be able to be passed on as a quantifier. *Solved in finding 93.*

*Read:* Reinhart and Reuland (1993), section 4, 5.1.2 in part, 6.2 and the start of 6.3, for this. Reinhart and Siloni (2005) not yet.

**93. Choice functions** (`python/choice.py`). Øystein Nilsen asks whether choice functions for indefinites (Reinhart 1997 and others) are relevant. They are, and they replace a part of finding 90.

*The idea.* An indefinite is an individual that is picked out by a function, f(student), so it has the type s, like a name. What has scope is that there is such an f. A raising verb then only passes on s. The second types for quantifiers in finding 90, and the extra one for scope between two raising verbs, are not needed.

*Conditions.*

- The noun is interpreted where the phrase is used, as in finding 90.
- The f can be closed around a phrase that lacks at most a subject, or by a verb that uses the phrase. This is my formulation. For Reinhart, it is anywhere.
- Nothing between f and its closure binds into the noun. This is from Schwarz (2001), who needs it for *No candidate submitted a paper he had written*.

*Results.* All the scope and binding facts from Fox (1999) and Lasnik (2019) that we had come out.

- *Every* and *no* only have high scope, as they are not individuals. They are functors and cannot be kept, so no verb can ask for them. In finding 90, this was stated.
- *His father seems to every boy to be a genius* is no longer a problem. *His father* is an individual, and it is used after *every boy*.
- *Seems to himself* only has high scope, since f is also in an argument of *seem*.
- In *A student of his seems to David to be at the party*, *his* can be bound only with low scope. This is what we need for Condition C, and it depends on the condition from Schwarz. Without it, *his* can be bound on both readings (checked).

*Problems.*

- *At least one soldier* has low scope in Fox's example, but does not have scope out of islands, and Reinhart does not count modified numerals.
- Schwarz notes that with this condition, choice functions do little that a quantifier with free scope does not. For us, the difference is in the type.
- *A certain* does not obey the condition.

*Read:* Reinhart (1997), 6.1, 6.2, 6.4 and 6.5; Winter (1997), 3.3.4, 3.4.2, 3.5 and the part of 4.6 on binding; Schwarz (2001, long version), sections 1 to 4; Mirrazi (2025), 1 to 4. Not read: Kratzer (1998), Chierchia (2001), Schwarz (2011).

**94. Condition C in the literature.** Øystein Nilsen suggests that Condition C is something more foundational, and asks for a search. This is about the literature. The proposal at the end is not implemented, and the paper has not been changed.

*Where it comes from.*

- *Reinhart (1983), Grodzinsky and Reinhart (1993):* a name is avoided if binding would give the same meaning. The draft assumes this.
- *Schlenker (2005):* a description should not contain more than is needed (*Minimize Restrictors!*). A pronoun is a minimal description, so a name is redundant if its referent is already salient. The same principle excludes *the small American President*. It allows *He forced Peter to hire John's girlfriend*, where the name disambiguates. Schlenker argues that Reinhart's principle does not cover this.
- *Bruening (a draft on left-to-right processing):* Schlenker's principle, with words processed from left to right. A referent is active when it is mentioned, until the phase that contains it is finished. This gives precedence together with command.
- *Bruening (2019, a draft):* binding conditions also hold for coreference, against Reinhart.

*Reconstruction.*

- The correlation between low scope and Condition C (Romero, Fox) is disputed. Keine and Poole (2018) argue that in Hindi, low scope is possible without Condition C, but an opaque reading of the noun is not. Sharvit and Lechner have proposed the latter correlation (as cited by Keine and Poole).
- Sternefeld (2001) and Ruys (2015) derive Fox's correlation without lower copies (also as cited there). The draft has to discuss these.
- Experiments on questions disagree. Adger et al. (2017) and Bruening and Al Khalaf (2019) question the effect (as cited by Stockwell et al.). Stockwell et al. (2021) find it, with 223 speakers. I have found no experiment on raising.
- Barker and Shan's book, which also has delayed evaluation, expects no Condition C effects under reconstruction, and takes the facts to be unsettled.

*A proposal (mine, Claude's, not tested).* A name is bad if its referent is active when the noun phrase is interpreted. In *A student of David's seems to him to be at the party*, the noun is interpreted late on the low reading, when *him* has been heard. For the high reading, the set has to be known where f is closed (93), which is before *him*. This gives Fox's correlation without comparing derivations. It would mean that the noun is interpreted where f is closed, and not always where the phrase is used, as finding 93 has it.

It also leaves room for a third case: the noun is interpreted early, and f is closed late. This is low scope with a transparent noun, and there should be no Condition C effect. This seems to be what Keine and Poole report for Hindi. For English, Fox does not report it, but he does not separate the two either, and four of his twelve speakers had no contrast.

*Read:* Schlenker (2005), sections 1 and 2 and most of 3; Bruening's first draft, section 2; Bruening (2019), 1 and 2 in part; Keine and Poole (2018), section 3 and 4.2 in part; Stockwell et al. (2021) in part; Barker and Shan, 6.3. Not read: Sharvit, Lechner, Sternefeld, Ruys (2015), Romero, Adger et al., Bruening and Al Khalaf, Davis on Salish, and Lasnik on Thai and Vietnamese, where Condition C is said to be weaker.

**95. Condition C and integrity from when a noun is interpreted.** `names.py` tests the proposal in finding 94, and the Condition C section of `paper/raising.tex` has been rewritten around Schlenker (2005).

- *Condition (Claude's formulation):* a noun is interpreted at some point from where its phrase is heard until the phrase is used, and not below the point where its f is closed. Pronouns, names and the world depend on the context at that point.
- *Names (Schlenker):* a name is bad if its referent is already in the context.

*Results.* Integrity and the time condition of finding 93 no longer have to be stated. The program gives the reported scopes for all the sentences of `choice.py`. This replaces what finding 93 says, that the noun is always interpreted where the phrase is used.

*A student of David's seems to him to be at the party:* low scope is possible only if the noun is interpreted early, that is, if it is transparent. If the noun has to be interpreted exactly where f is closed (*strict*), low scope is excluded, as Fox reports. Without *strict*, we get the pattern that Sharvit, Lechner, and Keine and Poole report, where Condition C goes with opacity. Fox does not separate the two, so this is open.

*He praised a student of David's* is bad with high scope as well, since the noun cannot be interpreted before it is heard. This answers an objection in Fox (n. 13).

*Problems.*

- In questions (*Which picture of Harry did he frame?*), the noun can be interpreted early, so there should be no effect. Stockwell et al. (2021) find one.
- If *his* is bound in *Someone from his class seems to every professor to be a genius*, the noun should be opaque. No judgement, and it may be wrong.
- Names that disambiguate, epithets and differences between languages are not in the program.

**96. Trapped subjects.** *How likely to win is someone from New York?* has only high scope (Barss 1986; here from Ruys 2011). This is an argument for movement, since the subject no longer c-commands the lower position. It was missing from the raising paper, and is now argument 5.

*Test* (`names.py`, `TRAPPED`). If *f* only has to be closed above the noun, low scope is derived, which is wrong. It is not derived if *f* can only be closed around a phrase when the indefinite has been heard before the phrase is over. The same goes for *See everyone, someone did* (Huang 1993, from Ruys). All earlier results are as before.

So the condition in finding 95 gets a third part: the noun is interpreted no later than the end of the phrase that f is closed around. The fronted phrase simply lacks a subject, so there is no unbound trace, which is a problem for other semantic accounts according to Ruys.

*A prediction that could be wrong:* order matters and not c-command. A subject that follows the whole predicate without fronting, as in languages where subjects come last, should have only high scope. Not checked.

*Not read:* Barss, Huang, Sauerland and Elbourne (2002), and van de Koot (2004, the site breaks the connection).

**97. Raising in the Ask-or-Keep calculus.** Øystein Nilsen wants the syntax of the raising paper to be cast in AK. The draft had the types, but not the rules. `ak_raising.py` has the rules of the formal paper and nothing else, apart from Domain (noun phrases are single words here). All constructions in the paper are derived, and the bad ones are not.

- *Subjects.* *She* and *someone* are atoms, s, and are kept. *She seems to win* uses the subject once, when *seem to win* is complete.
- *Quantifiers and scope.* To have low scope, a subject has to wait, and nothing waits that can act. *Every coin* is a functor and has to ask at once. An indefinite with low scope has to be an atom, and this is what choice functions make possible. So Lasnik's generalization follows from the principle behind word order.
- *Time.* The points mentioned in findings 95 and 96 are those of the derivation: heard (Hear), waiting (Keep), used (Ask).
- *Words after the verb.* *Herself* and *every battle* are functors, so a verb before them has to ask for their type. This is in the lexicon, as there is no lifting.

*Too much is derived:* with s as an atom, *seem win she* is possible, and so is a subject before *how*. The first is a possible order for some languages, and English has to exclude it. The second is about questions, which the formal paper does not cover. When and where f is closed belongs to the meaning and not to the calculus.

**98. Cases to investigate: subjects that come last.** Now a point in section 5 of the raising paper. In a language where the subject follows the whole predicate, compare *seem win someone* and *seem win every child*.

- *Scope:* the indefinite should only have high scope (finding 96). Low scope would refute the condition on time.
- *Order:* the indefinite can come last with the usual types. The quantifier needs a predicate that asks for a quantifier. So we expect languages where only the first is possible, and not the opposite.

*Candidates:* Malagasy (quantified subjects occur, Keenan 2007; the article allows indefinite readings, Paul, Giusti and Lebani 2022), Tzotzil and Fijian. Indefinite subjects after the verb are restricted in some Mayan languages. If the order comes from fronting the predicate, only the second point is a test. Known from abstracts and search results only.

**99. Raising and the Level Embedding Conjecture** (`python/raising_levels.py`). Øystein Nilsen asks whether finding 73 fits with the paper on raising. As it was, it did not say. In finding 73, the ban on improper movement needs assumption (b), that verbs do not pass anything on, and raising verbs do. With one type t for all clauses, \**She seems that wins* was not excluded.

*Solution.* Verbs can pass on. What matters is which words inside the complement do. The words up to the level m where a subject is asked for have to pass on a lacking subject, already in simple clauses. The words above m never see one there, so there is no evidence that they pass it on. If they do not, no phrase bigger than m lacks a subject.

| Size of the complement | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| All words pass on | yes | yes | yes | yes |
| Words up to 2 pass on | yes | yes | yes | no |

This is Williams's table for one m, with verbs that pass on, and for one and two raising verbs. It replaces (b) in finding 73 for subjects. Finding 100 does the same for clitics, quantifiers and topics.

*Not excluded:* \**She seems wins*, with a finite complement of level 2. Williams's generalization does not exclude it either, if the subject is of level 2. *Exceptions* are lexical: a *that* that passes on. The quantifiers in findings 84 and 85 remain a problem.

*In the papers:* The conjecture is not mentioned in the empirical paper or the formal one. It is now in section 3 of the raising paper.

**100. Level embedding when verbs pass everything on** (`python/one_level.py`). Finding 99 replaced assumption (b) of finding 73, that verbs pass nothing on, but was only tested for subjects. Here it is tested for clitics, quantifiers, objects and topics. No verb is special, and all of them pass on whatever is lacking.

> **Rule.** What is lacking is of a kind, and each kind x has one level m, where it is asked for in a simple clause. The words up to m pass on x, and the words above m do not.

*Result.*

| Out of | Clitic (0) | Quantifier (1) | Topic (3) |
|---|---|---|---|
| restructuring infinitive (0) | yes | yes | yes |
| other infinitive (1), irrealis clause (1) | no | yes | yes |
| indicative clause (2) | no | no | yes |

This is the French table of finding 84, with the sizes and places of finding 85, which were chosen to fit it.

> **Checked** for levels 0 to 3: x leaves a clause of size k if and only if k ≤ m. With a clause inside a clause, the biggest one decides. If x and y leave the same clause, the lower of the two decides. The orders of verb, object and one or two words above it are the same as in finding 75, so the link between word order and infinitives is kept. One order of words was tested for the embedded clauses, that of English.

*What it costs.* One kind can only have one level. If a clitic and a topic leave the same kind of gap, the words up to the topic pass it on, and the clitic then gets out of everything. So there have to be different kinds, and a verb must be able to lack any of them. Finding 84 needed this for *o* and *q*, for other reasons. It is the difference between A- and A-bar-movement, as a difference between types. In finding 73, one kind was enough, but raising verbs were impossible there.

*What this says about learning.* A child who knows where something is heard in simple clauses knows which clauses it can leave, apart from the sizes of the clauses.

*Later decision (Øystein Nilsen, 27 December 2026):* A-bar movement gets a separate treatment, with hypothetical reasoning. The column for topics then does not belong here. A topic would leave a hypothesis behind and not something that verbs pass on, which may be why it is of another kind. This has not been worked out.

*Not solved:* why there should be different kinds, for clitics and quantifiers. The Greek and Icelandic problems of finding 85 are as before.

**101. Level embedding for objects, when verbs pass on** (`python/leaving.py`). This was done at the same time as finding 100, in the session for the empirical paper, and the two agree: something leaves an infinitive of size k only if the words up to k pass it on. What is new here is that the place of the object and the words that pass on are varied independently, that all orders are tested for clauses with an infinitive, and that objects which the verb asks for are included.

| | O X V in a simple clause | Leaves an infinitive of size k |
|---|---|---|
| asked for by its verb | no | never |
| asks at level p, words pass on up to m | if p is 1 or more | if and only if k is at most m |

> **Checked** for all orders of the words, with sizes and levels up to 2.

If words only pass on what they pass on in simple clauses, m is the highest level where objects are found, and this is Williams's generalization. It differs from his if objects have several places: what counts is the highest one, and not the one that the object goes to.

*A problem with topics.* They leave finite clauses, so *that* passes on what they lack. If that were the same as what scrambled objects lack, these could leave finite clauses too. So the two have to be of different kinds. Finding 73 does not have this problem, since the condition there is about each position.

*In the paper:* section 8 of the empirical paper. The Polish examples with and without *żeby* (Wurmbrand 2015, (6c,d)) show the effect of one word inside the infinitive with the same verb above.

*Simple clauses in Italian and Polish.* If something leaves infinitives of size 1 or more, it should be separable from its verb by an adverb or an auxiliary in a simple clause.

| | Separated in a simple clause | Source |
|---|---|---|
| Italian clitics | yes, *L'ho già scoperto* | Cinque (2006, p. 62, n. 62) |
| Polish clitics | yes, *Piotr mu go wczoraj zwrócił* | Marušič, Mišmaš and Žaucer (2024), (12e) |
| Polish full objects | not found | Wiland (2009, p. 107) has *Jan szybko książkę posłał Marii*, with the adverb first |

The last one is a real test. If Polish objects cannot precede any adverb or auxiliary without the verb, the assumption about simple clauses is wrong, since they leave the infinitive under *postanowił*. The sentence to ask a speaker about is *Jan książkę wczoraj przeczytał* (constructed). Haider and Szucsich (2021) say that all 24 orders of *Marek dał Ewie kwiaty* are good, so it would be surprising if it were bad.

*Read:* Wiland (2009), section 1.1 and chapter 4 in part; Marušič et al., section 3 in part; Haider and Szucsich (2021), sections 1, 2 and 3.1 in part. Not read: Witkoś (2007), Bondaruk (2004), Kupść (2000).

**102. Quantifier movement in Icelandic** (`python/icelandic.py`), with verbs that pass everything on (finding 100). The facts are those of Svenonius (2000) and Engels (2011) in findings 81 to 84, and one from K. R. Christensen.

*The types.*

| | Type | |
|---|---|---|
| *ekkert* 'nothing' | (q ⊸ a) ⊸ a₁, or the place of the object of a missing verb | only asks |
| *margar bækur* 'many books' | the same, and o | asks, or is asked for |
| *bókina* 'the book' | o, and can shift over adverbs when the verb is missing | is asked for |
| *bækur* 'books' | o | is asked for |

What a quantifier leaves behind, q, has level 1. Verbs pass it on, and so do the words at the edge of infinitives and of subjunctives under *want* (size 1). Adverbs and indicative clauses (level 2) do not.

*Result.* English words stand for the Icelandic ones, and capitals for a finite verb in front.

| Derived | Not derived |
|---|---|
| has nothing read, has many read, has read many | \*has read nothing, \*has the-book read, \*has books read |
| has not many read | \*has many not read |
| has nothing told Svein, TOLD Svein nothing | \*TOLD nothing Svein |
| has many promised to read | \*ORDERED her nobody to marry |
| has nothing wanted that he could buy (some speakers) | \*has nothing known that he can buy |

> **Checked:** 17 good and 7 bad strings, all as reported. The subject is left out. The types were written with the facts known, so this is a fit.

*What is new.* Findings 81 and 83 could describe \**sagði ekkert Sveini* 'said nothing Svein' and \**skipaði henni engum að giftast* 'ordered her nobody to marry', but gave no reason. One claim covers both:

> Only a verb that is there can lack q. A phrase that is missing its verb does not lack q as well.

So when the verb is in front, *ekkert* can only stand where the verb wants its object, after the indirect object. When there is a participle, the participle can lack q, and *ekkert* is free to come first. It is the same claim as in finding 80, where only a verb that is there can supply what a weak pronoun lacks. So quantifier movement and Holmberg's Generalization are mirror images in Icelandic: a weak pronoun needs a verb that is there to its left, and a moved quantifier needs one to its right. This also gives the effect that Fox and Pesetsky derive from order preservation (*setti mörg glös eitur í*, finding 82). Varieties like Faroese, where *nothing* also leaves infinitives when the verb is in front, need one more type (finding 81).

*In situ.* According to Christensen (2005, handout from Lund), *Ég hef fengið engin stig* 'I have received no points' is good if it means 'I scored zero points', but it cannot negate the sentence. *Engin stig* before the participle has both readings. So negation goes with the type that asks, and the amount reading goes with o. This corrects findings 79 and 81: \**has read nothing* is out only as sentential negation.

*Predictions* (no source has them):

1. Definite objects and bare plurals do not leave infinitives: \**hefur bókina lofað að lesa*. This is still the missing test from finding 76.
2. *Hefur engum skipað henni að giftast*, literally 'has nobody ordered her to marry', should be better than the bad sentence with the finite verb in front.
3. *Hann lofaði engum að giftast*, with *promise* in front, should not mean 'He promised to marry nobody'.

*Objects and subjects.* If *bókina* is complete, it can be kept until the participle comes, and then \**has the-book read* is derived. So objects must lack something (finding 54). In the raising paper, subjects are atoms, and are kept until the lower verb comes. So subjects and objects differ in this. As Øystein Nilsen points out, it is hardly universal, and then it is lexical variation. The raising paper now says so, with a suggestion: a learner has a reason to assume that a phrase can wait only if it is heard before what takes it. Then objects that wait should mainly be found where the object precedes the verb. Not checked.

*Not covered:* subjects cannot leave subjunctives; heavy quantified phrases do not move well; and *say* against *want* is by the size of the clause, which findings 85 and 86 do not settle.

*Read:* K. R. Christensen (2005), *Quantifiers and Phases* (handout, Lund). Svenonius (2000) and Engels (2011) as in finding 83, not reread. Rögnvaldsson (1987) is only known through Christensen, since the copy could not be opened.

**103. Quantifier movement in Icelandic, with whole sentences** (`python/icelandic_orders.py`). This was done independently of finding 102, and the condition below is essentially the one there. There are more examples here, and findings 104 and 105 derive most of the condition. Findings 79 to 86 left two things open: why a quantifier cannot follow a main verb that has moved, except as its own object, and how it can be low in its clause and still leave big clauses. Here the examples of Svenonius (2000) and Engels (2011) are derived with real words.

> **Condition.** A quantifier can ask for a phrase that lacks an object, (o ⊸ P) ⊸ Q, where P is a nonfinite verb phrase. It cannot ask for a phrase that lacks a verb as well.

*What it gives* (finding 106 changes the part about auxiliaries). A finite auxiliary takes the participle or infinitive, and leaves no missing verb behind. A finite main verb asks for a phrase that lacks it. So a quantifier is good after an auxiliary, and not after a main verb, unless it is the object of that verb:

| After an auxiliary | After a main verb |
|---|---|
| *hefur ekkert sagt Sveini* 'has nothing said Svein' | \**sagði ekkert Sveini* |
| *hefur mörg glös sett eitur í* 'has many glasses put poison in' | \**setti mörg glös eitur í* |
| *hefur engum skipað henni að giftast* 'has nobody ordered her to marry' | \**skipaði henni engum að giftast* |
| *hefur engan lofað að kyssa* 'has nobody promised to kiss' (Engels) | \**lofaði engan að kyssa* |
| *þarft ekkert að segja* 'need nothing to say' | *las ekkert* 'read nothing' |

> **Checked** for 46 judgements. Seven other orders of the same words are derived, with the finite verb first, and they are all ordinary sentences without quantifier movement.

*For finding 102.* Two of its predictions are in the sources, and both come out right. Svenonius' (46c), *Hann hefur engum skipað henni að giftast*, is only '?', while (46d), with the finite verb in front, is out. Engels' (25b), \**Hún lofaði engan að kyssa*, is bad. Negative objects after a participle, which are out here, are out only as sentential negation, as finding 102 says.

*The condition is replaced in finding 104,* where most of it follows from the types.

*Compared with Svenonius.* He proposes that quantifier movement and case compete for one position when there is no auxiliary. That covers the same examples. Engels's pair shows that nothing has to stand in between the verb and the quantifier. The present account does not mention case, and the difference is one that we need anyway, between verbs that ask for a phrase that lacks them and auxiliaries that do not. It should also bear on parasitic gaps, which are bad after a main verb, but these have not been looked at.

*Variation is in single entries.*

- Faroese and some varieties of Jutlandic have *lofaði engan að kyssa* (Engels). There, a quantifier also takes an infinitive that lacks its object where the main verb is missing. This is the third type of finding 81. That no variety has this type without the others still does not follow.
- Speakers who let quantifiers out of subjunctives have a complementizer, a subject and a subjunctive verb that pass on that an object is lacking.

*The low position is not a problem any more.* Finding 85 had to say that infinitives under 'promise' and irrealis clauses have the same size. With finding 101, the question is only which words pass on. Quantifiers precede nonfinite auxiliaries (*mun mikið hafa viljað lesa*) and *að* (*þarft ekkert að segja*) in simple clauses. So these words pass on, and they are all that there is in *lofað að lesa*. Quantifiers do not precede subjects in simple clauses, or any adverb. So speakers have no evidence that the words of a subjunctive clause pass on, and this is where they differ. Infinitives are good for all speakers who move quantifiers at all.

This also supports the prediction in section 8 of the empirical paper: the objects that leave infinitives are the ones that precede a nonfinite auxiliary without their verb.

*A prediction.* An infinitive with an adverb or a negation of its own should not let a quantifier out, since quantifiers never precede adverbs: 'He has many books promised to read not', meant as 'He has promised not to read many books'. In Icelandic, the infinitive then precedes the negation (*lofaði að lesa ekki*). I have not found this in the literature, and it should be checked with a speaker, together with the sentence in finding 86.

*What is stipulated.*

- The condition. It fits finding 80, where a phrase that lacks something does not itself fill the place of a missing verb, but it is not derived from it.
- Nonfinite verbs do not ask for a phrase with a moved quantifier, so the quantifier is above all of them (\**mun hafa mikið viljað lesa*).
- Negative objects are not o. Only definite objects shift over adverbs.
- Why no speaker lets quantifiers out of indicatives. The entry is the same as for subjunctives, on another verb form. Finding 86 is about this.

*Not covered:* subjects of the lower clause, clauses with an adverb in the infinitive, verb movement inside infinitives, \**tala um engan* and pied-piping, small clauses, noun phrases, and meaning. The examples were known when the types were written, and some words have been replaced by others of the same kind.

*Read:* Svenonius (2000) and Engels (2011), as for finding 83. Section 2 of Svenonius, on scope, only in part.

**104. The condition of finding 103 from types and AK** (`python/one_type.py`). Finding 103 says that a quantifier can ask for a phrase that lacks an object, but not for one that lacks a verb as well. That is too complex, and also too strong. One half of it follows from types that are simpler than the ones used there, and the other half is variation.

*The types.* What a verb in front leaves behind is now a phrase that lacks a word of the verb's own type, v, and not an invented atom. All verbs in front are (v ⊸ Y) ⊸ F.

| Word | Type | v |
|---|---|---|
| *sagði* 'said' | (v ⊸ Y) ⊸ F | D ⊸ (O ⊸ fin) |
| *talaði* 'spoke' | (v ⊸ Y) ⊸ F | PP ⊸ fin |
| *Sveini*, after a verb in front | (y ⊸ Y) ⊸ ((D ⊸ y) ⊸ Y) | |
| *við* 'with', after a verb in front | O ⊸ ((PP ⊸ fin) ⊸ fin) | |
| *ekkert* 'nothing' | (O ⊸ X) ⊸ X′ | |

Noun phrases are lifted, as *Ola* in *Jeg så ikke Ola*, and quantifiers have this type too.

*What follows.* A phrase that lacks two things lacks them in an order.

- *Sveini* takes the place of the missing verb with its argument filled, which leaves v ⊸ (O ⊸ fin). The verb is lacking first, and the object after it, since the object is the verb's.
- *ekkert* needs O ⊸ (v ⊸ …), with the object first. AK cannot change the order, so \**sagði ekkert Sveini* is out.
- With *við*, the object is the preposition's, and it does come first: O ⊸ (v ⊸ fin). So *talaði engan við* can be derived if X can be v ⊸ fin. The same goes for infinitives, as in *lofaði engan að kyssa*.
- After an auxiliary, there is no missing verb, and *hefur ekkert sagt Sveini* is good.

> **Result** (made more precise in finding 105). When the main verb is in front, a quantifier can never cross another argument of the verb, whatever X is. It can cross a preposition or an infinitive if X can be a phrase that lacks a verb of that kind, and this can vary.

*This is what Engels (2011) finds* (her table 5, for eight groups of speakers of Scandinavian):

| Crossing, with the main verb in front | Groups that allow it |
|---|---|
| an indirect object | none |
| a preposition | West Jutlandic (both groups), Icelandic |
| an infinitive | West Jutlandic (one group), Faroese |

In finding 103, the preposition was excluded for everybody, but *Ég talaði engan við* is only '?' for Svenonius. So the condition was wrong there, and the types are better.

> **Checked** for 52 judgements, with X = v ⊸ fin for prepositions only (Icelandic). The four ways of choosing between prepositions and infinitives give the four patterns. If X can be a phrase that lacks any of the seven verb types used, \**sagði ekkert Sveini*, \**setti mörg glös eitur í*, \**talaði ekkert við hann um* and \**skipaði engum henni að kyssa* are still out.

*What it depends on.*

- Noun phrases do not pass on that an object is lacking (finding 105: this is not needed). If *Sveini* could also be O ⊸ (v ⊸ fin), the bad order would be derived. All other words that pass this on take the phrase with the gap as their own argument: verbs, prepositions, *að*. Noun phrases do not.
- A verb asks for its indirect object first. This is just the base order.

*What is still stipulated.* Which X a variety has, here that Icelandic has prepositions and not infinitives; that quantifiers are below adverbs and nonfinite verbs, while definite objects can be above them, and bare nouns above nothing; that a variety with X = v ⊸ fin also has nonfinite X (Engels' other generalisation); and that indicatives let nothing out.

*Not sure:* *setti bókina ekkert í* 'put the book nothing in' is derived, with an object that shifts by itself and a quantifier out of the PP. Svenonius' (43e) is bad with a bare noun, *eitur*, which cannot shift for us. He expects the definite one to be bad too, but does not give it.

*Read:* Engels (2011), sections 2.2 to 2.4 and table 5.

**105. Noun phrases may pass on** (`python/one_type.py`). Finding 104 assumed that noun phrases do not pass on that an object is lacking. The aim was to derive this, but it turns out that it is not needed.

*Two ways to make types.* The words here have a basic type, and types that are made from it by lifting, A to (A ⊸ Y) ⊸ Y (also with a rest, as in finding 104), and by passing on, A ⊸ B to (c ⊸ A) ⊸ (c ⊸ B). So let noun phrases have all of these, like other words.

> **Observation.** Lifting and passing on always give a type that asks for a functor first. A noun phrase is basically an atom. So it never gets a type that asks for an object first, and never is o ⊸ (v ⊸ fin) by itself.

*Why this is enough for \**sagði ekkert Sveini*.* If *Sveini* passes on that an object is lacking, it asks for a phrase that lacks the object. But nothing follows *Sveini*. The only word that asks for the object is *sagði*, and it is in front. In AK, nothing can be made from no words. In *hefur ekkert sagt Sveini*, on the other hand, *sagt* follows. In general:

> The phrase that a quantifier asks for has to contain the word that asks for the object.

This also covers *talaði engan við* and *lofaði engan að kyssa*, where that word is *við* or *kyssa*.

*What now depends on the variety.* In \**setti mörg glös eitur í*, \**talaði ekkert við hann um* and \**skipaði henni engum að kyssa*, the word that asks for the object does follow. If noun phrases pass on, the first two are out only if X does not include phrases that lack the verb in question. So:

| | Noun phrases do not pass on | Noun phrases pass on |
|---|---|---|
| X as in Icelandic, only v = PP ⊸ fin | all 52 judgements right | all 52 judgements right |
| X with every v | *Sveini*, *eitur í*, *við hann um* and *engum henni að* still out | only \**sagði ekkert Sveini* still out |

So finding 104 claimed too much. That a quantifier does not cross an indirect object with the verb in front is derived for all varieties. That it does not cross other noun phrases or prepositional phrases is derived for Icelandic from its X, and other varieties are possible in principle. Engels does not test these.

> **Checked** with the 52 judgements, and with every X for the indirect object. No type made by up to three steps of lifting and passing on asks for an atom first.

*AK is needed for this.* In linear logic with hypothetical reasoning, *Sveini*, D, does have the type o ⊸ (v ⊸ fin): assume an object and the verb, and give them all to the verb. So \**sagði ekkert Sveini* would be derived there. This is worth remembering for A-bar movement, which does cross indirect objects with the verb in front, and which gets a separate treatment with hypothetical reasoning.

*Still an assumption:* that lifting and passing on are the only ways to make types. A lexicon could list o ⊸ (v ⊸ fin) for a noun phrase. It would then be the type of a phrase with a gap for something that no word in the phrase asks for.

**106. Scope in Icelandic** (`python/icelandic_scope.py`). Svenonius (2000) says that quantifier movement in Icelandic is quantifier raising that can be heard. So where a quantifier is, and what its type is, should tell us its scope. Here the words have meanings, and the readings are computed from the derivations.

*Two kinds of noun phrases,* from the raising paper (findings 93 and 95):

| | Type | Scope |
|---|---|---|
| Individual: *bókina*, and indefinites like *margar bækur* as f(books) | o, or lifted from o | f can be closed anywhere above the place where the phrase is |
| Quantifier: *ekkert*, *hverju vitni*, and *margar bækur* when it has moved | asks, (o ⊸ X) ⊸ X′ | where it asks, and nowhere else |

A quantifier after a participle is asked for by the participle, and has scope just above that verb. A moved one asks for a phrase that lacks its object and a verb, o ⊸ (v ⊸ fin), as in finding 104.

*Finite auxiliaries are now like other verbs in front,* and leave a missing verb behind. In finding 103, they did not, but scope shows that they do: *getum engum lögreglumönnum boðið* 'can no policemen invite' means that we cannot, although 'can' comes first. This also makes things simpler. A moved quantifier always asks for a phrase that lacks a verb, and a variety chooses which verbs. That it is above all nonfinite verbs (\**mun hafa mikið viljað lesa*) was a separate stipulation in finding 103, and now follows from the type.

*Result* (Svenonius' numbers; glosses in the word order of Icelandic):

| | | Reported and derived |
|---|---|---|
| 51b | has wanted read many books | many > want, want > many |
| 54a | has many books wanted read | many > want |
| 27a | has wanted that he could bought many | many > want, want > many |
| 54b | has wanted that he could many bought | want > many |
| 54c | has many wanted that he could bought (some speakers) | many > want |
| 53a | has shown every witness some pictures | both |
| 53b | has some pictures shown every witness | some > every |
| 53c | has every witness shown some pictures | both |
| 52a, b | read not three books; read three books not | both; three > not |
| 56a | has various nothing said | various > no |
| 37c, 39c | can nobody invited; need nothing to say | no > can; no > need |

> **Checked** for 14 sentences with readings and 12 with word order only. The types were written with the facts known.

*What follows, and what Svenonius has to say about it.*

- Movement fixes scope, because a moved phrase is a quantifier. Unmoved indefinites are free, because they are individuals. So there is no need for two registers, one with silent movement and one without, which is his proposal. He mentions the other way out himself for (53c), with a reference to Reinhart.
- Only quantified phrases move, and not definites or bare plurals. The type of a moved phrase, (o ⊸ X) ⊸ X′, cannot be made by lifting an o, since what it gives is not what it asks for. A definite object is only an o. This was stated before.
- *Every witness* in (53b) can only have low scope. Svenonius leaves open how it is interpreted. Here, the participle asks for it.

*Negative objects after a participle* were simply out in finding 103. Now they are in, with low scope only: *hef fengið engin stig* 'I scored zero points', and not 'I have not received any' (Christensen 2005). Svenonius says the same about Norwegian: *Russerne har valgt ingen* only has narrow scope, and *Jeg har kysst ingen* is odd because that meaning is. So Norwegian has the quantifier that the participle asks for, and accepts no missing auxiliary. The bad order follows from the scope that sentential negation needs.

*One more entry for Icelandic.* Before the participle, *engin stig* has both readings, but in Danish only the high one (Christensen). An entry (o ⊸ part) ⊸ ((part ⊸ fin) ⊸ q), with scope below the auxiliary, gives this. The order is the same, and nothing else in the table changes, except that 37c and 39c get a second reading. It may be needed for (54b) too: Svenonius' gloss, 'that the number could be high', suggests can > many, and without this entry, we only get many > can.

*Predictions* (not found in the sources, for a speaker of Icelandic):

1. *Few*, *no* and *every* are not individuals. In *Hann hefur viljað lesa fáar bækur*, only want > few should be possible, unlike with *margar*.
2. *Many* cannot move out of an indicative clause, but should have high scope from inside it, in *Hún hefur lengi vitað að hann getur keypt margt*.

*Problems.*

- \**höfum hverju vitni nokkrar myndir sýnt* (55b) is derived. Svenonius gives it as bad, but *hef ýmsum ekkert sagt* as good, with two moved phrases in the same order. I see no difference that the types could use.
- English and Finland Swedish have both readings for negative objects after the participle. The participle's quantifier only gives the low one, so they need another type.
- Definite objects and *three books* shift over adverbs, but *few books* does not (50b). Individuals do and quantifiers do not, which fits, but the numeral is from another example, and *margar bækur* has not been checked.
- This does not explain why nothing moves out of indicatives.
- *Kysst har jeg ingen*, with high scope, has a fronted participle, and is left out with the rest of A-bar movement.

*Read:* Svenonius (2000), all of section 2, and *On Object Shift, Scrambling, and the PIC*, sections 1 and 2; Christensen (2005), section 2.3.5; Engels (2011), notes 1 and 12. She has narrow scope for *lovet ingen kager at købe* 'promised no cakes to buy' in Danish, with the negative object inside the infinitive, as for (54b).

**107. Raising out of finite clauses.** Finding 99 says that such raising needs a word like *that* which passes on a missing subject. The literature (hyperraising) shows that there are such words, and that it varies word by word.

| | Across a complementizer | Without one | Source |
|---|---|---|---|
| Brazilian Portuguese | yes, *que* | | Martins and Nunes |
| Lubukusu | *mbo* yes, *-li* no | yes | Carstens and Diercks (2013) |
| Lusaamia | *koti* no | yes | the same |
| Shona | *kuti* no | yes | Diercks et al. (2023) |
| Zulu, Logoori | yes, *ukuthi*, *ndɪ* | | Halpert, in Diercks et al. |
| Cantonese, Vietnamese | yes, *waa*, *rằng*, with some verbs only | | Lee and Yip (2021) |

*What supports finding 99.* The complementizer decides in Lubukusu, and the verb in Cantonese. These are the two places where our types can differ. Phases need clauses that are not phases, or stop being so. Idioms survive (Portuguese, Zulu, Logoori, Cantonese), so the subject is lacking and not a null pronoun. Only subjects are raised across *waa*, not objects.

*Two facts that are easier here than with case.* In Zulu and Logoori, raising is possible out of finite clauses and impossible out of infinitives. And it is optional, which Fong (2019) leaves unexplained. For us, nothing forces a subject to raise, and the rest is what *seem* takes.

*Low scope.* Logoori *someone* can be raised when the person is unknown, as in English. This goes with section 5 of the paper. Poole (2022, handout) points out that readings of this kind are not direct evidence for reconstruction.

*Learning has to be changed.* Finding 99 only looks at simple clauses. Martins and Nunes suggest that children got raising in Brazilian Portuguese from embedded finite clauses with null subjects. So these can also be evidence that a complementizer passes on a subject. Ura (1994) has proposed a connection between null subjects and hyperraising. Sundaresan and Greeson (Tamil) argue against it in both directions. That Tamil has null subjects without hyperraising is no problem here. The other direction would be: raising across a complementizer in a language without null subjects in embedded clauses.

*For Williams:* the ban cannot be universal for subjects. For us, it is what one gets without special evidence.

*Not covered:* raised subjects that the verb does not agree with (Zulu, Logoori); accusative subjects in Mongolian; null subjects in AK.

*Read:* Lee and Yip (2021) and their handout; Martins and Nunes, sections 1 to 3; Carstens and Diercks (2013), sections 1 to 6 and part of 7; Diercks, Mountjoy-Venning and Hernandez, draft of 2022, parts of 1 to 4; Fong (2019), section 1 and parts of 2 and 3; Poole's handout. Not read: Halpert (2019), since the publisher's site was down, Nunes (2008), Ura (1994), Sundaresan and Greeson, Zeller (2006).

**108. Parts and time** (`python/parts_and_time.py`). AK looks like linear logic with a stack of open arguments. But the stack does not do all the work. If functors could be kept, all orders would be derived, and the formal paper has to assume that they are not. If they are not kept, but open arguments can be supplied in any order, all orders are derived too (43). Here, the stack and the ban on keeping functors are one and the same axiom. The system is a *mereotopology*, a theory of parts and of what is connected, with time added to it.

*The primitives* are *part of*, *heard before* and *lacks*. What something lacks is given by its type: an A ⊸ B lacks an A. Something has been heard when all its words have been heard. Two things are *connected* if they share a word, or if a word of one comes right after a word of the other. Something is *self-connected* if it does not consist of two things that are not connected. Here, this means that it is an unbroken string.

| | Axiom | In AK |
|---|---|---|
| 1 | *Part of* is reflexive, transitive and antisymmetric | |
| 2 | *Connected* is reflexive and symmetric, and what is connected to a part is connected to the whole | |
| 3 | Things consist of words, and words are heard one at a time | The words to come have an order |
| 4 | Everything is part of one whole | Every word is used |
| 5 | Anything larger than a word consists of something and what it lacks | A functor takes its argument |
| 6 | Things share parts only if one is part of the other | No word is used twice |
| 7 | If something has been heard, lacks something, and has not been taken itself, the next word is part of what it lacks | Open arguments form a stack, and functors are not kept |
| 8 | Domains are self-connected | Domain |

1 and 2 are the usual axioms, known as ground mereotopology, and 2 follows from what *connected* means here. The others are added for word order.

> **Theorem.** A string can be derived as a B in AK if and only if there are things that satisfy the axioms, and the whole is a B.

*Proof.* By 3 to 6, the things form a tree with two branches at each node, where one branch is a functor and the other its argument. This is the tree of the main theorem (52). T_j(w) is the j-th argument of w, and w makes a new thing with each of its arguments in turn. Leave domains aside at first. Then it is enough to show that 7 says the same as the conditions (i) and (ii) there.

*From 7 to (i).* Let x come between w and the last word of T_j(w), and let T_k(w) be the first argument of w that has not been heard when x is the next word. Then k ≤ j. What w has made with its earlier arguments has been heard, and lacks T_k(w). So x is in T_k(w).

*From 7 to (ii).* Let T_j(w) lack something. If its last word came before w, there would be a next word when T_j(w) has been heard and has not been taken. But nothing is what it lacks, so this word cannot be part of it.

*From (i) and (ii) to 7.* Let y have been heard, lack something, and not have been taken, and let x be the next word. Suppose first that y gets what it lacks. Then it consists of a word w and its first k − 1 arguments, and T_k(w) has not been heard. So x comes between w and the last word of T_k(w), or is that word. By (i), x is in one of the first k arguments. The others have been heard, so it is in T_k(w). Suppose instead that y does not get what it lacks. It is not the whole, since there is a next word. So it is itself an argument that cannot wait, T_j(w), and by (ii), its last word comes after w. Since y has not been taken, some earlier argument of w has not been heard. So the last word of y comes between w and the last word of that argument, against (i). Hence, this case does not arise.

*Domains.* By 8, the words of a domain are an unbroken string. So 7 holds for the things in it as if it stood alone, and for the others as if it were a single word. This is what Domain gives, by the corollary on domains in the formal paper. ∎

*Examples.* A Dem N is out by 7, since A lacks an n, and Dem is not part of one. \**Jeg har 'n ikke sett* is out in the same way: *'n* lacks something, nothing has taken it yet, and *ikke* is not part of what it lacks. In N Dem A, N lacks nothing, so 7 does not say what comes after it.

*What is gained.* Finding 43 split the principle that nothing waits that can act into two parts, that a need is there when the word that has it is heard, and that what was needed last is met first. Axiom 7 says both at once. That complete phrases can be kept does not have to be said, since 7 is not about them. And there is no listener, no store and no stack. 4 and 8 are the same idea as 7, see finding 111.

*What is not.* 7 is still an assumption. It is the principle of the formal paper in other words, about what comes next instead of what can wait. The types still have to say what lacks what, and which words complete a domain. (*Correction:* at first, I also wrote here that the axioms have no proofs. But each structure that satisfies them is one proof in AK, see finding 110.)

*What the axioms do.* Without 7, all orders of a hierarchy are derived. Without 8, the words of an object can be mixed with others: with an adverb, a verb and [Dem A N], this happens in 17 of 42 orders. Without 6, nothing changes for a hierarchy, since each type is wanted in one place only, and nothing can be shared. (4 and 6 together are the linearity of linear logic.)

*Parts are not enough without time.* N Dem A and A Dem N are mirror images of each other. They have the same parts, and the phrase of A and N has the same hole, with Dem in it. So parts and connection cannot tell them apart, but only the first is derived. If nothing may have a hole at all, there are 4, 8 and 16 orders of three to five words, as with a single stack in 43.

*Knots do not fit.* Draw a line from each word's place in the hierarchy to its place in the string. Dem N A and A Dem N then have one crossing each, and one picture is the other turned round. As braids, they are conjugate, so they give the same link when the ends are joined. But only the first is derived. Of the 14 orders of four words, 6 are no longer derived when they are turned round. So it is not the crossings that decide.

*A-bar movement.* Without 6, something can be part of two things when neither of these is part of the other. This is an alternative to supposing a gap. Finding 110 compares the two, and finding 111 says when something can be shared. (*Correction:* at first, I wrote that this is what movement is in Adger (2025), who has parts instead of sets. It is not. There, a phrase that moves becomes part of something higher, which contains the first whole, and this kind of sharing is excluded.)

> **Checked** with random types against the two stores of finding 45: more than 450,000 strings of two to six words, some with words that want functors, and some with up to two domains. There was no difference. The lexicons behind the corollaries of the formal paper also give the same orders. That 4 to 6 only leave trees was checked by trying all sets of things over up to four words.

*Read:* the entry *Mereology* in the Stanford Encyclopedia of Philosophy, in part, for axiom 1. Axiom 2 is only known to me through a summary of the Wikipedia article *Mereotopology*, which follows Casati and Varzi (1999), *Parts and Places*. For Adger (2025), see finding 110. Not read: the book by Casati and Varzi; Pianesi and Varzi (1996), *Events, Topology, and Temporal Relations*, which could not be opened. According to a summary, they get time from the parts of events, and that would bear on 3.

**109. Hypothetical reasoning: first or last** (`python/right_rule.py`). In AK, a word can lack something, but there is no rule that says when a string of words does. ⊸ has a rule on the left, Ask, and none on the right. Finding 40 left open whether it should have one, and A-bar movement will need something of the kind, since a filler asks for a clause with a gap. Such a rule says that a string is an A ⊸ C if it gives a C when an A is supposed. But where does this A go?

| | To prove | it is enough to prove | |
|---|---|---|---|
| First | Δ ; Ω ⊢ A ⊸ C | Δ, A ; Ω ⊢ C | The A has already been kept, so it is complete |
| Last | Δ ; Ω ⊢ A ⊸ C | Δ ; Ω, A ⊢ C | The A is heard after the string |

First is the usual rule of linear logic, and the one in finding 40. But it does not go well with AK. *A Dem* becomes an n ⊸ d, because N A Dem is a d. A word of type n ⊸ d can also be followed by its N, while A Dem N is out. So a string can no longer do what a word of the same type can, and cut (48) is lost.

> **Theorem 1.** Take a hierarchy in which every phrase is complete, and add First. (a) The orders are still those without 2-1-3. (b) If cut is added as well, they are the separable orders. (c) If functors can be supposed too, and wait until they act, all orders are derived.

| Words | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| (a) | 5 | 14 | 42 | 132 |
| (b) | 6 | 22 | 90 | 394 |
| (c) | 6 | 24 | 120 | 720 |

*Proof.* (a) Nothing asks for a functor, so the rule is never used.

(b) An order is separable if it is a single word, or can be divided in two separable parts, where all the words in one part are higher than all those in the other.

*These orders are derived.* I show that a separable order of the words i to j is an l_{j+1} ⊸ l_i, or an l_i if j is the lowest word of all. A single word has this type. Otherwise, there are two parts, with the words i to k and k + 1 to j. By induction, they are an l_{k+1} ⊸ l_i and an l_{j+1} ⊸ l_{k+1}. Two *words* of these types give an l_{j+1} ⊸ l_i in both orders: the l_{j+1} that is supposed has been kept, so the lower word can take it at once, and the higher word can take what this gives. So by cut, the two parts do the same.

*No others are.* Only complete phrases are supposed, and each word takes one and gives one. So no string lacks two things, and every type that is proved, and hence every type that is cut, is an l_i or an l_j ⊸ l_i. Let an l_i stand for the words from i and down, and an l_j ⊸ l_i for those from i to j − 1. I show by induction that if Δ ; Ω ⊢ B has a proof, and each type in Δ, Ω is replaced by a separable order of its words, the result is a separable order of the words of B. When a functor F asks, what it takes from Δ is lower than all the rest, and F is higher than what it takes from Ω. So Δ, F, Ω is separable, and it takes the place of what F gives, with the same words. With cut, too, a type is replaced by a separable order of its words. First only leaves out some words, and the other rules change nothing.

(c) Let x₁, …, xₙ be the words in the order in which they are heard, and suppose x₂, …, xₙ. What is supposed has no order, so each of the words can get what it lacks. So x₁ is an x₂ ⊸ (… (xₙ ⊸ l₁)). By cut, it can then take the others as they come. ∎

So here, the 14 orders of Cinque, the 22 of Steedman (2, 29) and all 24 only differ in what can lack something: words, strings of words as well, or strings that can also lack a functor.

*Why it goes wrong.* First belongs to another arrow. Ordered linear logic (51) has both, and each has its own rule on the right (Polakow 2001, p. 57):

| Here | In Polakow | It takes its argument from | What is supposed comes |
|---|---|---|---|
| ⊸ | ↠ | what has been kept, and what comes next | last |
| ⇝ | ⊸ | only what has been kept | first |

A word that lacks an A can get it before or after. If a string gives a C when the A comes first, this says nothing about what happens when it comes last. The other way around, there is no problem: a complete phrase that comes last could as well have been kept from the start.

> **Theorem 2.** With Last, cut holds, and so a hierarchy has the same orders as before. This is also so if ⇝ is added, with its own two rules.

*Proof.* Leave domains aside at first. The proof is by induction on the type that is cut, and then on the two proofs. I show it for a string that can use what has been kept: if Δ ; Ω ⊢ A and Δ′ ; Γ, A, Γ′ ⊢ B, then Δ, Δ′ ; Γ, Ω, Γ′ ⊢ B. As usual, one goes up in the second proof until A is heard, and then in the first until A is made. The case that matters is where A is an E ⊸ C, made with Last and used by Ask. Then there are proofs of Δ ; Ω, E ⊢ C, of Δ₁ ; Γ₁ ⊢ E and of Δ₂ ; [C] Γ₂ ⊢ B. Put Γ₁ in the place of E in the first, and the result in the place of C in the third. This gives Δ, Δ₁, Δ₂ ; Ω, Γ₁, Γ₂ ⊢ B, with two cuts of smaller types. (With First, the E would be in front of Ω, while Γ₁ comes after it.) If A is an E ⇝ C, the E has been kept in both proofs, and one cut is enough. ∎

With domains, the proof still works if what is supposed last is never part of one. This has to be required, since what has been kept cannot get into a domain. If Dem completes one, *V Dem A* must not lack an n, because N V Dem A is out.

*What Last gives.* In a hierarchy, only strings in the order of the hierarchy lack something: *Dem A* does, and *A Dem* does not. The 41 lexicons of finding 108 have the same orders as before. (With First, two of them get 3-1-4-2.) And some types are no longer needed. In the formal paper, the adverbs between a verb and its object have a second type, by which they pass on that the verb is missing. With Last, this type follows from the first one.

*What it costs.* With either rule, a word passes on what its argument lacks, whether or not its type says so. Then it cannot be said that Italian *non* and French *vouloir* do not. With the types of the empirical paper, \**lo voglio non vedere*, \**lo me dà*, \**lo me ha dato*, \**je le veux voir* and \**il le me donne* are derived. With Last, the type in finding 40 that puts the verb before its object does not do so any more, either. So the formal paper could use this rule, but the empirical one could not, and I would leave ⊸ without it. This is no gap in the logic, since the rule could be added at no cost to cut or to the 14 orders. But only without it can words differ in what they pass on.

*A-bar movement.* Last is of no use to fillers. In *Who did you see yesterday?*, the gap is not at the end: V X O is out, so with Last, V X does not lack an object. With First, it does. So what a filler asks for has to be the other arrow. This is what the notes on A-bar movement have (`ABAR.md`, not yet in main): words have ⊸, and a filler asks for an x ⇝ C. The reason given there is Romance clitics. This is a second one, and it comes from the logic: if ⊸ had First, cut would be lost. Polakow has the same division. In his parser for relative clauses (p. 149), words have the ordered arrows, and *whom* asks for an np ⊸ snt, with the arrow that is ⇝ here.

> **Checked:** theorem 1 for three to six words. Cut with random types, also with words that want functors: with First, it was lost 949 times in about 61,000, and with Last, never in about 84,000, some of them with domains and some with ⇝. That the adverbs do not need their second type, for four and five words.

*Is it new?* The two arrows and their rules are Polakow's. I have not found theorem 1 anywhere, but I have only searched briefly.

*Read again:* Polakow (2001), sections 2.6, 4.1 and 10.8.

**110. Proofs and parts** (`python/proofs_and_parts.py`). Finding 108 gets the orders of AK from axioms about parts and time. Øystein Nilsen asks how these compare to the logic, and whether Adger's (2025) syntax, which has parts instead of sets, is the same system as AK. The logic and the axioms turn out to have the same structures. Adger's system is a different one, but his notion of a part suggests a shorter axiom.

*The logic and the axioms.* In a proof in AK, each Ask makes one thing from a functor and its argument. So every proof gives a structure.

> **Theorem 1.** If Fit is only used for functors, every structure that satisfies the axioms comes from exactly one proof in AK, and no other structure comes from any.

*Proof.* By finding 108 and the main theorem, the structures that come from proofs are those that satisfy the axioms. It remains to show that each comes from one proof only. Read a proof from the bottom up, and suppose that the structure is known. If nothing is in use, and no words are left, the rule is End. If the next word starts a domain that has not been opened yet, the rule is Domain, with the outermost of them. Otherwise it is Hear. If something complete is in use, the rule is Keep. If a functor is in use, the rule is Fit if nothing is left, and Ask if something is. For Ask, what has been kept and what is to come has to be divided, and the structure says which of it is part of the argument. So there is never a choice. ∎

Two phrases of the same type that have been kept must be told apart here. And in the formal paper, Fit is for all types. Then there are more proofs, since a complete phrase can either fit, or be kept and come to the end.

*Correction:* in the paper on the axioms (111), something was at first only an A if its type was A or □A. But a single word of type □□a is an a in AK, since Domain can be used twice. So any number of boxes has to be allowed for. The program did this already, and the paper did so too, with a proof that covers domains that are domains of domains (until commit `b656a28`, see 115).

So the structures are the proofs. This is familiar from linear logic, where a proof can be given as a graph, a proof net, and a condition on graphs says which of them are proofs (Moot 2016, section 9.4). Here, the axioms are this condition.

*What 7 says about holes.* 7 is about what comes next. If it also held backwards, nothing could have a hole:

> **Theorem 2.** Leave domains aside. A structure satisfies 7 both for the string and for the string read backwards if and only if every thing in it is an unbroken string, and no argument lacks anything.

*Proof.* Suppose first that all things are unbroken strings, and that no argument lacks anything. If an argument comes after its functor, it starts right after it, so the next word is part of it until all of it has been heard. This is 7, and the same holds backwards. Suppose instead that 7 holds in both directions, but that some thing has a hole, or an argument that lacks something. Take the smallest one. It consists of a functor and its argument. These have no holes, so one of them comes before the other. If the argument lacks something, it cannot come first, since the next word would then have to be part of what it lacks, and it never gets this. Read backwards, it cannot come last. So it lacks nothing, and there is a hole. But if the functor comes first, the next word is part of the argument by 7, and if the argument comes first, the same follows backwards. So there is no hole. ∎

So 7 is what is left of "nothing has a hole" when only the future counts. In both directions, every functor is right next to its argument, and a hierarchy of three to six words has 4, 8, 16 and 32 orders. With 7 alone, it has 5, 14, 42 and 132. What 7 lets in is a hole between an argument and a functor that comes later. In N Dem A, Dem is between N and the A that takes it. In A Dem N, which is out, it is between A and the N that it lacks.

*Adger (2025).* When something gets a part, it is for him still "the same object but has a new part" (p. 42). The first part is the complement, the second is the specifier, and there is no third (p. 44).

| | AK | Adger |
|---|---|---|
| A head and its arguments | A new thing for each argument, since a functor takes one at a time | One object with two parts. There is no X′ (p. 63) |
| Movement | None. Nothing is used twice | A phrase also becomes part of something higher, which contains the first whole (p. 57) |
| Word order | Comes from time | Comes from marks on the categories, which say where words and specifiers are pronounced (p. 67–73) |

His parts are numbered. So with at most two arguments for each word, and without movement, his objects say the same as our trees. But the systems are not equivalent. He writes that the last vestige of "physical events coming together in time" is gone (p. 51), and here, it is time that gives the orders. The restrictions on order in Cinque (2005), which 7 is about, are left open (p. 73). So is improper movement, for which he only has a suggestion (p. 233), while findings 73, 99 and 100 have an account of it. On the other hand, he gets successive cyclic movement and several islands from one condition on movement, together with what a part is (p. 89, 225), where we have domains, and words that pass on.

*A shorter axiom.* If the whole is the word that asked, 5 is not needed, and 7 can be put like this:

> As long as something lacks a part, whatever is heard becomes part of it.

> **Theorem 3.** If every word asks for one phrase at most, and this phrase is complete, the shorter axiom is equivalent to 7.

*Proof.* Let w ask for a phrase. This is the only part that w gets. So a word that is heard after w becomes part of w if and only if it is in this phrase. Both axioms then say that until all of the phrase has been heard, the next word is in it. That something may have been taken itself does not matter, since no argument lacks anything. ∎

This is enough for Universal 20. For words that ask for more, the shorter axiom lets in too much. If V asks for O and then for S, it gives V S O, since S becomes part of V too. By 7, this order needs a verb that asks for S first. To get the same from the shorter axiom, V with its O has to be kept apart from V, since it is S that is lacking now. This is what currying does, where a functor takes one argument at a time, and what V makes up with O is a thing of its own, as with X′. (*Correction:* at first, I wrote that it has to be a thing of its own. But it could also be the same object in a new state, which is how Adger describes what happens when something gets a part, p. 42. The argument shows that the stages have to be distinguished, and leaves open whether they are different objects.) If an argument lacks something itself, "has not been taken itself" is needed as well.

*Movement and gaps.* In the axioms, a thing is given by its words. So if C has a clause with *who* in it, and then takes *who* again, nothing has changed. Adger's movement needs objects that are more than what they are built from, and he says that they are (p. 235). What one can do here is to drop 6, so that two things can share a phrase when neither contains the other. Adger's system excludes this (p. 91). In the logic, it would correspond to a structural rule, Contraction. According to Adger (2017), Nunes (2001) has something of the kind for parasitic gaps. The alternative is to suppose a gap, with the ⇝ of finding 109. If nothing restricts what is shared, the two give this:

| | Shared | Supposed |
|---|---|---|
| *papers that Bob rejected* | yes | yes |
| *papers that Bob rejected without reading them* | yes | yes |
| *papers that Bob rejected without reading* | yes | no |
| \**Bob rejected the papers without reading* | yes | no |

Sharing gives the parasitic gap, but also where there is no other gap, and it needs one (Moortgat, Sadrzadeh and Wijnholds 2020, p. 2). Adger (2017, p. 10–12) argues against sharing here, mostly after Munn (2001): the second gap cannot stand for an amount, and the two gaps cannot have different answers, as they can with *and*. Then the second gap would be something else. It could be a silent pronoun, as in the notes on A-bar movement (`ABAR.md`, not yet in main), or the meaning of *without* could use *papers* twice, as in Moortgat, Sadrzadeh and Wijnholds (2020). I have not worked out either of them. (*Correction:* at first, I concluded from this that the second gap is something else. But the last sentence is only derived because nothing restricts what is shared. With the conditions of finding 111, it is out, and *papers that Bob rejected without reading* is still derived. Munn's observations remain open.)

*For the formal paper.* As they stand, no word order can tell the two apart, and the choice between them is one of elegance. Cut (48) and meanings are no reason to prefer the logic: the same strings are derived, so what can be done with a word can also be done with a phrase of its type, and the structures say what applies to what. (*Correction:* at first, I counted both in favour of the logic.) For word order, 7 is simpler, since it does the work of both the stack and the ban on keeping functors. What speaks for the logic is that it has a place for hypothetical reasoning (109). There, the rule for a gap also says what a clause with a gap means. With parts, the counterpart is what is left when a part is taken away (111). So I would keep it, but the main theorem could be stated as 7, and for Universal 20 as the shorter axiom. Then there are no rules in it, no stack and no store.

> **Checked** with random types, and strings of two to six words. Theorem 1: 506,138 structures in 884,132 strings, some with domains, also with several boxes on one word, and some with words that want functors, and all orders with the lexicons behind the corollaries of the formal paper. With Fit for all types, these structures have 4,280,274 proofs. Theorem 2: 447,515 structures. Theorem 3 and currying: 734,629 structures. Without currying, the shorter axiom lets in too much in 106,005 of them, and there is always a word with several parts.

*Read:* Adger (2025), *Mereological Syntax*, on Lingbuzz (009523): chapter 3, and parts of chapters 4, 5, 7 and 8. Adger (2017), *A memory architecture for Merge*, also on Lingbuzz (003440). In part: Moot (2016), *The Grail theorem prover* (arXiv 1602.00812), and Moortgat, Sadrzadeh and Wijnholds (2020), *A Frobenius algebraic analysis for parasitic gaps* (arXiv 2005.05639). I only know Munn (2001) and Nunes (2001) through Adger (2017).

**111. Shared parts, and a paper on the axioms** (`python/shared_parts.py`, `paper/parts.tex`, and since 31 December 2026 `paper/shared.tex`). Øystein Nilsen asks whether parasitic gaps and other kinds of movement could be parts that are shared, and asks for a paper on the axioms of 108, so that they can be compared to AK and to Adger (2025). The paper is called *Parts and Time*. It proves Universal 20, the effects of head movement and Holmberg's Generalization from the axioms, without the main theorem. This finding is about what is new in it.

*One principle.* 4, 7 and 8 all say that something has been begun, and that nothing else comes in until it is finished:

> While something is lacking, whatever is heard is part of it.

The whole is lacking from the start, what a functor takes is lacking from when the functor has been heard, and the rest of a domain is lacking from its first word. That what is lacking behaves like a stack follows from 6 and 7: if two things are lacking, the next word is part of both, so one is inside the other.

*Sharing.* In *papers that Bob rejected*, *papers* is what the verb lacks, and also what the relative clause modifies. C takes it first, and then a clause that has it as a part, x ⊸ (sˣ ⊸ r). A parasitic gap is a third use of the same phrase. For this, two axioms have to be weaker:

| | |
|---|---|
| 6′ | Things share parts only if one is part of the other, or if what they share is complete, was heard before everything that takes it, and after the first time is only taken inside what something that has it still lacks |
| 8′ | What a domain does not share with the rest is self-connected. If the domain is *closed*, whatever it does share is also taken outside of it, but within the smallest complete thing around it |

That nothing can take what it already has does not have to be added, since a thing is given by its words. By 6′, \**Bob rejected the papers without reading* is out: *rejected the papers* lacks nothing any more, so there is nothing inside which *the papers* could be taken again. In German, *Hans ohne zu umarmen begrüßt hat* is fine, since the adjunct with *Hans* still lacks a verb phrase. By 8′, a closed domain has what its neighbour has. So parasitic and across-the-board gaps fall under one condition. Which domains are closed is stipulated: adjuncts, subjects, conjuncts, embedded questions, noun phrases with a clause in them, and the first of two bare objects.

*The sentences.* 136 sentences from the literature, with the judgements given there. The first 54 were used to find the conditions. *Supposed* is for a C that lacks a clause with one gap, as in 109.

| | Good | Derived if shared | Bad | Not derived if shared | Right if supposed |
|---|---|---|---|---|---|
| One gap | 13 | 13 | 11 | 10 | 23 |
| A gap in an adjunct | 24 | 23 | 13 | 8 | 14 |
| The gap of a subject | 3 | 3 | 5 | 5 | 5 |
| A gap in the subject | 6 | 6 | 0 | 0 | 0 |
| A gap in an object | 9 | 9 | 6 | 3 | 6 |
| Across the board | 13 | 11 | 10 | 7 | 10 |
| Objects before their verbs | 9 | 9 | 9 | 7 | 9 |
| No filler | 1 | 0 | 4 | 4 | 4 |
| *The first 54* | 33 | 32 | 21 | 19 | 31 |
| *The later 82* | 45 | 42 | 37 | 25 | 40 |
| All | 78 | 74 | 58 | 44 | 71 |

If one gap is supposed, all but one of the bad sentences are excluded, but so are 64 of the good ones.

(*Since 2 January 2027, embedded questions are open, see 121. Then H 10a is derived, and one less of these sentences is right: 117, and 119 with 112. The numbers here are those with closed ones.*) So 118 of the 136 are right, 51 of the first 54 and 67 of the later 82. The conditions do better on good sentences than on bad ones: 12 of the 15 later mistakes are bad sentences that are derived. If something is missing, it is above all further restrictions. Without any of the conditions, 77 are right, and accepting everything would give 78. Without closed domains, it is 96. A domain is still an unbroken string then, apart from what it shares, so this is due to closure alone.

*It depends on the types.* I chose them by hand for the reading in question, and two choices were corrected after I had seen some results. At first, the verb phrases of all clauses had the same type, so that an adjunct clause could share the verb phrase that it modifies. Now each clause has its own. And in (3b) in de Vries, the coordination was not closed. Without the corrections, 113 are right: AM 9b, D 17a, H 7, H 14b, V 3b and V 25a, which are bad, are derived, and so is V 25b, which is good. It also matters what the adjuncts modify. I have mostly assumed that it is the verb phrase. If they could modify the whole clause as well, four more bad sentences would be derived, all of them with the gap of a subject (AM 6, AM 7a, D 24a, D 24b): the clause has the subject in it, and the verb phrase does not.

*Copying by words.* Moortgat, Sadrzadeh and Wijnholds (2020) put the copying into the lexicon. *Without* can take two things with a gap, and make one with a gap. Suppose that only C, the words that head an adjunct, and those that join two conjuncts can put together two things that both have the filler, and leave everything else as it is, also the closed domains. Then the 59 sentences with a filler and a gap in an adjunct or across the board come out the same, one by one, and so do those with one gap and with the gap of a subject. The differences are where two arguments of one word have a gap: 0 of 6 are right with a gap in the subject, instead of 6, and 6 of 15 with a gap in an object, instead of 12. One German sentence (SD 7c), which is bad, is derived if shared, but not if words copy. For such sentences, they let the word that introduces the filler do the copying. So the two views need not differ much in what they derive. They differ in whether using something twice is a property of certain words, or what happens when a part is shared.

*What comes out wrong.* Good, but not derived (4): Right Node Raising (2), which 7 excludes (but see 112), a parasitic gap that depends on a phrase that has not moved, and a sentence on which speakers disagree. Bad, but derived (14): the gap is the subject of the clause in the adjunct (4), as after *that*; the first of two bare objects (2); an object in one conjunct and a subject in the other (3); gaps in two different noun phrases (2); a gap in the second of two adjuncts, and none in the first (1); two sentences in German.

*Not covered:* what Munn (2001) says about amounts and about different answers (110), binding and crossover, fillers that are not noun phrases, and relative clauses that precede their noun. The filler has to come first.

*In the logic.* If there is only one gap, sharing gives the same as supposing it (proposition 12 of the paper, until commit `b656a28`). For more gaps, and without domains, it is the same as AK where a word lets what it has taken from the store be used again in what it asks for next. I have only checked this, and not proved it. It is a limited form of Contraction, which is a structural rule. For the axioms, it is the other way round: what has to be stipulated is that parts cannot be shared. So here, the choice between the two may be empirical after all.

*Curry–Howard and hypothetical reasoning.* Øystein Nilsen asks whether these are what is elegant about AK. They are one point, and not two. If nothing can be supposed, a proof only applies functors to arguments, and then it says no more about the meaning than the parts do. It is with a gap that the proof says something new, λx. And AK as it stands has no rule for supposing something. It is where such a rule would be at home (109). The axioms have a counterpart: *if something has a complete part that was heard before the rest of it, then what is left when this part is taken away lacks it.* This is close to a principle of classical mereology, Complementation. As in 109, what is left must not get the type ⊸, or phrases can no longer be put in the place of words.

*Which one.* The paper takes the axioms to be the better statement of the theory as far as base order goes, since one principle does the work of a stack, a ban on keeping functors, and a rule for domains, and since the proofs are shorter. AK is what one computes with. (In 110, I would still have kept the logic.)

*Adger.* If the whole is the object that gets the part, as it is for him, the things that have the filler in them are nested in all 15 sentences with one gap that are derived. But they are nested in only 3 of the 65 with a filler and more gaps. He excludes the others (p. 91). He leaves the restrictions on order open, but mentions that his marks could have a direction (p. 73). If nothing moves, a direction on \* gives 12 of the 14 orders and no others, and with one on @ too, there are 16, and 4 of them have a 2-1-3 pattern. This is my reading of a short remark.

The paper leaves these numbers out. There are many ways in which he could restate his theory so that it derives more, so not much follows from them. Two things do not depend on this. Objects that only have parts are the same in a string and in its mirror image, so without time, nothing can be said about asymmetries between left and right, unless one puts them in by hand. And once there is time, one has to know which part is lacking at a given point, so a head that has got its complement has to be told apart from one that has not. This is what X′ does, and that there is no X′ is then no advantage. He takes it to be one because nothing ever happens to X′ (p. 63). But this follows here, too: X′ takes its specifier, and what takes something is not taken itself, while a phrase that moves is taken twice.

> **Checked** with random types, without domains. Sharing against AK where things can be used again: 1,381,965 strings, 19,257 of them derived, and 2,788 only with sharing. One gap, shared or supposed: 3,171,300 strings, 127,303 of them derived. There was no difference. Appendix A of the paper has the axioms in symbols. They were tried on all sets of things over random strings of up to four words, and gave the same structures as the program of 108. The conditions on sharing are there as well, also those of 112. `python/shared_in_symbols.py` reads them as they are stated there, and tries them on every set of things and everything that these can take. This gives the same as the programs for 111 and 112 on all structures of the sentences, and on 1,530,990 random strings of up to five words, with 1,490,812 structures, 230,232 of them with sharing. If nothing comes last, the conditions of 112 allow the same structures as those of 111. If there is more than one smallest complete thing around a domain, 8′ holds for each of them. This can only happen if the domain is shared, or a functor that it is part of, and it does not happen in the sentences.

*Read,* in the parts that the sentences are from: Arregi and Murphy (2025), Hewett (2025), Davis (2023), de Vries (2015), Szarvas (2024, 2026) and Assmann (2012), all on Lingbuzz, and Moortgat, Sadrzadeh and Wijnholds (2020). In part: Adger (2017, 2025), and *Mereology* in the Stanford Encyclopedia. *Only known through these or through summaries:* Casati and Varzi (1999), Pullum and Scholz (2001), Munn (2001), Fanselow (2001), Kathol (2001), Nissenbaum (2000), Engdahl (1983), Citko (2005), Brody (2000), Williams (1978), Ross (1967).

**112. Sharing what is still lacking** (`python/shared_last.py`, section 7 of `paper/shared.tex`). In 111, what is shared has to come first, and the paper called Right Node Raising "something else". Øystein Nilsen says that this is the one weak part of the paper, since there is no hint of what that may be. He also asks about other dependencies to the right. Heavy NP shift is reported to give obligatory parasitic gaps, and the same is true of verb phrases that are fronted without their object:

> Han kysset aldri uten å danse med (\*henne) først, den jenta han traff i Valdres. (*he kissed never without to dance with (her) first, the girl he met in Valdres*)
>
> Kysset uten å danse med (\*henne) først, har han henne aldri. (*kissed without to dance with (her) first, has he her never*)

*The idea.* A listener keeps track of two things: what has been heard, and what is still lacking. In AK, these are the store and the stack. In 111, the former can be shared. If the latter can be shared too, we get Right Node Raising. In *Peter likes, and Susan hates, this book*, both verbs lack the same phrase when *hates* has been heard. Right Node Raising is to what is lacking what movement is to what has been heard.

| | |
|---|---|
| *Last* | What is shared was heard before everything that takes it, or is heard after everything that takes it. This goes for all of it, except for what it shares with other things itself |
| *Meanwhile* | While something is lacking, whatever is heard is part of it, or of something begun in the meantime that lacks it, too |
| *Once* | What is lacking already is not lacking anew when something else lacks it |
| *Whole* | A domain is heard without a break, except for what comes last |
| *Before* | What a closed domain shares with the rest is heard before it, unless it comes last. Nor does anything else get out of it in what comes last |
| *Open* | As in 111, but what comes last does not count: a thing has what it has as soon as the rest of it has been heard |

What comes in between cannot be shared. Closed domains need a neighbour only for what comes first. What comes last need not be complete, which is as it should be, since Norwegian objects lack something.

*Who has said this before.* That Right Node Raising is sharing goes back to McCawley (1982), and Wilder (1999), M. de Vries (2007) and Bachrach and Katzir (2009) defend it, among others. De Vries also has the link to movement, which is sharing as well. The problem is then how to pronounce the structure: a phrase that has moved is heard in the first of its positions, and one that two conjuncts share in the last. This takes a special procedure (2007: 12-13), and the condition on the right edge "must be explained in another way" (18). In Bachrach and Katzir, a phrase is only pronounced when everything that it is part of has been put together (2007: 11), which comes close to *Last*. Here, no structure has to be turned into a string, since a phrase is heard once. I have not found an account that derives from this when there can be a gap in an adjunct.

*Correction to Last.* At first, the program and the symbols only asked for the last word of what is shared to come after everything that takes it. This allowed \**Peter likes the, and Susan hates, book*, where the verbs share *the book*. *The* lacks *book*, and so does *and Susan hates the book*, which is begun in the meantime, so *Meanwhile* has nothing against it. But *the* is heard before *hates*. Now all of it has to come after, and no result changes for any of the sentences below: only the number of structures, for three that are good anyway and three of the four in `BEFORE`. I also tried to change *Meanwhile* instead, so that what is begun in the meantime has to lack the shared thing itself. This gives the same for all the sentences, but it still allows a part to be heard first, as in \**book Peter likes and Susan hates this*.

*More corrections.* The conditions still went wrong in some structures where something comes first and something else comes last. No result changes for any of the 238 sentences, nor does the number of structures.

- *Before* was missing. \**dass sie ohne Hans zu umarmen begrüßt hat* was allowed, with *Hans* heard inside the adjunct and shared with *begrüßt*. In 111, this follows from the condition that what is left of a domain is unbroken, and I had lost it when I replaced this by *Meanwhile*. \**Mary likes, and Bill asked who hates, pictures of* was allowed as well, where *of* takes *who*. Then *Mary likes pictures of who*, although *who* never leaves the embedded question.
- *Open* was too strict. A verb that waits for an object that comes last may have taken a filler long before. But the program only asked when all of the verb phrase had been heard, and this is after the object. So some gaps were excluded for no good reason.
- *Meanwhile* was too weak in one more case. What is begun in the meantime has to lack what is still to come because the two share something that comes last. It is not enough that it lacks something else in which this is a part. This is the same mistake as with \**Peter likes the, and Susan hates, book*, one step removed.
- *Whole* used to be a case of *Meanwhile*, so that a closed domain could be interrupted by something that lacks the same thing. Now only what comes last can be missing from it.
- If a thing shares two things with the rest that overlap in time, both are now left out when one asks where it begins. Before, they were taken away one by one, and then neither of them could be. Appendix A.2 of the paper has a new definition and a new proof for this.

*Nothing is lost.* If nothing is shared, *Meanwhile* says the same as the one principle in 111. Let x be lacking, and let y be begun in the meantime and lack x too. Let z be what is finished when x has been heard. Then what is still to come of x is part of both y and z, so one of them is inside the other. It must be y, since z was begun first. So y is in z, and since everything in z that is not in x had been heard before y was begun, y is in x. The principle could have been stated like this from the start.

*What follows.* The first gap is at the right edge of its conjunct, since anything after it would be part of neither. The last one need not be, as in *John bought, and Bill gave, a book about opera to Mary*. There need not be any coordination, as in *A man who likes, met a woman who dislikes, opera*. And islands do not matter.

*Gaps in adjuncts.* If the object has been heard when the adjunct comes, the adjunct can share it, but does not have to. If the object is still lacking, there are two possibilities. Either the adjunct lacks the object, too, or it is part of what is lacking. The first gives the gap in the two sentences above, and in (163a) in Nilsen (2003). The second is not possible if all that the verb lacks is an object. But a verb can also lack a phrase in which it is missing itself (section 5 of the paper), and what follows it is then part of this phrase. An adjunct of this kind does not need a gap.

In (161a), \**Jeg kysset henne aldri uten å danse med først*, the pronoun comes in between: after *kysset*, but before *med*. So there can be no gap. Vikner (2017, section 2.2) says the same about object shift in Scandinavian in general, with examples from Danish, and traces the observation back to Holmberg (1986). German is the same. A gap is possible in *dass sie Hans ohne zu umarmen begrüßt hat*, where the object precedes both verbs, but not in \**Hans sah Maria ohne zu küssen lange an*, where it is in between (Kathol 2001). So what matters is not whether the object has moved, but when it is heard.

*Correction.* At first, I assumed that adjuncts always take a finished verb phrase. Then there would have to be a gap in the Norwegian sentences, no matter what the adjunct is about. This is wrong. Øystein Nilsen says that all of these are fine:

> Kysset uten å nøle har jeg henne aldri. (*kissed without to hesitate have I her never*)
>
> Kysset uten å danse med Kari først har jeg henne aldri. (*kissed without to dance with Kari first have I her never*)
>
> Han kysset aldri uten å danse med Kari først, den jenta han traff i Valdres. (*he kissed never without to dance with Kari first, the girl he met in Valdres*)

Here, the adjunct is part of what *kysset* lacks. In the last one, this consists of *aldri*, the adjunct and the object, as in *Jeg så ikke Ola*. The types in sections 5 and 6 of the paper are enough for this, and nothing is shared. In the other two, it is presumably the rest of the whole clause, and not just a verb phrase without its verb, since a weak pronoun does not make up one of those (\**Jeg så ikke 'n*).

In the last one, the object has to be heavy. According to Øystein Nilsen, the sentence is bad with *Marit* in the place of *den jenta han traff i Valdres*. This does not follow, since *Ola* can come after *ikke*. But it can be stated in terms of types. If an adjunct clause takes a smaller verb phrase than *aldri* does, and only a heavy object makes up such a small verb phrase without its verb, *Marit* can come right after *aldri*, but not after the adjunct (`heavy()` in `python/objects_and_adverbs.py`). In English, too, one has to say that only heavy objects make up a verb phrase without its verb (114). Why they are special is another matter. In the other two sentences, the object is not heavy at all, which is one more reason to think that they are different.

So a gap is not needed in any of these. What is bad is only a pronoun in the place of the gap:

| The object is heard | A gap in the adjunct | A pronoun in its place |
|---|---|---|
| first, as in *the pie that we should reheat before we serve (it)* | yes | yes |
| in between, after object shift | no (161a, 162) | yes (161b) |
| last, in the sentences above | yes (163a) | only if it is somebody else (163b) |

The gaps follow. That the last pronoun is bad if it is the same woman does not, since *med henne* is no different from *med Kari* in terms of parts. My suggestion is that *Once* also holds for who or what a phrase refers to. When *med* is heard, we are already waiting for the one who was kissed. If *med* lacks the same person, nothing new is lacking, and there is no place for another phrase. If it lacks somebody else, there is. This makes two predictions, and according to Øystein Nilsen, both are right:

- (163b) should be fine if there are two women. It is, although it takes some context and contrast.
- A pronoun for the one who was kissed should be fine inside a phrase for somebody else. It is, as in *Kysset uten å danse med søsteren hennes først har jeg henne aldri* (*kissed without to dance with the.sister her first have I her never*), where *hennes* is the one who was kissed. Here, *med* lacks the sister, and she is new. (*Søsteren* is a complete noun phrase by itself, so *hennes* takes it. If *søsteren* lacked a possessor, this would be the one who was kissed, and there would be no place for *hennes*.)

But the axioms do not say anything about reference, so this is not part of them. Three other ideas do not seem to work:

- A gap is preferred wherever a pronoun would mean the same, in the spirit of Reinhart's Rule I. Then the pronoun should also be bad if the object comes first.
- No pronoun can refer to what is still lacking. But *hennes* does so in the sentence with *søsteren*, and *its* in *I returned to its owner the book that you had found* (my own example). At first, I thought that the latter might be fine because *its* precedes its noun. But *hennes* follows it.
- Crossover. But this is about phrases like *who* and *everyone*, and *henne* simply refers to someone.

Engdahl (1983) has a similar distinction for gaps with a filler. Her optional parasitic gaps follow the real one, and a pronoun can take their place. The obligatory ones precede it, and normally, no pronoun can take their place (according to a review of Culicover and Postal 2001 on the LINGUIST List, 12.1683).

In the first paper, *uten* has two types, one for a clause with a gap and one for a clause without. The latter wants a verb phrase that has its object, so it makes the same wrong prediction.

*English.* There are cases where the adjunct does need a gap. Larson (1989) observed that this is so with heavy NP shift across an adjunct clause, and Nissenbaum (2000: 59-64) and Overfelt (2015: 88-92) have the details. All of them follow if English adjunct clauses only take a finished verb phrase, so that there is only the first possibility. This is an assumption, but Overfelt (93-96) has independent evidence that they are higher up. The gap is also required if the adjunct is about something else, as in \*?*John filed without reading your e-mail a recent article about global warming*. If there are two adjuncts, both need a gap. An adjunct that follows the object does not, and with movement to the left, the gap is optional, since the object has then been heard. Shorter phrases can come in between without a gap, as in *I hired with no hesitation a person with fancy shoes*. They can be like the adverbs that take a verb phrase in which the verb is missing. Engdahl (1983) is reported to have found the same pattern in Swedish.

Some speakers of English accept the sentences without a gap. They get better if there is a strong pause after the adjunct (Nissenbaum 59, fn. 30), or if the adjunct is pronounced like a parenthetical (Overfelt 89). For some speakers, a pronoun makes them better, too (Overfelt 89, 118), which is the opposite of Norwegian.

*What the adjuncts modify.* That both of two adjuncts need a gap depends on this. *Meanwhile* does not ask each of them to lack the object. It only asks for something that lacks it and has the word that is heard as a part. Take four words V A B X, where V and B take X, and A has no gap. If A modifies a verb phrase, there is no analysis. If A modifies B, there is one. So both adjuncts have to modify the verb phrase, as Nissenbaum (62) assumes.

*One does not have to choose.* Postal (1994) takes such gaps to be Right Node Raising and not parasitic, Overfelt (2016) argues against this, and Kathol (2001) compares the German ones to *Left* Node Raising. Here, all of them come from sharing, and they only differ in whether what is shared comes first or last. What is left open is why conjuncts differ from adjuncts. *Sam bought and Kim bought a different book* can be about two books, but with *after* instead of *and*, it cannot (Overfelt 2015: 58). But that is what Munn observed for questions (111), where what is shared comes first. So this is a separate matter.

*The sentences.* 44 examples from the literature where what is shared comes last or in between, or could do so (33 with coordination, 7 without, 4 Norwegian), and four without a gap: the three with *nøle* and *Kari*, and the one with *Marit*. 42 of the 48 are right. Without *Meanwhile* it is 36, without *Once* 41, and if nothing can come last, 17. Of the 136 sentences in 111, 120 are right instead of 118: the two with Right Node Raising, which are also among the 48, are derived now, and nothing else changes. Apart from the two with *Kari* where the object comes last, I had seen all of them when I looked for the conditions, so this is not an independent test.

*Later sentences.* The examples in Nissenbaum (2000: 59-64) and Overfelt (2015: 55-61, 88-92) are a better test, since I only read them when the conditions were in place. That some adjuncts need a gap I knew before. I took all of them, except for those about readings and those without a clear judgment. That makes 39 after putting together those with the same types, and 36 are right. Without *Meanwhile* or without *Once*, it is 33, and if nothing can come last, 25. The three that are wrong are all bad, but derived:

- \**Tim met and gave a present his best friend*, where something follows the gap in the last conjunct. In an adjunct, this is possible (*Tim met in order to give a present his best friend*, and *med _ først* above). If what is lacking begins to be lacking anew in each conjunct, this one is right too, and nothing else changes in any of the three sets. But I know of no reason why it should.
- \**Who did Sam steal yesterday an autographed picture of*, and \**Who did Kim steal because she couldn't afford an autographed picture of*. Nothing can be extracted from an object that comes late, unless there is coordination.

*A third set.* The 15 examples in Bachrach and Katzir (2009, in the manuscript of 2007), which I read after that. I left out those about readings, those with the same types and judgment as one above, and one about superiority. 12 are right. Without *Meanwhile* it is 9, without *Once* 12, and if nothing can come last, 9. The three that are wrong:

- \**John congratulated and Mary gave the winner the prize* (68) is bad, but derived. Something follows what is shared, but this is also so in *John bought, and Bill gave, a book about opera to Mary*, which is reported to be fine, and I see no difference in structure. For Bachrach and Katzir, the gap has to be at the right edge of the last conjunct too.
- *Which book did John meet the man who wrote, and Mary meet the man who published?* (15), and *Which book did John say that he met the man who wrote, and the woman who published?* (45a) are good, but not derived. What comes first cannot be shared by a relative clause if nothing next to it has it.

*Islands in both conjuncts.* Bachrach and Katzir's explanation for (15) is that the question is formed on what the conjuncts share already, as in Right Node Raising. Kimura (2020) has such sentences as good as well, and (19) there, which is wrong here, is one of them. But the judgments differ. De Vries (2015: 2) has \**Which book do you know a man that likes and a woman that hates?*, where the coordination is the same as in (45a), and Belk, Neeleman and Philip (2023: 15), who have no account of (15) either, show that Dutch does not allow it. In 111, a coordination of noun phrases with a clause in them is closed, because of de Vries's example, and I do the same here. If it were open, his example would be wrong, and (45a) and Kimura's (19) right. (In the first version of this finding, I had an open one for Kimura's example only, which made it right.) Allowing (15) as well is not easy. I tried a weaker condition, by which a closed domain can share something with a neighbour further away, if the gap is at the right edge. Then nine bad sentences in 111 are derived too: six with a parasitic gap in an island inside the adjunct, and three with an island in only one of the conjuncts (de Vries 2015: 7).

*It depends on the types.* For heavy NP shift, some words need a second type, so that *to the party* or *with no hesitation* can come before the object. With such types, three of the bad sentences among the 48 are derived too, where a short phrase follows the first gap: \**John bought for Mary and Bill wrapped a book about opera*, and 108b and footnote 3b in Belk, Neeleman and Philip. The same goes for (64a) in Bachrach and Katzir, \**Joss will donate to the library today, and Maria will donate several old novels to the library tomorrow*. The judgments differ here. Overfelt (2015: 60) has *The doctor might have touched accidentally and the nurse certainly did touch deliberately his injured but still functional right arm* as good.

*What comes out wrong* among the 48, apart from Kimura's (19). (163b), with a pronoun for the same woman in the place of the gap, is derived in the same way as the sentence with *Kari*, since the program does not know who a pronoun refers to. Nor does it know what is heavy, so the sentence with *Marit* at the end is derived, too. \**John gave, but Bill didn't give, a present to Mary* (Kimura 2020) is derived, since nothing is said about contrast. So is \**The girl and the or the boy and the adult came* (Milward 1994), where two coordinations overlap. *Mary flattered, and Bill disparaged, John excessively* (Belk, Neeleman and Philip 2023) is not derived, since *excessively* is a functor that would have to be shared.

*The noun of a relative clause can now come last as well.* With the type of C in 111, *that Bob rejected papers* is a noun phrase. English has to exclude this. Bağrıaçık and Danckaert (2022) report such relative clauses for Pharasiot Greek, whereas J. Philip (2010) lists the order as one that is not found. If C comes between the clause and the noun instead, the gap has to be right before it.

*Not covered:* gapping and other cases where a verb would have to be shared, and mismatches, as in *I usually fail to, but Alice always succeeds in, waking up early*, which look like ellipsis. Belk, Neeleman and Philip conclude that there are two kinds of Right Node Raising, one with sharing and one with ellipsis, and that only the latter is found outside of coordination. But then it would be surprising that a pronoun cannot take the place of the Norwegian gaps. Also left out: how the verb phrase gets to the front, and how the finite verb gets in front of *aldri*.

*In the logic.* I have only reasoned about this. If two words ask for the same phrase, one would need Contraction for what is asked for, which cannot be stated as long as a sequent has a single conclusion. If the phrase is supposed in each conjunct instead, with ⇝ and a suitable type for *and*, nothing says that the gap is at the right edge. With AK's own arrow, where what is supposed comes last (109), it is. But then *Peter likes* is a functor, and cannot be kept until *and* comes.

*Where something begins.* One takes away everything that it shares with the rest and that is known at a word i, all at once. It begins at the last i such that what is left begins at i. Something is always left: the functor in X, the functor in that functor, and so on, down to a single word, all take something, so nothing takes them. What is shared is taken. So it cannot contain this word. And there always is such an i: what is known at a word is known at every later word, so the later i is, the later what is left begins. If one goes from i to where this is, again and again, one never goes back, and has to stop. The proof is in appendix A of the paper. At first, I took the shared things away one after the other, and showed that the order does not matter. This is true, but it is not what is needed if two of them overlap in time, since then neither can go before the other.

> **Checked** on the structures of all the sentences and on 1,376,166 random ones. In the latter, there are 1,859 things from which more than one thing is taken away.

> **Checked** with random types, also with domains: 2,556,160 strings, 3,009,610 structures, of which 1,208,840 satisfy axioms 7 and 8. If nothing is shared, *Meanwhile* and *Whole* give the same answer for all of them. The 41 sets of types of 108 allow the same orders as before.

*Read,* in the parts that the examples and claims are from: Belk, Neeleman and Philip (2023), Kimura (2020), Milward (1994), Szarvas (2026), and a handout by J. Philip on linkers (LAGB, 2010). Also Nissenbaum (2000), section 3.1, and in Overfelt (2015) the passages above and what is said there about Postal (1994). In Bağrıaçık and Danckaert (2022), the introduction. In de Vries (2007) and Bachrach and Katzir (2007), what they say about sharing and about order, and all the examples in the latter. *Only the abstract:* Overfelt (2016), Postal (1994). *Known through others:* McCawley (1982) and Wilder (1999) through de Vries, Larson (1989) and Engdahl on Swedish through Nissenbaum and Overfelt, Kathol (2001) and what Engdahl says about optional and obligatory gaps through Szarvas and the review on the LINGUIST List, Holmberg (1986) through Vikner (2017), of which I have read the section on parasitic gaps, Hudson (1976) through Belk, Neeleman and Philip.

**113. Indicatives, and one scale for what leaves which clauses** (`python/scope_islands.py`). Finding 103 left open why Icelandic quantifiers never leave indicatives. The question turns out to be the wrong one, and looking for the answer gave a better version of finding 101.

*It is not clear that it is about the indicative.*

- The bad example with 'say' is a subjunctive (finding 84). The bad ones with indicatives have 'know'. So all bad examples are under verbs of saying and knowing, and mood is not needed to tell them from 'want', 'order' and 'promise'.
- Barker (2021), *Rethinking scope islands*, shows with examples that have been found, and not made up, that finite clauses as such do not trap *every* in English. *Make sure* lets it out, and *claim* and *think* do not. It depends on the verb. He says that verbs of attitude and communication trap it.

This agrees with Svenonius' facts, but not with his explanation, which is about mood. It does not decide between time and content (finding 86), but it fits content better.

*Barker's generalization.* What traps one kind of phrase and what traps another are never in conflict: for any two scope islands, what the one traps is a subset of what the other traps (his *Scope Island Subset Constraint*).

| | *someone* | *anyone* | *everyone* | *no one* |
|---|---|---|---|---|
| *make sure* | | | | trapped |
| *claim* | | | trapped | trapped |
| *doubt* | | trapped | trapped | trapped |
| *only* | trapped | trapped | trapped | trapped |

He encodes this with numbers on the types, and says that this describes the pattern and does not explain it.

*It follows from two things that we have.*

1. The clauses that verbs take differ only in size: a bigger one has all the words of a smaller one, and more (Williams, finding 73).
2. What is lacking is passed on word by word.

> **Result.** What a clause traps is what at least one of its words does not pass on. A bigger clause has more words, so it traps at least as much. So any two clauses are nested in what they trap, and any two kinds of phrases in what traps them, whatever each word passes on.

> **Checked** in AK, with three words above the verb and all eight choices of which of them pass on. In each case, the object leaves the clauses up to some size, and no bigger ones.

*This removes an assumption.* Findings 100 and 101, and an earlier version of proposition 5 in the empirical paper, assume that for each kind of lack, there is a level m such that words up to m pass it on, and words above do not. This is not needed. Any choice of words gives a cut: m is just the level below the first word that does not pass it on. What the words above that one do makes no difference. The other assumption is still needed for the link to simple clauses: that words only pass on what they pass on there.

*So for Icelandic:* that there is a cut is derived, and also that what leaves a clause under 'say' leaves one under 'want'. Where the cut is has to be stated, for each kind of phrase. Nothing excludes a language where quantifiers leave indicatives. It is a possibility, and Icelandic does not use it.

| | 'promise', infinitive | 'want', subjunctive | 'say', subjunctive | 'know', indicative |
|---|---|---|---|---|
| moved quantifiers | out | out, for some | trapped | trapped |
| *sig* | out | out | out | trapped, but some speakers let it out with some factive verbs |

*Sig* is the well-known pattern from Thráinsson (1976), which I have not read. The part about variation is from a search result for Bliss, *On the syntax of verbal mood and LDR in Icelandic*, which could not be opened. If it is right, the cut for *sig* does vary, as expected. But the use of *sig* in subjunctives is often said to be a matter of point of view and not of syntax, and then it does not belong here.

*How to find the size without circularity.* Moved quantifiers are below adverbs like *sennilega* 'probably' (50c). So if size is what matters, they should be trapped by the clauses that can contain such adverbs. 'She said that he had probably bought the book' is fine, and 'She wants him to probably buy the book' is odd, at least in English. This is a test for Icelandic that uses neither time nor content. There are two reasons for care. Such adverbs may be out under 'want' because of the meaning of 'want', and not because of size. And English *suggest* should then be like *want*, but it traps *every* (Farkas and Giannakidou, finding 85).

*Problems.*

- *Doubt* and *only* in Barker's table hardly differ from *claim* in size. For them, the numbers have not been derived. So it is only the part of his generalization that is about the size of clauses that follows.
- His facts are about scope that is not heard, and ours are about word order. In finding 106, unmoved indefinites have free scope because they are individuals, which fits *someone*. But unmoved *every* has low scope only, and this is wrong for English.
- *No one* never leaves a finite clause in English, but Icelandic *ekkert* leaves subjunctives. So the cut for negative quantifiers is not the same in the two languages.
- French *croire* 'believe' lets *tout* out for some speakers (finding 86), although it is a verb of attitude.
- That the two tables here are nested says little, since each has only two kinds of phrases.

*Read:* Barker (2021), *Rethinking scope islands* (near-final version), sections 2.3 and 4, and 1, 5 and 6 in part. Not read: Antonenko (2008) on Russian subjunctives, where scrambling out of subjunctives and indicatives is said to differ in binding (search result; the link is dead).

**114. The opposite of Universal 20** (`python/objects_and_adverbs.py`, section 6 of `paper/parts.tex`). Neeleman (2015) describes a second asymmetry. If the object precedes the verb, an adverb can come between the two, as in Dutch, and if it follows, it cannot, as in English. So here, what comes before the head is free, and what comes after it is fixed. He argues that what one has to assume for Universal 20 is incompatible with what one has to assume for this. A modifier of the noun must not move across another one, but an object has to move across an adverb. Does it follow from axiom 7 (108)?

*It does, and it is the same asymmetry.* A noun lacks nothing, so it is at the bottom of its hierarchy. But a verb lacks its object, and an adverb lacks the verb. So the object is at the bottom, and the verb is in the middle. The order that is excluded is 2-1-3 in both:

| | Noun phrase | Verb phrase |
|---|---|---|
| 1-2-3 | *Dem A N* | *Adv V O* |
| 1-3-2 | *Dem N A* | *Adv O V* |
| 2-3-1 | *A N Dem* | *V O Adv* |
| 3-1-2 | *N Dem A* | *O Adv V* |
| 3-2-1 | *N A Dem* | *O V Adv* |
| 2-1-3 | \**A Dem N* | \**V Adv O* |

The two generalizations come from asking about different words. If both of the others precede word 3, there is one order, and if both follow it, there are two. This is Universal 20. If both of the others precede word 2, there are two orders, and if both follow it, there is one. This is the opposite.

> **Theorem.** Let a verb lack its objects one at a time, and let each adverb take the verb with none, some or all of them. An object is complete, lacks something that it does not get, or lacks the verb with its earlier objects. Once the verb has been heard, the objects that have not been heard follow at once, in the order in which the verb takes them.

*Proof.* Suppose that an object is still to come, and let y be the largest thing with the verb in it that has been heard. It is not the whole, and it lacks the next object. If y takes this object, the next word is part of it by 7, and so is every word after that, until all of it has been heard. Then the same can be said of the next object. If y is taken as it is, by an adverb or an object, what it lacks is not in the sentence, so by 7, there is no next word. But there is one. ∎

So this is not only about which orders are found in some language or other. No language where the verb lacks its object can have an adverb between a verb and an object that follows it.

*Before the verb,* complete objects and adverbs can come in any order. In Dutch, arguments and adverbs each keep their own order, but the two are shuffled freely: 10 of the 120 orders of three arguments and two adverbs are possible (Neeleman 2015: 15–18). This is what one gets if arguments lack the verb phrase, just as adverbs do, and no smaller verb phrase is complete.

*Verbs in front.* French has adverbs between the verb and its object, and they come in the order of the hierarchy. This is as expected if the verb lacks a phrase in which it is missing (40, 58).

In Norwegian, arguments that follow the finite verb are mixed with sentence adverbs as well, as in *Derfor ga Jens tydeligvis Kari ikke lenger kyllingen kald* (Nilsen 2003: (189), with nine good orders and two bad ones). Both keep their own order, just as in Dutch, so the only difference is where the verb is. This is what one gets with the types of Dutch, if the verb is missing from each of the phrases. All of the nine are then allowed, and neither of the two. (77 has the same for AK.) At first, the paper only had the types of French, where the object is the lowest of the words after the verb. These do not allow two adverbs in their usual order with an object in between. Adjunct clauses are more restricted than sentence adverbs. An object does not follow them unless it is heavy (112).

*What does not follow:*

- That *all* languages where the object precedes the verb allow adverbs in between. If objects lack the verb phrase, and adverbs can only take a finished one, they do not. So adverbs have to be free to take the verb with or without its object. There is independent evidence for this from Dutch: with the adverb first, the two books were read in one go, and with the adverb after the object, each of them was read quickly.
- Why prepositional phrases are different (*looked pensively at the telegram*). The verb must not lack them. For an account with Case, this is no surprise.
- Why adjectives after the noun have to be next to it (Giurgea 2009, Belk and Neeleman 2017). A noun does not lack an adjective.
- Malagasy, where adverbs between the verb and the object come in the reverse order. In provisional data from Dryer, 13 of 54 languages with the verb first have adverbs of manner in between.
- Why heavy objects are different, in English, and with adjunct clauses in Norwegian (112). That they can make up a verb phrase without its verb, or a smaller one than other objects, only restates it.

*Abels and Neeleman (2026)* are close to axiom 7: an adjective leads the listener to expect a noun, and it is costly if something else comes first. They do not relate this to verbs and objects, but their experiments are about verbs and objects.

> **Checked** with 153 choices of types, for up to three objects and two adverbs, with 1,505 orders in all. In Dutch, 10 of 720 orders are left, and they are the shuffles with the verb last. In Norwegian, they are the shuffles with the verb first. The orders stay the same if things can share parts (111, 112).

*Read:* Neeleman (2015), Lingbuzz 002207. Belk and Neeleman (2017) and Neeleman and Payne (2020), as manuscripts. Neeleman (2025), chapter 28 of *The Cambridge Handbook of Comparative Syntax*. Abels and Neeleman (2026). *Only through these:* Abeillé and Godard (2003), Bobaljik (1999), Creider (1989), Giurgea (2009), Haider (2005, 2013), Larson (1988), Overfelt (2015, in *Lingua*), Phillips (2003), Stowell (1981), Vikner (1994).

**115. Order without parts: Brody's precedence syntax** (`python/precedence.py`, section 8 of `paper/parts.tex`). Øystein Nilsen asks for a full discussion of Brody's work (2013 to 2019) in the paper on the axioms. For Brody, domination is precedence. What syntax builds are paths, strings of categories that end in a word, and a constituent only exists when the paths are put together. So he has order and no parts, and Adger has parts and no order.

*His condition on what can come in between:* if A immediately precedes B in syntax, X can intervene between A and B in spellout only if A precedes X in syntax (Brody 2018: 2).

> **Proposition.** If spellout keeps the precedence relations of syntax, this says that every phrase, that is, a category with everything it precedes, is an unbroken string that begins with its category.

*Proof.* On the path from A to something in its phrase, each category immediately precedes the next. If X comes in between, it is on this path, or it stands between two neighbours, and then the first of them precedes it in syntax. So A does, too. The other direction is immediate. ∎

So from when a category is heard until its phrase is finished, whatever is heard is part of it. This is the principle of 108. The difference is what announces a phrase. For Brody, it is its own category, which is silent, and for the axioms, it is a word that lacks it. Hence, he has 2^(n−1) orders without movement, and needs movement for the rest. With movement to the left, he gets the 14 orders, and with movement to either side, 22.

*Why to the left?* He has two answers.

1. Brody (2018): if something is attached again higher up on its path, that the new category precedes it is nothing new. So if this is to have an effect on interpretation, the new category has to precede it *directly*, and then it comes before its sister. This needs one more premise. That it is attached there is new in any case. If syntax only says what precedes what, one cannot ask for direct precedence either, and if it says what precedes what directly, the second attachment is new even in the weak sense. Meaning sees both attachments, and does not care whether something is adjacent in the string. So the premise would have to be that attachments must be recoverable from the order of the words, and this is about listeners and not about what syntax can see.
2. Brody (2015: 9): a dependent must be linked at once, so what it depends on has to come first. If this is said of everything that lacks something, and not only of gaps, it is axiom 7, except that what is lacking may also follow at once. In 2018, he gives this up, since it is an additional requirement. For the axioms, it is not: his condition above and this one are the same principle, with a phrase that is announced by its category in the one case, and by what depends on it in the other.

*One path at a time.* For Brody, movement goes up since syntax sees one path at a time. In time, this comes for free. There is one next word, and all that is lacking is on the path from the whole to this word.

*Objects and adverbs* (Brody 2017). He derives that the verb precedes the object if the two have to be adjacent. The axioms give the other direction: if the verb precedes the object, the two are adjacent (114). Neeleman's generalization is the latter.

*Sideward movement* (Brody 2019a; section 9.1 of `paper/shared.tex`). He argues against it, since it would make islands disappear. Sharing a part amounts to it, but closed domains (111) are a condition on the finished structure. Nine of the ten examples that I tried come out right. The one that does not is \**Which book did you finally read leaving the bookstore without finding?* It would, if there were a silent word in the place of *after*.

*What speaks for his theory* is that it does with one relation, where the axioms have *part of*, *heard before* and *lacks*. But it needs silent categories that precede something, and if precedence is time, it is not clear what this means.

*The paper* now also stands by itself, since it and the formal paper have different readers. So the comparison with AK has been taken out. It is in 108 to 111, and the full proofs are in the version of `paper/parts.tex` in commit `b656a28`: theorem 10 (the structures are the proofs, also with domains of domains) and proposition 12 (one gap can be shared or supposed).

> **Checked:** the proposition on 62,652 orders of categories and words, and the number of orders for three to five words.

*Read:* Brody (2013, 2015, 2017, 2018, 2019a, 2019b).

**116. Discontinuous constituents** (`python/discontinuous.py`). Øystein Nilsen asks for the claims in the literature that there are discontinuous constituents. In the terms of `paper/parts.tex`, these are phrases that have a hole, that is, phrases that are not self-connected. The paper only mentions McCawley (1982) in connection with Right Node Raising, and says in section 2.5 that languages do not have base orders like *N X V Dem*, as far as we know. This needed to be qualified, and has been.

*What has been claimed:*

1. **Wells (1947), in McCawley (1982: 91).** *A better movie than I expected*, *an easy book to read*, *his father, according to John, is the richest man in Scarsdale*, *wake your friend up*. McCawley says that descriptivists often assumed such constituents, and that transformational grammar rejected them for reasons "of little substance".
2. **McCawley (1982).** Some transformations only change the order, and leave the constituents as they were: the placement of parentheticals, scrambling, extraposition of relative clauses, particle separation and Right Node Raising. His evidence is that everything that is sensitive to the verb phrase behaves as if the parenthetical were not there. In *John talked, of course, about politics, and Mary did too*, what is missing is *talk about politics*, and neither *talk* nor *talk, of course, about politics*. And one cannot extract from an extraposed relative clause (\**What kind of clothing did a man enter who was wearing?*), as if it were still in its noun phrase.
3. **Hale's analysis of Warlpiri**, where the parts of a noun phrase can be far from each other if each of them has a case ending (Austin and Bresnan 1996). For Austin and Bresnan, they are only one constituent in f-structure.
4. **Split noun phrases elsewhere.** Féry and Fanselow (2020) distinguish two kinds. In the *inverting* kind, the noun comes first, as in German *Bücher hat sie viele geschrieben* 'books has she many written'. In the *preserving* kind, the modifier does, as in Czech *Hodně má Marie židlí* 'many has Mary chairs'.
5. **Latin.** Haug (2017) finds that there is no principled bound on discontinuity in Latin treebanks, only that complex patterns are rarer.

*How common are they?* Louagie and Verstraete (2016) look at 100 Australian languages. Discontinuous noun phrases are mentioned or attested in 49, and said to be impossible in 19. In the three languages with figures, they are about 1%, 1.4% and less than 5% of all noun phrases, and descriptions that say something about their function often mention focus and the like. The authors conclude that they are constructions of their own, and no evidence against noun phrases. In dependency treebanks, phrases with more than one hole are rare: 0.2% of the sentences in Danish and 0.4% in Czech have one (Kuhlmann and Nivre 2006).

*McCawley's axioms.* He states axioms for trees with two relations, *directly dominates* and *is to the left of* (p. 93), and chooses them so that phrases can have holes. This is the closest predecessor to the axioms in 108 that I know of, and the paper should cite it for that. Nothing in his axioms says where the holes can be.

*What the axioms say about this.* Axiom 7 does not rule out holes, but it says where they can begin.

> **Proposition.** Let every phrase in a hierarchy be complete. An order satisfies the axioms if and only if, whenever a hole begins in a phrase, what has been heard of the phrase is a finished phrase itself.

*Proof.* Suppose that the order is allowed, and that a higher word comes next. Then what has been heard of the lower words is one phrase (section 4.3 of the paper), and so is the part of it that belongs to a given phrase. Suppose conversely that the order is not allowed. Then there are words *b a c*, in this order, where *a* is higher than *b*, and *b* is higher than *c*. In phrase *b*, there is a hole with *a* in it. When it begins, *b* has been heard, and *c* has not. But every phrase that has *b* in it has *c* in it, too. So this is not a finished phrase. ∎

There is no limit on the number of holes. With *n* words, a phrase can have up to (*n* − 1)/2 of them, rounded down, as in 5-1-4-2-3. So the axioms agree with Haug that there is no principled bound. That more than one hole is rare has to have another reason.

*The examples:*

| | Allowed? |
|---|---|
| *A man entered who was wearing a black suit* | Yes, if the noun phrase is not a domain |
| *talked, of course, about politics* | Yes, if the prepositional phrase takes the verb. No, if the verb lacks it. The former is what 114 needs for other reasons |
| *sold Mary, of course, a pound of gold* | No. The verb still lacks an object |
| *his father, according to John, is the richest man* | Yes. The subject is complete |
| *wake your friend up* | Not if the verb lacks the particle first. Yes, if it lacks a phrase in which it is missing, as in section 5 of the paper |
| *a better movie than I expected* | Not with the constituent that Wells assumes, if *better* lacks *than I expected* |
| *N … Dem*, *N A … Dem*, *N … Dem A*, *N … A Dem* (inverting) | Yes, if the noun phrase is not a domain |
| The other eight orders, where what comes before the verb is not a finished phrase, as in *Dem … N* and *A … N Dem* (this includes the preserving kind) | No, whether or not it is a domain |

(The third one is my example, after McCawley's *John sold Mary, who had offered him $600 an ounce, a pound of gold*.)

*The two kinds of split noun phrases* are thus what axiom 7 distinguishes. The inverting kind only requires that the noun phrase is not a domain, and the preserving kind is impossible as a base order. According to Féry and Fanselow (pp. 62–63), it is not uncommon that a language only has the inverting kind, whereas the opposite is less frequent. This goes in the right direction, but there are three reasons to be careful.

- The preserving kind exists, in Slavic and Georgian, for instance, and in Bardi *gooyarra inamboona aarli* 'two he.speared fish' (Louagie and Verstraete 2016). It would have to be like the verbs in section 5, or like movement (111), or the axioms would have to change (117).
- In the inverting kind, both parts appear to be complete noun phrases (Féry and Fanselow, p. 63). If so, nothing is discontinuous, and it says nothing about axiom 7. The same holds for Warlpiri, if each part is a noun phrase of its own.
- Many of these orders have to do with focus or topics, so they may not be base orders at all. Cinque leaves out alternations of this kind for the same reason (section 4.3 of the paper).

*In the paper:* section 2.5 now says that such orders are attested, and that they often go with focus or topics. The proposition is in section 3.2, with a simpler proof that does not need section 4.3, and the examples are in a new section 3.3.

> **Checked:** the proposition for three to seven words, the examples, and the twelve orders in which a verb interrupts *Dem*, *A* and *N*. Four of them are allowed.

*Read:* McCawley (1982), and the relevant parts of Louagie and Verstraete (2016, manuscript), Féry and Fanselow (2020), Haug (2017), Austin and Bresnan (1996) and Kuhlmann and Nivre (2006). *Not read:* Wells (1947) and Hale (1983), which are only known through these, Huck and Ojeda (1987), Blevins (1990), and Devine and Stephens (2000) on Greek.

**117. Scattered domains** (`python/scattered.py`). Øystein Nilsen asks how the splits that the axioms exclude (116) could be allowed, what the system would then look like, and what would go wrong.

*The change.* So far, a domain is unbroken. Suppose that some domains need not be, but that their words have a time of their own:

> **7′.** If something in a domain has been heard, still lacks something, and has not been taken itself, the next word *of that domain* is part of what it lacks.

The domain is the smallest one that has both things in it, and without any domain, it is the whole. Axiom 8 now only holds for some domains, and the lexicon says which. I call the others *scattered*. In terms of the one principle in `paper/parts.tex`: while something is lacking, whatever is heard *of the same domain* is part of it.

- **If all domains are unbroken, 7′ is the same as 7.** When something in an unbroken domain is waiting for something else in it, the domain has been begun and is not finished, so the next word is in it anyway. So nothing in the paper changes for such languages.
- **The words of a scattered domain have the same orders as before.** 7′ only mentions the next word of the domain, so words from outside make no difference. A scattered [Dem Num A N] still has the 14 orders, and with a verb, the 70 orders are these 14 with the verb in any of the five places.
- **For the clause, only the last word of the noun phrase counts.** The others can be wherever nothing outside is waiting for something that they are not part of. With an adverb and a verb, one gets exactly the orders in which the last word is in a place where the whole noun phrase could be.

There are thus three kinds of noun phrases. With *Adv > V > [Dem > A > N]*, one gets:

| The noun phrase is | Orders | Interrupted | |
|---|---|---|---|
| an unbroken domain | 25 | 0 | |
| no domain | 42 | 17 | Only after a finished phrase, as in *N V Dem* (116) |
| a scattered domain | 70 | 45 | Also *Dem V A N*, *Dem A V N* |

*What it gets right.* Bošković (2014) has a detailed paradigm from Serbo-Croatian. What can be separated from the noun depends on the order of the noun phrase when it is not split:

- \**Ponosnog sam vidio tog oca* 'proud am seen that father' (20), but *Tog sam vidio ponosnog oca* (21).
- Adjectives and possessors can be in either order, and either can be separated (22). Of two adjectives with a fixed order, only the first one can (27).
- *Onu staru prodaje kuću* 'that old sells house', but \**Staru onu prodaje kuću* (68).

This is what the second point above says: \**A V Dem N* is excluded for the same reason as \**A Dem N*. For Bošković, it follows from phases, where only the outermost edge counts. Of 19 of his examples, 17 come out right. This requires that adverbs and prepositional phrases take the adjective or noun that they belong to. For prepositional phrases, he has the same assumption, and the paper needs it for those that belong to verbs (114). I chose the types with his judgments in front of me, so this shows that the paradigm fits, and it is no independent test.

The examples in 116 are derived as well: Czech *Hodně má Marie židlí*, Ukrainian *U jake vin pojide misto* 'in which he will.go town', where the preposition is in the domain, too, German *Wieviel hat Maria spannende Bücher gelesen* 'how.many has Mary fascinating books read', and Vergil's *aurea purpuream subnectit fibula vestem* 'golden purple bound clasp cloak'.

*Two other ways are worse.* If axiom 7 says nothing about the words of a noun phrase, they have all orders, and Universal 20 is gone. And if modifiers have the types of verbs that precede their phrase (section 5 of the paper), *Dem V A N* is derived, but so is \**A V Dem N*.

*What goes wrong:*

1. **Only the top of a hierarchy may be scattered.** If each phrase in [Dem Num A N] is a scattered domain, all 24 orders are derived. (With unbroken domains, it is 8 instead of 14.) So this has to be ruled out. With unbroken domains, nothing much depended on where they are.
2. **Clauses must not be scattered.** Otherwise, \**that John thinks Mary left* is derived. So noun phrases and clauses have to differ, and nothing says why.
3. **It is no longer clear what belongs together.** In *A A N N V*, each adjective can belong to either noun, and with *k* noun phrases, there are *k*! ways. With unbroken domains, or none, there is no way at all. So one would expect agreement or case where noun phrases are scattered. In Jiwarli, all nominals have case, whether they are separated or not. In Warlpiri, a noun phrase can have case on its last word only, but its parts can only be far apart if each of them has it (Austin and Bresnan 1996).
4. **Noun phrases can cross.** With a verb and two noun phrases, 20 of 76 orders are like *A₁ A₂ N₁ N₂* in this respect. Crossing dependencies of this kind are rare: they are in 0.1% of the sentences in the treebanks that Haug (2017) counts. For Latin, it is 0.2% in two treebanks, and 3.8% in a third one, which has a lot of poetry. Nothing here says why.
5. **There is no limit on the number of pieces.** \**Onu Ivan staru prodaje kuću* 'that Ivan old sells house' (64) is derived. For Bošković, the two have to move to the same place.
6. **Complements get out of what is lower.** \**Generalu sam vidio tog lojalnog vojnika* 'general.DAT am seen that loyal soldier' (38) is derived, since the dative is complete when it is heard. It is excluded if the dative takes the adjective, like a prepositional phrase.
7. **Half an object can shift.** In a language where objects lack something, as in Norwegian, *har A ikke sett N* is derived, where only the last word of the object follows the verb. So where Holmberg's Generalization holds for whole objects, noun phrases must not be scattered. The other Germanic languages are like German, which has such splits practically only with *wh*-words (Féry and Fanselow 2020: 62). Pronouns are one word, and nothing changes for them.
8. **There is no longer one stack.** What is lacking in one domain need not be inside what is lacking in another. The proof in section 2.4 of the paper only holds within a domain, so there is one stack for each domain that has been begun.

*What does not go wrong.* One might expect the grammar to become too strong. But it already is stronger than a context-free grammar. Let *x* and *y* be complete, and let *e* lack an *x*, a *y* and then an *s*, and give an *s*. If *z* is an *s*, the strings of the form *x*\* *y*\* *e*\* *z* that are derived are exactly *x*ⁿ *y*ⁿ *e*ⁿ *z*: every *e* needs one *x* and one *y*, and complete words can wait. The language is then not context-free, because its intersection with a regular language is not. The same goes for any number of kinds of words. This partly answers the question about strength that has been open since findings 7 and 47. Scattered domains add cases such as *a*ⁿ *b*ⁿ *c*ⁿ *e*ⁿ, where *a* is what lacks the others.

*What it does not say.* 7′ does not predict which kinds of splits go together. If the noun is always last in a language, a scattered noun phrase only gives the kind where the modifier comes first, as Féry and Fanselow report for North American languages. If it is no domain, it only gives the kind where the noun does. Nor does it say why German has *Bücher hat sie keine spannenden gelesen*, when *Bücher keine spannenden* is no noun phrase of its own. As they say, the two parts may be complete noun phrases. And if splits are movement (111), all of this has to be compared with an account where the modifier is shared. I have not done so.

*Assessment.* The change is small, and it leaves the results of the paper alone, but it has to be fenced in (1 and 2). The paper keeps axiom 8, and mentions 7′ as a possible way of loosening it, with the Serbo-Croatian contrast as the reason to take it seriously (section 3.3). Predecessors that it does not cite yet are the *word order domains* of HPSG (Reape 1994, Donohue and Sag 1999 on Warlpiri).

> **Checked:** the numbers above, that 7′ gives the same orders as `parts_and_time.py` if no domain is scattered (for two lexicons, with unbroken domains and with none), that the 70 orders with a verb are as described, and the strings with up to two of each word.

*Read:* Bošković (2014, "More on the edge of the edge"), and the sources in 116. *Not read:* Reape (1994) and Donohue and Sag (1999), which I only know from descriptions, Fanselow and Ćavar (2002), and Bošković's other papers on left branch extraction.

**118. Where languages differ** (`python/scattered.py`). Øystein Nilsen asks whether there is a sensible way to encode the variation between languages here. I think so, and the paper has most of it already: the axioms are the same for all languages, with 7′ in place of 7, and languages only differ in the types of their words. For a noun phrase, there are two choices to make:

1. **For each word but the noun, how it goes together with the phrase below it** (section 4.2 of the paper). The phrase is complete (either order), it lacks something that it does not get (the word comes first), or it lacks the word (the phrase comes first).
2. **For the word that completes the noun phrase, what it makes**: an unbroken domain, a scattered one (117), or no domain.

For *Dem*, *A* and *N*, this gives 3² × 3 = 27 grammars. The table has the nine choices for order, and the orders in which a verb interrupts the noun phrase. There are none if it is an unbroken domain.

| *Dem* and its phrase | *A* and *N* | Orders of the noun phrase | Interrupted, no domain | Interrupted, scattered |
|---|---|---|---|---|
| complete | complete | all five | *N V Dem A*, *N V A Dem*, *N A V Dem*, *A N V Dem* | all five, in both places |
| complete | word first | *Dem A N*, *A N Dem* | *A N V Dem* | both, in both places |
| complete | phrase first | *Dem N A*, *N A Dem* | *N A V Dem* | both, in both places |
| word first | complete | *Dem A N*, *Dem N A*, *N Dem A* | *N V Dem A* | all three, in both places |
| word first | word first | *Dem A N* | none | *Dem V A N*, *Dem A V N* |
| word first | phrase first | *Dem N A* | none | *Dem V N A*, *Dem N V A* |
| phrase first | complete | *A N Dem*, *N A Dem* | *N V A Dem* | both, in both places |
| phrase first | word first | *A N Dem* | none | *A V N Dem*, *A N V Dem* |
| phrase first | phrase first | *N A Dem* | none | *N V A Dem*, *N A V Dem* |

*What is the same in all of them:*

- **The words of the noun phrase never have an order with a 2-1-3 pattern, whether or not other words come in between.** The proof in section 4.2 of the paper only looks at the point where word *a* is the next word. This word is in the noun phrase, so it makes no difference whether 7 or 7′ is used. So \**A Dem N* and \**A V Dem N* are excluded by the axioms, and no choice of types can bring them back.
- **The parts of a split noun phrase come in an order that the language also has when it is not split.** If axiom 7 holds in a string, or 7′ for a scattered noun phrase, it still holds when the words from outside are taken out, since whatever is lacking in the noun phrase is part of it.
- **The kinds are ordered.** Whatever is derived with an unbroken domain is derived with no domain, and whatever is derived with no domain is derived with a scattered one. The first is so because only axiom 8 is dropped. The second is so because 7 implies 7′: if the next word is part of what is lacking, it is in the domain.

*What this is good for:*

- **It tells us what a split can be.** If the order of the noun phrase is fixed, as in the four rows with *none*, it can only be interrupted if it is scattered, and then the parts keep their order. So if the parts have an order that the language does not have otherwise, as in German *Bücher hat sie viele geschrieben*, they cannot be a single noun phrase of any of the three kinds. This is what Féry and Fanselow (2020: 63) conclude on other grounds, such as the different case endings in Bulgarian.
- **The choice is made by words, not by languages.** In German, *wieviel* 'how many' can be separated from its noun, and other modifiers practically cannot (Féry and Fanselow 2020: 62). If the choice were made once for each language, this would be unexpected. If *wieviel* completes a scattered domain, and *viele* an unbroken one, there is nothing more to say.
- **It could be learned from what one hears.** As the kinds are ordered, one can start with unbroken domains. One noun phrase that is split is enough to show that the word in question has another type, and nobody has to notice that something is missing. (This is the *subset principle*, usually attributed to Berwick 1985.)

*How this relates to articles.* Bošković holds that only languages without articles allow adjectives to be separated from their noun. In these terms, articles would be words that complete an unbroken domain. The generalization could then be about what kind of word articles are. But nothing here says why they have to be like this, the generalization has been disputed, and I would not build on it.

*What it does not say.* Why a language has the types it has, here as for Holmberg's Generalization: this only says what is possible. Nor why only the top of the noun phrase can be scattered, and clauses with *that* cannot (117). These two would have to be stated once for all languages, and not in the lexicon of each. Finally, there may be more choices than needed. "No domain" only differs from the other two if the order of the noun phrase is free, so one would have to find a language with *N V Dem* and without *Dem V N*, although it has both *N Dem* and *Dem N*. If there are none, two kinds are enough.

*In the paper:* 116 and 117 are now in `paper/parts.tex`, in sections 2.5 and 3.2 and a new section 3.3, and McCawley (1982) is cited for his axioms. The paper says that the lexicon decides, and has the example with *wieviel*. Since then, the 27 grammars are in section 4.2, with a proof of the three statements for any number of words, and a shorter version of the table.

> **Checked:** the 27 grammars, and that the three statements hold for all of them.

*Not read:* Berwick (1985), and the papers for and against the generalization on articles, which I only know from Bošković (2014) and from abstracts.

**119. Nouns with arguments** (`python/objects_and_adverbs.py`, section 6.8 of `paper/parts.tex`). Øystein Nilsen asks about nouns like *analysis* in *analysis of the data*, since the paper says that nouns do not lack anything, and that verbs lack their objects.

What matters is whether the noun lacks its argument or the argument takes the noun. Of the orders of *N*, *A* and the argument *C* that begin with the noun, the first gives only *N C A*. The second gives *N A C* and *N C A*.

- **Prepositional phrases take the noun.** Adjectives after the noun precede its complements in Celtic, Romance and Semitic, unless they are heavy (Giurgea 2009, as reported in Belk and Neeleman 2017). If the noun lacked its complement, they could not. Prepositional phrases after verbs are the same (114).
- **The Hebrew construct state looks like a noun that lacks a noun phrase.** The two are adjacent, and the adjective follows. In the free state, with *šel* 'of', the adjective comes in between. Adjacency has also been attributed to prosody (Siloni 2001).
- **An obligatory argument need not be lacking.** If the noun is an *m*, the argument lacks an *m* and makes an *n*, and all else takes an *n* or what is made from it, the noun cannot do without its argument, and an adjective can still come in between. So it does not matter here whether Grimshaw (1990) is right that such arguments are obligatory.
- **A bare noun phrase is not always lacking.** In Welsh, adjectives come between a noun and its possessor (Sadler 1998). So this is a choice that words make.

*What does not follow:* that the adjective has to precede the prepositional phrase. \**N PP A* is derived either way, as before (114).

> **Checked:** the orders with each of the types.

*Read:* Belk and Neeleman (2017), section 2 in part; Bruening (2021), *Hebrew nominals do not require functional structure above the NP*, sections 1 and 2; Sadler (1998), sections 1 to 4 in part; Mourounas (2019), chapter 4 in part. *Not read:* Giurgea (2009), Grimshaw (1990), Borer (1999), Shlonsky (2004), Siloni (2001), Ritter (1991) and Adger (2013), which are only known through these.

**120. Raising in terms of parts and time** (`python/raising_parts.py`, `python/raising_time.py`, `paper/raising_parts.tex`). Øystein Nilsen asks for the raising paper in terms of parts and time. The first version, `paper/raising.tex`, stays as it is, in AK. The new one is called *Lacking a Subject* and uses the axioms of 108, without adding anything to them.

*The structure.* Seem takes a phrase that lacks a subject, and takes it as it is. What the two make up takes the subject. So everything that the subject is a part of has seem in it, and there is nothing that consists of the subject and the lower verb. This follows from axiom 6. What is passed on is that something is lacking, and not a phrase. So *taken* and *used* have to be kept apart: the subject is taken by *seem to win* and used by *win*.

> **Checked:** the 14 good sentences of 97 satisfy the axioms and the 7 bad ones do not, and all of them have the same orders as in AK. The sizes of complements are those of 99.

*Quantifiers.* By axiom 7, every word from a quantifier that comes first to the last word of what it takes is part of what it takes. So there is no low scope, whatever the type of the raising verb is, as long as the quantifier has its simple type.

*Raising is not sharing.* In 111, movement is one phrase that is part of two things. Raising could be the same, with seem taking the subject first and then a clause that has it as a part. But then the subject of a passive or a raising verb should be able to fill a parasitic gap, as in *The paper was filed after grabbing*. This is bad, in contrast to *What did Kim file after grabbing?* (van Urk 2016, who calls it a well-known difference; the observation is attributed to Engdahl 1983: 11–14). If the subject is taken once, they cannot. This is weaker than it looks, since subjects are also said not to license gaps in adjuncts that they c-command.

> **Checked:** with the types for sharing, the sentence is derived, and with those of 97, it is not.

*Time.* The conditions on closing a function and on interpreting a noun (93, 95, 96) were stated as meanings that are applied to each other. They can also be stated on the structure, with nothing but what has been heard, what is over, and what has been used. A reading is then a choice of two things in the structure: the one that the function is closed around, and the one that the noun is interpreted around.

> **Checked:** the 24 sentences of `names.py` get the same readings, both if the noun has to be interpreted where the function is closed and if it does not. A subject that comes last only gets high scope, as predicted in 98.

> **Corrected on 1 January 2027:** `raising_time.py` was wrong in two cases that are not among these sentences. In *Someone shouted to everyone to be careful*, low scope below *everyone* was missing, although *shout* uses the subject, so that the function can be closed there. And an object below *shout to everyone* was treated as if *shout* used it, so that *everyone* could not bind a pronoun in it. None of the readings in the paper change.

*Open.* As in 95, the condition on when a noun is interpreted is stated and not derived. It uses the same notions as axiom 7, but it is not the same condition. Van Urk explains the difference between the two kinds of movement with choice functions, which are used for something else here. This should be discussed. *Read:* van Urk (2016), *Why A-movement does not license parasitic gaps*, an abstract. *Not read:* Engdahl (1983), which is known through later work.

**121. *Which* and *how*** (`python/which_and_how.py`, section 6 of `paper/shared.tex`). In 111, movement is sharing. But *Hvordan vet du om Jon får lov til å oppføre seg?* is bad, and *Hvilket problem vet du om Jon får lov til å løse?* should be fine, as it is with *ikke*. Cinque (1990) distinguishes two kinds of A-bar movement here, and Øystein Nilsen wants to keep this distinction. Earlier, it was stated in AK as supposing against passing on. In terms of parts, nothing has to be added for it.

*What comes first can only be shared if it is complete.* Let *f* lack something and be heard first, before everything that takes it. By axiom 7, the next word is part of what *f* lacks, unless *f* has been taken. But what takes it has not been heard. So what it lacks has to follow, and *f* cannot be taken as it is later on. (This is in a footnote in *Shared Parts*.) So there are two cases:

| | Example | How the gap is filled | What stops it |
|---|---|---|---|
| The filler is complete | *hvilket problem* | C takes it, and the verb takes it again | closed domains |
| The filler stands for something that lacks something | *hvordan*, since a manner lacks a verb phrase | *hvordan* takes a clause that lacks a manner, and each word in between passes this on | the first word that does not |

*Tro*, *glemme*, *håpe* and *at* pass on a manner, and *om* and the prepositions *på* and *med* do not. This is stated. A manner that has just been mentioned is like an individual, and then *hvordan* can be complete.

> **Checked:** the same types give the judgements on *hvor syk* below, which were asked for after they had been fixed, although the words for these sentences had to be added. With one list of types, all 15 judgements by Øystein Nilsen from 27 December 2026 come out right, in simplified sentences. The types were written with these in view. If *hvordan* were always complete, four of the eight sentences with it would come out wrong.

*What follows:*

- **No closed domains are needed for *hvordan*.** *Fordi* does not pass on a manner, and this is enough.
- **Parasitic gaps.** With *hvilket problem*, a second gap comes for free. With *hvordan*, it does not: passing on a manner hands on one, and there are two to be filled. Only a word that takes two things that both lack a manner can do this. *And* takes two things of the same kind, whatever they are, but *without* does not. So gaps for manners and properties should be possible across the board, but not in adjuncts. Whether this is right is disputed. Cinque (1990) and Postal (1994, 2001) limit parasitic gaps to noun phrases, with examples like \**How sick did John say he felt before getting?* But Levine, Hukari and Calcagno (2001) give *How harshly do you think we can treat THEM without in turn being treated OURSELVES?* as good, with stress on the pronouns. They think that the bad ones are odd because one and the same degree has to hold of two things. All of these are quoted in Falk (2011, 3.2). In Swedish, such gaps are reported to be possible (Engdahl 1983). Norwegian is as the types lead one to expect (judgements by Øystein Nilsen, 2 January 2027): *Hvor syk må man se ut og føle seg for å få sykmelding?* is fine, and \**Hvor syk så Jon ut uten å føle seg?* and \**Hvor syk kan man se ut uten å føle seg?* are bad. The last one does not fit the explanation of Levine et al., since there is nothing odd about looking sicker than one feels. A property lacks a subject, so *hvor syk* is like *hvordan*. If *How harshly* is good, either *without* has a second type, or the manner is a certain one, and complete.
- **Right Node Raising is different.** What comes last need not be complete, so a manner can be shared across *om*. No judgements yet.

*What it costs:*

- **Embedded questions have to be open.** *Shared Parts* had them as closed, and then *hvilket problem* could not leave them either. This has been changed. For Norwegian, experiments found that many speakers are not sensitive to *whether*-clauses at all, although speakers differ (Kush, Lohndal and Sprouse 2018). Now one more of the 136 sentences in 111 comes out wrong, *shrimp that they threw away without asking why Joni wanted*. It has *why* and not *whether*, and it is in an adjunct.
- **Adverbs after the verb.** What lacks a manner cannot wait for *yesterday* in *How did he behave yesterday?*, so the verb has to take it, as with *ikke* in *Jeg så ikke Ola*. The same goes for the first of two conjuncts with a gap for a manner.
- **Prepositional phrases** are complete here. Then they should be able to fill parasitic gaps. Falk (2011) has a bad example from Italian, *A chi hai lasciato la lettera dopo esserti rivolto?*, and a good one from English, from Levine et al.: *That's the kind of table on which it would be wrong to put expensive silverware without also putting a fancy centerpiece.*

*Open:* why some words do not pass on a manner. Negation and quantifiers do, and what is wrong there is the meaning (Abrusán 2007). *Read:* Falk (2011), *Multiple-gap constructions*, section 3.2. *Not read:* Cinque (1990), Postal (1994, 2001), Engdahl (1983) and Levine et al. (2001), which are known through this and others, and the experiments, which are known through abstracts.

## Next

*Agreed on 27 December 2026, in this order:*

- **Level embedding.** Finding 100 has it for one version. Open: why there are different kinds of lacking.
- **A-bar movement** gets a separate treatment, with hypothetical reasoning. It is left out of the raising paper.
- **Quantifier movement in Icelandic.** The word order is in findings 102 to 105, and scope in 106. Open: the sentences to check with a speaker of Icelandic (86, 102, 103, 104, 106), which are in `questions/icelandic.docx`; and 'probably' under 'say' and 'want' (113); and whether objects can wait mainly in languages where they precede the verb.
- **The empirical paper** now has a section on level embedding (section 8, finding 101). Proposition 5 now does without the level m (113). Open: whether full objects in Polish can precede an adverb without the verb.
- **The paper on the axioms**, *Parts and Time* (`paper/parts.tex`; findings 108, 114, 115 and 116 to 118), is about base order. On 31 December 2026, its section on shared parts was cut to a short outlook. Open: why only whole noun phrases can be scattered, whether "no domain" is needed as a third kind (118), why a verb lacks a noun phrase but not a prepositional phrase, and why adjectives after the noun have to be next to it (114).
- **The paper on sharing**, *Shared Parts* (`paper/shared.tex`; findings 111 and 112), has the rest of that section, with its comparisons to Brody and Adger. Its introduction, the summary of the axioms and the conclusion are new. Open: why some domains are closed, the sentences that come out wrong, why conjuncts differ from adjuncts (Munn's observations, and 112), whether islands matter in questions with a gap at the end of both conjuncts (112), why heavy objects are special (112, 114), and how the axioms could say anything about reference. This is what one needs for the pronoun in *Kysset uten å danse med henne først har jeg henne aldri*, which is bad only if both pronouns are the same woman (112).
- **A better test of the conditions on sharing** (111) would have minimal pairs, with types that are chosen in advance. Most of the mistakes are bad sentences that are derived, so what is needed is above all bad sentences that would be derived if something were attached elsewhere.
- **The types of *uten* in the first paper** (163) should have room for an adjunct without a gap (112).
- **Other constructions that may share a part.** If sharing is what is behind movement and Right Node Raising (111, 112), one would expect to find it elsewhere. Nothing here has been looked at yet. Free relatives: one phrase belongs to both clauses, and in many languages it has to fit both in case. (Van Riemsdijk's *grafts* are an account with sharing, according to de Vries 2007: 6.) Serial verbs: two verbs, one object. Amalgams, as in *John invited you'll never guess how many people*. Control: one subject that is understood with two verbs. Parts of words, as in *his theory under-, and her theory overgenerates* (Sabbagh 2007, in Bachrach and Katzir 2007: 5).
- **The raising paper** now also has a version in terms of parts and time (120). Finding 107 has raising out of finite clauses. Still to read: Halpert (2019). Open: is it only found where embedded clauses can lack an overt subject? Test subjects that come last (finding 98).

*From before:*

The aim is the exact formalism behind the orders of Universal 20 and the base order of words, with the domains that this needs.

1. Is the store of haves a stack (44, 45, 53)? Clusters do not decide it (54).
2. What it is that a phrase lacks, when it has to follow its functor (42). If one of the six orders can be the only one in a language, how is a complete phrase required to wait (47)?
3. How strong the grammar is without a limit on open arguments (7). It is stronger than a context-free grammar (117).
4. Which words can ask for one that waits (49). It can always be the next one in Romance and Norwegian (55, 56). The mark can then be replaced by a lifted type, and the theorems hold without a case for waiting words (57, 58). The formal paper does this. Hungarian works in the same way (59).

*Parked,* since it goes beyond the base orders:

- Judgements on the last sentences in finding 12, and on those in 33. Islands.
- The rest of Norwegian: the finite verb first (13), keeping (14, 5), and adverbs as topics (33). Hungarian in the same terms (4). Whether binding has the same domains.
- Individuation (18): separate identity from counting in the model, with units (classifiers) in between; events; what groups remember; the same exercise for clauses as in finding 20. Read Ramchand and Svenonius first.
- Universal 25 (60).

## Citations in the formal paper

Checked on 27 December 2026. *What the paper says was compared with the text itself:* Nilsen (2003), section 1.4, and through it Ackema and Neeleman (2002), Mulders (2002) and Kayne (1994); Medeiros (2018); Moortgat (2010); Stanojević and Steedman (2021); Morrill and Valentín (2026) and Moortgat and Moot (2011), for the notion that is cited; Abels and Neeleman (2026), in the version at UCL Discovery.

*Only with abstracts, catalogues or later papers:* Knuth (1968), Cinque (2009), Steedman (2020), Pollock (1989), Kurtonina and Moortgat (1997), Moortgat (1999), Dryer (2018), Holmberg (1999), Abels and Neeleman (2012, 2023), Grimshaw (2005).

*Not looked up now:* Andreoli (1992), Cardinaletti and Starke (1999), Cinque (2005), Gentzen (1935), Girard (1987, 1993), Greenberg (1963), Hodas and Miller (1994), Lambek (1958), Moortgat (1996), Moot and Retoré (2012), Polakow (2001), Polakow and Pfenning (1999). Only the edition and the authors of Di Cosmo and Miller (2023) were looked at.

*Open:* the page of *il ne possédait déjà plus rien* in Cinque (1999). Both papers say 5. A review in *Revista Memento* (2009) is reported to give 11. The page range of Grimshaw (2005). (Abels and Neeleman (2026) is on pages 329–371, according to Crossref.)

## Reading

| | Status |
|---|---|
| Moortgat (1999), *Meaningful patterns* | Read, except the derivations in the figures |
| Moortgat, *Typelogical Grammar* (Stanford Encyclopedia) | Sections on control read |
| Moortgat (1997), *Categorial type logics* | Not available here |
| Morrill (1994), *Type Logical Grammar*, and later work on discontinuity | Not read |
| Williams (2003), *Representation Theory* | Chapters 3, 7 and 8 read, passages of 4 and 5. Chapters 1, 2, 6 and 9 not read. See finding 29 |
| Bastenhof (2011), *Polarized Montagovian semantics* (arXiv 1101.5757); Greco et al. (2020) (arXiv 2011.02895) | Abstracts and passages on polarity only |
| Medeiros (2018) | Read in part, see finding 51 |
| Polakow (2001), *Ordered linear logic and applications* | Chapters 2 and 4 and section 10.8, see finding 51 |
| Moortgat (2010), *Symmetric categorial grammar: residuation and Galois connections* | Most of it read. The Galois connected operators are used there for scope, and not for order |
| Kogkalidis, Moortgat and Moot (2020), *ÆTHEL* | The part on types read. Unary operators mark heads and dependents, which is close to projecting and embedding |
| Johnson (1998); Morrill (2000), *Incremental processing and acceptability* | Opening sections only. Available at aclanthology.org (J00-3002) and arXiv (cmp-lg/9711012) |
| Svenonius, *The Workspace as a source of Hierarchy in Extended Projections* (Nordlyd) | Not read. septentrio.uit.no |
| Dékány (2016), handout on the lower functional projections of the noun phrase, eggschool.org; Keizer on modifier-numeral order in English | Known through summaries |
| Keenan (2013); Ionin and Matushansky (2004, 2006); Solt (2007), on adjectives and numerals | Known through others |
| Fox, on Scope Economy | Not read for this |
| Ionin and Matushansky (2006), *The composition of complex cardinals* | Only the abstract. typeset.io |
| Hurford, *The Packing Strategy* | Known through a summary |
| Rothstein (2010); Landman (2011), and Iceberg semantics | Known through summaries |
| Frege, *Grundlagen*, on numbers and concepts; Kaplan, *Demonstratives*; King, on complex demonstratives | From memory, to be looked up |
| Wurmbrand, on restructuring infinitives; Kiefer and Németh (2018), on Hungarian bare nouns | Known through others |
| Morrill and Valentín (2026), *Logical Computational Linguistics*, arXiv 2604.17346 | Only the polarities of the connectives and the brackets. Section 15.2 is on Dutch verb raising, to be read |
| Kayne (2005), *Movement and Silence*, on NUMBER and COLOR | Known through summaries |
| Her and Tsai, *Color isn't Silent, Shallow isn't Deep* | Only a summary. onesoonher.github.io |
| Baker (2003), *Lexical Categories* | Not read. Known through a review and descriptions |
| Gupta (1980), *The Logic of Common Nouns* | Not read, known through others |
| Ramchand and Svenonius (2014), *Deriving the functional hierarchy* | Only the abstract. munin.uit.no/handle/10037/6890, which did not answer |
| Chatzikyriakidis and Luo (2018), *Identity criteria of common nouns and dot-types for copredication* | The part on adjectives read, the rest searched |
| Acquaviva, *Roots, categories, and nominal concepts* | Sections 2, 3 and 8 read |
| Krifka (1990), *Four thousand ships passed through the lock*; Barker (1999), *Individuation and quantification* | Known through others |
| Zamparelli, *Layers in the Determiner Phrase* | Not read. Known through descriptions and a review |
| Grimshaw (2005), *Extended projection* | Not read, known through others |
| Nakano (2000); Atkey and McBride (2013), on guarded recursion | Known only through later papers, such as arXiv 1606.09455 |
| Borer (2005), *In Name Only* | Only Potts's review |
| De Clercq, Caha, Starke and Vanden Wyngaerd, *Nanosyntax* (survey article) | Read. See finding 30 |
| Starke (2018), *Complex left branches, spellout, and prefixes* | Pages 239, 240, 242, 246–248, in the preview on Google Books. See finding 32 |
| Starke (2009) | Not read |
| Dryer (2018); Cinque (2005, 2025) on Universal 20 | Searched for languages with more than one order. The supplements could not be opened |
| LaPolla (2003), *Qiang* | The noun phrase section |
| Ionin and Matushansky (2006, 2018) on complex numerals; *Complex numerals in English: constituents or not?* (*English Language and Linguistics*, 2022) | Only the abstracts |
| Polakow and Pfenning (1999), *Natural deduction for intuitionistic non-commutative linear logic*; Hodas (1992), *Specifying filler-gap dependency parsers in a linear-logic programming language* | Only the abstracts |
| Cremers (1999), *A note on categorial grammar, disharmony and permutation*, aclanthology.org E99-1044 | Read (two pages). The collapse with crossed composition |
| Kurtonina and Moortgat (1997), *Structural control*; Vermaat (2006), *The Logic of Variation* | Not read. Known through the Stanford Encyclopedia and abstracts |
