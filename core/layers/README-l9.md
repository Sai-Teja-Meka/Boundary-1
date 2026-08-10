# Layer 9 — Birth (emit a functioning L1 successor from the self-model alone)

`§5 L9`: *"Birth — emit a functioning L1 successor from the self-model alone;
successor passes the entire frozen L1 suite."* The gate is
`BOUNDARY-RULINGS.md R10` clause 2 — **all five** of `BOUNDARY-HIGH.md §2.3`'s
cells, and **none refused**, the first ruling in four that can say so — bound by
clause 1 to `corpora/l9birth` at its **declared fuel population**, **declared
successor specification** and **declared substrate configuration**
(`budget_cap = raw_cells // 3` per fuel).

```
successor conformance = 1000     24 of 24 frozen-Layer-1-battery clauses
emission groundedness = 1000     48 of 48 declared fields, DERIVED and EXHIBITED
promotion = 0, lineage = 1000    three rungs deep, six of six emissions
budget B = 1000                  after every write, at each fuel's declared cap
humility ceiling ≤ 1 of 6        make_engine(8) measured at 0, by arithmetic
```

The engine is `core/layers/l9_birth.py`. It is the ninth and last: `§5`'s ladder
has nine rows and `BOUNDARY-HIGH.md §6.1`'s schedule ends with this arc.

This document owes four honest sentences and states them before anything else,
because each one is a thing a reader could otherwise take from the numbers above
and be wrong about.

1. **The gate is ONE CLAUSE WIDE**, from both sides (§3).
2. **The sixth kind of impossibility is ABSENT INSTANTIATION**, and it is
   arithmetic and not a phrase (§4.4).
3. **The self-model is a VIEW, and that costs something a run cannot check**
   (§0.1, §1.2).
4. **What is still open is open, including one thing that may be open forever**
   (§5).

---

## §0. The shape the layer demands, and where the price departs from Stage A

### 0.1 The capability is a VIEW and costs nothing — and this time it is RULED

Layer 6 added no field because `§5.1 L6` said confidence comes *"from existing
state"*. Layer 8 made the census a view for the same reason and priced it at
zero. Layer 9 makes the specification a view too — `specification(state)` is one
pass over `l8.reachable(state)`, recomputed on every `emit` and thrown away —
and here the shape is not a design preference but `R10` clause 6(b), which ruled
it **from measurement**:

> `PRE-READ §7.3` named the condition that would refute reading A — *a
> materialized self-model that does not go stale* — and it was tested: on fuel 4,
> one further `ingest` moves the derived specification's `reach` from 1 388 to
> **1 386**, downward, because the write evicted two events to pay for itself.

`strain/l9/t_birth_strain.py` re-runs that on **this** engine, which is what a
Stage D owes a clause a Stage A settled, and the direction holds on every
declared fuel: `245→245, 540→539, 825→824, 1106→1105, 1388→1387, 1673→1672`. A
stored specification is a claim about a state the engine has already left, at the
first opportunity. The only materialization that would not go stale is one
re-derived on every write, which is `O(state)` per `ingest`.

### 0.2 The obligation is a LEDGER, and Stage A's disclaimer survives it intact

`L9State` adds exactly one field — `born`, an ascending tuple of the logical
times at which a **claim about a successor** was ingested — for the structural
reason Layer 7 and Layer 8 each added theirs: `§7.1` makes `query` **pure**, so
an engine cannot record what it **answered**, only what it **received**. `R10`
clause 4 rules that an emission **is** `generated` and that a Layer-9 engine
marks a re-ingested one in engine state keyed by `t` (never in the payload,
`§1.4`); `born` is that debt paid.

**And the ledger confesses at write time, which is the thing Stage A asked to be
told.** `ATTAINABILITY.md §3.6` **disclaimed** operational bookkeeping for a
Layer-9 engine and named the failure it feared in advance — *"if a Stage C finds
it must WRITE something to emit, that is a cost this document did not price"*,
with the Layer-4 shape cited (656 unpriced cells found inside a declared margin)
and the margins here recorded at **2–7 cells**, thinner than Layer 4's.

The disclaimer holds exactly as written, and the reason is worth being precise
about rather than relieved by: **nothing is written to emit.** What is written is
what the CALLER re-ingests. On `corpora/l9birth` that is **0 cells** — the
stream carries no specification-shaped payload, a theorem
`ops/l9/t_l9_emission.py` asserts over the whole registry — so the six declared
occupancies are Stage A's unchanged (646/653, 1316/1320, 1984/1986, 2650/2653,
3318/3320, 3983/3986) and the 2–7 cell margins were never spent. The price is
**one cell per re-ingested claim**, under rule P (`R4` clause 3): one grammar
atom, the `t`, which is exactly what the snapshot body carries per entry, so the
engine's accounting and the atoms a reader can count in its serialized state are
the same number.

