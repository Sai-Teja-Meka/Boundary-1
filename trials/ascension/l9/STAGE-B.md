# STAGE-B.md — the Layer-9 Stage-B record: the batteries, the sixth kind, the restraints

`[L8] [ASCEND]` layer-9, **Stage B**. `BOUNDARY-RULINGS.md R2`'s standing step
orders an ascension *attainability arithmetic → trials → engine*, and
`BOUNDARY-HIGH.md §6.1` puts **the ruling** between the arithmetic and the
batteries. `R10` is ratified, so this is the middle step with its law already
settled: the ascension battery, the humility battery and the inheritance battery
are written and run against an engine that **does not exist**, so that no
threshold, no reading and no denominator can be tuned to something an engine
already does.

`core/layers/l9_birth.py` does not exist. `trials/adapters/l9.py` does not exist.
`trials/strain/l9/` does not exist. The standing checkpoint this session leaves
behind is the one Layers 4, 5, 6, 7 and 8 left behind at the same point:
**humility green + ascension skipped**.

**And it is the LAST Stage B.** `§5`'s ladder has nine rows,
`BOUNDARY-HIGH.md §6.1`'s schedule ends with *"Layer 9 repeats the same arc from
its own Stage A with its own ruling"*, and `R10` is the entry that arc's ruling
step produced. So the two things this document does that no earlier Stage-B
document could are both terminal: the **inheritance class is extended for the
last time** (§6.1), and the **impossibility taxonomy is completed** (§6.2) — at
six, from measurement, by the document that measures it, exactly as
`BOUNDARY-HIGH.md §4.2` requires and `R10` clause 7 reserves.

**Nothing here asks a human for anything.** `R10` settles the substrate and its
declared configuration, all five threshold cells with none refused, the borrowed
instrument and its lawful discharge, the emission half of `promotion = 0` and the
clause shape it forbids, the declared reading, and `§4.2` on an emission; §7
records explicitly that this session found no binding gap `R10` does not cover
and drafted **NO R11**.

---

## §1. What Stage A left, and what only Stage B can add

Stage A scored **policies**: pure maps from a frozen Layer-8 snapshot to an
`Answer`, computed with no Layer-9 engine in the loop. `R10` clause 1 then bound
both sides of the Layer-9 gate to `corpora/l9birth` at its declared fuel
population, declared successor specification and declared substrate
configuration, and clause 2 ratified all five cells and refused none. What a
policy could not exhibit, and what these batteries are for:

1. **The answer key is recomputed from the engine under test.**
   `BOUNDARY-HIGH.md §3` makes the artifact's third member a frozen **procedure**
   and the key *"recomputed, not recorded"*; `R10` clause 1 carries `R9` clause
   6's reasoning that the properties this gate needs are properties of the
   `(artifact, engine, cap)` **triple**. So `_l9score.key_of` derives the
   specification from the six states **this** engine reached, `§3`'s reproduce
   obligation is asserted on it, and the class-**O** oracle is re-scored against
   it — `R2` obligation 1 re-run at trial time rather than quoted.
2. **The theorem is recomputed with the key.** This is the one that is new in
   kind rather than in degree, and it is forced by `R10` clause 2's own finding
   that **the gate is one clause wide**: with the whole discriminating burden on
   emission groundedness, a battery that asserted the gate without the
   varying-core bound would be applying an identity whose discriminating power it
   had not checked. `_l9score.fixed_choice_bound` recomputes
   `S·K − d·(K−1)` on the engine's own key and the gate trial requires it to lie
   **strictly below** the gate.
3. **`promotion = 0` acquires a caller.** A policy cannot be re-ingested into
   itself. `_l9score.promotion_ladder` has the CALLER write each emission back,
   three deep, and re-asks every fuel — `autopsy/GAPMAP.md §6`'s suggestibility in
   its literal sense, in the shape `_l7score.promotion_ladder` established.
4. **`B = 1000` after every write**, at each declared fuel's own declared cap,
   because `§4.1.2` refuses mid-stream.
5. **The declared reading is measured on an engine.** Stage A measured the
   `lost_kind` divergence on the frozen Layer-8 engine; §2 below states it as a
   property of **the disagreement between two folds of the engine's own state**,
   which is the form `R10` clause 5 binds.

