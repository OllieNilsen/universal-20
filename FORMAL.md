# A formalism without direction

Notes for a formal paper. The idea, that types have no direction and that function application fixes the order, is Øystein Nilsen's. `python/simple.py`, `python/application.py` and `python/pieces.py` check what is claimed here, for up to six words.

## The simplest version

`python/simple.py`. The types are the closure of the basic types under linear implication, *x•y*: it wants an *x* and gives a *y*. There are two ways to combine two phrases. In both, *G* has type *x*, perhaps with a list *s* of needs still open, and those needs are passed on.

| | Order | Condition |
|---|---|---|
| Basic | *G F*, where *F* is *x•y* | none |
| Lifted | *M G*, where *M* is *x•y* | *M* has the type of a word |

The result is *y*, with *s* still open. Everything below about lifting and composition is contained in these two lines.

**What they derive.**

- **Noun phrases:** exactly the orders of No 213, up to six words. Without the condition on *M*: Steedman's number, 22.
- **Cross-serial dependencies, without tuples.** Let each verb want the verb phrase below it, and then its own argument: *V2* is *v₃•(a₂•v₂)*. Then *A1 A2 A3 V1 V2 V3* (Dutch) and *A1 A2 A3 V3 V2 V1* (German) are both derived, each argument goes with its own verb, and so its case can be matched. **Neither inverse order is derived** (*A3 A2 A1 V3 V2 V1*, *V3 V2 V1 A3 A2 A1*), checked for two to four pairs. The reason is that the need of a higher verb is added below the needs that are already open, so the argument of the highest verb is met last and stands first. This is close to Steedman's analysis of Dutch by composition, which must be compared and cited.
- **Long fronting:** *kysset tror jeg ikke at han har henne*, because the need for a verb stays open all the way up.
- **Topics:** *Ola har jeg ikke sett*, if the object is a need of the verb.

**One difference between languages.** If the object is a *need of the verb*, it can come before an adverb with the verb after it, as in Dutch and German scrambling. If it is a *modifier* that wants the verb, it cannot, and this is Holmberg's Generalization. So scrambling and cross-serial order would go together. But then Norwegian topics such as *Ola har jeg ikke sett* need something more, since treating the object as a need also allows *\*jeg har 'n ikke sett*. That may be a use for tuples.

## Does closure under implication give the lifts?

Yes. If *n₀* and *n₁* are types, so is *(n₀•n₁)•n₁*, and linear logic proves that every *n₀* also has that type. Nothing has to be added.

But linear logic proves too much. If every proof is allowed, every order is derived. Read the words from the left, and let each new word *w* be lifted over the phrase *P* so far: *λP. λrest. P w rest*. This is a linear term, *w* is the function and comes last, and the whole has the right meaning. So the types can be the full closure, but the proofs must be limited. The two rules above are such a limit: they allow composition and lifting, but no reordering of needs.

## Types

- A type is a level *n₀, n₁, n₂, …*, or *x•y*: it wants an *x* and gives a *y*. The dot says nothing about left or right.
- One rule combines phrases: *x* and *x•y* give *y*.
- One rule fixes the order: **what is wanted comes first, and what wants it comes last.**

*red* is *n₀•n₁* and *books* is *n₀*, so *red* follows: *books red*. This is the Yoruba order.

## Lifting is not an extra rule

A type is also the type of a linear lambda term, and application is function application. Then lifting is a term that exists anyway:

| | Term | Type |
|---|---|---|
| Lift a finished phrase | *x ⇒ λm. m x* | *n₀ ⇒ (n₀•n₁)•n₁* |
| Compose | *f ⇒ λg. λy. f (g y)* | *n₁•n₂ ⇒ (n₀•n₁)•(n₀•n₂)* |
| Lift past an open need | *g ⇒ λm. λy. m (g y)* | *n₀•n₁ ⇒ (n₁•n₂)•(n₀•n₂)* |

Lifted *books* is the function, so it comes last: *red books*. The meaning is the same as before, *red(books)*. In a pregroup with direction, lifting changes the order and has to be stipulated. Here it follows from the types and the rule of order.

## What must still be stipulated

How far a lift may reach. This one choice separates two known results:

| A lift may take | Orders of 3, 4, 5 words | Four words |
|---|---|---|
| the next modifier only: *n₀ ⇒ (n₀•n₁)•n₁* | 5, 14, 42 | Cinque's 14. Exactly No 213 (checked up to six words) |
| any phrase that wants it: *n₀ ⇒ (n₀•y)•y* | 6, 22, 90 | All but Num N Dem A and A Dem N Num. Steedman (2020) also derives 22 |