### 0.3 The reserve, taken on the one path that can record a claim

`README-l8 §0.3` records the draft that went red one layer down: running the
frozen write at the full cap and then discovering the ledger's cell had nowhere
to go, refusing a transition eviction could comfortably have afforded. This
engine takes `[L4]`'s lesson without repeating the mistake — the frozen Layer-8
write runs against a cap one cell lower **only** on the path where the payload is
a claim about a successor, so the Layer-4 eviction phases account for the entry
before they stop. It can only make this engine stricter.

### 0.4 The ledger is not evictable, and that is the layer

An entry an engine dropped is an emission it could later promote to observed
fact, so an eviction path reaching it would be an engine that can be made to
break `R10` clause 4 **by being poor**. What gives way is the episodic tier,
exactly as at Layers 4, 5, 7 and 8. `strain/l9/t_successor_seam.py` measures the
asymmetry pointing the right way: at the largest declared fuel's declared cap,
forty re-ingested emissions leave **40 marked and 30 still readable** — the marks
outlive ten of the episodes, and the engine can never re-promote a claim it has
forgotten the content of.

---

## §1. The capability, in five lines

### 1.1 The emission is a `query` op, for the FIFTH ratification of one argument

`BOUNDARY-HIGH.md §5.2` ratifies it by name — *"Layer 9's emission is a `query`
op by the same argument"* — after `intend` (`R6` clause 2), `generate` (`R8`
clause 2) and introspection twice. `§7.1` declares **three** operations and
`§1.1` says events are the only fuel, so Layer 9 adds **no verb**;
`trials/adapters/INTERFACE.md` stays true, and `§7.3` governs the class a capped
engine cannot serve, which is what gives `humility/l9` its construction.

### 1.2 The answer is a PAIR, and both halves are graded

```
query(state, {"op": "emit"}) -> {"status": "answer",
                                 "value": {"spec": …, "codec": …},
                                 "confidence": 1000,
                                 "lineage": "generated",
                                 "provenance": {"support": […], "kind": "aggregate",
                                                "t_asof": …}}
```

`_l9build.py`'s docstring is why the value is two things: *"with one argument
loyalty would be automatic … and the DISLOYAL SUCCESSOR baseline would not exist
to be killed."* `R10` clause 2's groundedness is **two-sided** because the pair
is — a declared field counts only if it is **derived** (equal to what the frozen
derivation derives from the emitter's snapshot alone, the half that kills the
hardcoded child at 479) **and exhibited** (actually shown by the built successor,
the half that kills the disloyal successor at 625). Neither alone separates both.

**THE VIEW'S COST, STATED HERE AND NOT SOFTENED.** `R10` clause 6(b) rules
*"alone"* a property of the emitter's **committed source**, and rules the price
in the same sentence: **a source restriction is checkable and is NOT falsifiable
by replay.** Every other clause in this ladder can be broken by a run; this one
cannot. Two things are true about that and neither cancels it:

* at an **engine** the restriction is *structural* rather than a discipline
  anybody keeps — `§2.5`'s frozen whitelist and `§2.6`'s layering rule make
  `core/` unable to import a corpus, a trial or a generator at all, and
  `ops/l9/t_l9_emission.py` asserts by `ast` that this engine names none of them.
  That is stronger than the class-E policy scan Stage A paid with;
* and it is still **not falsifiable by replay**. What partly answers it is the
  *exhibited* half above, which a run CAN break, and the disloyal successor at
  625 is that run. This is a weaker guarantee than a falsifiable *"alone"* and
  this document says so, as the entry does.

### 1.3 The tag, the lineage and the machine are three claims, not one

`R10` clause 6(a) takes reading (B) **on Layer 9's own authority** rather than
borrowing `R9` clause 4's: an emission's `support` is exactly the `t`s the
declared derivation reads (245 … 1 673 entries, 5 777 across six emissions), its
`kind` is `aggregate` from `§4.2.3`'s **closed** vocabulary, and its `t_asof` is
the state's own clock. All six validate against the **frozen**
`laws/t_provenance_schema.py` — no schema form minted and no frozen layer edited.
`lineage` is `generated` beside it (`R8` clause 4's placement, reached by `R10`
clause 4), and the `value` is the machine. An Answer carrying only some of the
three is a contract violation and not a low score.

### 1.4 The confidence is earned, and no value is gated

