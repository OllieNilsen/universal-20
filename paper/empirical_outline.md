# Outline of the revised empirical paper

The formal paper (`formal.tex`) has the system and the proofs. This paper applies it, and cites it for the rest. What is said below about clusters, Hungarian and clitics was tested in a first look (`python/first_look.py`, finding 53). It is not finished research.

**Title.** As now: *From Universal 20 to Holmberg's Generalization: Base order in noun phrases, verb clusters, clauses and clitics*.

**The claim.** A phrase is complete, lacks something, or asks for its functor. This, and which words can wait, is all that differs between words. The same three kinds are found in noun phrases, clusters, objects and clitics.

## Sections

| | Section | From `main.tex` | Status |
|---|---|---|---|
| 1 | Introduction | 1, rewritten | |
| 2 | The system, in three pages: the listener, the three kinds of phrase, words that wait, domains, and the main theorem without its proof | replaces 2 | In the formal paper |
| 3 | Noun phrases: the 14 orders, and which kinds of phrase give which order | 2.7 | Done |
| 4 | Verb clusters: orders of verbs, verbs and their arguments | 3.1, 3.2 | First look; one choice open |
| 5 | Hungarian | 3.4 | First look is good |
| 6 | Objects and Holmberg's Generalization | 4.1 to 4.6 | The core is done, the rest has to be redone |
| 7 | Romance clitics, and Universal 25 | 5 | First look: as good as before |
| 8 | What is assumed, for which data | 7.4, 10, 11 | At the end |
| | Appendices: orders, judgements, derivations | A to E | To be redone |

## What the first look says

**Clusters.** The orders of verbs are those of Universal 20, as before. In 3-1-2, verb 3 has to be complete. Barbiers and colleagues suggest that it is an adjective or a noun in that order, and those are what we would expect to be complete. But a complete phrase could also be in 1-3-2, 3-2-1 and 1-2-3, so this does not explain why 3-1-2 is common.

**Arguments of verbs.** The Dutch and the German order are derived for two and three verbs. *Saw John help Mary* is derived if the verb asks for its own argument first. This was a gap in the first version. There is a loss as well: what is kept is in no order, so the arguments can also come as A2 A1 V1 V2. If what is kept is a stack, the arguments come in the order of their verbs whenever all of them precede the verbs, as in the old proposition, and the 14 orders of the noun phrase are the same. But the main theorem is about the version without an order. *To decide:* a stack, no order, or a difference between languages (scrambling).

**Hungarian.** *Units* is no longer needed. Suppose that the lowest word (the prefix, or the lowest verb) asks for the verbs above it, one by one, as many as it likes, and that every other verb asks for what is below it. No phrase can wait. After negation or focus, this gives exactly the three orders of Koopman and Szabolcsi, with and without a prefix. If one thing can wait, and has to come directly before the finite verb, the result is exactly their neutral order and their seven orders with focus. What waits is the prefix, what the prefix has made, or a single verb. That it comes directly before the finite verb is stipulated. *To do:* noun phrases, verbs like *utálni*, *a szobában*, all 120 orders with the old test.

**Holmberg's Generalization.** A corollary, for objects that are not complete (formal paper, section 8). *Jeg så ikke 'n* is out without *One lift*. In clauses without topics and fronted verbs, 35 of 36 judgements are right (finding 49).

**Clitics.** A clitic asks for its verb. If the verb can wait, it can precede its clitics, which keep their order (*me lo dà, darmelo*). A weak pronoun is asked for by the verb, and the order is then the reverse. The same 20 of 27 varieties are derived as before, and the same seven are not. *To do:* the Italian and French strings, climbing, Corsican *lu*, *me se*. *One host* and *Blocking* are still assumed.

**Universal 25.** Still not derived. It says which kinds of phrase pronouns and noun phrases can be in one language, and this is a matter of the lexicon. To be said in a paragraph, together with the two languages that are reported as exceptions.

## What goes

- *Functors follow*, lifting, *One step*, *One lift* and *Units*.
- Section 7, the comparison and the counting of assumptions. The formal paper has what is needed.
- Topics, fronted verbs and parasitic gaps, since A-bar movement is left out. This also takes out the judgements from 2003 and 2005 that involve them, and the conditions on fronted verbs. The first version can keep them.
- Section 3.3 on generative power, until there is a proof for the new system.
- Section 8, on why some orders are common. The two costs were about lifting and have no counterpart yet. The frequencies did not decide between accounts anyway.

## Order of work

1. Clusters with arguments: decide on the order of what is kept.
2. Hungarian, all the data that the first version covers.
3. Clitics: the Italian and French strings, then the seven varieties.
4. Norwegian clauses without topics: which of the five conditions are still needed.
5. Write.
