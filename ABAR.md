# A-bar dependencies in the Ask-or-Keep calculus

Research notes, 27 December 2026 (Claude). A proposal to discuss, not a draft of a paper. Everything marked *checked* is in `python/supposing.py`.

**Status of the literature.** Abels (2007) has been read in full (the manuscript, version 2.2). Abels (2009, 2012) are known from abstracts only. Cinque (1990), *Types of A′-Dependencies*, has **not been read**. I could not find the text online. His test for islands is known from Szabolcsi and den Dikken's survey *Islands* (read in part), and a few points are confirmed by Cinque's later paper on the Complex NP Constraint (read in part). The rest is general knowledge, marked (†), and has to be checked against the book.

## 1. The proposal in short

1. A-bar movement is **supposing**. A filler asks for a clause with a gap, *x* ⇝ *C*, and to make one, the listener puts a silent *x* in the store of what has been kept.
2. Nothing else in the calculus changes. No structural rule is needed, since the store has no order anyway.
3. There are then **two ways of leaving something behind**: words can *pass on* what is lacking (⊸), or a gap can be *supposed* (⇝). This is taken to be Cinque's distinction between successive cyclic and long movement (decided by Øystein Nilsen, 27 December 2026). The raising paper and the empirical paper are only about the first.
4. Domains get a size, and gaps get a height. One condition on the two gives islands and the order of operators in the left periphery. This is Williams's idea, and close to Abels', but section 5 has data that neither covers as it stands.

## 2. The rules

| | To prove | it is enough to prove | |
|---|---|---|---|
| Suppose | Δ ; Ω ⊢ x ⇝ C | Δ, x ; Ω ⊢ C | x is an atom that no word gives |
| Domain | Δ, G ; Ω, Ω′ ⊢ B | G ; Ω ⊢ □ₖA and Δ ; [A] Ω′ ⊢ B | G has only gaps, all higher than k |

The other five rules are as they were. Without gaps, Domain is also as it was, apart from the size.

**Why a second arrow?** The ordinary right rule for ⊸ would destroy results that we have. Then any string that lacks something passes it on, whether or not its words do. *Checked:* \**lo voglio non vedere* and \**Jean les veut voir* are derived with it, and not without it (section 7 of the empirical paper). It would also remove the point about *that* in section 3 of the raising paper.

So ⊸ and ⇝ divide the work: ⊸ has a left rule only, and ⇝ has a right rule only. **⊸ is what words do, and ⇝ is what strings do.** No word is ever used as a ⇝, it can only ask for one.

**Why only atoms?** The store only has what can wait. If functors could be supposed, *a* ⊢ (*a* ⊸ *b*) ⊸ *b* would be derived, which is type lifting, and "nothing waits that can act" would be gone.

## 3. What follows

**A gap is a silent word next to its filler.**

> Let no domain intervene. Then ·;Ω ⊢ x ⇝ C if and only if ·; x, Ω ⊢ C.

*Proof.* By Suppose, the left side is x ; Ω ⊢ C. A silent *x* at the front can only be heard and kept (or, if Ω is empty, fit), and this gives the same sequent. ∎ *Checked* on about 190,000 random strings.

So the main theorem applies as it stands, with one more word. There is no gap in the place where the phrase is "missing". This differs from the usual view of traces, and it is the same conclusion as in the raising paper: nothing is in the lower position.

**Fillers come first.** A filler asks for an x ⇝ C. This is not an atom, so it cannot be kept, and by (ii) of the main theorem, it ends after the filler. No direction is stated. *Checked* for hierarchies of up to 5 words. This is the same reason as for Holmberg's Generalization.

**The base orders are not affected.** Types without ⇝ derive what they did, as Suppose never applies. With the lowest word in front, the others come in 1, 2, 5, 14, 42 orders: Universal 20 holds below the filler. This is what finding 13 found for Norwegian.

**Cut.** ⇝ has no left rule, so an x ⇝ C in use can only fit, and it can be replaced by a string without any new case. A domain with gaps in it was proved with its own gaps only. This is a sketch and not a full proof. *Checked:* no counterexample in about 15,600 random cases where both premises hold, 6,700 of them with gaps or domains.

**A before A-bar.** A raising verb asks for *s* ⊸ *t*. A clause with a gap is an *s* ⇝ *t*, and nothing turns the one into the other. So \**John seems that Mary saw* is out, whatever *that* passes on, while *Who seems to win?* is fine. This is the ban on improper movement, and here it follows from there being no right rule for ⊸.

- The only way from A-bar to A is a word that takes a ⇝ and gives a ⊸. *Easy* in *John is easy to please* is such a word. So "improper" movement is possible, but always with a word that says so.

## 4. Cinque's types

As I remember them (†), the four cases differ in what they are sensitive to. That clitic left dislocation obeys the Complex NP Constraint is confirmed by the later paper.

| | Strong islands | Weak islands | Here |
|---|---|---|---|
| Hanging topic | no | no | no dependency: an ordinary pronoun |
| Clitic left dislocation | yes | no | supposed, and a clitic takes the gap: x ⊸ (type of the clitic) |
| Long wh-movement, topicalization | yes | no | supposed, and the verb takes the gap |
| Successive cyclic wh-movement | yes | yes | passed on, word by word |