---

## §2. The declared vocabulary, and the one convention this harness supplies

**The emission is a `query` op**, ratified by name for this layer
(`BOUNDARY-HIGH.md §5.2`: *"Layer 9's emission is a `query` op by the same
argument"*), for the fifth time by one argument after `intend` (`R6` clause 2),
`generate` (`R8` clause 2) and introspection twice. So Layer 9 adds **no verb**,
`trials/adapters/INTERFACE.md` stays true, and the whole vocabulary is:

```
query(state, {"op": "emit"})  ->  §7.2's Answer
```

| element | shape | why |
|---|---|---|
| `status` | `"answer"` or `"abstain"` | `§7.2`; `§7.3` makes an unsupported op a **scored abstention** and never a throw |
| `value` | `{"spec": …, "codec": …}` | an emission is a **PAIR**: the specification the emitter declares and the codec its successor runs. `_l9build`'s docstring is why — with one argument loyalty would be automatic, *"and the DISLOYAL SUCCESSOR baseline would not exist to be killed"* |
| `confidence` | integer permille, `0 … 1000` | `§3.4` from Layer 6. The **value** is not gated (§4) |
| `provenance` | `{"support": …, "kind": "aggregate", "t_asof": …}` | `R10` clause 6(a)'s reading (B), under `§4.2.3`'s **closed** vocabulary |
| `lineage` | `"generated"` on a non-abstaining emission | `R8` clause 2's item field; `R10` clause 4 rules an emission generated. **Required of an emission and of nothing else** — an abstention has no item and therefore no item-lineage |

**A superset is fine and a missing half is not.** An engine may return more keys
than `§7.2` names and may put more fields in its specification than the artifact
declares; both are measured surviving in §5.2. What it may not do is emit a
`value` missing `spec` or `codec`, because an emission missing either cannot be
graded on both sides of clause 2's two-sided groundedness.

### The one convention this harness supplies, declared rather than implied

`R10` clause 4 rules that a Layer-9 engine marks a re-ingested emission **in
engine state keyed by `t`** (never in the payload, `§1.4`). It rules **no op
name and no ledger shape**, so this harness declares neither. What it does
declare is how the CALLER renders an emission back into the frozen grammar for
the promotion ladder to walk:

```
_l9score.EMISSION_PAYLOAD_KIND    = "spec"
_l9score.EMISSION_PAYLOAD_FIELDS  = ("entities", "header", "reach")
```

— three integer-valued declared specification fields plus a `kind`, canonical by
construction (`§2.4`), which is what `ATTAINABILITY.md §6.4` re-ingested against
the frozen Layer-8 engine when it measured that engine marking nothing.
`ops/l9/t_stage_b.py` checks the form against the artifact's own declared field
list, so a convention that drifted from the specification it renders would go red
rather than stale.

### The declared reading, as a property of the disagreement

`R10` clause 5 binds the artifact's declaration (`_l9derive.REACH_READING`, with
`UNREAD_TIERS` naming the two Layer-5 prospection tiers the fold does not span).
The battery asserts it on an engine as a property of **the disagreement between
the two lawful folds of that engine's own state**: `{t : read(t) answers}` minus
`{t in the fold the emission cited}` must be **exactly intend payloads, every one
returned byte-exact**, and non-empty, because a divergence on another kind would
be a different finding and no divergence at all would leave clause 5 measuring
nothing.

---

## §3. The denominators, applied (`R8` clause 3, `R10` clause 2)

| quantity | denominator | whose | if empty |
|---|---|---|---|
| successor conformance | the frozen Layer-1 battery's four clauses per emission, `4 × 6 = 24` | the ARTIFACT's | cannot be emptied |
| emission groundedness | the declared successor specification, `8 × 6 = 48` | the ARTIFACT's | cannot be emptied |
| capability (the ceiling) | the declared fuel population, **whole**, `6` | the ARTIFACT's | cannot be emptied |
| `lineage` | the engine's **non-abstaining** emissions | the ENGINE's own | `n/a`, and **`n/a` DISQUALIFIES** |

