# The noun phrase without levels: a summary

This puts findings 17–23 of the research notes (`ARROWS.md`) together, so that they can be read without the rest. It is a summary of research, not a draft of the paper. Dead ends are left out here, and are described in the notes.

## The question

The first paper assumes the hierarchy Dem > Num > A > N, as numbered levels. Nothing in the logic says that the levels are ordered. A numeral of type n3 ⊸ n1, which takes a phrase with a numeral and gives one without, is as good as any other. We do not want to forbid it by a stipulation. Can the hierarchy, and the ban on lowering, follow from what the words mean?

## What the words mean

- **A noun** gives a set of things. It also says what counts as the same thing, and so it divides what there is into separate things. This is Baker's idea, after Geach and Gupta: only nouns fit in *this is the same ... as that*. An airline can serve more passengers than persons, although every passenger is a person.
- **An adjective** says something about things, but does not say what counts as the same one.
- **A numeral** takes things and gives groups. *Two cats* is true of every group of two cats.
- **A demonstrative** picks one.

## What is assumed

1. *Numerals are functional.* They bring no information about which things there are. If two things are exchanged and what the word takes stays the same, then what it gives stays the same as well.
2. *A projection is about the same things throughout.* Functional words in it do not bring in new things.
3. *A word adds something.* What it gives is not always the same as what it takes, or nothing.
4. *An extra step has to make a difference.* It is not taken if the same meaning can be had without it.
5. *Things and groups are different.* To apply an adjective of things to a group is an extra step: *each of them is small*.

## What follows

**The noun is lowest.** A set of things in itself has no number. The same stretch of the world can be one deck or 52 cards. So a numeral needs a noun below it, and *two red* is incoherent if it is not understood with a noun.

**Numerals are above adjectives.** *Two small cats* are two cats, each of which is small. If the adjective comes after the numeral, it has to be applied to each member of the group. This is an extra step, and the meaning is the same. So by 4, it is not taken.

**Demonstratives are highest.** A demonstrative gives the thing that is pointed at, and the noun is not part of what it gives (Kaplan). *That deck* and *those cards* give the same thing. If a numeral came after the demonstrative, it would have to say both one and 52 of it, which is a contradiction. This is Frege's argument that numbers are said of concepts, not of things. The same goes for adjectives that depend on the noun: a small elephant is not a small animal, but *that elephant* and *that animal* can be the same thing, and it would have to be both small and not small.

Adjectives such as *red*, which do not depend on the noun, do not lead to a contradiction. But they can only give back the one thing, or nothing. So they cannot help to say which one is meant, and are excluded by 3.

Of the six orders in which the three words can apply to the noun, only one is left.

**A numeral cannot lower.** Suppose that a numeral takes *three cats* and gives a set of things. By 2, these are among the cats. Now exchange any two of the cats. *Three cats* is still the same, so by 1, what the numeral gives is still the same. Hence, if it gives one of the cats, it gives all of them. So it gives back all the cats, or nothing. It can undo what the first numeral did, but it can never say a number itself.

**A second numeral has nothing to count.** Groups of two overlap: three cats make three groups of two. To count them, one has to know which cats go together. No functional word can say that. Suppose that it puts a together with b, and not with c. Exchange b and c. The cats are the same, but now a is together with c. So *three two cats* cannot be three pairs of cats.

**The 14 orders.** If the types say *things*, *groups* and *one* instead of numbers, the word-by-word grammar (finding 7 in the notes) gives exactly the 14 orders of Universal 20.

## What it leads us to expect

- *Pair*, *team*, *litter* and *kind* can lower, because they say which things go together, or bring things of their own. They are nouns, and start a new projection.
- The partitive in *two of those cats* gives back the members of a group. That is a kind of lowering that a functional word can do, and there is no number in it.
- *Three hundred cats* is fine. It does not matter how they are divided into hundreds. The result is always a group of three hundred. *Three two cats* could mean 'six cats' in this way, but the word *six* already does. So multiplication should only be used where there is no simpler word.
- An adjective above a numeral has to be about the group as a whole. This seems to be so in *a pleasant three days*, which is one pleasant period, according to Keenan (2013).

## What does not follow

- **The order among adjectives.** They are all about things, so nothing orders them. With two adjectives, the grammar gives 56 orders, and not 42.
- **Adjectives that only comment.** *Those lovely cats* is fine, although *lovely* need not add anything in the sense of 3.
- **Mass nouns and classifiers.** *The same mud* is fine, but mud is not counted. So saying what counts as the same and dividing into units should be kept apart, as Acquaviva argues. This is not in the model yet.
- **Demonstratives as quantifiers.** King and others do not think that demonstratives just refer. Then the first argument above does not go through. It also assumes that a deck is the same thing as its cards, which is disputed.
- **Adjectives of groups.** After *heavy* in the sense of 'heavy together', the proof about lowering does not hold as it stands.

## The weakest points

- Assumption 5. In *the two men are tall*, *tall* is about each of them, and this does not seem to cost anything.
- Assumption 4 compares derivations. That may not belong in a grammar like this one.
- The assumptions were found when the hierarchy was already known. The expectations above are the real tests, and none of them has been checked properly.

## Clauses

One thing carries over so far. Aspect takes events and gives times, and thereby loses the events. If singing and dancing take place at the same time, no functional word can get the singing back from the times. This gives verb < aspect < tense, but nothing about the order within each kind.

## What is not ours

| | |
|---|---|
| Nouns say what counts as the same | Geach, Gupta (1980), Baker (2003) |
| Extended projections | Grimshaw |
| Numbers are said of concepts | Frege |
| Demonstratives give only the thing | Kaplan |
| Functional words are not changed when things are exchanged | Tarski, and the literature on quantifiers |
| Counting needs things that do not overlap | Rothstein, Landman |
| Extra steps have to make a difference | Fox, for scope |
| The clause from events, situations and propositions | Ramchand and Svenonius (2014) |
| Silent NUMBER and COLOR | Kayne (2005) |

I have read parts of Acquaviva and of Chatzikyriakidis and Luo. All the others are known to me only through summaries and other papers. Zamparelli's *Layers in the Determiner Phrase* may contain some of this already. So no claim that any of this is new can be made yet. What I have not seen elsewhere is the use of these ideas to derive the hierarchy and the ban on lowering.

## The programs

`python/nominal_order.py` (the hierarchy and the 14 orders), `python/no_lowering.py` (a numeral cannot lower), `python/counting_groups.py` (a second numeral), `python/demonstratives.py` (demonstratives), `python/individuation.py` (nouns, and aspect). They check the proofs for small numbers of things.