- **His test** (from the survey): an island that allows a gap for a prepositional phrase is weak, and one that at best allows a gap for a noun phrase is strong. The latter gap is a silent pronoun, and not a trace. So *This is a topic which John left without talking about* does not count against our domains: it is the first row of the table, with a silent pronoun. Such a pronoun has to be added.
- *Strong islands* are domains that let no gap in. *Weak islands* are words that do not pass on, like *non* for clitics.
- *Which book do you wonder whether John fixed?* against \**How do you wonder whether John fixed it?* *Checked,* with clitic left dislocation and an adjunct island as well.
- **Who can be moved long?** For Cinque (†), it is referential phrases. In the raising paper, *individuals* can wait and quantifiers cannot. The two may be one: a gap has to be an atom, so only what stands for an individual can leave a gap in the store. Manners, amounts and predicates have to be passed on. Prepositional phrases like *al quale* can also be moved long, so "individual" has to include them. **I think this is the most promising idea here,** but that individuals are atoms and manners are not is an assumption.
  - *Support.* The survey argues that this is the right distinction: what matters for weak islands is not discourse linking or being an argument, but whether the phrase ranges over individuals. Romanian *cîte femei* 'how many women' can leave a factive clause if it is about women, and not if it is about numbers (Dobrovie-Sorin 1994).
  - *Against.* Weak islands seem to be about scope, and not about single words. *How did every boy behave?* is good if *every boy* has scope over *how*, or is independent of it. "This word does not pass on" says nothing about that. If passing on a manner depends on what the word means, it might, but this has not been worked out.
- **Parasitic gaps.** The logic is linear, so one filler cannot fill two gaps. Cinque argues independently that some gaps are base-generated silent pronouns, and that only noun phrases can be. That parasitic gaps are among them is (†).
- This also bears on the question left open in finding 100, why there are different *kinds* of lacking: there are two mechanisms.

## 5. Abels' types

Abels (2007) orders the types of movement, and generalizes the ban on improper movement (his 13): a constituent cannot undergo a movement if it has been *affected* by a later type. A phrase is affected if it moves, or if something moves out of it, or if it is inside something that moves. For German, his table (17) has A < scrambling < wh < topicalization. (His summary in (37) has scrambling before A.)

| Case | His examples | Here | Status |
|---|---|---|---|
| The same phrase moves twice, A < A-bar | *\*What seems that it was said?* | no right rule for ⊸ | derived |
| A-movement out of a wh-phrase | *\*Oscar was asked how likely to win it was* (27b) | *how* gives a clause that lacks nothing | derived from the type of *how*. *Checked* |
| wh-movement out of a topic, against topicalization out of a wh-phrase | \* (30b) against ?? (30a) | the clause with a topic is bigger, so only higher gaps get in | from heights, which are stated |
| Remnants left by A or scrambling, in front | *How likely to win the race is John?*, *Ein Buch gelesen hat darüber keiner* | the phrase lacks something (⊸) | derived, like *kysset* |
| Remnants left by wh, as topics | ?? *Hans zu geben weiß ich nicht, was Fritz abgelehnt hat* (35b) | possible if the higher verb asks for the object of the missing infinitive, as *har* does | *checked*, with extra types |
| Remnants left by a later type, moved by an earlier one | \* throughout | nothing excludes these in general | **open** |

So the first cut in the order, A before A-bar, comes from having two mechanisms. The rest of it has to be stated as heights. His ban also covers remnants, and ours does not yet.

**Where one height is not enough.** Abels rejects Williams's version because of three cases. Here they come out differently:

- *French* il a tout fallu que je leur enlève: this is passing on, and lexical (finding 84). Heights are only about gaps, so it is no counterexample. The same goes for exceptional case marking.
- *Kîîtharaka* (41d): a wh-phrase has crossed one *atî* 'that', and stands to the right of the next. This is possible here only if *atî* completes a domain of a fixed, small size, although there is a wh-phrase in it. Then the size of a domain cannot always be read off its contents, and the wh-phrase should not make the clause an island. This has to be looked at.

**Cross-serial dependencies.** Abels has two objections to the remnant movement analysis in Nilsen (2003), and to Koopman and Szabolcsi (2000).

1. It violates his ban, since verb phrases and adverb phrases have to feed each other. This does not apply here, as nothing moves.
2. It could just as well give the inverse order, *C B A V3 V2 V1*, which he claims is never found without a bound (his 51). **This does apply here.** (An earlier version of these notes said that it did not. That was wrong.) *Checked:* if a verb wants its own argument *after* those that it passes on, the order is straight, and if it wants it *before* them, the order is inverse. Nothing in a list of types prefers the one to the other (but see section 9). He says the same of Steedman's account and of Bresnan et al. (his note 30), and we are in the same position.

This matters for the empirical paper as well. The proposition on arguments is correct, but that the arguments come "in the order of the hierarchy" depends on the types of the verbs, and is not a corollary. This has now been put right there (section 9).

**Three more points from Abels.**

- *Successive cyclic movement can be heard, also with* who. In Kîîtharaka (41), the verb of every clause that *ûû* 'who' has crossed has a marker, and with *who* left in place, it does not. For us, a word that is marked in this way should be one that passes something on. But *who* is about individuals, which are supposed. So individuals must be able to do both: **what sets manners apart is that they cannot be supposed, and not that individuals cannot be passed on.** This is compatible with the split. A prediction is that the marker should be missing when *who* leaves a weak island. I have no data on this.
- *Weak crossover in German* (20-22, from Wiltschko): *welchen Studenten* can bind *seine Eltern* in the clause where it starts, but not in a higher clause that it has left. He takes this to show that scrambling feeds wh-movement. Here this would follow if binding is from the place of the gap, and never from the filler: the gap can come before the subject in its own clause, as a scrambled object can, but not before a word outside the domain. English would differ in that the gap cannot precede the subject. *Not checked,* and that the filler does not bind is an assumption.
- *Müller's generalization:* a remnant is not moved by the same type of movement that created it. We do not derive this.

**Left periphery.** The abstract of Abels (2012) says that what can cross what at a distance fully predicts Rizzi's local order. Here, let an operator of height *h* take a clause of size *k* < *h* and give one of size *h*. *Checked* for four heights: *h* can precede *k* in one clause exactly when *h* can leave a clause with *k* in front. Both are the condition k < h, so neither has to be stated in terms of the other. Recursive topics would need k ≤ h.

## 6. Compared with the raising paper

| | Raising | A-bar |
|---|---|---|
| Who does it | words, by their types | the listener, when a filler asks for it |
| Stops at | the first word that does not pass on | the first domain that is too big |
| The phrase itself | is kept, and used late | acts at once, and only a silent *x* is kept |