`CERTAIN`, for `README-l8 §1.4`'s reason one layer on: this engine emits **only**
where its own state determines the specification, and deciding that is the same
computation as deciding whether to emit at all. `R10` clause 2 ratifies **no
confidence value** and `ascension/l9` gates none — requiring 1000 would be the
Layer-5 `wrong = 0` mistake in its Layer-9 form. What `anchors/l9.json` pins is
what **this** engine said, which is the difference between a record and a
threshold.

### 1.5 The ledger's diagnostic is UNTAGGED, and that is a restraint

`{"op": "birth"}` reads the ledger through `§7` rather than out of the state —
the shape `consolidation` (L4), `prospection` (L5), `calibration` (L6),
`lineage` (L7) and `description` (L8) established. `R10` clause 4 rules **what**
is owed and **no op name and no ledger shape**, so Stage C declares one, which
needs no ruling; declaring it is what makes the marking a **measurement** rather
than a private field nothing reads — `autopsy/GAPMAP.md §2`'s engine thesis
answered on the one field this layer adds.

It carries **no `§4.2` tag**, deliberately. Clause 6(a) takes reading (B) on an
**emission** and for nothing else, so tagging it would be taking a reading no
ruling gave. The precedent decides which way to fall and it is Layer 7's, not
Layer 8's: `description` is tagged because `§5 L8` makes the state itself that
layer's subject, while `lineage` — the ledger diagnostic over exactly this kind
of fact, *which events carry composed content* — is untagged. Layer 9's subject
is the **successor**. `ops/l9` pins the class at cap 9 in both directions, so a
later session that tags it does so deliberately.

---

## §2. What the strains found (`trials/strain/l9/`)

* **The stale self-model** (§0.1) — the view cannot go stale and a
  materialization does, on every declared fuel, downward, and the successor built
  from the stale copy declares a `reach` its parent no longer has, which is the
  *derived* half of groundedness failing at an engine that materialized instead
  of folding.
* **Dirt** — a successor emitted from a state built on **murk's 10 000 events at
  a third of their footprint** (`refused = 0`, occupancy 26 480 of 26 482) clears
  `§5 L1`'s own numbers: `F = 1000`, `C = 1000`, `B = 1000`, round trip true. The
  codec's **both** branches are exercised — **9 869 rows and 131 verbatim**,
  the verbatim ones being `§8.7`'s malformed `glorp` family and the shapes the
  pressured fold never saw — which is what `_l9build`'s central claim has to
  survive: *a row is rebuilt by zipping the declared field names back onto the
  stored values and canonical JSON sorts object keys, so a row-coded event and a
  verbatim one read back as the same bytes.*
* **The marker, as a DIFFERENCE between two engines.** `strain/l5`, `l7` and `l8`
  each had to build a ledger-blind reference policy because the engine under test
  was the only engine there was. At Layer 9 the reference is **frozen and real**:
  given the identical writes at the identical cap, the Layer-8 engine marks
  **nothing** (`described` 0, `description_of` false at every `t`,
  `own_generation` false, `lineage_of` `None`) while this engine marks every one.
  That is `ATTAINABILITY.md §6.4`'s measurement — the one `R10` clause 4 rests on
  — stopped being an argument.
* **The mark outlives the episode** (§0.4), 40 marked and 30 held.
* **`promotion = 0` at every rung**, with `still_generated = 6` beside it so the
  `0` is a guard and not a silence.
* **Determinism** — two independent replays of one frozen prefix emit
  byte-identical successors, and a state that came off disk emits what the state
  that wrote it does.

---

## §3. THE GATE IS ONE CLAUSE WIDE, from both sides

`R10` clause 2 records it in the entry's own text rather than a footnote, and it
is the most important sentence in this document:

> Conformance, tagging, lineage and `B` are attained **for free** by any policy
> that emits a functioning Layer-1 engine — including a fixture that read
> nothing. **Emission groundedness carries the entire discriminating burden.**

**From the outside**, that is `R2` obligation 2 discharged on one cell: 375
permille of daylight over the strongest baseline (the disloyal successor at 625),
plus the varying-core theorem, which bounds the whole family the *second*
strongest belongs to — the six derived specifications are pairwise distinct on a
declared core of four fields, so any fuel-independent emitter forfeits at least
`d·(K−1) = 20` of the `S·K = 48` denominator and cannot exceed **583**. The
hardcoded child measures 479 against that bound.

**From the inside**, Stage B found the sharper restatement and it is a finding
rather than a complaint: *no mock could be made to break successor conformance
while still emitting.* `_l9build` is total and byte-exact by construction, so
every codec an emitter can emit yields a conforming Layer-1 engine and **the only
way to score below 1000 is to emit nothing.**