*Num Dem* can be composed to *n₁•n₃*. If *N A* may be lifted to take that, the result is *Num Dem N A*, which is unattested. If it can take only the next modifier, *n₁•n₂*, it cannot.

The proof of No 213 in [ONE_RULE.md](ONE_RULE.md) carries over. Every phrase covers an unbroken stretch of the hierarchy, and only a single word has the type of the next modifier.

## Why it cannot be a pregroup

In a pregroup the brackets can be removed: *(n₀•n₁)•n₁* becomes *n₁• n₀•• n₁*. Without direction, *n₀••* is just *n₀*, and cancelling does not depend on the order. *red* and lifted *books* then cancel in either order, and nothing says which of them is the function. So all orders come out alike. The brackets must stay. What is left is the implication of linear logic, not a pregroup. The dot can be kept as notation.

## Tuples

*This was worked out before the simplest version, which derives most of these cases without tuples.*

A phrase is a pair: a main part and a waiting part. The rule of order applies to each part: *(x₀; x₁)* and *(f₀; f₁)* give *(x₀ f₀; x₁ f₁)*. At a landing place the waiting part is pronounced first.

- **Topics.** *Ola* is *(–; Ola)*. It combines as the object and is pronounced later: *(har jeg ikke sett; Ola)*, then *Ola har jeg ikke sett*. This is like movement with reconstruction. The fronted participles *kysset har jeg henne ikke* and *kysset tror jeg ikke at han har henne* work in the same way.
- **Cross-serial dependencies.** Each verb is added together with its own argument, as *(V; A)*, so cases can be matched. If every step is a lift, the result is *A1 A2 A3 V1 V2 V3*, for any number of pairs. This is the Dutch and Swiss German order.
- **Several waiting words** form a cluster in the waiting part. That is a prediction, for example for multiple wh-movement. It has not been tested.

## What the mathematics does not allow

**Tuples do not weaken or strengthen the rule. They change the hierarchy.** Suppose a word has a silent piece where it combines and a pronounced piece higher up, and lifting applies to pieces. Then the pronounced orders are exactly those without a 2-1-3 pattern in the hierarchy of *pronounced* pieces.

*Proof.* Leaving out silent pieces cannot create a pattern. In the other direction, take an order of the pronounced pieces without the pattern, and add the silent pieces one at a time. Put each one immediately before the piece with the next higher number that is present, or first if there is none. A pattern that uses only one of these two neighbours would exist without the new piece, since no number that is present lies between them. A pattern cannot use both. They are in rising order, so they would have to be *b c* or *a c*. But *a* stands between *b* and *c*, and the number of *b* lies between those of *a* and *c*. If the new piece comes first and has the highest number, it could only be *c*, which comes last. ∎

Two consequences:

1. **Landing places must be limited.** If any one noun phrase word may be pronounced above any higher word, all 24 orders are derived. So a tuple needs a place to land. If clauses have such places (topic, question) and noun phrases normally do not, that would explain why tuples are common in one and rare in the other. This is an assumption, not a result.
2. **The inverse cross-serial order is the basic one.** *A3 A2 A1 V3 V2 V1* is what comes out if nothing is lifted. Abels (2007) claims that inverse patterns are unattested without a limit. The earlier grammar with detours limited them, because a waiting word needed a host on its left. Pairs lose that. The simplest version excludes the inverse order again, without tuples.

## Open questions

- What limits landing places, and how is locality stated? With open needs, locality is a limit on which needs may be passed on.
- Is there a reason for the condition that a lifted phrase takes only something with the type of a word?
- What is left for tuples, if open needs do most of the work? Norwegian topics are one candidate.
- Power. The simplest version goes beyond context-free grammars if verbs match cases, but its exact power is not known. Stabler (2008, Theorem 3) shows that a restricted form of tupled pregroup grammar defines exactly the multiple context-free languages, which are mildly context-sensitive. The same is expected here if the number of parts is bounded and the types are finite, but it has not been proved.
- Earlier work on types without direction must be read before anything is called new. From memory: Curry on tectogrammatical structure, Oehrle's term-labelled grammars, de Groote's abstract categorial grammars, Muskens's lambda grammars, and Kanazawa on their power.