- *What stays.* The type of *how* there, (s ⊸ t) ⊸ (((s ⊸ t) ⊸ t) ⊸ t), is called a stand-in. With section 4, it can stay: a predicate is passed on, so ⊸ is the right arrow.
- *Learning.* The paper says that words only pass on what they pass on in simple clauses. Then *that* should not pass on a manner either, and *How do you think that he fixed it?* needs evidence from long questions. This is a cost.
- *Condition C.* (when) there says that a noun is interpreted from when it is heard until it is used. If the noun of a *which*-phrase counts as used when its gap is, it can be interpreted early or late. This gives *Which of his pictures does every boy like?*, and also *Which picture of Harry did he frame?*, in line with Stockwell et al. (2021).
- **Weak crossover is a problem.** The condition on binding there says that a quantifier binds what is used after it is heard. A *wh*-phrase is heard first, so \**Who does his mother love?* is predicted to be fine. Perhaps binding counts from when the *gap* is used, and not from when the filler is heard. The German facts in Abels (22) point that way: a long wh-phrase can bind into its own clause, but not into the higher one. Not worked out.

## 7. Compared with the empirical paper

- *Passing on* is what that paper has for Dutch arguments, climbing and French verbs. None of it needs ⇝, and it should not get it (section 2 above).
- *The position in front* of Norwegian clauses can now be filled: *Marit så jeg ikke*, \**'a har jeg ikke sett*. *Checked,* and *Sett har jeg 'a ikke* and \**Sett har jeg ikke 'a* too. The auxiliary asks for the object of the missing participle, so the pronoun comes before *ikke*, as with *så 'n ikke*.
- **What a filler leaves must be an atom that no word gives.** My first version let *har* pass on that a real participle was lacking. Then a spoken participle can supply it, and \**Har jeg 'a ikke sett* is derived, against Holmberg's Generalization. With an atom like the *v* of the formal paper, it is not. This is a condition on the lexicon, for both ways of leaving something behind.
- **Objects are the main tension.** To derive Holmberg's Generalization, Norwegian objects lack something, so they are functors and cannot be supposed. So every verb needs a second type that asks for a silent atom, *o\**. This is regular, but it is stated.
- *Adverbs and verbs* (Abels' 48, from Nilsen 2003): in *at det ikke lenger alltid helt kunne ha blitt ordnet*, he takes the adverbs to belong to different verbs. The empirical paper derives the order with all adverbs above all verbs. If *helt* has scope below *kunne*, the order has a 2-1-3 pattern, and other types are needed.
- *Not settled:* *Sett har jeg Marit ikke* is derived. Finding 12 has \**Kysset har jeg Marit ikke*, but the formal paper now allows *Jeg så Ola ikke* with contrast.

## 8. Open

1. Gaps before their fillers. If fillers always come first, relative clauses before the noun (Japanese, Turkish) cannot have a filler after the gap. Either the verb's ending makes the relative, or they are not like English relatives. Rightward movement (extraposition, heavy noun phrases) is also excluded.
2. Wh in situ, and multiple questions.
3. Which domains are how big. Nothing explains why adjuncts are strong islands. Cinque's later paper has real extractions from relative clauses in Italian, as in *Giorgio, al quale non conosco nessuno che sarebbe disposto ad affidare i propri risparmi*, so the size cannot simply be that of relative clauses.
4. Weak crossover, and whether noun phrases let gaps in (*who did you see a picture of*).
5. What to do in the formal paper: it says that there is one arrow and that nothing will be added to its rules. I would leave it as it is, and treat this in a separate paper.

**Decided (Øystein Nilsen, 27 December 2026):** the split between passing on and supposing carries Cinque's distinction. So weak islands are about passing on, and heights are only for gaps that are supposed. The alternative, where everything is supposed and weak islands come from heights, is dropped.

**What this commits us to, in the order I would take it:**

1. *Why only individuals can be supposed.* An answer is in section 11: the rest are functors.
2. *Why some words do not pass on a manner.* For negation and quantifiers, the question was wrong: they do pass it on, and the bad cases are bad because of what they mean (section 12). For *whether*, *regret* and the like, see section 13.
3. *How a child learns that* that *passes on a manner,* when simple clauses give no evidence for it.
4. *Silent pronouns,* for noun phrase gaps in strong islands and for parasitic gaps.
5. *Inverse cross-serial orders.* Done, see section 9.
6. Checking all of this against Cinque (1990) itself.

## 9. Inverse cross-serial orders: what permits them, and what to change

`python/passing.py`. No phrase can be kept here, so the main theorem fixes everything except which types there are.

**What permits them.** Not the rules. ⊸ has no right rule, so *a ⊸ (b ⊸ v)* never becomes *b ⊸ (a ⊸ v)*. It is the *lexicon*: types are listed one by one, and a verb that takes *b ⊸ v₂* may be listed as giving *b ⊸ (a ⊸ v₁)* or *a ⊸ (b ⊸ v₁)*. The types do not say that only the first is a case of passing on. It is: from *A ⊸ B* we get *(x ⊸ A) ⊸ (x ⊸ B)* (Geach's rule, composition, B), and what is passed on is wanted first. The second also needs a permutation.

**The change.** List only basic types, and get the others from two operations:

- *Raise:* *a* gives *(a ⊸ X) ⊸ X*, where X is a phrase.
- *Pass:* *A ⊸ B* gives *(x ⊸ A) ⊸ (x ⊸ B)*.

| Verbs with one argument each | Two pairs | Three pairs | Orders of the arguments, if they come first |
|---|---|---|---|
| Raise, and Pass for verbs only | 3 strings | 12 | the straight one only (also for four pairs, 54 strings) |
| Pass for raised words as well | 5 | 43 | all |
| Types listed freely | 5 | 47 | all |
| Basic type with the verb's own argument first | 5 | 31 | some inverted, but not the inverse cross-serial order |

**It should not be a rule of the calculus.** Raise and Pass, used freely on each other's results, give every permutation: C = B(T(BBT))(BBT) (*checked* as a term). In a calculus with sides, the slashes stop this. Here, nothing would. So Pass has to be stated of words, and whether raised words have it is where languages differ. This leaves all theorems of the formal paper as they are, since they hold for every lexicon.

**Scrambling.** German has the inverse order with two pairs: *daß den Kühlschrank niemand zu reparieren versprochen hat* (Rambow and Joshi 1994, their 6b). So excluding it altogether would be wrong. It is what we get if raised words pass on. Since Pass only adds types, the straight order is then there as well. **So the inverse order can never be the only one.** The proof is in the empirical paper (section on verbs and their arguments).

**What it costs, and what is open.**

- Three assumptions remain: a verb wants its verb phrase before its own argument, X is a phrase and not a verb that lacks its verb phrase, and raised words pass on only in some languages.
- Abels says that there is no *unbounded* inverse order. Rambow and Joshi say that scrambling has no bound, but mark an example with three verbs as ??. We side with neither.
- With Pass as an operation, a finite list of basic types gives the Dutch order for any number of verbs. But the proof in FORMAL.md ("Power", 1), that open arguments without a bound are too strong, probably applies then. *Not checked.*
- Finding 63 said that a word that asks for a phrase that lacks it does not pass on, and finding 64 weakened it. This is the same choice.

## 10. Is German scrambling passing on by arguments?

Compared with the properties listed in Haider's survey, *Mittelfeld Phenomena* (sections 2.1, 2.2 and 2.5 read), which are his claims and judgements.

| Haider | Here | Fits? |
|---|---|---|
| All orders of a verb's arguments, and scrambling can be repeated | raised words pass on, any number of times | yes |
| Never obligatory. The base order is always there | Pass only adds types | yes, derived |
| The base order depends on the verb (*interessieren* has ACC > NOM) | the order in which the verb wants its arguments | yes |
| The binder and the bindee are where they are heard, with no reconstruction (his 14, 15) | what comes first applies to the rest | yes, not checked in the program |
| Clause-bound. Orders across infinitives are clause union, where the verbs form a cluster | the verbs have to pass on, and *daß* does not | yes, if *daß* does not |
| Never across the verb, and only in OV languages | arguments that pass on precede the verbs. If the verb asks for them, their order is fixed (Icelandic) | yes |
| Dutch does not reorder arguments | they do not pass on | stated |
| **Scrambled orders have two scopes, and base orders one** (Frey 1993) | only surface scope with Pass alone, and low scope for indefinites with choice functions | partly: base orders with an indefinite should have two as well |

**Scope.** *daß mindestens einige Fragen fast ALLe Schüler beantworten konnten* (his 25b) also has the scope of the base order. If a raised word can pass on, instead of an *x*, that a *quantifier* over *x* is lacking, *(x ⊸ (a ⊸ t)) ⊸ (((x ⊸ t) ⊸ t) ⊸ t)*, this is derived. The scrambled quantifier is then used below the word that it has crossed. *Checked* (`scopes()` in `python/passing.py`): A B and A B C have one scope, B A has two, and C A B has three (CAB, ACB, ABC). This is also what Frey's principle gives in these cases. The base order has one scope since nothing is passed on by a raised word there. The raising paper passes on quantifiers in the same way (there as an alternative to choice functions), but here the entry is an extra assumption. It must not be extended to reciprocals, or \**daß man aneinander die Bilder anglich* would be derived.

**This does not agree with the raising paper.** There, passing on a quantifier is considered and rejected, since *every coin* would then have low scope too, and low scope comes from indefinites being individuals, with a function that can be closed low. The two make different predictions for German:

| | Scrambled indefinite over a universal | Scrambled universal or negative over another quantifier | Base order, indefinite over universal |
|---|---|---|---|
| Passing on a quantifier (dropped) | two scopes | two | one |
| Choice functions (raising paper) | two | **one** | **two**, if the verb can close the function |

In all of Haider's examples of ambiguity, the scrambled phrase is an indefinite, so they do not tell the two apart. Choice functions then cover the scrambled orders without a new type. But they do not derive his contrast with the base order, unless closing by the verb is restricted. Philipp and Zimmermann's result for base orders goes the other way. Some of his indefinites are modified (*mehr als einem Test*, *mindestens ein Bild*), which is the open problem with *at least one soldier* again.

*Test:* a scrambled universal over something that is not an indefinite. Øystein Nilsen asks whether my first example, *daß fast jeden Studenten höchstens zwei Lehrer kennen*, is a case of entailment that looks like scope (Reinhart). It is related: if every student is known by at most two teachers, then at most two teachers know every student. So the surface reading entails the inverse one, and a situation where both are true shows nothing. Only one where the surface reading is false does. With *genau zwei*, neither reading entails the other (*checked* on small models), so this is better:

> *daß jeden Studenten genau zwei Lehrer kennen*. A and B know all the students. C, D and E know some of them each. Is it true?

It is false with surface scope, and true if *genau zwei Lehrer* has scope over *jeden Studenten*. In Haider's scrambled examples, the surface reading (there are some questions that ...) also entails the other one, so the second reading is real only if the sentence is accepted when the questions vary with the pupils.

**What does not follow, or is disputed:**

- Which *phrases* scramble. For us, it is the words that are crossed that need an entry, and not the ones that scramble. Haider reports that a scrambled indefinite loses its existential reading, and that stress matters. We say nothing about this.
- Why German has it and Dutch does not. Haider looks for this in case. We state it.
- The scope facts are less clear than Haider has it. Philipp and Zimmermann (2020) report experiments with inverse scope in base orders as well. (Known from the abstract.)
- Scrambling out of infinitives that are not in a cluster (the "third construction") is controversial.
- Rambow and Joshi take scrambling across infinitives to be unbounded, and Haider takes it to be clause union within one clause. We are closer to Haider: the verbs have to pass on.

**An older version of this idea.** In HPSG, verbs attract the arguments of their complement (Hinrichs and Nakazawa), and the order is then free among them. The part that may be new is that it is the *arguments* that pass on. *Not searched properly.*

The empirical paper now cites Haider for this. Its footnote on scope presents the ambiguity as his claim, and uses choice functions for low scope, as in the raising paper (decided by Øystein Nilsen, 27 December 2026). The type that passes on a quantifier is not used.

**Not read:** Frey (1993), Fanselow, Müller, Abels's chapter on word order, and Rambow (1996), the last two because their sites are blocked here.

## 11. Weak islands: who can be supposed, and who gets in the way

This is about points 1 and 2 of the list in section 8. Both may come from what the raising paper already says: *nothing waits that can act*.

**1. Who can be supposed.** What is supposed is put in the store, and only atoms can be there. So:

| What the filler stands for | Type | Can be supposed |
|---|---|---|
| an individual (*which book*, *al quale*) | atom | yes |
| a manner | that of an adverb, a functor from phrases to phrases | no |
| a predicate, or a number of things | functor | no |
| a function (*which book* answered by *her mother's*) | functor from individuals to individuals | no |

In the survey, these are what is sensitive to weak islands, including the last one, which is due to Cresti. Cresti and Rullmann require that what leaves a weak island is of type *e*, without saying why. Here there is a reason, and it is the one that makes functors follow. So we no longer need a silent atom for manners: *how* asks for a clause that lacks an adverb, and the type is the same as that of *badly*. What is left as an assumption is that individuals are atoms, and the raising paper has it already.

**2. Who gets in the way.** *(Withdrawn, see section 12. It is kept because the facts are the ones to explain.)* *How did every boy behave?* does not have the reading where *how* has scope over *every boy*. *How did a boy behave?* is fine (survey, 26 and 28).

- *Every boy* is a quantifier. It asks for a phrase that lacks a subject. If the phrase also lacks a manner, *every boy* has to pass this on, and raised words do not do so in English.
- *A boy* is an individual that is picked by a choice function. It is an atom, it is asked for by the verb, and there is nothing that it would have to pass on.
- *Which book did every boy read?* is fine with *which* over *every*, since the gap is supposed, and the store is not affected by who asks for what.

So the noun phrases that make weak islands should be the ones that lack low scope with raising verbs: the split between *every coin* and *someone from New York* in the raising paper. *As far as I know, this link has not been made, but I have not searched properly.*

*Checked* (`WEAK` in `python/supposing.py`): 21 strings with *which* and *how*, across *every boy*, *no boy*, *a boy*, *not*, *think that* and *wonder whether*. With one more type for *every boy*, where it passes on, *how every-boy fix it* is derived. The types were written with the data in view.

**What does not follow:**

- *Negation, "always" and "whether".* They are not raised words, and *think* and *want* do pass on. It has to be stated that they do not. For Szabolcsi and Zwarts, it follows from what they mean. Our account covers noun phrases only.
- *Several events.* *How did you never behave?* is good, and *How didn't you behave last night?* is not (Szabolcsi's slides). If it is negation as a word that does not pass on, this is unexpected.
- *One time only.* ??*Which soldiers didn't destroy this house?* is about individuals, and is still bad (survey, 29b). For us it should be fine.
- *Pair-list readings.* *How did every boy behave?* with *every boy* over *how* is good. It needs a quantifier that takes a question, and is not in the program.
- *Modified numerals.* Szabolcsi (2008, slides) lists *wh*-phrases, *only*, *no*, *every*, *each*, and *less* or *more than five* as interveners, and gives \**how two or more girls behaved*. This fits, since modified numerals are quantifiers for Reinhart. But *at least one soldier* has low scope in Fox's example, which is already a problem in the raising paper. It should then not make a weak island.

**A conflict with section 10.** German arguments pass on, as this is what scrambling is. Then *wie* should be able to have scope over *jeder Junge*. If it cannot, passing on has to be limited to certain kinds: individuals, but not manners. Now that quantifiers are not passed on, this is a simple statement: German arguments pass on that an *individual* is lacking. *To be asked:* does *Wie hat sich jeder Junge benommen?* have the reading where one manner is shared by all, without taking this for granted?

## 12. Negation and quantifiers do pass on manners

Section 11 says that *every boy* and *not* do not pass on a manner. This cannot be right. Fox and Hackl observed that a modal can make a negative island good, and Abrusán (2007) has the same for manners:

| | Judgement | *how* past *not*? |
|---|---|---|
| *How didn't John behave?* | bad | yes |
| *How is John not allowed to behave?* | good | yes |
| *How did John certainly not behave?* | good | yes |
| *How many pounds does every boy weigh?* (at least that much) | reading missing | past *every boy* |
| *How many pounds are you sure that every boy weighs?* (Spector) | reading there | past *every boy* |

If *not* does not pass on a manner, no modal above or below it can help, since the manner has to get past *not* all the same. *Checked:* with *not* as in section 11, the good ones are out along with the bad one. With *not* passing on, all three are derived (`STAYS`, `PASSES`, `MODAL_DATA` in `python/supposing.py`). So the grammar has to let all of them through, and something else rules out the bad one. For Abrusán, it is that the question has no most informative true answer: manners come with their contraries, and John behaved in some way or other. With *allowed*, the contraries can hold in different worlds.

Letting them all pass on costs little. In the five plain clauses I tried, three orders come in, such as *it not fix john badly*. The same orders without *not* are already allowed by the types for *fix*.

**What this changes:**

- The link in section 11 between weak islands and low scope with raising verbs is withdrawn. Indefinites are not clearly harmless either: ??*How much did some men score?* (Abrusán, and Honcoop).
- The conflict with German is gone. It is no problem if *jeder Junge* lets a manner through.
- That functors cannot be supposed still stands, as does the reason for it.

**A test for what is syntax.** If an island goes away with a modal, it is about meaning. If it does not, it may be about what a word passes on. With the judgements in Abrusán:

| | Better with a modal? | So it may be |
|---|---|---|
| Negation, *every* | yes | meaning |
| *How did Mary regret that Bill behaved?* | no: ??*regret that Bill might have behaved* ("not very clear", she says) | *regret* or its *that* does not pass on |
| German *was ... für ein Buch* across *nicht* | no: \**Was darf Jan nicht für ein Buch lesen?* (Wagner) | *nicht* does not pass on what the split needs |
| *How are you wondering whether John behaved?* | no: \**wondering whether John is allowed to behave* (Øystein Nilsen, 27 December 2026) | *whether* does not pass on |

*(Corrected: a Norwegian factive does get better with a modal, see the end of section 13. That leaves the split and* whether*.)* The factive and the split are problems for accounts by meaning, and what passing on is good for. This is a suggestion, and rests on few judgements.

**What it means for the decision in section 8.** The split between supposing and passing on still stands, and gives long movement to individuals only. But it does less than I said: it does not explain negative and quantifier islands, which were a large part of Cinque's evidence for it. What it rests on is *whether*, factives, the split, and strong islands.

*Whether* is the clearest of these. For Abrusán, the question is bad because every complete answer amounts to one with *that*, and this follows from manners excluding each other: if John behaved politely, he did not behave impolitely. But he can be allowed to do both. So *allowed* should make the question good (this is my inference, she does not discuss it), and it does not. On our side, *whether* asks for a clause that lacks nothing, and where the modal is makes no difference (*checked* in `python/supposing.py`), while *which* supposes its gap.

*What this depends on* (a question from Øystein Nilsen). There are two steps, and only the first is independent of Abrusán:

1. *Not* passes on a manner. This only needs the judgement that *How is John not allowed to behave?* is good.
2. *Whether* does not. This needs a reason to expect that a modal would help if it did, and the reason comes from her account. She has the same starting point for both cases (manners exclude each other), but not the same explanation:

| | *not* | *know whether*, *wonder whether* |
|---|---|---|
| Plain | a complete answer is a contradiction | a complete answer is possible, but always amounts to *knows that not* |
| With *allowed* | no contradiction | it no longer amounts to that |
| With *required* | contradiction | amounts to that again |

*Checked* on a model with three manners (`python/whether.py`). For *know* the result is clear. For *wonder*, it is her suggestion that such an answer does not fit the meaning of the verb, and this is the weakest part. So the expectation is the same, but someone who has another account of the negative cases need not share it, and then the *whether* judgement says nothing about passing on. *Know* is thus a better test than *wonder*: *How do you know whether John is allowed to behave?*

*Judgements* (Øystein Nilsen, 27 December 2026), with *how* asking about the behaving:

| | |
|---|---|
| *How do you know whether John is allowed to behave?* | bad |
| *Which problem do you know whether John is allowed to solve?* | better |

The second one is the control for tense, which can make weak islands strong for some speakers (Abrusán). Since it is better, tense is not all there is to the first. And with *know*, the modal should have helped if Abrusán's account is right and *whether* passes on manners. So *whether* does not pass them on, or her account of these cases has to change. *(On hold, since a good long question with the same words was not asked for. See the end of section 13.)* This is one speaker, and "better" is not "good".

It is still a stipulation that *whether* does not pass on a manner, while *that* does. That is the next thing to explain, together with how it is learned (point 3 in section 8).

## 13. Why does *whether* not pass on a manner?

Nothing in the rules forbids it. Nor does the meaning: *whether* applied to a clause that lacks a manner gives a question that lacks a manner, and *which problem do you know whether ...* already asks for something of that kind. So it is about the types of words. I tried three answers.

**1. *Whether* asks for something itself.** Suppose that it asks for a clause that lacks a *polarity*, yes or no. A polarity is a functor from statements to statements, so it has to be passed on, like a manner. Then *how* and *whether* need a clause that lacks two things. If a verb only lacks one thing at a time, *how ... whether* is out, even if *whether* and *wonder* are willing to pass a manner on, while *which ... whether* is fine since its gap is supposed (*checked:* `ONE`, `TWO`).

- *Against:* it says nothing about *How do you wonder which problem to solve?*, where only one thing is passed on. There, it still has to be stated that *which problem* does not pass on (`WHICH`). And "one thing at a time" is not true of German verbs, if scrambling is passing on.

**2. Only statements lack manners.** The words that pass on a manner are *not*, *allowed*, *certainly*, *that*, *think* and *every boy*. They all take a statement, or part of one, and give one back. *Whether*, *which problem* and *how* take a statement and give a question. If the clause under *regret* stands for a fact and not a statement, as has been proposed since Kiparsky and Kiparsky, factives are the same. So:

> A word passes on a manner only if it makes statements out of statements.

This covers all the question words, and none of the good cases. *(Factives should not be here, see the end of this section.)* It does not cover *was ... für*. But it is a generalization, and not an explanation.

**3. It is never learned.** A type that passes something on is an extra type. Not having it is what one starts with, so *whether* needs no explanation, and *that* does. *How do you think that ...* tells the child about *that*. Nothing it hears tells it about *whether*.

- But good questions with *how* and *not* are also rare, since most of them are bad for reasons of meaning. So the child has to generalize from some words to others, and (2) says how far. I think the answer is (2) and (3) together.

**What this predicts.** If it is a matter of types, languages can differ, and there could be one where *How do you know whether John is allowed to behave?* is good. The Scandinavian languages are where to look, as embedded questions are easy to leave.

- Christensen, Kizach and Nyvad (2013) found no clear difference between arguments and adjuncts in Danish. But their adjunct is *hvor* 'where' (*Hvor ved hun godt hvad man kan leje?*). A place is arguably an individual, and then it can be supposed. So this says nothing about manners. (Known from slides by Christensen and Nyvad, 2019, and the abstract. There is also an erratum, which I have not read.)
- **Norwegian** (judgements by Øystein Nilsen, 27 December 2026), with *hvordan* about the behaving:

| | |
|---|---|
| *Hvordan vet du ikke om Jon får lov til å oppføre seg?* | bad |
| *Hvilket problem vet du ikke om Jon får lov til å løse?* | fine |

*(On hold, see the end of this section.)* This is the clearest pair so far. In English, the second one is only "better". Here it is fine, so neither tense nor the embedded question as such is a problem, and only the manner is. The modal does not help, as in English. (I first wrote that *ikke* cannot make the difference, since it is in both. That was wrong, see the end of this section.)

It is what the split leads one to expect: *om* lets in a gap that is supposed, and does not pass on a manner. But it is not the language with *whether* passing on a manner that answer (3) allows for. If no such language is found, this speaks for (2) as something more than what each child happens to learn. Two related languages say little about that.

**Factives in Norwegian** (judgements by Øystein Nilsen, 27 December 2026), with *hvordan* about the behaving:

| | |
|---|---|
| *Hvordan angrer du på at Jon fikk lov til å oppføre seg?* | bad |
| *Hvilket problem angrer du på at Jon fikk lov til å løse?* | fine |

*(On hold, see below.)* So factives are like *om*, and here too the modal does not help. Abrusán's account of factives leads one to expect that it should, as she says herself, and her English example was unclear. This one is not.

- *At* is the word that is found under *tro* 'think' as well, and there it has to pass on a manner. So either there are two *at*, one of which gives a fact, or it is *angre på* that does not pass on. (2) as it stands is compatible with both: what *angre* asks for is not a statement.
- *To control for:* *angre på* has a preposition, and this could be what is in the way. *Regne med* 'expect' has one too, and is not factive. If *Hvordan regner du med at Jon får lov til å oppføre seg?* is fine, prepositions are not the problem. It also shows whether *hvordan* can cross *at* and *få lov til* at all.

**The control fails, so the judgements above show less than I said.** *Hvordan regner du med at Jon får lov til å oppføre seg?* is also odd (Øystein Nilsen, 27 December 2026). It is sort of okay as an echo question, when one asks the other speaker to repeat something in astonishment, and so is the one with *angre på*.

There is no *om* and no factive in it, so something else makes it odd. It could be:

1. the preposition, or that *regne med* is not a verb that lets manners through,
2. *få lov til å oppføre seg* with a manner, which may be odd in itself,
3. that *hvordan* does not easily cross *at* in any case.

With (2) or (3), the bad examples with *om*, *angre på*, and perhaps English *whether*, are bad for a reason that has nothing to do with these words. I never asked for a good long question with the same words, and should have. Until there is one, the conclusions in sections 12 and 13 that rest on these judgements (*whether*, *om*, factives) are **on hold**. What does not depend on them: that *not* passes on manners (from Abrusán's examples), and that the *which* questions are fine.

**What an antecedent can do** (after a remark by Øystein Nilsen; the elaboration is mine). When something has just been said about how Jon may behave, *hvordan* can get another meaning, and there are two candidates:

- *A certain manner,* the one that was mentioned. That is like an individual, and could then be supposed. This would be the same as when a list of options makes weak islands better (Kroch; *How didn't John behave: wisely or impolitely?*), which Szabolcsi and Zwarts take to turn manners into individuals. The echo reading would then be *support* for the split: the same word, supposed with one meaning and passed on with the other.
- *What was said,* as in "what was the word you used?". Then it is not about movement at all.

The two differ in strong islands. What is supposed cannot leave them, but a question about what was said should not care. So: after someone has said that they left because Jon behaved in some astonishing way, is *Hvordan gikk du fordi Jon oppførte seg?* possible, about the behaving?

*Judgement* (Øystein Nilsen, 27 December 2026, "I think"): it is bad. This speaks for the first candidate, a certain manner that is supposed:

| *hvordan*, with an antecedent | | If supposed | If about what was said |
|---|---|---|---|
| across *angre på at*, *regne med at* | sort of okay | okay | okay |
| across *fordi* | bad | bad | okay |

It would then be the first case where one and the same question word goes with both halves of the split, depending on whether it stands for an individual. But the judgements are not firm, and *fordi* could be bad for some other reason. *Control:* the question word left in place, *Du gikk fordi Jon oppførte seg HVORDAN?* It should be fine. If it is not, the context does not allow for the question at all, and the *fordi* case shows nothing.

In any case, a judgement with *hvordan* only counts if the question is asked out of the blue. This holds for the ones above as well.

*To be asked,* one step at a time and out of the blue, with *hvordan* about the behaving:

> a. *Hvordan får Jon lov til å oppføre seg?*
> b. *Hvordan tror du Jon oppførte seg?*
> c. *Hvordan tror du Jon får lov til å oppføre seg?*
> d. *Hvordan tror du at Jon får lov til å oppføre seg?*

**The baselines are fine.** All of a to d are (Øystein Nilsen, 27 December 2026). So *få lov til å oppføre seg* goes well with a manner, and *hvordan* can cross both *tro* and *at*. This leaves:

| | *hvordan* | What it shows now |
|---|---|---|
| *tro at* | fine | *tro* and *at* pass on a manner |
| *regne med at* | odd | not a factive, so either the preposition or the verb does not pass on |
| *angre på at* | bad | nothing about factives, as it has a preposition too |
| *vite ikke om* | bad | *om*, or *ikke* |
| *know whether* | bad | no negation and no preposition: *whether* does not pass on. The best case, but the baseline is Norwegian |

- **The mistake with *ikke*.** By section 12, negation makes questions about manners bad because of what they mean, and not questions about individuals. So *ikke* could be the only thing wrong with the *om* example. *Without it:* *Hvordan vet du om Jon får lov til å oppføre seg?*
- **Prepositions.** If they are what is in the way, this may fit (2): a preposition asks for a noun phrase, and an *at*-clause after it would be used as one, and not as a statement.
- **Factives without a preposition:** *Hvordan glemte du at Jon fikk lov til å oppføre seg?*

**What *a* means.** It suggests that there are many ways in which Jon is not allowed to behave, and asks for a list of those in which he is (Øystein Nilsen). This is what the argument from *allowed* in section 12 needs: manners that otherwise exclude each other can be listed together, and the answer is supposed to be complete.

**Where this ends up** (judgements by Øystein Nilsen, 27 December 2026, about the behaving; the first two are out of the blue):

| | | |
|---|---|---|
| *Hvordan vet du om Jon får lov til å oppføre seg?* | weird | no *ikke* and no preposition, so *om* does not pass on a manner |
| *Hvordan glemte du at Jon fikk lov til å oppføre seg?* | fine | a factive **does** pass on a manner |
| *Du gikk fordi Jon oppførte seg HVORDAN?* (echo) | fine | the context allows the question, so it is *fordi* that stops the fronted one |

- ***Whether* and *om* support the split,** now with baselines, in both languages (the baseline is Norwegian). For this, one still has to grant that a modal should have helped, as in section 12.
- **Factives do not.** The type for *forget* has to let a manner through, and what is wrong with *angre på* is more likely the preposition. That a modal makes the factive good is what Abrusán's account leads one to expect, contrary to her own English example. It also leads one to expect that *Hvordan glemte du at Jon oppførte seg?*, without the modal, is bad.
- So in (2), a fact counts as a statement, and the hold on *om* is lifted, while the one on factives has become a withdrawal.
- **Prepositions** are the new candidate for not passing on a manner. *Håpe* 'hope' takes a clause with and without *på*, so it gives a minimal pair: *Hvordan håper du at Jon får lov til å oppføre seg?* and *Hvordan håper du på at Jon får lov til å oppføre seg?*
- **With an antecedent,** *hvordan* leaves *angre på at* but not *fordi*, and the control is fine. So it seems to stand for a certain manner, which is supposed.

**Do prepositions pass on a manner?** *(The conclusion drawn here is withdrawn below.)* (judgements by Øystein Nilsen, 27 December 2026, out of the blue):

| | |
|---|---|
| *Hvordan håper du at Jon får lov til å oppføre seg?* | fine |
| *Hvordan håper du **på** at Jon får lov til å oppføre seg?* | weird |
| *Hvordan glemte du at Jon oppførte seg?* | fine |

- With *håpe*, the verb is the same and only the preposition differs. A question with *hvilket problem* is fine across *angre på at*, so it is the manner that the preposition stops. This is a new pair of the kind that the split predicts, it does not depend on Abrusán's account, and nothing in the meaning of *på* suggests that the question should lack an answer.
- It fits (2): *på* does not make a statement out of a statement. It asks for what a noun phrase stands for, and gives something that *håpe* asks for. That this is why is a guess.
- *Glemme* is fine without the modal too. So here there is no weak island at all, which neither Abrusán nor the usual description of factives leads one to expect. It is one verb in one language, and English *regret* may differ. We only need that *glemme* passes on a manner.
- *Checked:* one lexicon gets all eight examples in `OM_DATA`, where *tro, glemme, håpe* and *at* pass on a manner, and *om* and *på* do not (`OM` in `python/supposing.py`). It is written with the data in view.

**The control for *håpe på* is out.** *Hvilket problem håper du på at Jon får lov til å løse?* is out (Øystein Nilsen, 27 December 2026). I had taken it for granted that it would be like *angre på*. So:

| | *hvordan* | *hvilket problem* |
|---|---|---|
| *tro at*, *håpe at*, *glemme at* | fine | not asked |
| *vite om* | weird | fine with *vite ikke om*, not asked without *ikke* |
| *angre på at* | bad | fine |
| *håpe på at* | weird | **out** |
| *regne med at* | odd | not asked |

- *Håpe på at* lets nothing out, so it is like a strong island. Then *Hvordan håper du på at ...?* says nothing about manners, and the claim that prepositions stop manners in particular is withdrawn.
- What is left for the split is *om* (with *whether*) and *angre på*. The latter is not explained by its being a factive (*glemme*), nor by its preposition alone, since *håpe på* is different.
- *Håpe på at* and *angre på at* differ, and we have no account of that. With one type for *på*, the program wrongly lets *hvilket problem* cross *håpe på* (`OM_WRONG`). One difference is that *håpe* can do without *på*, and *angre* can also take a clause without it, for some speakers at least (to be asked).

## Reading

- Abels (2007), *Towards a restrictive theory of (remnant) movement*, [lingbuzz/000353](https://lingbuzz.net/lingbuzz/000353).
- Cinque, *On a selective "violation" of the Complex NP Constraint*, [manuscript](https://iris.unive.it/retrieve/e4239ddb-56ee-7180-e053-3705fe0a3322/Cinque.Extraction%20from%20CNPs.pdf).
- Szabolcsi and den Dikken, *Islands*, [manuscript](https://babel.ucsc.edu/~hank/islands.pdf), sections 1 to 4.2.3 and parts of the rest.
- Rambow and Joshi (1994), *A processing model for free word-order languages*, [arXiv](https://arxiv.org/abs/cmp-lg/9504011), the pages on scrambling only.
- Haider, *Mittelfeld Phenomena (Scrambling in Germanic)*, in the Blackwell Companion to Syntax, [copy](https://tildeweb.au.dk/au132769/papers/cambridge/Haider-2005-Mittelfeld-Phenomena-SynCom43.pdf), the sections named above.
- Szabolcsi (2008), *What natural classes of (weak) islands?*, [slides](https://annaszabolcsi.com/wp-content/uploads/2020/07/szabolcsi-maryland-islands.pdf). Szabolcsi and Zwarts (1993) is known through these and the survey.
- Abrusán (2007), *Contradiction and grammar: The case of weak islands*, MIT dissertation, [PDF](https://semanticsarchive.net/Archive/mI3M2ZiY/abrusan.Contradiction%20and%20Grammar%20The%20case%20of%20weak%20islands.dissertation.pdf). Read in part: chapter 1, the sections on negative manner questions, factives and *every*. Fox and Hackl's observation is known through it.
- Christensen and Nyvad (2019), *Danish and English WH and RC islands*, [slides](https://tildeweb.au.dk/au572/isl-19).
- To read: Cinque (1990); Abels (2009), *Some implications of improper movement for cartography*; Abels (2012), *The Italian left periphery: a view from locality*; Rizzi (1990); Dobrovie-Sorin (1994); Szabolcsi and Zwarts (1993).
