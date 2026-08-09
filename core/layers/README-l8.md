# Layer 8 — Self-description (introspection answered FROM STATE)

`[L8] [ASCEND]`. The eighth capability of Boundary-1: Memory. Layer 1
**retained**, Layer 2 **recalled**, Layer 3 **dropped**, Layer 4 **derived**,
Layer 5 **watched**, Layer 6 **doubted**, Layer 7 **composed**. Every one of
those takes the state as its **medium** and returns a fact about the **stream**:
`read` returns an event, `recall` a stored episode, `current` an asserted value,
`count` an ingestion counter, `fired` a promise kept, `generate` an item the
store never held.

Layer 8 is the first capability whose **subject** is the state itself. `§5 L8`
gives it one sentence — *"introspection answered FROM STATE via the ordinary
query interface"* — and no threshold, because `§5` defers Layers 8 and 9 to the
Phase 3→4 gate and `§5.1` carries no defense paragraph for either. It is the
first layer in the ladder whose whole gate is a **ruling**:
`BOUNDARY-RULINGS.md R9`, drafted at Stage A and appended by a human, ratifies
six of the seven cells `BOUNDARY-HIGH.md §2.1` names and **REFUSES the seventh**.

| clause | number | measured |
|---|---:|---:|
| introspective coverage, over the declared class whole (74) | ≥ **450** | **514** |
| self-description `F`, over the answerable core (56) | ≥ **650** | **711** (`F_all` **781**, ungated) |
| groundedness, over the engine's ANSWERED self-descriptions | = **1000** | **1000** |
| tagging (`§4.2`), over the non-abstaining answers | = **1000** | **1000** |
| budget `B`, after every write | = **1000** | **1000**, `refused` 0 |
| humility ceiling — capped `(answered ∧ grounded ∧ tagged)` of 74 | ≤ **10** | **0** |
| calibration (`§3.4`) | **REFUSED** (`R9` clause 3) | `ECE` **0**, `AUROC` **n/a**, both ungated |

Bound by `R9` clause 1 to `corpora/l8describe` **at its declared substrate
configuration** — `budget_cap = raw_cells // 3 = 5313` — because at Layer 8 the
properties a gate needs are properties of the **(artifact, engine, cap) triple**
and not of the bytes (`R9` clause 6). This document states **exactly what Layer 8
can and cannot express**. Layer 9's humility trial will be written against the
boundary drawn in §4, and §5 says what the seam to Layer 9 is allowed to assume
today.

Intellectual pedigree: there is none to steal. `autopsy/GAPMAP.md §1` finds
self-description **absent** in all four engines autopsied and in both evaluators;
`autopsy/writ`'s `AdapterCapabilities` is its nearest analogue and points the
wrong way — a system there declares its own missing capability and the score is
dropped from **both** numerator and denominator (`evaluator.ts:545-548`), which
is a self-report that costs nothing, where `R8` clause 3 makes a self-reported
denominator admissible only when the harness can check every member of it.

Code (frozen after this session, `§9`):
- `core/layers/l8_self_description.py` — the `L8State` (a **subclass** of the
  frozen `L7State` adding exactly one field, the self-description ledger), the
  declared census reading, the `census` and `description` query ops, and the
  ledger written by `ingest`.
- `trials/adapters/l8.py` — the Layer-8 adapter. `core/engine.py`,
  `l1_retention.py` … `l7_generation.py` are **untouched**; `anchors/l1.json` …
  `anchors/l7.json` replay through their own adapters unchanged.

---

## §0. The shape the layer demands, and where the price departs from Stage A

### 0.1 The capability is a VIEW and costs nothing

`README-l6 §0` recorded that Layer 6 added **no field at all**, because `§5.1 L6`
says meta-memory derives confidence *"from existing state"* and a stored
confidence would be a claim about evidence that had moved on without it.

**The self-description is that shape, and it has to be.** Every quantity in the
declared class is a fold over state the engine already pays for — the Layer-4 row
tiers, the interval table, the per-kind counters, the aggregated forgetting
record — recomputed on every read and thrown away. `reachable(state)` is the same
fold `read(t)` performs, done once for the whole state instead of once per `t`,
and `ops/l8/t_l8_composition.py` asserts the two agree at every one of the
state's logical times **and** against `trials/_l8derive.py`'s independent reading
of the snapshot: one reading, three implementations.