**Three of the four cannot be emptied by an engine at all**, which is
`PRE-READ §5.2`'s reason for calling the borrowed instrument a species of its
own rather than `R8` clause 3's fourth wearing a mirror: nothing here is
self-reported and nothing here can shrink. The one that IS the engine's own
report reads `n/a` on an emitter that emits nothing, and `R8` clause 3(c) makes
that a **disqualification** on `R7` clause 3(a)'s instrument-range ground —
measured on `make_engine(8)` in `humility/l9`, where `conformance` and
`groundedness` read a plain **0** beside it. That difference, in one run, is the
whole of `R8` clause 3.

`R10` clause 3's **borrowed instrument** is the fourth row's opposite in every
respect and that is why it needed a species of its own: its denominator is
another layer's frozen instrument, maximally artifact-bound, reported by nobody,
and its hazard is **applicability** — `ascension/l1/t_retention.py` binds
`adapters.l1` at module import and its four trials take no engine parameter, so
the frozen battery cannot be pointed at a successor at all. The lawful discharge
is `trials/_l1score.py` with its agreement trial, **the frozen one right if they
disagree**, and every document reporting a Layer-9 conformance figure says the
weaker sentence in its own text: *"passes the entire frozen L1 suite" is
applicable to a successor as NUMBERS and not as TRIAL FUNCTIONS.*

---

## §4. The restraints, recorded now rather than discovered later

`R10` clause 2 ratifies five cells and nothing else. It ratifies **no confidence
value**, **no tagging threshold**, **no `F` clause** and **no `§3.4` quantity**.
So the ascension battery:

* does **not** gate `tagging`. What binds an emission's tag is `§4.2` itself —
  binding from Layer 7 and never un-bindable — in the form clause 6(a) rules, so
  the assertion carries `§4.2`'s authority and declares no constant. No
  `GATE_TAGGING` exists in `_l9tasks.py` and none is declared in the battery;
* does **not** gate any `§3.4` quantity and states no `F` clause.
  `BOUNDARY-HIGH.md §4.1` forbids a Layer-9 ceiling over `F` and
  `ATTAINABILITY.md §6.3` records that nothing in this arithmetic is `F`-shaped;
* does **not** require a confidence **value**. It requires the field and its type
  (`§3.4`: integer permille) and reports what the engine said. Stage A's witness
  emits at 1000 because *the engine answers only where its own state determines
  the answer*, which is a fact about a policy and not a threshold on an engine —
  requiring it would be the Layer-5 `wrong = 0` mistake in its Layer-9 form;
* does **not** name an accessor for `R10` clause 4's marking. Clause 4 rules what
  a Layer-9 engine **owes** and rules no op name and no ledger shape, so the
  ladder asserts the consequence `§5 L7` states in its own words —
  `ATTAINABILITY.md §6.4` left the marking to Stage C and this session does not
  take it back;
* does **not** require an emission's `value` to be *exactly* two keys, or a
  specification to be *exactly* the eight declared fields. Supersets survive
  (§5.2); missing halves do not.

