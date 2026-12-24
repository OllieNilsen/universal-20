# What follows from lifting, and what has to be assumed

This is a list for deciding what a richer system should derive. It sorts everything the grammar uses into three groups: what follows from plain lifting, what is assumed for grammar in general, and what is a property of words or languages. No new mechanism is proposed.

**Plain lifting** means that functors follow, that anything can be lifted over what wants it, and that open arguments can be passed on (LIFT and COMP), with no limit.

## 1. The core generalizations

`python/plain.py` tests each generalization with a separate small parser that has no conditions for particular languages. One step has two halves: what a lifted phrase takes is **a single word**, and it **wants a level** of the hierarchy, so that a simple argument is never lifted in a derivation.

| Generalization | Plain | + word | + level | One step (both) | + arguments in order |
|---|---|---|---|---|---|
| Universal 20: 14 of 24 orders | no (22) | yes | no (22) | yes | yes |
| Clusters of three verbs: no 2-1-3 | no | yes | no | yes | yes |
| Holmberg's Generalization | no | yes | yes | yes | yes |
| A lifted object follows the verb | no | no | yes | yes | yes |
| A clitic (simple type) precedes the verb | no | no | yes | yes | yes |
| Clitic climbing is possible | yes | yes | yes | yes | yes |
| Two clitics have one order before the verb | yes | yes | yes | yes | yes |
| Two clitics keep their order after a waiting verb | no | yes | yes | yes | yes |
| Two lifted objects have one order, also around an adverb | no | no | no | no | yes |

- **Plain lifting excludes little.** It bans 2 of the 24 noun phrase orders. It says that climbing is possible, and that two clitics have one order before the verb.
- **The two halves do different work.** The word half gives Universal 20 and the clusters. The level half gives where objects and clitics stand. Holmberg's Generalization follows from either.
- **Neither half orders two lifted objects.** That needs a further statement: a simple argument is only passed on by something that wants a level.
- That statement resembles the level half, but the two have not been reduced to one. The obvious common version, that only what wants a level passes *anything* on, is wrong. It loses 18 good Norwegian sentences, because in *ikke Jens 'a* one lifted object has to pass on the verb that the other one wants.

## 2. General assumptions beyond plain lifting

These are not facts about single words. They are what a richer system should derive.

| Assumption | Concerns | What depends on it | Evidence |
|---|---|---|---|
| Functors follow | order | everything | direction only matters for clitics; see `pronoun_order.py` |
| One step: a single word | hierarchy | 14 orders and not 22; clusters | strong |
| One step: wants a level | arguments | objects and clitics; *at Jens ikke fiskekaker liker* is out | strong |
| Arguments are supplied in order | arguments | 9 of the 39 bad Norwegian sentences | strong |
| One lift: a weak pronoun's argument is not passed on | arguments | 4 sentences: *\*Jeg så ikke 'n* | strong, but the mark itself is lexical |
| Modifiers take a lifted phrase if it has a verb (condition 1) | hierarchy | 2 sentences: *\*at jeg så Ola ikke* | probably Norwegian, see below |
| Limit on open arguments | arguments | 2 give Dutch and German, 3 give all five clusters | keeps the grammar mildly context-sensitive |
| A phrase lands when it is complete, and a step only waits for the clause edge | waiting | Dutch arguments, topics, infinitives, imperatives, Hungarian | one statement for five uses, see Waiting below |
| A waiting verb lands above an adverb (part of condition 5) | waiting | 1 sentence: *\*Hvorfor fortalte du det meg*; also *me se* | weak |
| One host for all clitics | arguments | 3 Italian and 5 French strings | also in the literature |
| A fronted verb leaves no full object (condition 4) | arguments | 3 sentences, 2 of them predicted | good |
| No object after a particle phrase (condition 3) | order | 1 sentence: *\*Jeg har aldri lagt på bordet dem* | weak |
| Units (Hungarian) | hierarchy | 28 orders without it, 4 with it | one language, made to fit |

The numbers for Norwegian are from `python/ledger.py`: 80 sentences, 39 of them bad. The types and the verb-second frame exclude 15. Each condition is needed for at least one of the rest, as long as the others stay.

Most of these fall under two questions:

1. **What may be passed on, and past what?** Arguments in order, One lift, one host, stranding, and the limit on open arguments are all about arguments, not about the steps of a hierarchy.
2. **What may wait, and where does it land?** One statement covers most of it, see below. Nothing in section 1 bears on it.

An account of the first question alone would leave the second untouched, and also the word half of One step, which is about the hierarchy.

### Waiting

Section 6 of the paper lists five uses of waiting. `python/waiting.py` tests whether one statement will do:

1. **A phrase lands when it is complete**, that is, when it is a level and wants nothing more.
2. **A step of the hierarchy only waits for the edge of the clause.** A step is a word that wants a level, such as a modifier or an auxiliary. Below the clause edge, only other words can wait: arguments, lifted objects, and the innermost word.
3. **Languages differ in which levels are landing places, and in which words wait.** This part is listed.

| Use | What waits | Where it lands | Result |
|---|---|---|---|
| Noun phrase | the noun, which is not a step | any level | 14 orders. If steps could wait: 24 |
| Norwegian topics | anything, also a step (*Ikke har jeg sett Ola*) | clause edge | all ten core sentences right |
| Italian infinitives | the verb | its complete verb phrase | only *dare me lo*. If it could land before it is complete: also *\*me dare lo* |
| Dutch and German arguments | arguments | the complete cluster | cross-serial and nested orders only |
| Hungarian | one unit | clause edge | all seven groups of orders in Koopman and Szabolcsi, the finite verb does **not** wait (see below) |
| Norwegian *fortalte du det meg ikke* | the verb | above an adverb | derived, and *\*fortalte du det meg* is not (see below) |

