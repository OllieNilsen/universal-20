# Two arrows: research notes

Notes for the second paper. The research comes first; `paper/arrows.tex` is an early draft and is not updated until the picture is stable.

**Aim.** Find every assumption in the first paper that is not a matter of the lexicon, and look for a formalism in which it does not have to be stipulated. The starting point is multimodal type-logical grammar (Moortgat, Morrill), with one arrow for steps of the hierarchy and one for selection.

**The system so far** (`python/arrows.py`). Functors follow. Phrases combine loosely (o) or tightly (\*). Projecting words have a key, embedding ones do not. *Regroup:* (A o B) o C becomes A o (B o C). *Swap:* A o m becomes m \* A, if m is a word with a key.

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
| 10 | Norwegian 1: a phrase with a verb is lifted to take an adverb or auxiliary | 4.6 | **Candidate:** the same licence |
| 11 | Norwegian 2, and the verb-second frame | 4.2, 4.6 | **Candidate:** Moortgat's rules for the position of the finite verb |
| 12 | Topics wait, and land at the clause edge | 6 | **Open** |
| 13 | Norwegian 3, 4 and 5 | 4.6 | **Open.** 4 and 5 depend on 12 |
| 14 | One host, and blocking, in Romance | 5.3 | **Open.** Try: a clitic combines tightly with its host |
| 15 | No lifted pronouns with simple noun phrases (Universal 25) | 5.5 | **Open.** Perhaps a matter of the lexicon |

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

## Next

1. Norwegian with a licence (10 and 11). If it works, Units, the obligatory order of adverbs and verbs, and verb second are the same thing: where the clause passes its key.
2. Waiting (12), with the edge condition from finding 5. Compare Morrill's calculus of split strings.
3. Generative power without a limit on open arguments (7).
4. Clitics (14).
5. Why these things are so: functors follow, projecting arrows have keys, swapped pairs are tight.

## Reading

| | Status |
|---|---|
| Moortgat (1999), *Meaningful patterns* | Read, except the derivations in the figures |
| Moortgat, *Typelogical Grammar* (Stanford Encyclopedia) | Sections on control read |
| Moortgat (1997), *Categorial type logics* | Not available here |
| Morrill (1994), *Type Logical Grammar*, and later work on discontinuity | Not read |
| Williams (2003), *Representation Theory* | Not available here. CAT is known only through Steedman |
| Borer (2005), *In Name Only* | Only Potts's review |
| Starke (2009, 2018) | Not available here |