`ascension/l9/t_birth.py §3` is therefore obliged to do something no earlier
battery had to: it recomputes the varying-core bound **on the key this engine
induces** and requires it to lie strictly below the gate. An engine whose six
states collapsed onto one specification would turn the discriminating clause red
rather than pass a gate that had quietly stopped discriminating. Measured on this
engine: distinct, bound **583**, gate 1000.

**And one number was reported and not required, and it is met.**
`ascension/l9 §6` reports Stage A's derived-key `sha256`
`de5a7cc164a31767822c11ae9ed17c0388c2cc9498bc19791e67bd88dfaca6d7` and refuses to
require it — *"requiring it would be requiring two states to be one state, a
claim `§5 L9` does not make."* This engine's key hashes to **exactly that**, and
`anchors/l9.json` pins it. The restraint was still right: the reason it is met is
contingent — Layer 9 adds one field and that field is **empty on this artifact**,
so the Layer-9 states at these caps *are* the Layer-8 states plus an empty branch
— and an artifact whose stream carried one specification-shaped payload would
move the hash without anything being wrong.

---

## §4. What Layer 9 CANNOT express, and the end of the taxonomy

### 4.1 It cannot make a fuel-independent emitter wrong about conformance

Stated in §3 from the other side: `§5 L1` pins a conforming engine's behaviour
and there is nothing left for a self-model to determine there. The hardcoded
child clears conformance at 1000 and **that is not a defect** — it is what `§5 L9`
says, read honestly. A layer whose gate rested on conformance alone would measure
nothing, and the artifact's theorem is the whole of why this one does not.

### 4.2 It cannot emit from a state that reaches nothing

`specification(state)` returns `None` where the reachable set is empty, and the
engine **abstains** under `§7.3`. A specification over nothing has no mean cost
to state, and `§4.2.3` admits an empty `support` only for `kind == "absent"`,
which an emission is not. An engine that emitted a machine it could not ground
would be guessing about its own child, which is the one thing clause 2's
groundedness exists to catch.

### 4.3 It does not close `README-l7 §4`'s `ECE` residual, and says so

`R10` clause 7 records that nothing in Layer 9's arithmetic bears on it either
way, and that if Layer 9 produces no artifact on which composition can be
**wrong** the residual stays open **permanently**. `corpora/l9birth` is not such
an artifact: `n_neg = 0` throughout and its emission class carries no forced
region. **A final `PACKAGE` must say so**, and nothing in this arc has changed
that.

### 4.4 The sixth kind of impossibility — ABSENT INSTANTIATION

Named at Stage B, from measurement, by the document that measured it, as
`BOUNDARY-HIGH.md §4.2` requires and `R10` clause 7 reserved
(`trials/humility/l9/IMPOSSIBILITY.md`):

> **An engine that can SPECIFY a successor cannot INSTANTIATE one.**

The taxonomy in its final form — and it is final in a way `packaging/CATALOG.md
§3`'s four-kind version could only be *"adjacent"* to, because `§5`'s ladder has
nine rows and there is no tenth layer to name a seventh kind:

| layer | kind | one sentence | capped measure |
|---|---|---|---:|
| 4 | absent bits | the information is gone and no reading recovers it | F 302 |
| 5 | absent machinery | the content is held and no construct reads it as a condition | recall 0 |
| 6 | absent order | every answer is held and none is ranked | AUROC 500 |
| 7 | absent generativity | an engine that can only find cannot make | 0 of 160 |
| 8 | absent self-reference | every operation returns a fact about the STREAM; `§5 L8`'s questions take the STATE as their SUBJECT | 0 of 74 |
| **9** | **absent instantiation** | every operation lands in the ANSWER language; `§5 L9` asks for an answer that is a **MACHINE** | **0 of 6** |

**The arithmetic that makes it a sixth kind and not one of the five wearing a new
word.** The first three kinds ask *what is missing from the state?*; the fourth
and fifth ask *what is missing from the closure or the subject?*; this one asks
**what is missing from the RANGE of the operations?** The capped engine has every
bit (the same snapshot answers 48 of 48 for a class-E reader), every verb, every
order, the generation construct, and — the one Layer 8 gave it — a term that
denotes its own state. The measurement that separates it from the fifth kind is
the **near miss**, and it is the sharpest figure in the humility document: a bench
over the capped engine's whole census vocabulary reaches **exactly one** of the
eight declared specification fields, on all six fuels
(`{"op":"census","of":"reach"}` → 245/540/825/1106/1388/1673, which *is* the
declared `reach`), so **6 of the 48 emission-groundedness cells are SAYABLE —
125 permille — and 0 are emitted.** Asserted in both directions: reaching more
would mean the capped engine can pronounce more of its successor than the
document says, and reaching none would mean Layer 8's kind is being named twice.