- **Why modifiers of a noun do not wait, although a Norwegian adverb can.** The noun phrase has no clause edge. The answer has a price: it predicts that if a noun phrase does have such an edge, for focus say, the orders outside the 14 should be found there.
- **No 213 is safe below the clause edge.** If no step waits, the innermost word can only land first, and it has the largest number, so it never creates a 2-1-3 pattern. The proof is the one for the noun phrase.
- **Norwegian has no landing place above the adverbs.** Adding one derives *\*Jeg har 'n ikke sett*. Holmberg's Generalization thus depends on this gap.

**Hungarian and the Norwegian waiting verb** (`python/waiting_tests.py`)

- **Hungarian: the finite verb does not wait.** A landing puts everything that waits in front at once. If the finite verb waited together with the fronted unit, the neutral order 5-1-2-3-4 would be lost and *\*1-5-2-3-4* derived. Instead, the phrase below the finite verb is always lifted to take it. It only waits when it is the sole verb (*nem megy be*), and then it is the innermost word and not a step.
- **Hungarian: a unit must be complete.** Otherwise *\*5-1-2-4-3* is derived. The orders are the same as in `hungarian.py` for two to five verbs.
- **Hungarian does not test the condition on steps.** Dropping it changes nothing. What matters is that the clause edge is the only landing place: with others, *\*2-1-5-3-4* is derived.
- **Norwegian needs completeness with a full subject.** If the verb could land before it has all its arguments, *\*Hvorfor Jens fortalte det meg ikke?* and two similar orders would be derived. With *du*, leaning already excludes them.
- **Norwegian also needs two things that the paper has not combined:** the subject is a plain argument of the verb like the two pronouns, and weak pronouns, *du* included, lean (the statement in the appendix on sides).
- ***\*Hvorfor fortalte ikke du det meg?* is bad.** The grammar in the paper (`typed_clauses.py`) excluded it before it was judged. Here it is only excluded if *du* leans as well.
- **An open prediction:** with a full subject, *Hvorfor fortalte ikke Jens det meg?*, this small grammar derives the order and the one in the paper excludes it. It has not been judged, so it would decide between the two.
- That the verb only lands above an adverb is still stipulated.

**Some things that seemed to need waiting do not.** Suppose that arguments have a simple type and do not wait.

- Dutch scrambling follows: *ik het boek niet gelezen heb*. An argument precedes the verb at any height, just as a climbing clitic does.
- With two verbs and an object, exactly three orders are derived: O V2 V1, O V1 V2 and V1 O V2. Haeberli and Pintzuk (2012) give these three as good in Swiss German. The third is known as verb projection raising.
- With three verbs and an object of the lowest one, nine orders are derived. The object always precedes its own verb. West Flemish is reported to have V2 O V3 V1, which is one of the nine. Swiss German is reported not to, so more has to be said there.

What separates Standard Dutch from Flemish and Swiss German is then whether arguments **have to** wait. The price is that cross-serial orders without waiting need more open arguments the more verbs there are.

**What is left over.**

- The Norwegian rule that a waiting verb only lands above an adverb still stands alone, and still rests on one sentence.
- **A possible counterexample to No 213.** Salzmann argues that Swiss German has a true verb cluster with the order 2-1-3. Section 6.2 of the paper says so, and leaves it open.

The Swiss German and West Flemish facts come from search summaries of Haeberli and Pintzuk (2012), Wurmbrand's survey and Salzmann's papers. None of these could be opened from here, so they must be checked before section 6.2 is final.

## 3. Properties of words and languages

These are expected to be listed, and a richer system need not derive them.

- Which words are lifted in the lexicon: Norwegian objects are, Romance clitics are not, French *moi* is.
- Which pronouns carry the mark that One lift refers to.
- Which levels are landing places, and whether arguments have to wait (Dutch) or do not (Flemish, Swiss German).
- Which verb forms wait or host clitics: Italian infinitives wait, French ones do not.
- Which words block climbing: Italian *non*, French *vouloir* (one string each).
- The order in which a verb wants its clitics: French *me le*, *le lui*.
- Corsican *lu*, which can take the dative, and whether *se* may, must or cannot be added early.
- Verb second, and that a finite verb precedes the adverbs (condition 2).
- Hungarian verbs like 'hate', which want a finished phrase.

Condition 1 may belong here too. It says that Norwegian lifts where other languages need not. The choice between lifting and not lifting is how languages differ in the noun phrase as well.

**Not clear where it belongs.** Universal 25 needs the assumption that no language lifts its pronouns but not its noun phrases. That is a restriction on lexicons, so it is neither a property of one word nor something about derivations.

## 4. What is not covered

- V1 A1 V2 A2, as in *saw John help Mary*, is not derived.
- Italian *loro* follows an adverb but cannot be coordinated. The grammar cannot separate the two.
- Which datives can precede *se* (*te se* more easily than *me se*) is only stated.
- Particles of one word, such as Norwegian *ut*.
- Subject clitics, and clitics separated from the verb.
- Scrambling that changes the order of the arguments.
- Colloquial French *donne-moi-le*, if it is good.
- Prepositional phrases in most positions: there are few judgements.