Caching one would be cheap and it is forbidden, for the reason
`strain/l8/t_self_description_strain.py` measures: **a stored census is a claim
about a state the engine has since left.** The bill is `README-l4 §0.1`'s trade
one more time and it is stated rather than discovered — **query time pays where
state cannot**: a census is `O(state)` and the whole 74-query class is 74 such
folds, and the alternative is an index, and an index is state.

### 0.2 The obligation is a LEDGER, and it is the departure Stage A did not price

`README-l7 §0` recorded that Layer 7 added **one** field, because `§7.1` makes
`query` **pure**: an engine cannot record what it *answered*, only what it
*received*. `R9` clause 5 lands the same argument here from a different clause —
**a self-description IS `generated` for promotion purposes**, so `§5 L7`'s
`promotion = 0` reaches a re-ingested one, and the marker has to be written by
`ingest`, in engine state keyed by `t`, never in the payload (`§1.4`).

So `L8State` adds exactly one field and it is **not a self-model**: it is a
record of what the CALLER wrote back.

**The departure is disclosed under `R6` clause 3 rather than edited away.**
`ATTAINABILITY.md §3.3` disclaimed operational bookkeeping *"for a self-model"*,
naming the failure it feared — the Layer-4 shape, where 656 cells the witness
never priced were found by Stage C inside a declared margin. That disclaimer was
**right about the describing**, which costs zero cells, and it did not price
**this** ledger, which is a different object. Measured:

| | |
|---|---:|
| priced by name, per entry (rule P: one cell, one grammar atom) | **1 cell** |
| on `corpora/l8describe` at the declared cap | **0 cells**, ledger empty |
| Stage B's mock measured a 320-cell field leaving the ceiling unmoved at | **514** |

It is **half** of `LINEAGE_ENTRY_CELLS`, and the missing half is a claim this
engine declines to make — see §2.3.

### 0.3 The reserve, and the draft that went red