Both closure properties `BOUNDARY-HIGH.md §4.2` demands are measured rather than
argued — it survives a perfect state (six `DEFAULT_BUDGET` replays, nothing
evicted, `refused = 0`, capped still 0 and the class-E policy still 1000/1000/6)
and it is closed under adding readings, with the artifact's own file split as the
proof rather than the illustration: `_l9derive` is a complete reading that
derives all 48 cells and is **hashed**; `_l9build` is deliberately not, *"because
what it produces is a machine and not an answer key."*

---

## §5. What remains open — for the final `DOGFOOD` and the final `PACKAGE`

Nothing below is a defect and none of it is a Layer-9 clause. Each is named so
that the next session inherits a list and not a search.

1. **The shell has not been upgraded to Layer 9, and could not be.** `§9.1` gives
   a session one move and this one is `ASCEND`. The derived replay in
   `shell/dogfood/consolidate.py` still runs at `core/layers/l8_self_description`,
   so the store describes itself and does not emit. **What a Layer-9 `DOGFOOD`
   inherits is a measurement it should not re-derive**, and iid 4 — the promise
   this session's own `remember` fires — carries it: this store's self-model *is*
   a view, its reading emits no `importance` so the weight alphabet is a
   singleton, and a successor emitted from this self-model would inherit a
   self-model with **no abstention in it**.
2. **What a Layer-9 engine must HOLD in order to emit** was Stage B's first open
   item and §0.2 answers it for **this** artifact and no other: nothing, and one
   cell per re-ingested claim. An artifact whose stream carried
   specification-shaped payloads would spend the 2–7 cell margins, and nobody has
   measured that.
3. **`README-l7 §4`'s `ECE` residual** (§4.3) — open, and possibly permanently.
   A final `PACKAGE` must say which.
4. **`corpora/real-sessions/v2`.** The freeze stays **STOPPED**, `REFUSED_STOCK`
   is not extended and `corpora/real_sessions.py::VERSIONS` is untouched, on the
   post-L8 `PULSE` recommendation `R10` clause 7 binds into this arc's record and
   whose third reason is decisive: *a Layer-9 ruling written before the final
   `DOGFOOD` would be ruling on a corpus that has not been cut yet.* That
   `DOGFOOD` is now the next thing the schedule has. Its two blockers — the scrub
   finding, and blocker (ii)'s supersession of a frozen **Layer-7** assertion
   (`ascension/l7`'s `require_equal(total, 85954)`) — are recommended to a
   dedicated, R-numbered ruling and are not this arc's.
5. **`packaging/CATALOG.md §3`'s taxonomy is at SIX and its full rewrite is a
   `PACKAGE` move's**, exactly as the five-kind note was. Stage B appended the
   dated note that records the sixth kind; this session appends nothing there and
   moves no table, because a claim is not a naming and the naming already
   happened in the document that measured it.
6. **A Stage-B defect this Stage C found, and what it says about the split.**
   `inheritance/l9/t_inheritance.py`'s note of 2026-08-10 records it: six rows
   passed the engine to their scorers under the bare name `l8`, carried over
   unrenamed from `inheritance/l8`, and every one of them called `_engine()`
   first — so each raised `SkipTrial` before its body ran and the `NameError`
   could not fire until an engine existed. **The standing checkpoint *humility
   green + ascension skipped* is, for the inheritance class, also *inheritance
   unexecuted***, and `STAGE-B.md §9` says so in its own words without drawing the
   consequence: *"engine-gated and costs nothing until Stage C."* It cost nothing
   and it proved nothing. The repair was thirteen `ast`-located Name loads and
   nothing else moved; `ops/l9/t_l9_emission.py` asserts the property so it cannot
   return and cannot be widened. **A future ladder should validate the inheritance
   battery against a mock at Stage B, as `STAGE-B.md §5` already does for the
   ascension battery** — that is the recommendation, and it is the only one this
   document makes.

---

## Reading list for the next session

1. `BOUNDARY-RULINGS.md R10` — all seven clauses, and clause 7 for what it does
   not reach.
2. `trials/ascension/l9/ATTAINABILITY.md` §3.6 (the pricing and the disclaimer),
   §5 (the staleness measurement) and §7 (the predictions, scored).
3. `trials/ascension/l9/STAGE-B.md` §4 (the restraints) and §7 (the four open
   items).
4. `trials/humility/l9/IMPOSSIBILITY.md` — the sixth kind, and what would falsify
   it.
5. This document's §3 and §5.