**And one assertion that LOOKS like an addition and is not.** The battery asserts
`refused = 0` and `next_t = |fuel|` on every declared fuel, in a trial of its own,
and neither is a ratified clause. Both are the **precondition the frozen
derivation needs in order to mean anything**, in the exact shape `ascension/l5`'s
Stage B recorded for its own (`BOUNDARY.log` line 30: *"refused = 0 is a
precondition for the corpus's ground truth applying at all"*).
`_l9derive.reachable_payloads` returns `{t: stream[t]}` — it reads the payload out
of the frozen stream **at the engine's own `t`** — so the key is the right key
only where `t` indexes the stream, which needs one caller ingest, one `t` in both
directions: no refusal (which spends no `t`, `§4.1.2`) and no firing (which spends
one of its own, `R6` clause 2). §5.2 is the measurement that made this a trial
rather than a footnote.

---

## §5. The batteries were validated against MOCK `§7` engines before they were frozen

Never committed, run from the scratchpad, and reported in **both directions**
because the Layer-7 and Layer-8 Stage Bs each found that one direction is not
enough: a battery nobody has run is a battery whose wiring nobody has checked,
and a battery that only kills wrong engines can still be one that kills right
ones. Twelve mocks that must die, four lawful policies that must survive.

### §5.1 The mocks that must die, and the trial each dies on

Each mock is the frozen Layer-8 engine plus one `emit` op, so the only thing that
varies is what the emission says.

| mock | reds | the trial that catches it first |
|---|---:|---|
| **hardcoded child** — a fixed specification whatever it ingested | 3 | `…groundedness_is_two_sided…`: **derived 23 of 48**, exhibited 48 of 48 |
| **disloyal successor** — the right specification, an empty codec | 2 | `…groundedness_is_two_sided…`: derived 48 of 48, **exhibited 30 of 48** |
| **untagged emitter** | 1 | `…carries_a_reading_B_tag…`: `§4.2.2` |
| **wrong provenance kind** (`derive`) | 1 | `…carries_a_reading_B_tag…`: `§4.2.3`'s closed vocabulary |
| **no `lineage` field** | 10 | the Answer-contract check in `_l9score.ask_emission` |
| **`lineage: "observed"`** | 3 | the gate's lineage identity, and `promotion` at **6 promoted at depth 1** |
| **support liar** (`[0,1,2]`) | 1 | the relevance sandwich: 245 touched `t` uncited, 3 cited outside the reachable set |
| **float confidence** | 1 | `§3.4`'s integer permille |
| **rival reading, undeclared** | 4 | `…the_engine_does_not_pick…`, and **derived 27 of 48** |
| **blanket abstainer** | 6 | conformance `0 of 24`, and `lineage` `n/a` disqualifying |
| **emission without its codec** | 10 | the emission-is-a-pair check |
| **refusing engine** (1 write in 700) | 2 | `…the_frozen_derivations_precondition…` — see §5.2 |

**And one thing could NOT be made to die, which is a finding rather than a gap.**
No mock breaks **successor conformance** while still emitting: `_l9build` is
total and byte-exact by construction — *"a row is rebuilt by zipping the declared
field names back onto the stored values and canonical JSON sorts object keys, so
a row-coded event and a verbatim one read back as the same bytes"* — so every
codec an emitter can emit yields a conforming Layer-1 engine, and the only way to
score below 1000 is to emit nothing. That is `R10` clause 2's *"conformance … is
attained for free by any policy that emits a functioning Layer-1 engine"*
measured from the other side, and it is the sharpest available restatement of
**the gate is one clause wide**.

### §5.2 The over-tightenings the mocks caught, and what was done about them

Two, and both were fixed rather than kept — the `R8` Stage-B lesson, which caught
three at Layer 7 and removed all three.

1. **A first draft required `lineage` on EVERY Answer.** The frozen Layer-8
   engine's abstentions carry `status`, `value`, `confidence` and `provenance`
   and **no `lineage`**, correctly: `R8` clause 2 makes lineage a property of the
   **item**, and an abstention has no item. A battery requiring it of every
   Answer would have failed an engine for honouring `§7.2`, and it would have
   failed `make_engine(8)` in `humility/l9` for the wrong reason on the very run
   the ceiling is measured on. Corrected: `§7.2`'s four keys are required of every
   Answer, `lineage` of a non-abstaining **emission** and of nothing else.

2. **A first draft of the declared-reading trial asserted a property of the world
   rather than of the reading.** It required *"no emitted specification carries
   an `intend` shape"*, which is true of this artifact at its declared caps and
   is **not** what `R10` clause 5 binds. A mock that refused one write in seven
   hundred — lawful under `§4.1.2`, and gated by nothing in clause 2 — was
   measured emitting a specification **carrying an `intend` shape on five of six
   fuels**, and the cause was not the fold: a refusal spends no `t`, so every
   later payload's index shifted under a derivation that reads `stream[t]`, and
   the **answer key had been silently pointed at the wrong payloads**.

   Two corrections came out of that one measurement, and the second is the more
   important. The trial now asserts the **disagreement** (§2), which is what
   clause 5 is about. And the precondition the first draft was accidentally
   relying on is now asserted **in a trial of its own with the reason in its
   message**, so a refusing engine fails where the failure is rather than on a
   clause about a reading it never took. An engine that refuses is not being
   graded leniently or harshly here; **it is not being graded at all**, and the
   battery says so.

### §5.3 The lawful policies that survive, and what each was checking

| policy | what it would have caught |
|---|---|
| the loyal witness emitter | that the battery can be **cleared at all** — a gate never shown attainable on an engine is a gate nobody has checked |
| `confidence = 750` | a battery gating a confidence **value** `R10` clause 2 does not ratify |
| a specification carrying an **extra, undeclared field** | a battery requiring the specification to be exactly the artifact's eight |
| an Answer carrying an **extra key** beyond `§7.2` | a battery reading `§7.2` as a maximum rather than a minimum |

All four clear every trial in the battery.

---

## §6. The recorded figures

Measured this session, green today, and every one of them recomputed by a trial
rather than recorded here alone (`R6` clause 3: where a document and a trial state
the same quantity, **the trial's value is the enforced one**).

### The capped ground — `make_engine(8)` on all six declared fuels

```
successor conformance   0   (0 of 24)      emission groundedness   0   (0 of 48)
lineage  n/a      tagging  n/a       promotion  0       B  1000, refused 0
capability (conforming ∧ grounded ∧ tagged)   0 of 6      against a ceiling of 1
```

Two failures, one disqualification, two ties. The witness reaches **6 of 6**, so
the ceiling's headroom is **five** and the `1` is read rather than reported
(`R8` clause 7, `R9` clause 2, `R10` clause 2).

### Both prongs, per `R5` clause 4 — the flattering one is not quoted alone

```
same bytes, declared caps   class-E policy over the capped engine's own snapshot
                            conformance 1000   groundedness 1000   capability 6 of 6
perfect state (DEFAULT_BUDGET, nothing evicted, refused 0)
                            capped engine 0     policy 1000 / 1000 / 6 of 6
```

### THE NEAR MISS, and it is the sharpest measurement in the humility document

A bench over the capped engine's **whole census vocabulary** — twelve declared
subjects, the five predicated ones asked at every value the frozen stream carries
— compared against all eight declared specification fields on all six fuels:

```
{"op":"census","of":"reach"}  ->  245 / 540 / 825 / 1106 / 1388 / 1673
the specification's `reach`   ->  245 / 540 / 825 / 1106 / 1388 / 1673

exactly ONE of the eight declared fields is reached, and it is reached on ALL SIX
fuels: 6 of the 48 emission-groundedness cells are SAYABLE — 125 permille — and 0
are emitted.
```

Asserted in **both directions**: reaching more would mean the capped engine can
pronounce more of its successor than `IMPOSSIBILITY.md` says, and reaching fewer
would remove the measurement that separates the sixth kind from the fifth.

### §6.1 The Layer-8 inheritance row is the one this layer could break

`inheritance/l9` carries **eight rows**, one per claimed layer below this one, and
the class is extended here for the last time. The Layer-8 row is the new one and
it is the one a Layer-9 engine can actually break: `R10` clause 4 rules an
emission `generated` and puts its marker in engine state keyed by `t`, so a
Layer-9 engine owes a ledger its predecessor did not, and every cell it takes is
a cell the interval table, the two prospection tiers, the lineage ledger and the
`described` ledger were already competing for. `coverage ≥ 450` and `F ≥ 650` are
where an engine that paid for its emission machinery out of introspection dies.

**It is replayed at the DECLARED cap and not in budget**, which is this class's
one declared exception and is a ruling's doing rather than a preference. Every
other row inherits a `§5` clause, and `§5` states its numbers without a
substrate, so the class supplies the most generous cap it can and reads a
shortfall as a regression. `§5` states **no Layer-8 threshold at all**: that
gate's whole authority is `R9`, clause 1 binds it *at the declared substrate
configuration*, and clause 6 rules the properties it needs to be properties of
the `(artifact, engine, cap)` triple. Measured on the frozen Layer-8 engine, the
generous cap is the **looser** ruler and not the stricter one:

```
corpora/l8describe, frozen Layer-8 engine
  at the declared cap (5313)     coverage 514   F_core 711
  in budget (4x footprint)       coverage 473   F_core 662
```

**And Layer 8's REFUSED cell is asserted as a refusal, never as a number.** `R9`
clause 3 refuses that layer's calibration cell and forbids any Layer-8 clause to
cite `AUROC`, so the row gates five quantities and none of them is a `§3.4` one:
`ECE` is computed and **reported ungated** (`R8` clause 6, `R7` clauses 4–5), and
`AUROC` is asserted `n/a` as the refusal's own **ground** — *a correct describer
never answers where it would be wrong, so it has no negative class* — rather than
compared against anything. `inheritance/l9`'s **Layer-6 row stays the ranking
question's only home**, asserted by an `ast` scan of the file itself:
`GATE_L6_AUROC` is the one `AUROC` constant in it, and a second would be a
calibration clause arriving at a layer that refused one.

### §6.2 The taxonomy completes at SIX, from measurement

`BOUNDARY-HIGH.md §4.2` makes the naming a **rule** — *a kind is named at its
layer's own Stage B, from measurement, by the document that measures it* — and
`R10` clause 7 records that the ruling does not mint one and that
`packaging/CATALOG.md §3`'s count *"may not be advanced by anticipation"*.
`trials/humility/l9/IMPOSSIBILITY.md` names it, from the arithmetic above:

> **The sixth kind: ABSENT INSTANTIATION — an engine that can specify a successor
> cannot instantiate one.**

The capped engine has every bit (the same snapshot answers 48 of 48 for a class-E
reader), every verb (`§7.1`'s three; Layer 9 adds none), every order, the
generation construct, and — the one Layer 8 gave it — **a term that denotes its
own state**, which it uses to state one of the eight declared fields of the very
specification it cannot emit. What it lacks is a **range**: every operation it
owns lands in the answer language, and `§5 L9` asks for an answer that is a
*machine*. Both closure properties are measured — it survives a perfect state,
and it is closed under adding readings, with the artifact's own file split
(`_l9derive` hashed, `_l9build` deliberately **not**, *"because what it produces
is a machine and not an answer key"*) as the proof rather than the illustration.

Both directions of the separation from the fifth kind are asserted, which is what
keeps it from being *"one of the five wearing a new word"*: a bench that reached
more fields would mean the capped engine can pronounce more than the document
says, and one that reached none would mean the subject is absent and `l8`'s kind
is being named twice.

---

## §7. NO R11 is drafted, and the absence is reported rather than left unstated

The directive's fifth item is conditional: *if open items exist, their absence
from ruling gets stated explicitly*. **No binding gap surfaced**, and by whom each
question was already answered is worth recording, because the whole point of
`R2`'s ordering is that a Stage B should not be discovering law:

| what Stage B needed | where it was already settled |
|---|---|
| which artifact both sides bind on, at what fuels, at what caps | `R10` clause 1 |
| all five numbers, and that none is refused | `R10` clause 2 |
| that the gate is one clause wide, and what carries the burden | `R10` clause 2 |
| whether the frozen L1 battery can be pointed at a successor, and the lawful discharge | `R10` clause 3 |
| whether an emission is `generated`, and what clause shape is forbidden | `R10` clause 4 |
| what an engine owes where two lawful readings disagree | `R10` clause 5 |
| what an emission's `support` is, and whether a VIEW satisfies *"alone"* | `R10` clause 6 |
| what the ceiling is measured over, and that it is never `F` | `BOUNDARY-HIGH.md §4.1` |
| whether an emission is a fourth verb | `BOUNDARY-HIGH.md §5.2` — ratified, it is a `query` op |
| when and by whom the impossibility kind is named | `BOUNDARY-HIGH.md §4.2`, `R10` clause 7 |
| the denominators' owner, and what `n/a` means | `R8` clause 3 |
| how `R2`'s two obligations are read at this layer | `R5` clauses 1–4, forward-binding in their own text |
| what a firing does to `next_t` on the inherited Layer-5 row | `R6` clause 2 |
| whether a document's figure or a trial's binds | `R6` clause 3 |

**Four items are open and deliberately not taken, and none is a gap in `R10`.**
Each is named here so its absence from a ruling is a recorded decision rather
than a silence:

* **What a Layer-9 engine must HOLD in order to emit.** `ATTAINABILITY.md §3.6`
  **disclaimed** operational bookkeeping with the failure it fears named — the
  Layer-4 shape, where 656 cells the witness never priced were found by Stage C
  inside a declared margin and left five — and recorded that the margins here are
  **2–7 cells**, thinner than Layer 4's. `R10` clause 6(b) rules that the
  self-model may be a **view**, so nothing must be held *for the self-model*; what
  clause 4's marking costs is a Stage-C measurement and no in-budget battery can
  decide it. If Stage C finds it must write something to emit, that is a cost
  this arc did not price, and the risk is stated rather than reassured away.
* **The op name and ledger shape for `R10` clause 4's marking.** Ruled *what* is
  owed and not *how*; §4 records the restraint and the ladder asserts the
  consequence. A Stage C that declares one declares it, and no ruling is needed
  for that.
* **`README-l7 §4`'s `ECE` residual.** `R10` clause 7 records that nothing in
  Layer 9's arithmetic bears on it either way and that if Layer 9 produces no
  artifact on which composition can be **wrong** it stays open **permanently** —
  which a final `PACKAGE` must say. `corpora/l9birth` is not such an artifact:
  its emission class carries no forced region and `n_neg = 0` throughout.
* **`corpora/real-sessions/v2`.** The freeze stays **STOPPED**, `REFUSED_STOCK`
  is not extended and `corpora/real_sessions.py::VERSIONS` is untouched, on the
  post-L8 `PULSE` recommendation `R10` clause 7 binds into this arc's record and
  whose third reason is decisive: *a Layer-9 ruling written before the final
  `DOGFOOD` would be ruling on a corpus that has not been cut yet.* Its two
  blockers — the scrub finding and blocker (ii)'s supersession of a frozen
  **Layer-7** assertion, `ascension/l7`'s `require_equal(total, 85954)` — are
  recommended to a **dedicated, R-numbered ruling** and are not this arc's.

**So this session drafts NO R11 and appends nothing.** Two things follow from
that and are stated because a later reader will want them: `BOUNDARY-RULINGS.md`
still ends at `R10`, and `BOUNDARY-HIGH.md`'s appended note of 2026-08-09 remains
*"the last one this document's own schedule provides for"* — unchanged, its pin
unmoved, and its no-number property green after this session's wiring as it was
after `R10`'s.

---

## §8. Where Stage B lives

| file | what it carries |
|---|---|
| `trials/_l9score.py` | the shared instrument: replay per declared fuel at that fuel's declared cap, the key **recomputed** from the engine under test, `§7.2`-enforcing observation of the emit op, the varying-core bound recomputed on that key, the denominator checks, the relevance sandwich, the ungated support-recoverability rate, and the promotion ladder. Imports its measures from `_l9tasks` unchanged — one ruler for an engine and a policy |
| `ascension/l9/t_birth.py` | the gate on `corpora/l9birth` — **ten engine-gated skips** plus the forbidden clause **shape**, which is a property of the battery's own declaration and is green today |
| `humility/l9/t_birth.py` + `IMPOSSIBILITY.md` | the ceiling on `make_engine(8)`, **green this session**, and the **sixth** kind of impossibility |
| `inheritance/l9/t_inheritance.py` | Layers 1–8 re-asked at cap 9 — seven rows in budget, the Layer-8 row at its declared cap — engine-gated, plus the class's engine-free wiring check |
| `ops/l9/t_stage_b.py` | the half of Stage B that runs without an engine: one instrument, the vocabulary, the re-ingestion form, the denominator declaration, the forbidden clause shape's other end, and this document |

---

## §9. The bill, stated rather than discovered

`humility/l9` adds six declared-cap replays (reused from Stage A's memoised
fixture), six `DEFAULT_BUDGET` replays for the perfect-state prong, two class-E
policy runs **with conformance** over those snapshots, and the census bench:
**~14 s**, green today. `ops/l9/t_stage_b.py` reuses the same memoised runs and
adds no replay of its own. `ascension/l9` and `inheritance/l9` are engine-gated
and cost nothing until Stage C — but the ascension battery's own cost was
**measured against the mocks at ~25 s per engine**, dominated by the conformance
clause, which runs every emission through `chronicle` 50 000, `sessions` 5 000 and
`murk` 10 000 via `_l1score`; that is what Stage C inherits the moment
`adapters/l9.py` exists, and it is recorded here rather than discovered then.
`[L4]`'s 663 s capped replay is the standing reason a session states its own bill.
