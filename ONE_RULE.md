# Lifting without detours

`python/open_lifting.py`. One device instead of two: no tuples, no detours, no silent words.

## The grammar

- **Types** are strings of simple types *a*, *aʳ*, *aʳʳ*, … The only operation on them is contraction: *a aʳ → 1*, *aʳ aʳʳ → 1*, and so on. Only right adjoints are used.
- **Hierarchy.** Words are numbered 1 (outermost) to *n* (the head). Below, *s(k)* is the type of a phrase whose outermost word is *k*. The head has type *s(n)*. Every other word *i* has one basic type, *s(i+1)ʳ s(i)*: it follows its phrase.
- **Lifting.** Let a phrase have type *Γ s(k)*, where *Γ* is empty or one open need *s(j)ʳ*. Then it can be lifted to *s(k−1)ʳ s(k)ʳʳ Γ s(k−1)*. It now takes word *k−1* on its left, before *Γ* is met.

The rule used in the paper so far is the case where *Γ* is empty.

Lifting can be written on the last word of the phrase. If the last word has type *δ s(k)*, it becomes *δ Γʳ s(k−1)ʳ s(k)ʳʳ Γ s(k−1)*. *Γʳ* cancels the open need, and *Γ* puts it back after the new one.

## Theorem

The orders of 1 … *n* are exactly those with no 2-1-3 pattern: no three words *b … a … c*, in that order, with *a < b < c*.

**What phrases there are.** Every phrase covers an unbroken stretch *i … j* of the hierarchy, and is built in one of three ways:

1. one word;
2. *X Y*, where *Y* has an open need that *X* meets. *X* then covers the inner part *k+1 … j*, and *Y* the outer part *i … k*;
3. *i X*, where *X* covers *i+1 … j* and is lifted to take *i*. The new need is *s(i)ʳ s(i+1)ʳʳ*, and only the basic type of word *i* meets it.

**No other order.** By induction, no phrase has the pattern.

- In *X Y*, every number in *X* is larger than every number in *Y*. If *c* is in *Y*, then *b* must also be in *Y*, since *b < c*. If *c* is in *X*, so are *a* and *b*, which come before it. So the pattern would lie inside *X* or inside *Y*.
- In *i X*, the word *i* is the smallest and comes first. It cannot be *b*, which has a smaller word after it, nor *a* or *c*, which have a word before them. So the pattern would lie inside *X*.

**All of these orders.** Take an order of *i … j* without the pattern, and find *i*: it is *L i R*.

- If *L* is empty, *R* is an order of *i+1 … j*. Build *R*, and lift it to take *i*.
- If not, every word of *R* is smaller than every word of *L*, since otherwise some *b* in *L*, then *i*, then some *c* in *R* would form the pattern. So *L* is an order of *k+1 … j* and *i R* is an order of *i … k*. Build both, and join them by 2.

There are 1, 2, 5, 14, 42, … such orders (the Catalan numbers). With four words they are Cinque's 14.

The theorem is about phrases. When lifting is written on words, the program finds the same orders for three, four and five words, with one derivation each.

## Cross-serial dependencies

It depends on the hierarchy. Let A1, A2, A3 be the arguments of the verbs V1, V2, V3.

- **Each verb takes its argument at once:** A1 > V1 > A2 > V2 > A3 > V3. The Dutch order A1 A2 A3 V1 V2 V3 is 1 3 5 2 4 6, which has the pattern (3 2 4). So does the inverse order V3 V2 V1 A3 A2 A1, 6 4 2 5 3 1 (4 2 5).
- **The verbs cluster first:** A1 > A2 > A3 > V1 > V2 > V3. The Dutch order is 1 2 3 4 5 6 and the German order A1 A2 A3 V3 V2 V1 is 1 2 3 6 5 4. Both are derived, for any number of pairs. So is the inverse order, 6 5 4 3 2 1, which Abels (2007) claims is unattested without a limit.

The types give the order, but not which argument belongs to which verb. A pregroup grammar with a finite lexicon generates a context-free language (Buszkowski 2001), and Swiss German, where the verbs fix the cases of their arguments, is not context-free (Shieber 1985). So unlimited case matching needs something more.