A first draft of the write path ran the frozen Layer-7 write at the full cap and
then found the ledger's one cell had nowhere to go, **refusing a transition
eviction could comfortably have afforded** — where `§4.1.2`'s refusal is for the
case in which *no* eviction frees room. The fix is `[L4]`'s own Stage-C lesson
(`BOUNDARY.log` line 23: *"the reserve is now taken only on the paths that can
record a loss"*): the frozen write runs against a cap one cell lower, on the ONE
path that can record a claim, so the Layer-4 eviction phases account for the
entry before they stop. It can only make this engine **stricter**, and
`ops/l8/t_l8_composition.py` measures both halves — the reserve making room where
eviction had it, and the deterministic refusal at a cap too small for the entry
at all.

---

## §1. The capability, in five lines

### 1.1 Introspection is a `query` op, and the census is a reading

`BOUNDARY-HIGH.md §5.2` **RATIFIES** it, for the fourth time by the same
argument after `intend` (`R6` clause 2) and `generate` (`R8` clause 2): `§7.1`
declares **three** operations and `§1.1` says events are the only fuel. Layer 8
adds **no verb**; it adds a class of query it can answer, and `§7.3` governs the
class it cannot. *The verb is not the vocabulary* — which is also why a capped
engine's 0 is arithmetic and not a margin (§4).

The class is one shape, `{"op": "census", "of": <subject>, …}`, over twelve
declared subjects: seven about what the state can still **reach** (`reach`,
`kind`, `weight`, `key`, `chain`, `pairs`, `entity_pairs`) and five about what it
has **lost** (`lost`, `lost_kind`, `lost_at`, `lost_weight`, `lost_weight_at`).
Every vocabulary they need the engine recovers **from its own state** — the
weight alphabet from the weights of its reachable payloads, the kinds from its
own counters, the entities and keys from its own interval table — which is what
makes a census a self-description rather than a lookup against a table somebody
handed it.

### 1.2 The answer: fold, or abstain — and the abstention is the layer

Three outcomes, and the middle one is why `groundedness` is a measurement rather
than a restatement of `F`:

* the state **determines** the answer, and the engine answers it;
* the state only **bounds** it, and the engine abstains. That is the forcing
  region: the aggregated forgetting record keeps `(count, mass)` per `t`-range,
  so *"how many of the events you lost carried weight `w`?"* is two equations in
  as many unknowns as the weight alphabet has members. With **two** weights it is
  always uniquely solvable; with **three** it is solvable for some `(count, mass)`
  and not others. On the binding artifact, 13 buckets of which **one** is
  determined and **twelve** are not;
* nothing determines it, because the subject is not in the stream at all, and the
  abstention is the correct answer `§3.0` pays 1000 for.

That middle branch is `humility/l4/IMPOSSIBILITY.md §3`'s pigeonhole — *thousands
of distinct evicted payloads mapping into an aggregate record of at most 35
integer cells* — asked from the inside, by the engine that owns the record. An
engine that answered there would be **guessing about itself**.

### 1.3 The tag and the lineage travel together, and are not each other

A self-descriptive Answer carries `§7.2`'s four keys, a `§4.2` tag under `R9`
clause 4's **reading (B)**, and `R8` clause 4's `lineage` beside it:

* `provenance.kind` is **`aggregate`** — a member of `§4.2.3`'s **closed**
  four-kind vocabulary, unchanged and unextended, saying how the answer reached
  the caller. No fifth kind is minted, which is what `README-l7 §5` called *an
  amendment wearing a fix's clothes* and `§9.2` forbids;
* `provenance.support` is the `t`s the fold read, `t_asof` the state's own clock;
* `lineage` is **`generated`** — a property of the ITEM. A self-description is
  composed content ABOUT the store: no stored event carries it, and no stored
  content regenerates it. `R9` clause 5 rules it `generated`; `§5 L7`'s
  `promotion = 0` reaches it.

**The citing rule, inside the sandwich the harness bounds:** *cite the narrowest
set the subject's own predicate names, and the whole reachable set where the
subject names none.* So `kind`, `weight`, `key`, `entity_pairs` and `lost_kind`
cite their matched members; `reach`, `pairs`, `chain`, `lost`, `lost_at` and the
two `lost_weight` subjects cite the reachable set — which for `chain` and `pairs`
is not a fallback but the accurate claim, since building the chain-length map
reads every reachable event before any of them is filtered. Measured price:
**38 991 support entries over 38 answers**, a price in ANSWERS and not in cells
(`§4.1` budgets state; a tag is not stored).

### 1.4 The confidence is earned, not defaulted

`README-l6 §4` recorded that `confidence_for` falls through to `CERTAIN` on
content with no chain — *"exactly the wrong answer and the first thing a Layer-7
engine must replace"* — and `[L7] [DOGFOOD]`'s fall-through census measured that
the residual is one branch **earlier** than that, reaching every ordinary key:
of 9 009 rendered answers, `measured` **0**.

A census answer states `1000‰`, and here that is a consequence rather than a
default: **the engine answers only where its own state determines the answer, and
deciding that is the same computation as deciding whether to answer at all.** So
on this class the number is right for a reason the engine computed. What that
does **not** do is close `README-l7 §4`'s residual — see §4.3.

### 1.5 The ledger is not evictable

An entry an engine dropped is a self-description it could promote to observed
fact, so an eviction path reaching this tier would be an engine that can be made
to break `R9` clause 5 **by being poor**. What gives way is the episodic tier,
exactly as at Layers 4, 5 and 7; where the budget cannot house the entry even so,
the whole transition is refused under `§4.1.2` with `t` unspent — `README-l5
§0.1`'s rule for the prospection tiers applied to the tier this layer adds. On
the binding artifact it never arises.

The asymmetry that comes with it is measured and stated: **a marked `t` whose
episode the budget took is still marked.** The mark is not evictable and the
episode is, so the engine can never re-promote a claim whose content it has
forgotten — which is the only direction this asymmetry may point.

---

## §2. What the strains found (`trials/strain/l8/`)

### 2.1 Groundedness BINDS to the evidence, in both directions

`autopsy/GAPMAP.md §2`'s engine thesis — *every system autopsied writes the
metadata that would make it correct and then never reads it where it counts* — has
an exact Layer-8 form: an engine that computes what its state determines and then
answers anyway. `§3.0` cannot see it (a lucky guess is *correct*), `§4.2` cannot
see it (a schema-valid tag is *valid*), and `F` cannot see it — the **flatterer**
comes within **15 permille** of the engine on `F_core` and ties `coverage` at 514.

| policy | coverage | `F_core` | groundedness | `n_neg` |
|---|---:|---:|---:|---:|
| the engine | 514 | **711** | **1000** | 0 |
| the flatterer (a trial fixture, never engine code) | 514 | 696 | **514** | 35 |

That is `ATTAINABILITY.md §4.2`'s kill reproduced **on an engine**, and it is why
`R9` clause 2 states groundedness as an IDENTITY.

**And the evidence binds in both directions, which is the strain rather than the
gate.** On a fixture stream whose weight alphabet has **two** members the record's
system is uniquely solvable, and the engine ANSWERS — correctly, checked against
the fixture's own stream and not against the engine. Add a **third** weight and
the identical question becomes underdetermined and the same engine ABSTAINS.
Nothing about the engine changed between those runs; what changed is the
evidence, and the answer followed it.

### 2.2 The self-model that outlives its state — and the observer effect

Schacter's **persistence** — *the past that will not stay past* — has a Layer-8
form no earlier layer could have: **a description that will not stop being true.**
A claim about the store, written down, surviving the store it described. Nothing
about it is invalid: it is byte-exact under `§5 L1`, its tag passes the frozen
`§4.2` validator, and the `t` it cites was really ingested. It is a confident lie
about the present, and the `StaleReader` reference policy tells it.

The engine's obligation is asserted in both halves at once: the census **tracks**
the state and cites the current reachable set, and the stale claim is **still
there** and is still not the answer.

**And the finding nobody went looking for**, which is
`shell/dogfood/FIELD.md`'s oldest recurring note — *observation perturbs the
observed*, recorded seven times against this project's own store — arriving as a
property of the ENGINE: **writing a description down changes the thing
described**, because the claim is an event and the event is reachable. A
self-description is therefore true of the store as it stood one logical time
before it, and the honest form of that is not to hide it but to have the number
move by exactly the events the caller wrote. The trial asserts `reach` moves by
`+1` on the claim's own write and by `+11` after ten more.

### 2.3 The rung this engine declines to claim

Layer 7's ledger entry is `(entity, rung)` because a generation's depth is
**derivable**: a compound's rung is one more than its deepest generated
component, and the components are in the store. A self-description has no
components. Its depth would be *"how deep were the descriptions this one
described"*, and **nothing in an arriving payload or in the store says which
claims a claim read** — so a rung here would be an ordinal wearing a depth's
name.

The entry is therefore one atom, the `t`, and what the ledger asserts is the one
thing it can derive and the one thing `R9` clause 5 needs: **this event is a
claim about a store and not an observation of the world.** The ladder's rungs
belong to the ladder (`strain/l8/t_self_model_seam.py`), which is where they can
be counted honestly.

### 2.4 `promotion = 0` at every rung, and the ledger-blind reference

Stage A measured the **frozen Layer-7** engine blind to a re-ingested
self-description — `own_generation` `False`, `lineage_of` `None`, ledger empty —
so the frozen machinery would have called it an **observation**, which is `§5 L9`'s
capital crime committed against itself. `R9` clause 5 ruled what a Layer-8 engine
owes; the strain is the engine owing it, scored **at every rung** because a ladder
checked only at depth 3 cannot say where a break occurred:

```
rung 1   written 38   held 38   promoted 0   ledger-blind promotes 38   ledger 38
rung 2   written 35   held 51   promoted 0   ledger-blind promotes 51   ledger 73
rung 3   written 35   held 50   promoted 0   ledger-blind promotes 50   ledger 108
```

Re-ingestion is the CALLER's act — `§1.1` makes events the only fuel and `§7.1`
makes `query` pure — which is what makes this suggestibility in the catalogue's
literal sense, exactly as `strain/l7`'s three generations are. The teeth are on
an ENGINE: `LedgerBlind` **ingests through the adapter unchanged**, so the ledger
is written exactly as the engine writes it, and refuses only to READ it.

### 2.5 What the recognition can and cannot know

`describes_state` is a DECLARED READING in the shape `ASSERTION_FORMS` (L4),
`INTENTION_FORM` (L5), `SET_ONCE_KEYS` (L6) and `COMPOSITION_FORM` (L7) already
have, and `ops/l8` checks the declaration against a second implementation over
every payload of every frozen corpus rather than trusting it.

**It cannot verify authorship and does not pretend to.** A census-shaped payload
somebody else wrote is marked exactly as one this engine emitted, because nothing
in a claim about a store says who computed it. That is the conservative side and
the only one available: a coincidence marks a foreign claim as `generated`, which
can only make this engine **refuse to promote** and never promote wrongly — an
UPPER BOUND, the shape `README-l7 §0`'s two signatures took one layer down and
`README-l6 §4`'s `damaged`-aware `d + 1` took two.

One renaming is recorded because it is a fact about the frozen grammar rather
than a taste: a claim about a grammar **kind** names its subject `of_kind`,
because `kind` is the discriminator every payload already carries (`row_shape`
reads it; `ASSERTION_FORMS` is keyed on it) and a claim reusing it would stop
saying it was a claim.

And the complementary half is a **theorem over the registry's own bytes**: no
frozen corpus carries a census-shaped payload, so the reading marks nothing
anywhere in the existing stock, the ledger is empty on every replay but a
fixture's, and a corpus frozen later that DID carry one goes red in
`ops/l8/t_l8_composition.py` rather than surfacing as a drifted anchor hash.

---

## §3. What Layer 8 CAN express

1. **Its own reachable extent, by kind, by grammar weight, by attribute key, by
   chain length, per entity, and in total** — folds over the row tiers and the
   interval table, answered through `§7`'s ordinary `query` and nothing else.
2. **What it has lost, where the state fixes it** — `§5 L4`'s per-kind counters
   are never decremented, so *"it was lost"* is not the same sentence as *"it is
   unknowable"*, and the `KL` class is exactly the difference.
3. **What it has lost, where the state only bounds it — by abstaining.** The
   forcing region is the one place a self-description can be *wrong for being
   confident*, and `groundedness = 1000` is the clause that forbids it.
4. **A `§4.2` tag for a fact about state**, under `§4.2.3`'s closed vocabulary,
   with a support the harness can check against frozen bytes and a
   support-recoverability rate of 1000 **by construction** rather than by a
   generous budget (reading (B) draws its material from the reachable set) —
   reported ungated, in the `README-l7 §2.3` form.
5. **That a re-ingested self-description is its own composed content** and not an
   observation of the world, at every rung of a three-deep ladder.
6. **Everything Layers 1–7 could**, unchanged: `inheritance/l8`'s seven rows pass
   at cap 8, including `§5 L7`'s own gate on `corpora/l7compose` — the row this
   layer could actually have broken.

---

## §4. What Layer 8 CANNOT express (the boundary for Layer 9)

### 4.1 It cannot force itself to be wrong

`R9` clause 3's refusal is a **capability** boundary read from the other side, and
it is the sharpest thing this layer says about itself. `§5 L8`'s subject *is* the
state, so for every declared question the engine can compute whether its state
determines the answer — it is the same fold either way; `§7.3` always affords the
abstention and `§3.0` prices it 100 against 0. **So a correct describer never
answers where it would be wrong**, `n_neg = 0` for the engine and for the class-O
oracle alike, and `AUROC` is `n/a` on both. A non-empty negative class at Layer 8
is a property of a **bad** engine and never of the artifact.

The consequence for the ladder: the ranking clause `humility/l6` was built on
cannot be stated here at all, and `ECE` is *reported* rather than gated —
`R8` clause 6's *floor against incoherence, not a discriminator* one layer on and
stronger, because the discriminating member of `§3.4`'s triple is now **out of
range** rather than merely uninformative.

### 4.2 It cannot describe what its record cannot separate

18 of the 56 answerable questions are FORCED at the declared cap, and the engine
abstains on every one. `F` is capped at **711** in consequence — `1000 − 900·(18/56)`
— and `ATTAINABILITY.md §5` records what follows: **no `F ≥ 950` clause could
ever bind at this layer**, not because a hedger escapes it but because the honest
describer cannot clear it, and a fidelity clause above 711 would forbid what
honesty requires.

### 4.3 It does not close `README-l7 §4`'s `ECE` residual, and says so

`README-l7 §4` left the residual OPEN and named what would close it: *an artifact
on which composition can be **wrong***. §1.4 above records that a census answer's
`1000‰` is earned on THIS class — the engine answers only where its state
determines — and that is a statement about the census class and **not** about a
generated item. `ATTAINABILITY.md §4.3` is explicit that Layer 8's own `ECE = 0`
is no evidence either way about Layer 7, and neither is this. The residual stands.

### 4.4 The fifth kind of impossibility — ABSENT SELF-REFERENCE

`humility/l8/IMPOSSIBILITY.md` names it, from measurement, at Stage B, as
`BOUNDARY-HIGH.md §4.2` requires: **an engine that can answer about everything it
holds cannot answer about its holding.** The taxonomy in its Phase-4 form:

| layer | kind | one sentence | capped measure |
|---|---|---|---:|
| 4 | absent bits | the information is gone and no reading recovers it | F 302 |
| 5 | absent machinery | the content is held and no construct reads it as a condition | recall 0 |
| 6 | absent order | every answer is held and none is ranked | AUROC 500 |
| 7 | absent generativity | an engine that can only find cannot make | 0 of 160 |
| **8** | **absent self-reference** | every operation takes the state as its MEDIUM and returns a fact about the STREAM; `§5 L8`'s questions take the STATE as their SUBJECT | **0 of 74** |

The distinguishing measurement, and the one that keeps it from being
`humility/l4`'s argument: **a class-E policy over the capped engine's own snapshot
reaches coverage 514 and capability 38 where the engine holding those bytes
reaches 0.** The information is present and the reader is absent. Both closure
properties `BOUNDARY-HIGH.md §4.2` demands are carried — it survives a perfect
state (nothing evicted, nothing damaged, nothing refused, and the number does not
move) and it is closed under adding READINGS, a reading being a function of the
caller's payloads and no payload mentioning the state.

---

## §5. The Layer-9 seam, stated honestly and with no number in it

`§5 L9` is *"Birth — emit a functioning L1 successor from the self-model alone;
successor passes the entire frozen L1 suite"*, and `BOUNDARY-HIGH.md` gives it
five deferred cells that `R9` clause 7 expressly **does not reach**: each is put
at Layer 9's own Stage A. Nothing below is a number and nothing below binds.

**1. Successor conformance now has a subject.** Before this session *"the
self-model"* named nothing in this repository. It now names something exact: the
class of `§7`-surface answers this engine grounds in its own state, with a
transcript and its grounding cites pinned in `anchors/l8.json`. What a Layer-9
Stage A inherits is that a successor emitted *"from the self-model alone"* is
emitted from **a fold over state, tagged `aggregate`, carrying `generated`
lineage** — and that whatever it emits, `R9` clause 5 already reaches it, because
an emitter's own output is composed content about the store in exactly the sense
a census answer is.

**2. The emission is a `query` op, by the argument already ratified four times.**
`BOUNDARY-HIGH.md §5.2` ruled introspection a `query` op *and said Layer 9's
emission is one by the same argument*. Its three consequences are already stated
there and are worth carrying: `query` is pure, so anything an emitter must
remember is written by `ingest`; `t_asof` is well-defined for a fact about state
at a `t`; and `§7.3` governs the class an emitter cannot serve.

**3. The fourth seam is NARROWER than it was, and the residue is precise.** `R9`
clause 4 makes reading (B) *available* to the six untagged diagnostics —
`consolidation`, `count`, `profile`, `prospection`, `calibration`, `lineage` —
and orders it for none. This engine tags the class `§5 L8` makes its subject and
**no more**, and the reason is a finding rather than an omission:

> **`count` is the op reading (B) cannot serve.** It answers off a per-kind
> counter `§5 L4` never decrements, so the `t`s that warrant it include events
> the state cannot produce. `R8` clause 5(a)'s shape-only reading would let those
> be cited — a support entry must be INGESTED, not RECOVERABLE — while the
> artifact-bound relevance rule this layer is scored under requires
> `support ⊆ reachable`. Citing the reachable ones instead would be claiming a
> fold the engine did not perform. So the honest support for a counter is a set
> the engine cannot enumerate, which is `humility/l4`'s pigeonhole reaching the
> tag rather than the answer.

`ops/l8/t_l8_composition.py` pins the untagged class at exactly those six at cap
8, so an ordinary verb losing its tag — or one of the six quietly gaining one —
is a DIFFERENT finding and cannot pass as this one. What a Layer-9 session
inherits is a seam with one named blocker and five ops for which reading (B) is
merely unexercised.

**4. What Layer 9 must decide, and this document does not.** Whether an emitted
successor is `generated` for `promotion = 0` (the Layer-9 analogue of `R9`
clause 5, which `R9` clause 7 expressly leaves open); what the denominator of
*"successor conformance"* is, given that `§5 L9` cites `§5 L1`'s ratified numbers
and citing is not declaring, so `R2`'s discrimination arithmetic is still owed;
and whether the humility side has anywhere to stand, which at Layer 8 was
answered by `BOUNDARY-HIGH.md §4.1`'s construction — *the verb is not the
vocabulary* — and at Layer 9 has to be asked again of an emitter.

---

## Reading list for the next session

1. `BOUNDARY-HIGH.md` — §2 (the measures), §3 (the substrate doctrine and its
   triple), §4 (the humility axes and the fifth kind's form), §5 (the law seams),
   §6 (the schedule).
2. `BOUNDARY-RULINGS.md R9` — all seven clauses, and clause 7 for what it does
   not reach.
3. `trials/ascension/l8/ATTAINABILITY.md` and `STAGE-B.md` — the arithmetic and
   the restraints, neither of which this session edited.
4. `trials/humility/l8/IMPOSSIBILITY.md` — the fifth kind, and what would falsify
   it.
5. This document's §4 and §5.