## Is this just a monoid?

Almost. Types form a free monoid, but contraction must go one way only. If it were an equation, then *a = a (aʳ aʳʳ) = (a aʳ) aʳʳ = aʳʳ*, and the levels that lifting depends on would collapse. So it is a monoid with an order.

## Costs and coverage

- The 14 orders need an open lift exactly where they needed a detour. The other cost, stopping, now also applies to N Num A Dem, where the adjective is lifted to take the numeral and then stops. `python/one_rule_costs.py`: the correlation with adjusted frequency is 0.82, against 0.87 for the earlier costs, and 0.68 when each order is predicted from the others.
- In the learning simulation (`sim/examples/one_rule.rs`, 2,000 runs), carrying on and undoing give 0.75, against 0.85 with the earlier grammar.
- Num N Dem A (5 languages) and N Num Dem A (1 language) are no longer derived. Nor is Dem A Num N (3 languages), as before.

## Holmberg's Generalization without tuples

`python/one_rule_clauses.py`. The hierarchy is: topic > finite auxiliary > adverbs > other auxiliaries > object > indirect object > subject > verb.

**The core follows from the theorem.** Adverbs are above objects, and objects are above the verb. So *object … adverb … verb* is a 2-1-3 pattern, and no phrase can have it. An object can come before an adverb only if the verb does too:

| | | |
|---|---|---|
| jeg så 'n ikke | verb, object, adverb | possible |
| *jeg har 'n ikke sett | object, adverb, verb | 2-1-3 |
| *at jeg 'n ikke så | object, adverb, verb | 2-1-3 |
| kysset har jeg 'n ikke | verb, object, adverb | possible |
| *jeg ga boka ikke Ola | object, adverb, indirect object | 2-1-3 |

**All the judgements.** The grammar gets all 51 judgements from Nilsen (2003) right, and 8 of 10 from Nilsen (2005), with the same two errors as the tuple grammar. It was built with the judgements known. The theorem, the hierarchy and the verb-second frame (one topic or fronted verb, and one place for the subject) exclude 12 of the 21 bad examples from 2003. The other nine need four conditions, and each is needed:

1. A phrase is not lifted to take an argument: the verb comes before its objects.
2. A phrase is lifted to take an adverb, auxiliary or high subject, except after a fronted verb.
3. A finite main verb comes before the adverbs, unless a focus particle precedes it.
4. A phrase that starts with a weak pronoun is not lifted to take an adverb. This makes object shift obligatory for weak pronouns.

**Fewer bad orders.** All orders were compared on 30 sets of words. The tuple grammar allows orders such as *at så jeg Ola ikke* and *derfor jeg ikke så 'n*, which are bad. This grammar excludes them. The orders that only this grammar allows, such as *at ikke jeg så Ola*, look good but have not been judged by a speaker.

**What it assumes.**

- A topic fills a gap in the clause, and does not combine by lifting. Otherwise *Ola har jeg ikke sett* would be a 2-1-3 pattern too.
- The subject has two heights: next to the verb, or among the adverbs when there is an auxiliary or complementiser.
- The object is always below the adverbs. This cannot hold in Dutch and German, where *object, adverb, verb* is a good order. There, objects would have to be allowed above adverbs.
- The program works with phrases and conditions, not with word types.

## What it is not for

Scrambling, topicalization and wh-movement break the ban on 2-1-3, and are left out on purpose. The proposal is that base word order has this simple algebra, and that long-distance dependencies have another. The risk is circularity: a counterexample may be called scrambling only if something other than its order shows that it is.

**Where the two meet.** A participle can be fronted out of an embedded clause: *Kysset tror jeg ikke at han har henne* (judgement by the author). So participle fronting belongs to the other system, also in *kysset har jeg henne ikke*. The rest, *har jeg henne ikke*, is derived as before: it is a phrase with an open need for a verb. The other system would meet that need at a distance. The ban on 2-1-3 then holds of words as they are pronounced, not of the place where the participle belongs.
